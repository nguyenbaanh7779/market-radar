"""Score a calls file against stored bars and save the scorecard."""

from __future__ import annotations

import dataclasses
import hashlib
import json
import subprocess
from pathlib import Path

import pandas as pd

from market_radar.calendar import TradingCalendar
from market_radar.config import Settings
from market_radar.data.quality import price_limits
from market_radar.data.store import BarStore
from market_radar.scorecard.calls import (
    DEDUP_SESSIONS,
    drop_repeats,
    read_calls,
)
from market_radar.scorecard.prices import fill_gaps, load_rule7
from market_radar.scorecard.score import (
    BENCHMARK,
    Costs,
    base_rate,
    close_table,
    format_row,
    score_calls,
    summarize,
)


@dataclasses.dataclass(frozen=True)
class ScorecardResult:
    """Everything one scorecard run produced.

    Attributes:
        calls: Kept calls, scored, one row each.
        summary: One row per broker and rating group.
        text: The rows as text for the post.
        missing: Symbols called but without stored bars.
        last_session: Last session with bars, i.e. the scoring date.
        prices: ``rule7`` (raw closes adjusted for share events only)
            or ``arena`` (Arena's bars, adjusted for cash dividends
            too, against rule 7).
        events: Ex-dates found in the rule-7 prices (empty for
            ``arena``).
        filled: Rule-7 closes missing from CafeF and filled from
            Arena (see ``prices.fill_gaps``).
        horizon: Sessions from entry to exit.
        costs: Stock-side costs used.
        calls_path: The calls file scored.
        unmatched: Listed cash dividends with no price drop on their
            ex-date (see ``prices.unmatched_cash``); a final page needs
            none.
        prices_last: Earliest and latest last date of the CafeF
            histories (``None`` for ``arena``).
    """

    calls: pd.DataFrame
    summary: pd.DataFrame
    text: str
    missing: list[str]
    last_session: pd.Timestamp
    prices: str = "arena"
    events: pd.DataFrame = dataclasses.field(
        default_factory=pd.DataFrame)
    filled: int = 0
    horizon: int = 63
    costs: Costs | None = None
    calls_path: Path | None = None
    unmatched: pd.DataFrame = dataclasses.field(
        default_factory=pd.DataFrame)
    prices_last: tuple[pd.Timestamp, pd.Timestamp] | None = None


class StalePricesError(ValueError):
    """CafeF histories end before the stored bars."""


def run_scorecard(
    settings: Settings,
    calls_path: Path,
    horizon: int = 63,
    prices_dir: Path | None = None,
) -> ScorecardResult:
    """Read calls, score them and build the scorecard.

    Args:
        settings: Run settings (data folder, costs, universe).
        calls_path: CSV of calls (see ``config/calls.example.csv``).
        horizon: Sessions from entry to exit; 63 is the main figure,
            21 and 126 the secondary ones.
        prices_dir: Folder of CafeF histories (``collect-prices``),
            for stock prices as rule 7 wants them; VN-Index stays on
            the stored bars. Without it Arena's bars are used, which
            also take out cash dividends.

    Returns:
        The scored calls, the summary and its text.

    Raises:
        ValueError: No VN-Index bars are stored.
        StalePricesError: A CafeF history ends before the symbol's
            stored bars.
    """
    store = BarStore(settings.data_dir / "raw" / "bars")
    raw_calls = read_calls(calls_path)
    symbols = sorted(set(raw_calls["symbol"]))
    bars = store.load([BENCHMARK, *symbols])
    index_bars = bars[bars["symbol"] == BENCHMARK]
    if index_bars.empty:
        raise ValueError(f"No {BENCHMARK} bars in {store.root}")
    calendar = TradingCalendar(index_bars["date"])
    factors = None
    moves = None
    events = pd.DataFrame()
    unmatched = pd.DataFrame()
    prices_last = None
    filled = 0
    if prices_dir is None:
        closes = close_table(bars).reindex(calendar.sessions)
        missing = [symbol for symbol in symbols if symbol not in closes]
    else:
        arena = close_table(bars)
        rule7 = load_rule7(prices_dir, symbols, arena,
                           calendar.sessions)
        arena = arena.reindex(calendar.sessions)
        prices_last = _check_fresh(rule7.closes, arena)
        closes, filled = fill_gaps(
            rule7.closes.reindex(calendar.sessions), arena)
        closes[BENCHMARK] = arena[BENCHMARK]
        factors = rule7.factors.reindex(calendar.sessions).ffill()
        moves = rule7.moves.reindex(calendar.sessions)
        events = rule7.events
        unmatched = rule7.unmatched
        missing = rule7.missing
    kept = drop_repeats(raw_calls, calendar)
    costs = Costs.from_settings(settings.trading)
    scored = score_calls(kept, closes, calendar, costs, horizon,
                         _limit_table(bars, settings, calendar), factors,
                         moves)
    summary = summarize(scored, base_rate(scored, closes, costs))
    text = "\n\n".join(format_row(row, horizon)
                       for _, row in summary.iterrows())
    return ScorecardResult(
        calls=scored, summary=summary, text=text, missing=missing,
        last_session=calendar.last,
        prices="arena" if prices_dir is None else "rule7",
        events=events, filled=filled, horizon=horizon, costs=costs,
        calls_path=calls_path, unmatched=unmatched,
        prices_last=prices_last)


