"""Tests of filling the experiment A post from a scorecard summary."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import pytest
from scripts.fill_post import main

from market_radar.scorecard.post import (
    END,
    START,
    fill_post,
    post_template,
    tag_link,
)

POST = Path(__file__).parents[1] / "docs/product/experiment-a-post.md"
LINK = "https://x.org/p?src=voz"
FINAL = {"horizon": 63, "prices": "rule7", "final": True}


@pytest.fixture
def template() -> str:
    """Return the post of the real drafts file."""
    return post_template(POST.read_text(encoding="utf-8"))


def make_summary(**mbs) -> pd.DataFrame:
    """Return a summary, with cells of the MBS BUY row replaced."""
    row = {"broker": "MBS", "group": "positive", "scored": 104,
           "hits": 24, "hit_rate": 0.2308, "ci_low": 0.1603,
           "ci_high": 0.3205, "base_rate": 0.2728,
           "first": "2024-03-02", "last": "2026-07-22"}
    return pd.DataFrame([
        {**row, **mbs},
        {"broker": "KBSV", "group": "positive", "scored": 96, "hits": 27,
         "hit_rate": 0.2813, "ci_low": 0.2011, "ci_high": 0.3783,
         "base_rate": 0.2874, "first": "2024-05-15",
         "last": "2026-08-22"},
        {"broker": "MBS", "group": "neutral", "scored": 0, "hits": 0,
         "first": "2023-03-17", "last": "2026-09-10"},
    ])


def save_run(folder: Path, meta: dict | None) -> Path:
    """Write a summary and its metadata; return the summary path."""
    path = folder / "scorecard_20261231_h63_rule7.csv"
    make_summary().to_csv(path, index=False)
    if meta is not None:
        (folder / "metadata").mkdir()
        (folder / "metadata" / "20261231_h63_rule7.json").write_text(
            json.dumps(meta))
    return path


def run_script(summary: Path, *extra: str) -> int:
    """Run the script for one venue and return its exit code."""
    return main([str(summary), "--url", "https://x.org/p", "--src", "voz",
                 "--post", str(POST), *extra])


def test_fills_every_figure_of_the_real_draft(template):
    """The figures come from the summary, none from the draft."""
    text = fill_post(template, make_summary(), LINK)
    assert "Tôi chấm thử 200 khuyến nghị 2024–2026**" in text
    assert "| KBSV | 96 | 27/96 (28 %) | 20–38 % | 29 % |" in text
    assert "| MBS | 104 | 24/104 (23 %) | 16–32 % | 27 % |" in text
    assert "của KBSV và MBS đăng" in text
    assert "từ 03/2024 đến 08/2026," in text
    assert f"ở đây: {LINK}." in text
    assert "không phải khuyến nghị đầu tư" in text
    assert "[" not in text


@pytest.mark.parametrize("column", ["scored", "hits", "hit_rate", "ci_low",
                                    "ci_high", "base_rate", "first",
                                    "last"])
def test_refuses_an_empty_figure(template, column):
    """An empty cell stops the fill and is named."""
    with pytest.raises(ValueError, match=f"empty cells in: {column}"):
        fill_post(template, make_summary(**{column: None}), LINK)


def test_refuses_a_broker_below_the_minimum(template):
    """The scored calls decide, whatever the enough column says."""
    with pytest.raises(ValueError, match="fewer than 30 .*MBS"):
        fill_post(template, make_summary(scored=29, enough=True), LINK)


def test_refuses_another_number_of_brokers(template):
    """The post has two slots: one or three brokers do not fit."""
    two = make_summary()
    three = pd.concat([two, two.iloc[[0]].assign(broker="VCI")])
    for summary in (two.iloc[1:], three):
        with pytest.raises(ValueError, match="needs 2 brokers"):
            fill_post(template, summary, LINK)


@pytest.mark.parametrize(("old", "new"), [
    ("[từ–đến]", "từ tháng 1/2025 đến tháng 9/2026"),
    ("[link?src=…]", "trang của tôi"),
    ("| [Công ty 2] | [n] |", "| [Công ty 2] | 104 |"),
    ("[%–%] | [%] |", "[%] | [%–%] |"),
    ("Đã trừ phí mua", "[ngày] Đã trừ phí mua"),
])
def test_refuses_a_draft_whose_placeholders_changed(template, old, new):
    """A figure typed over, a slot lost, moved or added is reported."""
    assert old in template
    with pytest.raises(ValueError, match="placeholders changed"):
        fill_post(template.replace(old, new), make_summary(), LINK)


def test_post_is_cut_at_its_comments_only():
    """A rule inside the post stays; a missing comment is an error."""
    assert post_template(f"a\n{START}\nb\n---\nc\n{END}\nd") == "b\n---\nc"
    for text in ("a\n---\nb\n---", f"{START}\nb", f"{END}\nb\n{START}"):
        with pytest.raises(ValueError, match="post:start"):
            post_template(text)


def test_tag_link_keeps_the_query_and_the_fragment():
    """The tag joins an existing query, before the fragment."""
    assert tag_link("https://x.org/p", "voz") == LINK
    assert tag_link("https://x.org/p?utm=1&src=a#top", "voz") == (
        "https://x.org/p?utm=1&src=voz#top")
    with pytest.raises(ValueError, match="bad src"):
        tag_link("https://x.org/p", "../voz")


@pytest.mark.parametrize(("meta", "reason"), [
    (None, "no run metadata"),
    ({**FINAL, "horizon": 21}, "horizon 21, 63 needed"),
    ({**FINAL, "prices": "arena"}, "arena prices, rule7 needed"),
    ({**FINAL, "final": False}, "not a final run"),
    ({"horizon": 63, "prices": "rule7"}, "not a final run"),
])
def test_script_refuses_any_other_run(tmp_path, capsys, meta, reason):
    """Only the final main run gives a post."""
    assert run_script(save_run(tmp_path, meta)) == 1
    assert reason in capsys.readouterr().out
    assert not list(tmp_path.glob("post_*"))


def test_draft_skips_only_the_final_condition(tmp_path):
    """A preview has its own name and still needs the main run."""
    summary = save_run(tmp_path, {**FINAL, "final": False})
    assert run_script(summary, "--draft") == 0
    assert [path.name for path in tmp_path.glob("post_*")] == [
        "post_draft_20261231_h63_rule7_voz.md"]
    (tmp_path / "metadata" / "20261231_h63_rule7.json").write_text(
        json.dumps({**FINAL, "horizon": 126}))
    assert run_script(summary, "--draft", "--force") == 1


def test_script_keeps_an_edited_post(tmp_path):
    """A second run does not overwrite a post without --force."""
    summary = save_run(tmp_path, FINAL)
    assert run_script(summary) == 0
    post = tmp_path / "post_20261231_h63_rule7_voz.md"
    post.write_text("edited")
    assert run_script(summary) == 1
    assert post.read_text() == "edited"
    assert run_script(summary, "--force") == 0
    assert "KBSV" in post.read_text(encoding="utf-8")
