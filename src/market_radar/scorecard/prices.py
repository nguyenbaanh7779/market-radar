"""Price series for rule 7: adjusted for share events, not for cash.

On an ex-date the exchange sets the reference price below the last
close: the drop is the cash dividend, if any, plus a share event (bonus
shares, a stock dividend, a rights issue, a split). Rule 7 of
experiment A wants both sides without cash dividends, so each drop is
split: the cash dividend Vietstock lists for that ex-date explains
``(last close - cash) / last close`` of it, and only the rest, the
share part, is applied to earlier closes.

On HOSE and HNX the reference price is the last close on every other
day, so its ratio to the last close is the exchange's own adjustment.
On UPCoM it is the last session's average price, so there the drop is
read from the adjusted prices instead: CafeF's, or Arena's where those
adjust more (CafeF missed GMD's 50 % stock dividend of 2026-10-07).
"""

from __future__ import annotations

import dataclasses
from pathlib import Path

import pandas as pd

PRICE_STEP = 0.01
MIN_CHANGE = 0.003
SMALL_UNEXPLAINED = 0.03
REFERENCE_SHARE = 0.6
REFERENCE_WINDOW = 21
CASH_FILE = "cash_dividends.csv"


def share_events(
    history: pd.DataFrame,
    cash: pd.DataFrame | None = None,
    other_adjusted: pd.Series | None = None,
    sessions: pd.DatetimeIndex | None = None,
) -> pd.DataFrame:
    """Find one symbol's ex-dates and split each drop in two.

    Where the reference price is the last close (HOSE, HNX), the drop
    is ``reference / last close``, but only when the two rows are
    consecutive sessions. Elsewhere (UPCoM, or a session missing from
    the history) it is read from CafeF's adjusted price, or from
    ``other_adjusted`` when only that one shows a drop above
    ``SMALL_UNEXPLAINED``.

    Args:
        history: One symbol's rows with ``date``, ``close`` (raw),
            ``adjusted`` and ``reference``, in thousand VND.
        cash: Optional cash dividends of the symbol with ``ex_date``
            and ``cash`` (thousand VND per share).
        other_adjusted: Optional second adjusted series by date (Arena's
            bars).
        sessions: Optional trading sessions; without them every two
            rows in a row count as consecutive sessions.

    Returns:
        One row per ex-date: ``date``, ``last_close``, ``total_ratio``
        (price after / before the ex-date), ``cash``, ``share_ratio``
        (1 when the drop is all cash), ``unexplained`` (a small drop
        with no cash dividend listed, which may be a dividend missing
        from the calendar) and ``source`` (``reference``, ``adjusted``
        or ``other``).
    """
    rows = history.sort_values("date").reset_index(drop=True)
    last_close = rows["close"].shift(1)
    noise = _noise(rows["close"])
    use_reference = (_reference_is_last_close(rows["reference"],
                                              last_close)
                     & _consecutive(rows["date"], sessions))
    total = _factor_change(rows["adjusted"], rows["close"])
    source = pd.Series("adjusted", index=rows.index)
    if other_adjusted is not None:
        other = _factor_change(rows["date"].map(other_adjusted),
                               rows["close"])
        take = (((total - 1.0).abs() <= noise)
                & (other < 1.0 - SMALL_UNEXPLAINED))
        total = total.where(~take, other)
        source = source.where(~take, "other")
    total = total.where(~use_reference, rows["reference"] / last_close)
    source = source.where(~use_reference, "reference")
    paid = pd.Series(0.0, index=rows.index)
    if cash is not None and not cash.empty:
        paid = rows["date"].map(
            cash.groupby("ex_date")["cash"].sum()).fillna(0.0)
    changed = ((total - 1.0).abs() > noise).fillna(False)
    events = pd.DataFrame({
        "date": rows["date"], "last_close": last_close,
        "total_ratio": total.where(changed, 1.0), "cash": paid,
        "source": source,
    })[changed | (paid > 0)]
    cash_ratio = (events["last_close"] - events["cash"]) / events[
        "last_close"]
    share = events["total_ratio"] / cash_ratio
    tolerance = noise[events.index] + PRICE_STEP / events["last_close"]
    share = share.where((share - 1.0).abs() > tolerance, 1.0)
    events["share_ratio"] = share.clip(upper=1.0)
    events["unexplained"] = ((events["cash"] == 0)
                             & (events["share_ratio"]
                                > 1.0 - SMALL_UNEXPLAINED)
                             & (events["share_ratio"] < 1.0))
    return events.reset_index(drop=True)