def _check_fresh(
    rule7: pd.DataFrame, arena: pd.DataFrame
) -> tuple[pd.Timestamp, pd.Timestamp] | None:
    """Fail when a CafeF history ends before the symbol's bars.

    Args:
        rule7: Rule-7 closes by date and symbol, as read.
        arena: Stored closes by date and symbol, on the calendar.

    Returns:
        The earliest and latest last date of the CafeF histories.

    Raises:
        StalePricesError: Some histories stop early.
    """
    last = rule7.apply(lambda column: column.last_valid_index()).dropna()
    if last.empty:
        return None
    stale = [symbol for symbol, day in last.items()
             if symbol in arena
             and arena[symbol].last_valid_index() is not None
             and day < arena[symbol].last_valid_index()]
    if stale:
        raise StalePricesError(
            f"CafeF prices end before the stored bars for "
            f"{', '.join(stale)}; run `market-radar collect-prices "
            "<calls.csv> --refresh`")
    return last.min(), last.max()


def run_stamp(result: ScorecardResult) -> str:
    """Name a run by scoring date, horizon and prices.

    Args:
        result: Output of :func:`run_scorecard`.

    Returns:
        E.g. ``20261231_h63_rule7``, so secondary horizons and price
        sources do not overwrite the main run.
    """
    return (f"{result.last_session:%Y%m%d}_h{result.horizon}"
            f"_{result.prices}")


def save_scorecard(
    result: ScorecardResult, out_dir: Path, final: bool = False
) -> list[Path]:
    """Write the scored calls, the summary, the text and the metadata.

    Args:
        result: Output of :func:`run_scorecard`.
        out_dir: Folder for the files (created when missing); the
            metadata goes to its ``metadata`` subfolder.
        final: The run passed every check of ``--final``.

    Returns:
        The paths written.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = run_stamp(result)
    paths = [out_dir / f"calls_scored_{stamp}.csv",
             out_dir / f"scorecard_{stamp}.csv",
             out_dir / f"scorecard_{stamp}.txt",
             out_dir / "metadata" / f"{stamp}.json"]
    result.calls.to_csv(paths[0], index=False)
    result.summary.to_csv(paths[1], index=False)
    paths[2].write_text(result.text + "\n", encoding="utf-8")
    paths[3].parent.mkdir(exist_ok=True)
    metadata = {**run_metadata(result), "final": final}
    paths[3].write_text(json.dumps(metadata, indent=2) + "\n",
                        encoding="utf-8")
    return paths


def run_metadata(result: ScorecardResult) -> dict:
    """Describe a run well enough to repeat it.

    Args:
        result: Output of :func:`run_scorecard`.

    Returns:
        Horizon, rule-6 window, prices, costs, the calls file and its
        SHA-256, the span of CafeF last dates, closes filled, unmatched
        cash dividends and the git commit of the code.
    """
    calls_path = result.calls_path
    last = result.prices_last
    return {
        "last_session": f"{result.last_session.date()}",
        "horizon": result.horizon,
        "dedup_sessions": DEDUP_SESSIONS,
        "prices": result.prices,
        "costs": (dataclasses.asdict(result.costs)
                  if result.costs else None),
        "calls_file": str(calls_path) if calls_path else None,
        "calls_sha256": (hashlib.sha256(calls_path.read_bytes())
                         .hexdigest()
                         if calls_path and calls_path.exists() else None),
        "cafef_last_min": f"{last[0].date()}" if last else None,
        "cafef_last_max": f"{last[1].date()}" if last else None,
        "closes_filled": result.filled,
        "unmatched_cash": len(result.unmatched),
        "git_commit": _git_commit(),
    }


def _git_commit() -> str | None:
    """Return the commit of this code, marked when files changed."""
    here = Path(__file__).resolve().parent
    try:
        commit = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=here, check=True,
            capture_output=True, text=True).stdout.strip()
        dirty = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=no"],
            cwd=here, check=True, capture_output=True,
            text=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None
    return f"{commit}-dirty" if dirty else commit


def _limit_table(
    bars: pd.DataFrame, settings: Settings, calendar: TradingCalendar
) -> pd.DataFrame | None:
    """Return daily price limits by date and symbol, universe only."""
    universe = settings.universe
    known = bars[bars["symbol"].isin(universe.stocks)]
    if known.empty:
        return None
    known = known.reset_index(drop=True)
    limits = known.assign(limit=price_limits(known, universe))
    table = limits.pivot_table(index="date", columns="symbol",
                               values="limit", aggfunc="last")
    return table.reindex(calendar.sessions)
