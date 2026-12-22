"""Collect broker calls from Vietstock's list of analysis reports.

The list at ``finance.vietstock.vn/bao-cao-phan-tich`` can be filtered by
source (broker) and loads its rows with a form post that needs the
page's anti-forgery token. Company reports usually carry the ticker,
the rating and the target in the title, e.g. "TCB: Khuyến nghị KHẢ QUAN
với giá mục tiêu 44,300 đồng/cổ phiếu", so no PDF has to be read.
Vietstock has no terms page (checked 2026-12-21): collect slowly, keep
the raw rows outside git and publish only derived figures and links.
"""

from __future__ import annotations

import datetime as dt
import html
import re
import time
from collections.abc import Callable

import pandas as pd
import requests

from market_radar.data.sources import USER_AGENT

BASE_URL = "https://finance.vietstock.vn"
LIST_URL = f"{BASE_URL}/bao-cao-phan-tich"
ROWS_URL = f"{BASE_URL}/View/ChannelEDocumentPage"
EVENTS_PAGE_URL = f"{BASE_URL}/lich-su-kien.htm"
EVENTS_URL = f"{BASE_URL}/data/eventstypedata"
DIVIDEND_EVENTS = 1
CASH_CHANNEL = 13
VIETNAM_UTC_OFFSET = pd.Timedelta(hours=7)
PAGE_SIZE = 20
MAX_PAGES = 200

SOURCE_IDS = {"MBS": 3, "Vietcap": 8, "FPTS": 11, "KBSV": 15, "HSC": 25,
              "SSI": 26, "ACBS": 68, "VNDirect": 69}

_TOKEN = re.compile(
    r'name="?__RequestVerificationToken"?\s+type="?hidden"?\s+'
    r'value="?([^"\s>]+)')
_DATE = re.compile(r"/Date\((-?\d+)\)/")
_CASH = re.compile(r"([\d.,]+)\s*đồng\s*/\s*CP", re.I)
_ITEM = re.compile(
    r'<a class="title-link" href="(/bao-cao-phan-tich/\d+/[^"]+)">'
    r'(.*?)</a>.*?<a class="title-link"[^>]*>([^<]*)</a>.*?'
    r'<i>(\d\d/\d\d/\d{4})</i>', re.S)
_CALL = re.compile(
    r"^\s*([A-Z0-9]{3})\s*:\s*khuyến nghị\s+(.+?)"
    r"(?:\s+với\s+giá\s+(?:mục tiêu|trị hợp lý)\s*:?\s*([\d.,]+)"
    r"|\s+với\b|\s*[,(-]|\s*$)",
    re.I)


def parse_rows(page_html: str) -> list[dict[str, str]]:
    """Read the report rows of one list page.

    Args:
        page_html: HTML returned by the list's form post.

    Returns:
        Rows with ``title``, ``broker``, ``published`` (YYYY-MM-DD) and
        ``source_url``, in page order.
    """
    rows = []
    for path, title, broker, day in _ITEM.findall(page_html):
        published = dt.datetime.strptime(day, "%d/%m/%Y").date()
        rows.append({"title": _text(title), "broker": _text(broker),
                     "published": published.isoformat(),
                     "source_url": BASE_URL + path})
    return rows


def parse_title(title: str) -> dict[str, object] | None:
    """Read the ticker, rating and target of a company report title.

    Args:
        title: Report title as shown in the list.

    Returns:
        ``symbol``, ``rating`` and ``target_price`` (thousand VND, or
        None), or None when the title has no rating.
    """
    match = _CALL.match(title)
    if match is None:
        return None
    symbol, rating, target = match.groups()
    return {"symbol": symbol.upper(), "rating": " ".join(rating.split()),
            "target_price": _thousand_vnd(target)}


def fetch_rows(
    source_id: int,
    start: dt.date,
    end: dt.date,
    session: requests.Session | None = None,
    pause_s: float = 1.0,
    sleep: Callable[[float], None] = time.sleep,
) -> list[dict[str, str]]:
    """Download every report row of one broker between two dates.

    Args:
        source_id: Vietstock source of the broker (see SOURCE_IDS).
        start: First publication date.
        end: Last publication date.
        session: HTTP session (a new one when omitted).
        pause_s: Seconds to wait between requests.
        sleep: Waiting function, replaced in tests.

    Returns:
        Rows from :func:`parse_rows`, newest first, without duplicates.

    Raises:
        RuntimeError: The list page has no anti-forgery token.
        requests.HTTPError: Vietstock answers with an error status.
    """
    session = session or requests.Session()
    token = _token(session, LIST_URL)
    rows: list[dict[str, str]] = []
    seen: set[str] = set()
    for number in range(1, MAX_PAGES + 1):
        sleep(pause_s)
        response = session.post(ROWS_URL, timeout=60, data={
            "__RequestVerificationToken": token,
            "keyword": "", "sourceID": source_id,
            "fromdate": start.isoformat(), "todate": end.isoformat(),
            "page": number, "pageSize": PAGE_SIZE,
        }, headers={"X-Requested-With": "XMLHttpRequest",
                    "Referer": LIST_URL})
        response.raise_for_status()
        new = [row for row in parse_rows(response.text)
               if row["source_url"] not in seen]
        if not new:
            break
        seen.update(row["source_url"] for row in new)
        rows.extend(new)
    return rows


