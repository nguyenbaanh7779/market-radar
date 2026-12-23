"""Score broker calls against VN-Index by the fixed method of experiment A.

The method is in ``docs/product/experiments.md`` (fixed on 2026-12-08,
before any call was scored). In short: entry at the close of the
session after publication, a fixed horizon of 63 sessions, fees and tax
on the stock side, and a positive call is right when the stock beats
VN-Index. Each broker's hit rate sits next to the base rate of the
stocks it covers over the same windows.
"""

from __future__ import annotations

import dataclasses
import math

import numpy as np
import pandas as pd

from market_radar.calendar import TradingCalendar
from market_radar.config import TradingSettings
from market_radar.scorecard.calls import NEGATIVE, NEUTRAL, POSITIVE

BENCHMARK = "VNINDEX"
MIN_CALLS = 30
TARGET_SESSIONS = 252
Z_95 = 1.959964
LIMIT_TOLERANCE_PCT = 0.5


@dataclasses.dataclass(frozen=True)
class Costs:
    """Round-trip costs on the stock side, as fractions.

    Attributes:
        buy_fee: Brokerage fee on the buy.
        sell_fee: Brokerage fee on the sell.
        sell_tax: Tax on the sell.
    """

    buy_fee: float
    sell_fee: float
    sell_tax: float

    @classmethod
    def from_settings(cls, rules: TradingSettings) -> Costs:
        """Take the costs of the paper-trading rules.

        Args:
            rules: Trading settings with fees and tax in percent.

        Returns:
            Costs as fractions.
        """
        return cls(buy_fee=rules.buy_fee_pct / 100.0,
                   sell_fee=rules.sell_fee_pct / 100.0,
                   sell_tax=rules.sell_tax_pct / 100.0)

    def net_return(self, entry: float, exit_: float) -> float:
        """Return the stock return after buying and selling costs.

        Args:
            entry: Entry close.
            exit_: Exit close.

        Returns:
            Net return as a fraction.
        """
        bought = entry * (1.0 + self.buy_fee)
        sold = exit_ * (1.0 - self.sell_fee - self.sell_tax)
        return sold / bought - 1.0


def close_table(bars: pd.DataFrame) -> pd.DataFrame:
    """Pivot long bars into closes by date and symbol.

    Args:
        bars: Long bars with ``symbol``, ``date`` and ``close``.

    Returns:
        Closes indexed by date, one column per symbol.
    """
    return bars.pivot_table(index="date", columns="symbol",
                            values="close", aggfunc="last").sort_index()


def score_calls(
    calls: pd.DataFrame,
    closes: pd.DataFrame,
    calendar: TradingCalendar,
    costs: Costs,
    horizon: int = 63,
    limits_pct: pd.DataFrame | None = None,
    board_factors: pd.DataFrame | None = None,
    moves: pd.DataFrame | None = None,
) -> pd.DataFrame:
    """Score each call over a fixed horizon.

    A positive call is right when its net return beats VN-Index; a
    negative call is right when the stock's return before costs trails
    VN-Index (no trade is made); neutral calls are counted, not scored.
    A call without a full horizon of realised sessions is ``pending``.

    Args:
        calls: Kept calls from :func:`drop_repeats`.
        closes: Closes from :func:`close_table`, with ``VNINDEX``.
        calendar: Realised trading sessions.
        costs: Stock-side costs.
        horizon: Sessions from entry to exit.
        limits_pct: Optional daily price limits by date and symbol, to
            flag entries that closed at the ceiling or the floor.
        board_factors: Optional factors from board prices to
            ``closes`` by date and symbol (see ``prices.board_factor``).
            A target is scaled by the factor of the publication day,
            the board it was set on, and the entry and exit closes are
            reported as on the board; without factors ``closes`` are
            taken as board prices.
        moves: Optional moves from the reference price by date and
            symbol (``close / reference - 1``), which the price limit
            applies to. Without them, or where a move is missing, the
            move between two ``closes`` is used, which on an ex-date
            includes the cash drop.

    Returns:
        One row per call with entry and exit sessions and closes
        (thousand VND), returns, excess return, ``status`` (scored,
        pending, no_data, neutral) and ``right`` (True, False or NA).

    Raises:
        KeyError: ``closes`` has no VN-Index column.
    """
    if BENCHMARK not in closes:
        raise KeyError(f"Closes need a {BENCHMARK} column")
    sessions = calendar.sessions
    rows = []
    for call in calls.itertuples(index=False):
        rows.append(_score_one(call, closes, sessions, costs, horizon,
                               limits_pct, board_factors, moves))
    scored = pd.concat([calls.reset_index(drop=True),
                        pd.DataFrame(rows)], axis=1)
    scored["right"] = scored["right"].astype("boolean")
    return scored


