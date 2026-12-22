"""Read broker calls and apply the counting rules of experiment A.

A call is one broker, one symbol, one rating and one publication date
(rule 1 of ``docs/product/experiments.md``). Ratings map to three
groups (rule 2), and the same broker repeating the same group on the
same symbol within 63 sessions counts once (rule 6).
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from market_radar.calendar import TradingCalendar

REQUIRED_COLUMNS = ["broker", "symbol", "rating", "published"]
OPTIONAL_COLUMNS = ["target_price", "source_url", "checked"]
DEDUP_SESSIONS = 63

POSITIVE = "positive"
NEUTRAL = "neutral"
NEGATIVE = "negative"

RATING_GROUPS = {
    "buy": POSITIVE,
    "strong buy": POSITIVE,
    "outperform": POSITIVE,
    "overweight": POSITIVE,
    "accumulate": POSITIVE,
    "add": POSITIVE,
    "mua": POSITIVE,
    "mua mạnh": POSITIVE,
    "khả quan": POSITIVE,
    "tích lũy": POSITIVE,
    "tích luỹ": POSITIVE,
    "hold": NEUTRAL,
    "neutral": NEUTRAL,
    "watch": NEUTRAL,
    "market perform": NEUTRAL,
    "nắm giữ": NEUTRAL,
    "trung lập": NEUTRAL,
    "theo dõi": NEUTRAL,
    "phù hợp thị trường": NEUTRAL,
    "sell": NEGATIVE,
    "strong sell": NEGATIVE,
    "underperform": NEGATIVE,
    "underweight": NEGATIVE,
    "reduce": NEGATIVE,
    "bán": NEGATIVE,
    "kém khả quan": NEGATIVE,
    "giảm tỷ trọng": NEGATIVE,
}


class CallsError(ValueError):
    """The calls file breaks a rule of the scoring method."""


def rating_group(rating: str) -> str:
    """Map a broker rating to positive, neutral or negative.

    Args:
        rating: Rating as written by the broker, in English or
            Vietnamese, any case.

    Returns:
        The group name.

    Raises:
        CallsError: The rating is not in the published table.
    """
    key = " ".join(str(rating).strip().lower().split())
    if key not in RATING_GROUPS:
        raise CallsError(
            f"Rating {rating!r} is not in the rating table; add it to "
            "RATING_GROUPS and to the published table first")
    return RATING_GROUPS[key]


def read_calls(path: Path) -> pd.DataFrame:
    """Read a calls CSV and check its columns and values.

    Args:
        path: CSV with ``broker, symbol, rating, published`` and
            optionally ``target_price, source_url, checked``.

    Returns:
        Calls with a ``group`` column, sorted by broker, symbol and
        date.

    Raises:
        CallsError: A column is missing or a value is invalid.
    """
    frame = pd.read_csv(path, dtype=str, keep_default_na=False)
    return prepare_calls(frame)


def prepare_calls(frame: pd.DataFrame) -> pd.DataFrame:
    """Check raw calls and add their rating group.

    Args:
        frame: Raw calls, one row per report.

    Returns:
        Clean calls with ``group``, sorted by broker, symbol and date.

    Raises:
        CallsError: A column is missing or a value is invalid.
    """
    missing = [col for col in REQUIRED_COLUMNS if col not in frame]
    if missing:
        raise CallsError(f"Missing columns: {', '.join(missing)}")
    calls = frame.copy()
    for column in OPTIONAL_COLUMNS:
        if column not in calls:
            calls[column] = ""
    calls["broker"] = calls["broker"].str.strip()
    calls["symbol"] = calls["symbol"].str.strip().str.upper()
    blank = calls[(calls["broker"] == "") | (calls["symbol"] == "")]
    if not blank.empty:
        raise CallsError(
            f"{len(blank)} rows without broker or symbol, first at row "
            f"{blank.index[0] + 2}")
    calls["published"] = pd.to_datetime(
        calls["published"], format="%Y-%m-%d", errors="coerce")
    bad_dates = calls[calls["published"].isna()]
    if not bad_dates.empty:
        raise CallsError(
            f"{len(bad_dates)} dates not in YYYY-MM-DD, first at row "
            f"{bad_dates.index[0] + 2}")
    calls["group"] = calls["rating"].map(rating_group)
    calls["target_price"] = pd.to_numeric(
        calls["target_price"].replace("", None), errors="coerce")
    calls = calls.sort_values(["broker", "symbol", "published"])
    return calls.reset_index(drop=True)


def drop_repeats(
    calls: pd.DataFrame,
    calendar: TradingCalendar,
    window: int = DEDUP_SESSIONS,
) -> pd.DataFrame:
    """Keep one call per repeated rating within 63 sessions (rule 6).

    A call repeats an earlier one when the same broker gives the same
    group on the same symbol fewer than ``window`` sessions after the
    last kept call. A changed group is always a new call. Rule 6 says
    "the same rating"; it is read as the same group, so "Mua" after
    "Khả quan" is a repeat. The window is fixed by rule 6 and does not
    follow the scoring horizon, so the 21- and 126-session figures
    score the same calls as the main one.

    Args:
        calls: Clean calls from :func:`prepare_calls`.
        calendar: Trading sessions used to count the gap.
        window: Sessions within which a repeat is dropped.

    Returns:
        Kept calls with ``repeats``, the number of reports folded into
        each.
    """
    kept_rows: list[int] = []
    repeats: list[int] = []
    for _, rows in calls.groupby(["broker", "symbol"], sort=False):
        last_group = None
        last_day = None
        for index, row in rows.iterrows():
            same = row["group"] == last_group
            if same and _sessions_between(
                    calendar, last_day, row["published"]) < window:
                repeats[-1] += 1
                continue
            kept_rows.append(index)
            repeats.append(0)
            last_group = row["group"]
            last_day = row["published"]
    kept = calls.loc[kept_rows].copy()
    kept["repeats"] = repeats
    return kept.reset_index(drop=True)


def _sessions_between(
    calendar: TradingCalendar, start: pd.Timestamp, end: pd.Timestamp
) -> int:
    """Count the sessions after ``start`` up to and including ``end``."""
    sessions = calendar.sessions
    return int(((sessions > start) & (sessions <= end)).sum())
