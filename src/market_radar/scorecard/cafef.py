"""Raw closes and reference prices from CafeF's price history.

Arena's bars, like CafeF's adjusted price, are adjusted for cash
dividends as well as for share events. Rule 7 of experiment A wants
prices without cash dividends on both sides, so the scorecard needs the
raw close too. CafeF's history gives, per session, the raw close
(``GiaDongCua``), the adjusted close (``GiaDieuChinh``) and the
reference price (``GiaThamChieu``), from which the ex-dates and their
kind are read. The history is served in pages of 30 rows, and a query
must stay within one calendar year.
"""

from __future__ import annotations

import datetime as dt
import time
from collections.abc import Callable

import pandas as pd
import requests

from market_radar.data.sources import USER_AGENT

HISTORY_URL = ("https://cafef.vn/du-lieu/Ajax/PageNew/DataHistory/"
               "PriceHistory.ashx")
PAGE_SIZE = 30
MAX_PAGES = 20
ATTEMPTS = 3
_COLUMNS = {"GiaDongCua": "close", "GiaDieuChinh": "adjusted",
            "GiaThamChieu": "reference"}


def parse_history(payload: dict) -> pd.DataFrame:
    """Turn one CafeF answer into rows of date and prices.

    Args:
        payload: Decoded JSON of one history page.

    Returns:
        Columns ``date``, ``close``, ``adjusted`` and ``reference`` in
        thousand VND (index points for an index); empty when the page
        has no rows.
    """
    data = (payload.get("Data") or {}).get("Data") or []
    if not data:
        return pd.DataFrame(columns=["date", *_COLUMNS.values()])
    frame = pd.DataFrame(data)
    frame["date"] = pd.to_datetime(frame["Ngay"], format="%d/%m/%Y")
    frame = frame.rename(columns=_COLUMNS)
    return frame[["date", *_COLUMNS.values()]].astype(
        {name: float for name in _COLUMNS.values()})


def fetch_history(
    symbol: str,
    start: dt.date,
    end: dt.date,
    session: requests.Session | None = None,
    pause_s: float = 1.0,
    sleep: Callable[[float], None] = time.sleep,
) -> pd.DataFrame:
    """Download one symbol's daily prices between two dates.

    Args:
        symbol: Ticker, or ``VNINDEX``.
        start: First date.
        end: Last date.
        session: HTTP session (a new one when omitted).
        pause_s: Seconds to wait before each request.
        sleep: Waiting function, replaced in tests.

    Returns:
        Rows from :func:`parse_history`, oldest first, one per date.

    Raises:
        requests.RequestException: A page still fails after
            ``ATTEMPTS`` tries.
    """
    session = session or requests.Session()
    session.headers["User-Agent"] = USER_AGENT
    parts = []
    for year_start, year_end in _years(start, end):
        for number in range(1, MAX_PAGES + 1):
            page = parse_history(_get_page(
                session, symbol, year_start, year_end, number, pause_s,
                sleep))
            if page.empty:
                break
            parts.append(page)
            if len(page) < PAGE_SIZE:
                break
    if not parts:
        return parse_history({})
    history = pd.concat(parts).drop_duplicates("date")
    return history.sort_values("date").reset_index(drop=True)


def _get_page(session, symbol, year_start, year_end, number, pause_s,
              sleep):
    """Fetch one page, trying again when the connection drops."""
    for attempt in range(1, ATTEMPTS + 1):
        sleep(pause_s * attempt)
        try:
            response = session.get(HISTORY_URL, timeout=30, params={
                "Symbol": symbol,
                "StartDate": f"{year_start:%m/%d/%Y}",
                "EndDate": f"{year_end:%m/%d/%Y}",
                "PageIndex": number, "PageSize": PAGE_SIZE})
            response.raise_for_status()
            return response.json()
        except requests.RequestException:
            if attempt == ATTEMPTS:
                raise
    raise AssertionError("unreachable")


def _years(start: dt.date, end: dt.date) -> list[tuple[dt.date, dt.date]]:
    """Split a date range at the turn of each year."""
    spans = []
    current = start
    while current <= end:
        year_end = min(dt.date(current.year, 12, 31), end)
        spans.append((current, year_end))
        current = dt.date(current.year + 1, 1, 1)
    return spans