def _score_one(call, closes, sessions, costs, horizon, limits_pct,
               board_factors, moves):
    """Score one call; see :func:`score_calls`."""
    result = {"entry": pd.NaT, "exit": pd.NaT, "entry_close": np.nan,
              "exit_close": np.nan, "stock_return": np.nan,
              "net_return": np.nan, "index_return": np.nan,
              "excess_return": np.nan, "limit_at_entry": False,
              "target_reached": pd.NA, "status": "pending",
              "right": pd.NA}
    later = np.flatnonzero(sessions > call.published)
    if later.size == 0 or later[0] + horizon >= len(sessions):
        return result
    entry_day = sessions[later[0]]
    exit_day = sessions[later[0] + horizon]
    result["entry"] = entry_day
    result["exit"] = exit_day
    if call.symbol not in closes:
        result["status"] = "no_data"
        return result
    entry = closes.at[entry_day, call.symbol]
    exit_ = closes.at[exit_day, call.symbol]
    if not (np.isfinite(entry) and np.isfinite(exit_)):
        result["status"] = "no_data"
        return result
    index_return = (closes.at[exit_day, BENCHMARK]
                    / closes.at[entry_day, BENCHMARK] - 1.0)
    stock_return = exit_ / entry - 1.0
    net_return = costs.net_return(entry, exit_)
    entry_factor = _factor(board_factors, entry_day, call.symbol)
    until = sessions[sessions <= call.published]
    set_on = until[-1] if len(until) else entry_day
    target_factor = _factor(board_factors, set_on, call.symbol)
    result.update(entry_close=entry / entry_factor,
                  exit_close=exit_ / _factor(board_factors, exit_day,
                                             call.symbol),
                  stock_return=stock_return, net_return=net_return,
                  index_return=index_return,
                  excess_return=net_return - index_return,
                  limit_at_entry=_limit_at_entry(
                      call.symbol, entry_day, closes, limits_pct, moves),
                  target_reached=_target_reached(
                      call, entry_day, closes, sessions, target_factor))
    if call.group == NEUTRAL:
        result["status"] = "neutral"
        return result
    result["status"] = "scored"
    if call.group == POSITIVE:
        result["right"] = net_return > index_return
    else:
        result["right"] = stock_return < index_return
    return result


def _limit_at_entry(symbol, entry_day, closes, limits_pct, moves=None):
    """Tell whether the entry session closed near its price limit."""
    if limits_pct is None or symbol not in limits_pct:
        return False
    move = np.nan
    if moves is not None and symbol in moves and entry_day in moves.index:
        move = abs(moves.at[entry_day, symbol]) * 100.0
    if not np.isfinite(move):
        history = closes[symbol].loc[:entry_day].dropna()
        if len(history) < 2:
            return False
        move = abs(history.iloc[-1] / history.iloc[-2] - 1.0) * 100.0
    limit = limits_pct.at[entry_day, symbol]
    return bool(np.isfinite(limit)
                and move >= limit - LIMIT_TOLERANCE_PCT)


def _factor(board_factors, day, symbol):
    """Return the board-to-closes factor of a day, 1 when unknown."""
    if board_factors is None or symbol not in board_factors:
        return 1.0
    value = board_factors.at[day, symbol]
    return float(value) if np.isfinite(value) else 1.0


def _target_reached(call, entry_day, closes, sessions, factor=1.0):
    """Tell whether a close reached the target within 12 months."""
    target = call.target_price * factor
    if not np.isfinite(target) or call.group == NEUTRAL:
        return pd.NA
    start = int(np.flatnonzero(sessions == entry_day)[0])
    if start + TARGET_SESSIONS >= len(sessions):
        return pd.NA
    window = closes[call.symbol].loc[
        entry_day:sessions[start + TARGET_SESSIONS]]
    if call.group == POSITIVE:
        return bool((window >= target).any())
    return bool((window <= target).any())


def base_rate(
    scored: pd.DataFrame, closes: pd.DataFrame, costs: Costs
) -> pd.DataFrame:
    """Compute each broker's base rate over its own windows.

    For every scored positive call, every stock the broker covers is
    checked over the same entry and exit sessions: does it beat
    VN-Index after the same costs? The base rate is the share that do.

    Args:
        scored: Output of :func:`score_calls`.
        closes: Closes from :func:`close_table`.
        costs: Stock-side costs.

    Returns:
        One row per broker: ``base_pairs`` and ``base_rate``.
    """
    rows = []
    for broker, calls in scored.groupby("broker", sort=True):
        covered = [symbol for symbol in calls["symbol"].unique()
                   if symbol in closes]
        windows = calls[(calls["status"] == "scored")
                        & (calls["group"] == POSITIVE)]
        beat = 0
        pairs = 0
        for entry_day, exit_day in zip(windows["entry"], windows["exit"],
                                       strict=True):
            index_return = (closes.at[exit_day, BENCHMARK]
                            / closes.at[entry_day, BENCHMARK] - 1.0)
            entry = closes.loc[entry_day, covered]
            exit_ = closes.loc[exit_day, covered]
            valid = entry.notna() & exit_.notna()
            net = costs.net_return(entry[valid], exit_[valid])
            beat += int((net > index_return).sum())
            pairs += int(valid.sum())
        rows.append({"broker": broker, "base_pairs": pairs,
                     "base_rate": beat / pairs if pairs else np.nan})
    return pd.DataFrame(rows)