def rows_to_calls(
    rows: list[dict[str, str]], broker: str
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split rows into calls and company reports without a rating.

    Args:
        rows: Output of :func:`fetch_rows`.
        broker: Name written in the ``broker`` column of the calls.

    Returns:
        Calls in the format of ``config/calls.example.csv``, oldest
        first, and the company reports whose rating is only in the PDF.
    """
    calls = []
    unrated = []
    for row in rows:
        call = parse_title(row["title"])
        if call is not None:
            calls.append({"broker": broker, **call,
                          "published": row["published"],
                          "source_url": row["source_url"], "checked": ""})
        elif re.match(r"^\s*[A-Z0-9]{3}\s*:", row["title"]):
            unrated.append(row)
    columns = ["broker", "symbol", "rating", "published", "target_price",
               "source_url", "checked"]
    frame = pd.DataFrame(calls, columns=columns)
    frame = frame.sort_values("published", kind="stable")
    return (frame.reset_index(drop=True),
            pd.DataFrame(unrated, columns=["title", "broker", "published",
                                           "source_url"]))


def fetch_cash_dividends(
    symbols: list[str],
    start: dt.date,
    end: dt.date,
    session: requests.Session | None = None,
    pause_s: float = 1.0,
    sleep: Callable[[float], None] = time.sleep,
) -> pd.DataFrame:
    """Download the cash dividends of some symbols from the calendar.

    All dividend events are asked for: only then does each event carry
    its kind (``ChannelID``), and the cash ones are kept.

    Args:
        symbols: Tickers.
        start: First ex-date.
        end: Last ex-date.
        session: HTTP session (a new one when omitted).
        pause_s: Seconds to wait before each request.
        sleep: Waiting function, replaced in tests.

    Returns:
        Rows from :func:`parse_cash_dividends` for all symbols.

    Raises:
        RuntimeError: The calendar page has no anti-forgery token.
        requests.HTTPError: Vietstock answers with an error status.
    """
    session = session or requests.Session()
    token = _token(session, EVENTS_PAGE_URL)
    parts = []
    for symbol in symbols:
        sleep(pause_s)
        response = session.post(EVENTS_URL, timeout=60, data={
            "__RequestVerificationToken": token,
            "eventTypeID": DIVIDEND_EVENTS, "channelID": 0,
            "code": symbol, "catID": "", "fDate": start.isoformat(),
            "tDate": end.isoformat(), "page": 1, "pageSize": 100,
            "orderBy": "Date1", "orderDir": "DESC",
        }, headers={"X-Requested-With": "XMLHttpRequest",
                    "Referer": EVENTS_PAGE_URL})
        response.raise_for_status()
        if response.text.strip():
            parts.append(parse_cash_dividends(response.json()))
    if not parts:
        return parse_cash_dividends([])
    return pd.concat(parts, ignore_index=True)


def parse_cash_dividends(payload: list) -> pd.DataFrame:
    """Read the cash dividends of one calendar answer.

    Args:
        payload: Decoded JSON: a list of events, then the total count.

    Returns:
        Columns ``symbol``, ``ex_date`` and ``cash`` (thousand VND per
        share); events of other kinds and notes without an amount are
        left out.
    """
    rows = []
    for event in (payload[0] if payload else []) or []:
        if event.get("ChannelID") != CASH_CHANNEL:
            continue
        amount = _CASH.search(event.get("Note") or "")
        stamp = _DATE.search(event.get("GDKHQDate") or "")
        if amount is None or stamp is None:
            continue
        ex_date = (pd.Timestamp(int(stamp.group(1)), unit="ms")
                   + VIETNAM_UTC_OFFSET).normalize()
        rows.append({"symbol": event["Code"], "ex_date": ex_date,
                     "cash": _thousand_vnd(amount.group(1))})
    return pd.DataFrame(rows, columns=["symbol", "ex_date", "cash"])


def _token(session: requests.Session, url: str) -> str:
    """Open a page and return its anti-forgery token."""
    session.headers["User-Agent"] = USER_AGENT
    page = session.get(url, timeout=30)
    page.raise_for_status()
    token = _TOKEN.search(page.text)
    if token is None:
        raise RuntimeError(f"No anti-forgery token on {url}")
    return token.group(1)


def _text(fragment: str) -> str:
    """Return the plain text of an HTML fragment."""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", fragment))
                    .split())


def _thousand_vnd(text: str | None) -> float | None:
    """Turn '44,300' or '44.300' (VND) into 44.3 (thousand VND)."""
    if not text:
        return None
    digits = re.sub(r"[.,]", "", text)
    return int(digits) / 1000.0 if digits.isdigit() else None
