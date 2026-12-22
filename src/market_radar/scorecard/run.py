"""Score a calls file against stored bars and save the scorecard."""

from __future__ import annotations

import dataclasses
from pathlib import Path

import pandas as pd

from market_radar.calendar import TradingCalendar
from market_radar.config import Settings
from market_radar.data.quality import price_limits
from market_radar.data.store import BarStore
from market_radar.scorecard.calls import drop_repeats, read_calls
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
    events = pd.DataFrame()
    filled = 0
    if prices_dir is None:
        closes = close_table(bars).reindex(calendar.sessions)
        missing = [symbol for symbol in symbols if symbol not in closes]
    else:
        arena = close_table(bars)
        rule7 = load_rule7(prices_dir, symbols, arena,
                           calendar.sessions)
        arena = arena.reindex(calendar.sessions)
        closes, filled = fill_gaps(
            rule7.closes.reindex(calendar.sessions), arena)
        closes[BENCHMARK] = arena[BENCHMARK]
        factors = rule7.factors.reindex(calendar.sessions).ffill()
        events = rule7.events
        missing = rule7.missing
    kept = drop_repeats(raw_calls, calendar, horizon)
    costs = Costs.from_settings(settings.trading)
    scored = score_calls(kept, closes, calendar, costs, horizon,
                         _limit_table(bars, settings, calendar), factors)
    summary = summarize(scored, base_rate(scored, closes, costs))
    text = "\n\n".join(format_row(row, horizon)
                       for _, row in summary.iterrows())
    return ScorecardResult(
        calls=scored, summary=summary, text=text, missing=missing,
        last_session=calendar.last,
        prices="arena" if prices_dir is None else "rule7",
        events=events, filled=filled)


def save_scorecard(result: ScorecardResult, out_dir: Path) -> list[Path]:
    """Write the scored calls, the summary and the text.

    Args:
        result: Output of :func:`run_scorecard`.
        out_dir: Folder for the files (created when missing).

    Returns:
        The paths written.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = f"{result.last_session:%Y%m%d}"
    paths = [out_dir / f"calls_scored_{stamp}.csv",
             out_dir / f"scorecard_{stamp}.csv",
             out_dir / f"scorecard_{stamp}.txt"]
    result.calls.to_csv(paths[0], index=False)
    result.summary.to_csv(paths[1], index=False)
    paths[2].write_text(result.text + "\n", encoding="utf-8")
    return paths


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