def wilson_interval(hits: int, n: int) -> tuple[float, float]:
    """Return the 95 % Wilson interval of a proportion.

    Args:
        hits: Successes.
        n: Trials.

    Returns:
        Lower and upper bounds, or NaN when ``n`` is 0.
    """
    if n == 0:
        return math.nan, math.nan
    share = hits / n
    centre = share + Z_95**2 / (2 * n)
    spread = Z_95 * math.sqrt(share * (1 - share) / n + Z_95**2 / (4 * n**2))
    scale = 1 + Z_95**2 / n
    return (centre - spread) / scale, (centre + spread) / scale


def summarize(
    scored: pd.DataFrame, base: pd.DataFrame, min_calls: int = MIN_CALLS
) -> pd.DataFrame:
    """Build one scorecard row per broker and rating group.

    Args:
        scored: Output of :func:`score_calls`.
        base: Output of :func:`base_rate`.
        min_calls: Scored calls needed before a hit rate is shown.

    Returns:
        Rows with counts, hit rate and its interval, mean and median
        excess return, share of targets reached, the base rate for
        positive calls, and ``enough`` (False below ``min_calls``).
    """
    rows = []
    for (broker, group), calls in scored.groupby(["broker", "group"],
                                                 sort=True):
        done = calls[calls["status"] == "scored"]
        hits = int(done["right"].sum())
        n = len(done)
        low, high = wilson_interval(hits, n)
        targets = calls["target_reached"].dropna()
        enough = n >= min_calls
        rows.append({
            "broker": broker, "group": group, "calls": len(calls),
            "scored": n, "pending": int((calls["status"]
                                         == "pending").sum()),
            "no_data": int((calls["status"] == "no_data").sum()),
            "first": calls["published"].min(),
            "last": calls["published"].max(),
            "hits": hits,
            "hit_rate": hits / n if enough else np.nan,
            "ci_low": low if enough else np.nan,
            "ci_high": high if enough else np.nan,
            "excess_mean": done["excess_return"].mean(),
            "excess_median": done["excess_return"].median(),
            "targets_checked": len(targets),
            "targets_reached": (targets.astype(bool).mean()
                                if len(targets) else np.nan),
            "limit_at_entry": int(done["limit_at_entry"].sum()),
            "enough": enough,
        })
    table = pd.DataFrame(rows)
    if table.empty:
        return table
    table = table.merge(base, on="broker", how="left")
    not_positive = table["group"] != POSITIVE
    table.loc[not_positive, ["base_pairs", "base_rate"]] = np.nan
    return table


def format_row(row: pd.Series, horizon: int) -> str:
    """Write one scorecard row as the text shown in the post.

    Args:
        row: A row of :func:`summarize`.
        horizon: Horizon in sessions, for the heading.

    Returns:
        Two or three lines of text.
    """
    label = {POSITIVE: "BUY", NEGATIVE: "SELL", NEUTRAL: "HOLD"}
    period = (f"{row['first']:%m/%Y}–{row['last']:%m/%Y}")
    head = (f"{row['broker']} · {row['scored']} {label[row['group']]} "
            f"calls scored ({period}) · {horizon} sessions, after fees "
            "and tax")
    if row["group"] == NEUTRAL:
        return f"{head}\n  Counted, not scored: {row['calls']} calls"
    if not row["enough"]:
        return (f"{head}\n  Not enough data: {row['scored']} scored "
                f"calls, {MIN_CALLS} needed")
    beat = "Beat" if row["group"] == POSITIVE else "Trailed"
    lines = [head,
             f"  {beat} VN-Index: {row['hits']}/{row['scored']} "
             f"({row['hit_rate']:.0%}, 95 % CI {row['ci_low']:.0%}–"
             f"{row['ci_high']:.0%})"]
    if row["group"] == POSITIVE and np.isfinite(row["base_rate"]):
        lines[-1] += f" · All stocks it covers: {row['base_rate']:.0%}"
    lines.append(f"  Excess return: mean "
                 f"{row['excess_mean'] * 100:+.1f} points, median "
                 f"{row['excess_median'] * 100:+.1f}")
    return "\n".join(lines)
