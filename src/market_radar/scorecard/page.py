"""Render the public scorecard page of experiment A as static HTML."""

from __future__ import annotations

import math

import jinja2
import pandas as pd

from market_radar.scorecard.calls import RATING_GROUPS
from market_radar.scorecard.run import ScorecardResult
from market_radar.scorecard.score import MIN_CALLS, NEGATIVE, NEUTRAL, POSITIVE

GROUP_VI = {POSITIVE: "MUA", NEUTRAL: "NẮM GIỮ", NEGATIVE: "BÁN"}
GROUP_TITLE = {POSITIVE: "Tích cực", NEUTRAL: "Trung lập",
               NEGATIVE: "Tiêu cực"}


def render_page(
    result: ScorecardResult,
    form_url: str,
    contact: str,
    unrated: int = 0,
    draft: bool = True,
    checked: int | None = None,
) -> str:
    """Build the HTML of the scorecard page.

    Args:
        result: Output of :func:`run_scorecard` (63 sessions).
        form_url: Link of the sign-up and lookup form, with ``?src=``.
        contact: Where brokers can reply, as shown on the page.
        unrated: Company reports left out because they give no
            rating (meeting notes, results updates, IPO notes).
        draft: Show a banner saying the figures are not checked yet.
        checked: Calls whose hand checks all passed (see
            ``checks.passed_checks``); ``None`` before any check.

    Returns:
        A self-contained HTML document.
    """
    summary = result.summary
    calls = result.calls
    positive = summary[summary["group"] == POSITIVE]
    others = summary[summary["group"] != POSITIVE]
    scored = calls[calls["status"] == "scored"]
    environment = jinja2.Environment(
        loader=jinja2.PackageLoader("market_radar.report", "templates"),
        autoescape=jinja2.select_autoescape(["html", "j2"]))
    template = environment.get_template("scorecard.vi.html.j2")
    return template.render(
        draft=draft,
        period=_period(calls),
        brokers=sorted(summary["broker"].unique()),
        scored_to=f"{result.last_session:%d/%m/%Y}",
        positive=positive.to_dict("records"),
        others=others.to_dict("records"),
        min_calls=MIN_CALLS,
        form_url=form_url,
        contact=contact,
        rating_table=_rating_table(),
        total_scored=len(scored),
        unrated=unrated,
        limit_hits=int(scored["limit_at_entry"].sum()),
        checked=checked,
        calls=_call_rows(calls),
        group_vi=GROUP_VI,
        pct=_pct,
        points=_points,
        status_vi=_status_vi,
    )


def _period(calls: pd.DataFrame) -> str:
    """Return the publication period as 'MM/YYYY–MM/YYYY'."""
    first = calls["published"].min()
    last = calls["published"].max()
    return f"{first:%m/%Y}–{last:%m/%Y}"


def _rating_table() -> list[tuple[str, str]]:
    """List the ratings of each group, as published on the page."""
    rows = []
    for group in (POSITIVE, NEUTRAL, NEGATIVE):
        labels = [label.capitalize() for label, value
                  in RATING_GROUPS.items() if value == group]
        rows.append((GROUP_TITLE[group], ", ".join(labels)))
    return rows


def _call_rows(calls: pd.DataFrame) -> list[dict[str, object]]:
    """Return the calls as dicts, newest first, dates as DD/MM/YYYY."""
    rows = calls.sort_values("published", ascending=False)
    rows = rows.to_dict("records")
    for row in rows:
        row["published"] = f"{row['published']:%d/%m/%Y}"
        row["source_url"] = row.get("source_url") or ""
    return rows


def _pct(value: float) -> str:
    """Format a fraction as a whole percentage, or a dash."""
    if value is None or not math.isfinite(value):
        return "–"
    return f"{value:.0%}".replace("%", " %")


def _points(value: float) -> str:
    """Format a fraction as signed percentage points, or a dash."""
    if value is None or not math.isfinite(value):
        return "–"
    return f"{value * 100:+.1f} %".replace(".", ",")


def _status_vi(call: dict[str, object]) -> str:
    """Describe the outcome of one call in Vietnamese."""
    status = call["status"]
    if status == "pending":
        return "Chưa đủ 3 tháng"
    if status == "no_data":
        return "Thiếu dữ liệu giá"
    if status == "neutral":
        return "Chỉ đếm"
    right = call["right"]
    mark = "Đúng" if right is True or right == 1 else "Sai"
    if call.get("limit_at_entry"):
        mark += " (mua sát trần/sàn)"
    return mark