def _noise(close: pd.Series) -> pd.Series:
    """Return the smallest change that is not rounding of the price."""
    return (MIN_CHANGE + 2.0 * PRICE_STEP / close).clip(upper=0.02)


def _reference_is_last_close(
    reference: pd.Series, last_close: pd.Series
) -> pd.Series:
    """Tell, day by day, whether the reference is usually the close.

    The share of nearby sessions whose reference equals the last close
    is above ``REFERENCE_SHARE`` on HOSE and HNX and near 0 on UPCoM,
    so a stock that moved between them is read right on both sides.
    """
    same = ((reference / last_close - 1.0).abs() < 1e-6).astype(float)
    share = same.rolling(REFERENCE_WINDOW, center=True,
                         min_periods=5).mean()
    return (share > REFERENCE_SHARE).fillna(False)


def _consecutive(
    dates: pd.Series, sessions: pd.DatetimeIndex | None
) -> pd.Series:
    """Tell whether each row follows the previous one directly."""
    if sessions is None:
        return pd.Series(True, index=dates.index)
    position = pd.Series(sessions.get_indexer(dates), index=dates.index)
    return ((position >= 0) & (position.diff() == 1)).fillna(False)


def _factor_change(adjusted: pd.Series, close: pd.Series) -> pd.Series:
    """Return the day-to-day change of the adjustment factor."""
    factor = adjusted / close
    return factor.shift(1) / factor


def rule7_closes(
    history: pd.DataFrame, events: pd.DataFrame
) -> pd.Series:
    """Return closes adjusted for share events only.

    Closes before each share event are multiplied by its ratio, so the
    latest closes stay as traded.

    Args:
        history: One symbol's rows with ``date`` and ``close``.
        events: Output of :func:`share_events` for the symbol.

    Returns:
        Adjusted closes indexed by date.
    """
    closes = history.set_index("date")["close"].astype(float)
    return closes * board_factor(history, events)


def board_factor(
    history: pd.DataFrame, events: pd.DataFrame
) -> pd.Series:
    """Return the factor from board prices to rule-7 closes by date.

    A target price set on a day is in that day's board terms;
    multiplying it by the day's factor puts it on the rule-7 scale.

    Args:
        history: One symbol's rows with ``date``.
        events: Output of :func:`share_events` for the symbol.

    Returns:
        Factors indexed by date (1 after the last share event).
    """
    dates = pd.Index(history["date"]).sort_values()
    factor = pd.Series(1.0, index=dates)
    for event in events.itertuples(index=False):
        if event.share_ratio < 1.0:
            factor[factor.index < event.date] *= event.share_ratio
    return factor


def unmatched_cash(
    history: pd.DataFrame, cash: pd.DataFrame, events: pd.DataFrame
) -> pd.DataFrame:
    """Return the listed cash dividends with no price drop that day.

    The cash part of a drop is taken out only when Vietstock's ex-date
    is the day the price fell. If the calendar is a session off, the
    whole drop on the real ex-date is read as a share event and the
    cash dividend disappears from the series without a warning, so
    each such dividend is listed here. A dividend too small to move
    the price beyond rounding counts as matched: on any date its drop
    is below the noise, so it can never be read as a share event.

    Args:
        history: One symbol's rows with ``date``.
        cash: The symbol's cash dividends with ``ex_date``.
        events: Output of :func:`share_events` for the symbol.

    Returns:
        The rows of ``cash`` whose ex-date falls after the first and
        up to the last date of ``history`` but on no drop.
    """
    first, last = history["date"].min(), history["date"].max()
    listed = cash[(cash["ex_date"] > first) & (cash["ex_date"] <= last)]
    small = (events["cash"] / events["last_close"]
             <= _noise(events["last_close"]))
    dropped = events.loc[(events["total_ratio"] < 1.0) | small, "date"]
    return listed[~listed["ex_date"].isin(dropped)]


