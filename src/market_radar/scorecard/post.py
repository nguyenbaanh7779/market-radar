"""Fill the experiment A post with the figures of a scorecard run.

The post text lives in ``docs/product/experiment-a-post.md``, between
the ``post:start`` and ``post:end`` comments; its figures are
placeholders in square brackets. Filling them by hand is where a typo
gets into a public post, so this module does it from the summary file.
It takes the final main run only, and stops when the draft or the
summary is not what it expects.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

import pandas as pd

from market_radar.scorecard.score import MIN_CALLS, POSITIVE

MAIN_HORIZON = 63
MAIN_PRICES = "rule7"
START = "<!-- post:start -->"
END = "<!-- post:end -->"
_PLACEHOLDER = re.compile(r"\[[^\]]*\]")
_BROKERS = ("[Công ty 1]", "[Công ty 2]")
_ROW = "| {} | [n] | [x/n] ([%]) | [%–%] | [%] |"
_EXPECTED = Counter({
    "[Công ty 1]": 2, "[Công ty 2]": 2, "[n]": 3, "[x/n]": 2, "[%]": 4,
    "[%–%]": 2, "[năm]": 1, "[từ–đến]": 1, "[link?src=…]": 1})
_COLUMNS = ["broker", "scored", "hits", "hit_rate", "ci_low", "ci_high",
            "base_rate", "first", "last"]


def check_run(summary_path: Path, draft: bool = False) -> str:
    """Check that a summary comes from the final main run.

    Args:
        summary_path: A ``scorecard_<stamp>.csv``; the metadata is read
            from ``metadata/<stamp>.json`` next to it.
        draft: Accept a run that did not pass ``--final``, to preview.

    Returns:
        The stamp of the run.

    Raises:
        ValueError: No metadata, another horizon or price source, or
            not a final run.
    """
    stamp = summary_path.stem.removeprefix("scorecard_")
    path = summary_path.parent / "metadata" / f"{stamp}.json"
    if not path.exists():
        raise ValueError(f"no run metadata at {path}")
    meta = json.loads(path.read_text(encoding="utf-8"))
    problems = []
    if meta.get("horizon") != MAIN_HORIZON:
        problems.append(f"horizon {meta.get('horizon')}, "
                        f"{MAIN_HORIZON} needed")
    if meta.get("prices") != MAIN_PRICES:
        problems.append(f"{meta.get('prices')} prices, "
                        f"{MAIN_PRICES} needed")
    if not draft and meta.get("final") is not True:
        problems.append("not a final run (score with --final --checks, "
                        "or preview with --draft)")
    if problems:
        raise ValueError(f"{stamp}: {'; '.join(problems)}")
    return stamp


def tag_link(url: str, src: str) -> str:
    """Add the venue tag to the page address.

    Args:
        url: Address of the page; its own query and fragment are kept.
        src: Venue tag: letters, digits, ``-`` and ``_``.

    Returns:
        The address with ``src=<src>`` in its query.

    Raises:
        ValueError: The tag has other characters.
    """
    if not re.fullmatch(r"[A-Za-z0-9_-]+", src):
        raise ValueError(f"bad src tag: {src!r}")
    parts = urlsplit(url)
    query = [(key, value)
             for key, value in parse_qsl(parts.query,
                                         keep_blank_values=True)
             if key != "src"]
    return urlunsplit(parts._replace(
        query=urlencode([*query, ("src", src)])))


def post_template(markdown: str) -> str:
    """Return the post text from the drafts file.

    Args:
        markdown: Contents of ``experiment-a-post.md``.

    Returns:
        The text between the two post comments, stripped.

    Raises:
        ValueError: The comments are not there once each, in order.
    """
    if (markdown.count(START) != 1 or markdown.count(END) != 1
            or markdown.index(START) > markdown.index(END)):
        raise ValueError(f"the draft needs one {START} and then one {END}")
    return markdown.split(START)[1].split(END)[0].strip()


def _check_template(template: str) -> None:
    """Raise ValueError unless the draft has every slot we fill."""
    found = Counter(_PLACEHOLDER.findall(template))
    wrong = [f"{slot} {found[slot]} times, {_EXPECTED[slot]} expected"
             for slot in sorted(found.keys() | _EXPECTED.keys())
             if found[slot] != _EXPECTED[slot]]
    lines = template.splitlines()
    wrong += [f"no table row '{_ROW.format(slot)}'" for slot in _BROKERS
              if lines.count(_ROW.format(slot)) != 1]
    if wrong:
        raise ValueError(f"placeholders changed: {'; '.join(wrong)}")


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
        ValueError: Not exactly two brokers, an empty cell, or a broker
            below the minimum of scored calls.
    """
    rows = summary[summary["group"] == POSITIVE].sort_values("broker")
    if len(rows) != len(_BROKERS) or rows["broker"].nunique() != len(rows):
        raise ValueError(f"the post needs {len(_BROKERS)} brokers, got "
                         f"{rows['broker'].tolist()}")
    rows = rows[_COLUMNS].reset_index(drop=True)
    empty = rows.columns[rows.isna().any()].tolist()
    if empty:
        raise ValueError(f"empty cells in: {', '.join(empty)}")
    short = rows.loc[rows["scored"] < MIN_CALLS, "broker"].tolist()
    if short:
        raise ValueError(f"fewer than {MIN_CALLS} scored calls: "
                         f"{', '.join(short)}")
    return rows


def fill_post(template: str, summary: pd.DataFrame, link: str) -> str:
    """Put the figures of a run into the post.

    Brokers take the slots in alphabetical order. The period is the
    first and last month of their BUY calls.

    Args:
        template: Output of :func:`post_template`.
        summary: The ``scorecard_<stamp>.csv`` of a run.
        link: Address of the page with its ``src`` tag.

    Returns:
        The post, ready to paste.

    Raises:
        ValueError: The placeholders are not the expected ones, or see
            :func:`broker_rows`.
    """
    _check_template(template)
    rows = broker_rows(summary)
    text = template
    for slot, row in zip(_BROKERS, rows.itertuples(), strict=True):
        text = text.replace(
            _ROW.format(slot),
            f"| {row.broker} | {row.scored:.0f} "
            f"| {row.hits:.0f}/{row.scored:.0f} ({_pct(row.hit_rate)} %) "
            f"| {_pct(row.ci_low)}–{_pct(row.ci_high)} % "
            f"| {_pct(row.base_rate)} % |")
        text = text.replace(slot, row.broker)
    first, last = rows["first"].min(), rows["last"].max()
    years = dict.fromkeys([first[:4], last[:4]])
    return (text.replace("[n]", f"{rows['scored'].sum():.0f}")
            .replace("[năm]", "–".join(years))
            .replace("[từ–đến]", f"từ {_month(first)} đến {_month(last)}")
            .replace("[link?src=…]", link))
