"""Tests of filling the experiment A post from a scorecard summary."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

from market_radar.scorecard.post import fill_post, post_template

POST = Path(__file__).parents[1] / "docs/product/experiment-a-post.md"


def _summary(enough: bool = True) -> pd.DataFrame:
    """Return a summary like the run of 2026-12-21."""
    return pd.DataFrame([
        {"broker": "MBS", "group": "positive", "scored": 104, "hits": 24,
         "hit_rate": 0.2308, "ci_low": 0.1603, "ci_high": 0.3205,
         "base_rate": 0.2728, "enough": enough,
         "first": "2025-01-02", "last": "2026-09-22"},
        {"broker": "KBSV", "group": "positive", "scored": 96, "hits": 27,
         "hit_rate": 0.2813, "ci_low": 0.2011, "ci_high": 0.3783,
         "base_rate": 0.2874, "enough": True,
         "first": "2025-01-15", "last": "2026-09-22"},
        {"broker": "MBS", "group": "neutral", "scored": 0, "hits": 0,
         "hit_rate": None, "ci_low": None, "ci_high": None,
         "base_rate": None, "enough": False,
         "first": "2025-03-17", "last": "2026-09-10"},
    ])


def test_fills_the_post_from_the_drafts_file():
    """Every placeholder of the real post gets a figure."""
    template = post_template(POST.read_text(encoding="utf-8"))
    text = fill_post(template, _summary(), "https://x.org/p?src=voz")
    assert "Tôi chấm thử 200 khuyến nghị" in text
    assert "| KBSV | 96 | 27/96 (28 %) | 20–38 % | 29 % |" in text
    assert "| MBS | 104 | 24/104 (23 %) | 16–32 % | 27 % |" in text
    assert "của KBSV và MBS" in text
    assert "từ 01/2025 đến 09/2026" in text
    assert "https://x.org/p?src=voz" in text


def test_refuses_a_broker_below_the_minimum():
    """A broker under 30 scored calls stops the fill."""
    template = post_template(POST.read_text(encoding="utf-8"))
    with pytest.raises(ValueError, match="MBS"):
        fill_post(template, _summary(enough=False), "https://x.org")


def test_refuses_a_placeholder_it_cannot_fill():
    """A new placeholder in the draft is reported, not posted."""
    template = "| [Công ty 1] | [n] |\n| [Công ty 2] | [n] |\n[ngày]"
    with pytest.raises(ValueError, match=r"\[ngày\]"):
        fill_post(template, _summary(), "https://x.org")