@dataclasses.dataclass(frozen=True)
class Rule7Prices:
    """Rule-7 closes of many symbols, read from a CafeF folder.

    Attributes:
        closes: Closes adjusted for share events, by date and symbol.
        factors: Board-to-closes factors, by date and symbol.
        events: Ex-dates of all symbols (see :func:`share_events`).
        missing: Symbols without a history file.
        moves: Raw close over the reference price, minus 1, by date
            and symbol: the move the daily price limit applies to.
        unmatched: Listed cash dividends with no price drop on their
            ex-date (see :func:`unmatched_cash`); ``symbol``,
            ``ex_date`` and ``cash``.
    """

    closes: pd.DataFrame
    factors: pd.DataFrame
    events: pd.DataFrame
    missing: list[str]
    moves: pd.DataFrame = dataclasses.field(default_factory=pd.DataFrame)
    unmatched: pd.DataFrame = dataclasses.field(
        default_factory=pd.DataFrame)


def load_rule7(
    folder: Path,
    symbols: list[str],
    other_adjusted: pd.DataFrame | None = None,
    sessions: pd.DatetimeIndex | None = None,
) -> Rule7Prices:
    """Read CafeF histories and cash dividends into rule-7 closes.

    Args:
        folder: Folder with ``<symbol>.parquet`` histories and
            ``cash_dividends.csv`` (see ``market-radar collect-prices``).
        symbols: Stock symbols to read (VN-Index is not adjusted and
            is taken from the stored bars instead).
        other_adjusted: Optional adjusted closes by date and symbol
            (Arena's bars), passed to :func:`share_events`.
        sessions: Optional trading sessions, passed to
            :func:`share_events`.

    Returns:
        The closes, factors, events, missing symbols, moves from the
        reference and unmatched cash dividends.

    Raises:
        FileNotFoundError: The cash dividends file is missing.
    """
    cash = pd.read_csv(folder / CASH_FILE, parse_dates=["ex_date"])
    closes, factors, moves, events, missing = {}, {}, {}, [], []
    unmatched = []
    for symbol in symbols:
        path = folder / f"{symbol}.parquet"
        if not path.exists():
            missing.append(symbol)
            continue
        history = pd.read_parquet(path)
        other = (other_adjusted[symbol]
                 if other_adjusted is not None
                 and symbol in other_adjusted else None)
        own_cash = cash[cash["symbol"] == symbol]
        found = share_events(history, own_cash, other, sessions)
        closes[symbol] = rule7_closes(history, found)
        factors[symbol] = board_factor(history, found)
        rows = history.set_index("date")
        moves[symbol] = rows["close"] / rows["reference"] - 1.0
        events.append(found.assign(symbol=symbol))
        unmatched.append(unmatched_cash(history, own_cash, found))
    columns = ["symbol", "ex_date", "cash"]
    return Rule7Prices(
        closes=pd.DataFrame(closes).sort_index(),
        factors=pd.DataFrame(factors).sort_index(),
        events=(pd.concat(events, ignore_index=True) if events
                else pd.DataFrame()),
        missing=missing,
        moves=pd.DataFrame(moves).sort_index(),
        unmatched=(pd.concat(unmatched, ignore_index=True)[columns]
                   if unmatched else pd.DataFrame(columns=columns)))


def fill_gaps(
    closes: pd.DataFrame, other: pd.DataFrame
) -> tuple[pd.DataFrame, int]:
    """Fill sessions missing from rule-7 closes using another series.

    CafeF leaves out some sessions (e.g. 2025-02-03, the first after
    Tết). The ratio of rule-7 closes to Arena's only changes on
    ex-dates, so a missing close is Arena's close times the ratio of
    the last session before it. Only gaps between a symbol's first and
    last CafeF close are filled: past the last one, Arena's closes
    would bring back the cash dividends rule 7 leaves in, so a history
    that ends early must be downloaded again instead.

    Args:
        closes: Rule-7 closes by date and symbol, on the calendar.
        other: Arena's closes by date and symbol, same index.

    Returns:
        The filled closes and the number of cells filled.
    """
    common = [symbol for symbol in closes if symbol in other]
    ratio = (closes[common] / other[common]).ffill()
    filled = closes.copy()
    seen = closes[common].notna()
    inside = seen.cummax() & seen[::-1].cummax()[::-1]
    gaps = ~seen & other[common].notna() & inside
    filled[common] = closes[common].where(~gaps, other[common] * ratio)
    return filled, int((gaps & filled[common].notna()).sum().sum())
