"""Fill the experiment A post with the figures of a scorecard run.

The post text lives in ``docs/product/experiment-a-post.md``, between
the first two ``---`` lines; its figures are placeholders in square
brackets. Filling them by hand from the summary is where a typo gets
into a public post, so this module does it from the summary file and
refuses to leave a placeholder behind.
"""

from __future__ import annotations

import re

import pandas as pd

_PLACEHOLDER = re.compile(r"\[[^\]]*\]")
_PERIOD = re.compile(r"từ \d{2}/\d{4} đến \d{2}/\d{4}")
_BROKERS = ("[Công ty 1]", "[Công ty 2]")


def post_template(markdown: str) -> str:
    """Return the post text from the drafts file.

    Args:
        markdown: Contents of ``experiment-a-post.md``.

    Returns:
        The lines between the first two ``---`` lines, stripped.

    Raises:
        ValueError: The file has fewer than two ``---`` lines.
    """
    parts = re.split(r"^---$", markdown, flags=re.MULTILINE)
    if len(parts) < 3:
        raise ValueError("no post between two '---' lines")
    return parts[1].strip()


def _pct(rate: float) -> str:
    """Format a rate as a whole percent, without the sign."""
    return f"{rate * 100:.0f}"


def _month(date: str) -> str:
    """Format a YYYY-MM-DD date as MM/YYYY."""
    return f"{date[5:7]}/{date[:4]}"


def broker_rows(summary: pd.DataFrame) -> pd.DataFrame:
    """Select the BUY rows the post shows, one per broker.

    Args:
        summary: The ``scorecard_<stamp>.csv`` of a run.

    Returns:
        The positive rows, sorted by broker.

    Raises:
        ValueError: Not exactly two brokers, or one has fewer scored
            calls than the minimum.
    """
    rows = summary[summary["group"] == "positive"].sort_values("broker")
    if len(rows) != len(_BROKERS):
        raise ValueError(f"the post needs 2 brokers, got {len(rows)}")
    short = rows.loc[~rows["enough"].astype(bool), "broker"].tolist()
    if short:
        raise ValueError(f"too few scored calls: {', '.join(short)}")
    return rows.reset_index(drop=True)


def fill_post(template: str, summary: pd.DataFrame, link: str) -> str:
    """Put the figures of a run into the post.

    Brokers take the slots in alphabetical order. The period is the
    first and last month of their BUY calls.

    Args:
        template: Output of :func:`post_template`.
        summary: The ``scorecard_<stamp>.csv`` of a run.
        link: Address of the page with its ``?src=`` tag.

    Returns:
        The post, ready to paste.

    Raises:
        ValueError: A placeholder is left, or see :func:`broker_rows`.
    """
    rows = broker_rows(summary)
    lines = template.splitlines()
    for slot, row in zip(_BROKERS, rows.itertuples(), strict=True):
        cells = {"[n]": f"{row.scored}",
                 "[x/n] ([%])": (f"{row.hits}/{row.scored}"
                                 f" ({_pct(row.hit_rate)} %)"),
                 "[%–%]": (f"{_pct(row.ci_low)}–{_pct(row.ci_high)} %"),
                 "[%]": f"{_pct(row.base_rate)} %"}
        for i, line in enumerate(lines):
            if line.startswith(f"| {slot} |"):
                for old, new in cells.items():
                    line = line.replace(old, new, 1)
                lines[i] = line
    text = "\n".join(lines)
    for slot, broker in zip(_BROKERS, rows["broker"], strict=True):
        text = text.replace(slot, broker)
    text = text.replace("[n]", f"{rows['scored'].sum()}", 1)
    period = (f"từ {_month(rows['first'].min())}"
              f" đến {_month(rows['last'].max())}")
    text = _PERIOD.sub(period, text)
    text = text.replace("[link?src=…]", link)
    left = _PLACEHOLDER.findall(text)
    if left:
        raise ValueError(f"placeholders left: {', '.join(left)}")
    return text
