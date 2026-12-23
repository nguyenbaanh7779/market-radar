"""Tests of the Vietstock report list parser (no network)."""

from __future__ import annotations

from market_radar.scorecard.vietstock import (
    parse_rows,
    parse_title,
    rows_to_calls,
)

ITEM = """
<div class="edoc-child">
  <a class="title-link" href="/bao-cao-phan-tich/{id}/x.htm">{title}</a>
  <div class="m-t m-b-xs"><span>Nguồn: </span>
    <a class="title-link" href="https://finance.vietstock.vn/MBS.htm"
       rel="noopener" target="_blank">MBS</a></div>
  <div><a target="_blank" href="/downloadedoc/{id}">Tải về</a>
    <small class="pull-right"><i>{day}</i></small></div>
</div>
"""


def page(*items) -> str:
    """Build a list page from (id, title, day) tuples."""
    return "".join(ITEM.format(id=i, title=t, day=d) for i, t, d in items)


def test_parse_rows_reads_title_broker_date_and_link():
    rows = parse_rows(page(
        (22, "TCB: Khuyến nghị KHẢ QUAN với giá mục tiêu 44,300 "
             "đồng/cổ phiếu", "22/09/2026"),
        (21, "B&#225;o c&#225;o ng&#224;nh Điện", "21/09/2026")))
    assert [row["published"] for row in rows] == ["2026-09-22",
                                                  "2026-09-21"]
    assert rows[0]["broker"] == "MBS"
    assert rows[0]["source_url"].endswith("/bao-cao-phan-tich/22/x.htm")
    assert rows[1]["title"] == "Báo cáo ngành Điện"


def test_parse_title_reads_rating_and_target_in_thousand_vnd():
    assert parse_title("HPG: Khuyến nghị Khả quan với giá mục tiêu "
                       "32,000 đồng/cổ phiếu") == {
        "symbol": "HPG", "rating": "Khả quan", "target_price": 32.0}
    assert parse_title("FPT: Khuyến nghị MUA với giá mục tiêu 152.600 "
                       "đồng/cp")["target_price"] == 152.6
    assert parse_title("VTP: Khuyến nghị PHÙ HỢP THỊ TRƯỜNG")["rating"] \
        == "PHÙ HỢP THỊ TRƯỜNG"
    assert parse_title("ABC: Khuyến nghị TRUNG LẬP với giá mục tiêu: "
                       "68,000 đồng/cp") == {
        "symbol": "ABC", "rating": "TRUNG LẬP", "target_price": 68.0}
    assert parse_title("ABC: Khuyến nghị TRUNG LẬP với giá trị hợp lý "
                       "18,500 đồng/cp")["target_price"] == 18.5
    assert parse_title("MSR: Báo cáo cập nhật KQKD Q2/2026") is None


def test_rows_to_calls_keeps_rated_titles_and_lists_the_rest():
    rows = parse_rows(page(
        (3, "TCB: Khuyến nghị KHẢ QUAN với giá mục tiêu 44,300 đồng",
         "22/09/2026"),
        (2, "MSR: Báo cáo cập nhật KQKD Q2/2026", "25/08/2026"),
        (1, "Báo cáo ngành Ngân hàng", "01/08/2026")))
    calls, unrated = rows_to_calls(rows, "MBS")
    assert calls[["symbol", "rating", "target_price"]].values.tolist() \
        == [["TCB", "KHẢ QUAN", 44.3]]
    assert unrated["title"].tolist() == ["MSR: Báo cáo cập nhật KQKD "
                                         "Q2/2026"]
