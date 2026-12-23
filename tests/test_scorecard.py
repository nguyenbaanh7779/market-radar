"""Tests of the experiment A scorecard: counting rules and scoring."""

from __future__ import annotations

import json

import numpy as np
import pandas as pd
import pytest

from market_radar import cli
from market_radar.calendar import TradingCalendar
from market_radar.config import TradingSettings
from market_radar.data.store import BarStore
from market_radar.scorecard.calls import (
    CallsError,
    drop_repeats,
    prepare_calls,
    rating_group,
)
from market_radar.scorecard.checks import check_problems, passed_checks
from market_radar.scorecard.run import run_scorecard, save_scorecard
from market_radar.scorecard.score import (
    Costs,
    base_rate,
    format_row,
    score_calls,
    summarize,
    wilson_interval,
)
from tests.conftest import make_bars

DAYS = pd.bdate_range("2025-01-02", periods=120)
CALENDAR = TradingCalendar(DAYS)
COSTS = Costs.from_settings(TradingSettings())
HORIZON = 10


def make_closes() -> pd.DataFrame:
    """Build closes: UP rises, DOWN falls, FLAT is flat, index +1 %."""
    steps = np.arange(len(DAYS))
    return pd.DataFrame({
        "VNINDEX": 1000.0 * (1.0 + 0.001) ** steps,
        "UP": 10.0 * (1.0 + 0.01) ** steps,
        "DOWN": 10.0 * (1.0 - 0.01) ** steps,
        "FLAT": np.full(len(DAYS), 10.0),
    }, index=DAYS)


def make_calls(rows) -> pd.DataFrame:
    """Build clean calls from (broker, symbol, rating, date) tuples."""
    frame = pd.DataFrame(rows, columns=["broker", "symbol", "rating",
                                        "published"])
    return prepare_calls(frame.astype(str))


def test_rating_groups_cover_both_languages_and_reject_unknown():
    assert rating_group(" BUY ") == "positive"
    assert rating_group("Khả quan") == "positive"
    assert rating_group("nắm giữ") == "neutral"
    assert rating_group("PHÙ HỢP THỊ TRƯỜNG") == "neutral"
    assert rating_group("Kém khả quan") == "negative"
    with pytest.raises(CallsError, match="rating table"):
        rating_group("moon")


def test_prepare_calls_rejects_missing_columns_and_bad_dates():
    with pytest.raises(CallsError, match="Missing columns: published"):
        prepare_calls(pd.DataFrame({"broker": ["X"], "symbol": ["UP"],
                                    "rating": ["Buy"]}))
    with pytest.raises(CallsError, match="YYYY-MM-DD"):
        make_calls([("X", "UP", "Buy", "02/01/2025")])


def test_repeats_within_horizon_fold_and_changes_are_new_calls():
    calls = make_calls([
        ("X", "UP", "Buy", "2025-01-02"),
        ("X", "UP", "Buy", "2025-01-08"),   # repeat: 4 sessions later
        ("X", "UP", "Hold", "2025-01-09"),  # changed: new call
        ("X", "UP", "Buy", "2025-01-10"),   # changed back: new call
        ("X", "UP", "Buy", "2025-02-14"),   # 25 sessions later: new
    ])
    kept = drop_repeats(calls, CALENDAR, HORIZON)
    assert len(kept) == 4, kept
    assert kept["repeats"].tolist() == [1, 0, 0, 0]


def test_entry_is_the_session_after_publication_and_costs_apply():
    calls = make_calls([("X", "UP", "Buy", "2025-01-03")])
    closes = make_closes()
    scored = score_calls(calls, closes, CALENDAR, COSTS, HORIZON)
    row = scored.iloc[0]
    assert row["entry"] == pd.Timestamp("2025-01-06")
    assert row["exit"] == DAYS[DAYS.get_loc(row["entry"]) + HORIZON]
    gross = 1.01**HORIZON - 1
    assert row["stock_return"] == pytest.approx(gross)
    assert row["net_return"] < row["stock_return"]
    assert row["status"] == "scored"
    assert bool(row["right"]) is True


def test_negative_right_when_trailing_and_neutral_not_scored():
    calls = make_calls([("X", "DOWN", "Sell", "2025-01-03"),
                        ("X", "FLAT", "Hold", "2025-01-03"),
                        ("X", "UP", "Sell", "2025-01-03")])
    scored = score_calls(calls, make_closes(), CALENDAR, COSTS, HORIZON)
    by_symbol = scored.set_index("symbol")
    assert bool(by_symbol.at["DOWN", "right"]) is True
    assert by_symbol.at["FLAT", "status"] == "neutral"
    assert pd.isna(by_symbol.at["FLAT", "right"])
    assert bool(by_symbol.at["UP", "right"]) is False


def test_calls_without_full_horizon_or_data_are_not_scored():
    calls = make_calls([("X", "UP", "Buy", DAYS[-5].strftime("%Y-%m-%d")),
                        ("X", "ZZZ", "Buy", "2025-01-03")])
    scored = score_calls(calls, make_closes(), CALENDAR, COSTS, HORIZON)
    assert scored["status"].tolist() == ["pending", "no_data"]
    assert scored["right"].isna().all()


def test_base_rate_uses_the_brokers_own_stocks_and_windows():
    calls = make_calls([("X", "UP", "Buy", "2025-01-03"),
                        ("X", "DOWN", "Buy", "2025-03-03")])
    closes = make_closes()
    scored = score_calls(calls, closes, CALENDAR, COSTS, HORIZON)
    base = base_rate(scored, closes, COSTS)
    # Two windows x two covered stocks; only UP beats the index.
    assert base.iloc[0]["base_pairs"] == 4
    assert base.iloc[0]["base_rate"] == pytest.approx(0.5)


def test_summary_hides_rates_below_minimum_sample():
    calls = make_calls([("X", "UP", "Buy", "2025-01-03"),
                        ("X", "DOWN", "Buy", "2025-03-03")])
    closes = make_closes()
    scored = score_calls(calls, closes, CALENDAR, COSTS, HORIZON)
    table = summarize(scored, base_rate(scored, closes, COSTS))
    row = table.iloc[0]
    assert row["scored"] == 2 and row["hits"] == 1
    assert not row["enough"] and np.isnan(row["hit_rate"])
    assert "Not enough data" in format_row(row, HORIZON)
    shown = summarize(scored, base_rate(scored, closes, COSTS),
                      min_calls=2).iloc[0]
    assert shown["hit_rate"] == pytest.approx(0.5)
    assert "Beat VN-Index: 1/2 (50%," in format_row(shown, HORIZON)


def test_wilson_interval_known_values():
    low, high = wilson_interval(17, 30)
    assert low == pytest.approx(0.392, abs=0.002)
    assert high == pytest.approx(0.728, abs=0.002)
    assert all(np.isnan(wilson_interval(0, 0)))


def test_page_shows_scores_method_and_disclaimer():
    from market_radar.scorecard.page import render_page
    from market_radar.scorecard.run import ScorecardResult

    rows = [("X", "UP" if i % 2 else "DOWN", "Buy",
             DAYS[i].strftime("%Y-%m-%d")) for i in range(0, 60, 2)]
    calls = make_calls(rows + [("X", "UP", "Khả quan", "2025-05-02")])
    closes = make_closes()
    scored = score_calls(calls, closes, CALENDAR, COSTS, HORIZON)
    summary = summarize(scored, base_rate(scored, closes, COSTS))
    result = ScorecardResult(calls=scored, summary=summary, text="",
                             missing=[], last_session=DAYS[-1])
    page = render_page(result, "https://form/?src=f319", "a@b.c",
                       unrated=3)
    assert "Bản nháp" in page
    assert "https://form/?src=f319" in page
    assert "Không phải khuyến nghị đầu tư" in page
    assert "3 báo cáo doanh nghiệp" in page
    assert "<td>X</td>" in page
    assert "Chưa kiểm tra tay khuyến nghị nào" in page
    assert "cùng nhóm (MUA, NẮM GIỮ hoặc BÁN)" in page
    assert "trả lời trong 24 giờ" in page
    final = render_page(result, "#", "a@b.c", draft=False, checked=50)
    assert "Bản nháp" not in final
    assert "Đã kiểm tra tay 50 khuyến nghị" in final


def store_bars(settings, sessions: int = 400) -> pd.DataFrame:
    """Store synthetic bars of VN-Index and two stocks."""
    bars = make_bars(symbols=("VNINDEX", "AAA", "BBB"), sessions=sessions)
    store = BarStore(settings.data_dir / "raw" / "bars")
    for symbol, rows in bars.groupby("symbol"):
        store.upsert(symbol, rows.drop(columns="symbol"),
                     "2026-01-01T00:00:00Z")
    return bars


def write_calls(path, rows) -> None:
    """Write a calls CSV."""
    pd.DataFrame(rows, columns=["broker", "symbol", "rating",
                                "published"]).to_csv(path, index=False)


def test_rule_6_window_does_not_follow_the_horizon(settings, tmp_path):
    """The 21-, 63- and 126-session runs score the same calls."""
    store_bars(settings)
    calls_path = tmp_path / "calls.csv"
    write_calls(calls_path, [
        ("X", "AAA", "Buy", "2022-02-01"),
        ("X", "AAA", "Buy", "2022-03-15"),  # ~30 sessions: repeat
        ("X", "AAA", "Buy", "2022-06-15"),  # ~65 sessions: new call
        ("X", "BBB", "Buy", "2022-02-01"),
    ])
    kept = {}
    for horizon in (21, 63, 126):
        result = run_scorecard(settings, calls_path, horizon)
        kept[horizon] = result.calls[["symbol", "published",
                                      "repeats"]].to_dict("records")
    assert kept[21] == kept[63] == kept[126]
    assert [row["repeats"] for row in kept[63]] == [1, 0, 0]


def test_outputs_carry_horizon_prices_and_metadata(settings, tmp_path):
    """A secondary run does not overwrite the main one."""
    store_bars(settings)
    calls_path = tmp_path / "calls.csv"
    write_calls(calls_path, [("X", "AAA", "Buy", "2022-02-01")])
    out_dir = tmp_path / "out"
    names = set()
    for horizon in (21, 63):
        result = run_scorecard(settings, calls_path, horizon)
        names |= {path.name for path in save_scorecard(result, out_dir)}
    day = f"{result.last_session:%Y%m%d}"
    assert f"calls_scored_{day}_h21_arena.csv" in names
    assert f"calls_scored_{day}_h63_arena.csv" in names
    meta = json.loads((out_dir / "metadata"
                       / f"{day}_h63_arena.json").read_text())
    assert meta["horizon"] == 63
    assert meta["dedup_sessions"] == 63
    assert meta["prices"] == "arena"
    assert meta["final"] is False
    assert meta["costs"]["sell_tax"] == pytest.approx(0.001)
    assert len(meta["calls_sha256"]) == 64


@pytest.mark.parametrize("extra", [["--horizon", "21"],
                                   ["--prices", "arena"]])
def test_page_is_only_for_the_main_run(settings, tmp_path, extra):
    """A secondary run cannot write the public page."""
    args = cli.build_parser().parse_args(
        ["scorecard", str(tmp_path / "calls.csv"), "--page",
         str(tmp_path / "index.html"), *extra])
    assert cli.cmd_scorecard(settings, args) == 1
    assert not (tmp_path / "index.html").exists()


def store_cafef(folder, bars, cash) -> None:
    """Write CafeF histories of the stored bars and a dividend file."""
    folder.mkdir(parents=True)
    for symbol, rows in bars.groupby("symbol"):
        rows = rows.sort_values("date")
        pd.DataFrame({
            "date": rows["date"], "close": rows["close"],
            "adjusted": rows["close"],
            "reference": rows["close"].shift(1).fillna(rows["close"]),
        }).to_parquet(folder / f"{symbol}.parquet", index=False)
    pd.DataFrame(cash, columns=["symbol", "ex_date", "cash"]).to_csv(
        folder / "cash_dividends.csv", index=False)


def final_setup(settings, tmp_path, cash=()):
    """Store prices and 60 calls; return the calls and prices paths."""
    bars = store_bars(settings)
    days = sorted(bars["date"].unique())
    prices_dir = tmp_path / "cafef"
    store_cafef(prices_dir, bars, list(cash))
    rows = [(f"X{broker}", symbol, "Buy", f"{days[start]:%Y-%m-%d}")
            for broker in range(10) for symbol in ("AAA", "BBB")
            for start in (10, 90, 170)]
    calls_path = tmp_path / "calls.csv"
    write_calls(calls_path, rows)
    return calls_path, prices_dir


def write_checks(path, calls_path, n, answer="yes") -> None:
    """Write a filled check file for the first n calls."""
    calls = pd.read_csv(calls_path).head(n)
    for column in ("rating_ok", "target_ok", "date_ok", "prices_ok"):
        calls[column] = answer
    calls.to_csv(path, index=False)


def saved_final(tmp_path) -> bool:
    """Return the ``final`` flag of the one run saved."""
    (path,) = (tmp_path / "out" / "metadata").glob("*.json")
    return json.loads(path.read_text())["final"]


def run_final(settings, calls_path, prices_dir, page, checks=None):
    """Run the scorecard with --final and return its exit code."""
    argv = ["scorecard", str(calls_path), "--prices-dir", str(prices_dir),
            "--out", str(page.parent / "out"), "--page", str(page),
            "--final"]
    if checks is not None:
        argv += ["--checks", str(checks)]
    return cli.cmd_scorecard(settings, cli.build_parser().parse_args(argv))


def test_final_refuses_an_unmatched_cash_dividend(settings, tmp_path,
                                                  capsys):
    """A listed dividend without a price drop blocks the final page."""
    day = pd.bdate_range("2022-01-03", periods=400)[200]
    calls_path, prices_dir = final_setup(
        settings, tmp_path, [("AAA", f"{day:%Y-%m-%d}", 1.0)])
    checks = tmp_path / "checks.csv"
    write_checks(checks, calls_path, 50)
    page = tmp_path / "index.html"
    assert run_final(settings, calls_path, prices_dir, page, checks) == 1
    assert "without a price drop" in capsys.readouterr().out
    assert not page.exists()
    assert saved_final(tmp_path) is False


def test_final_refuses_too_few_or_failed_checks(settings, tmp_path,
                                                capsys):
    """Fewer than 50 checks, or a check that failed, block it too."""
    calls_path, prices_dir = final_setup(settings, tmp_path)
    page = tmp_path / "index.html"
    checks = tmp_path / "checks.csv"
    write_checks(checks, calls_path, 49)
    assert run_final(settings, calls_path, prices_dir, page, checks) == 1
    assert "50 needed" in capsys.readouterr().out
    write_checks(checks, calls_path, 50, answer="no")
    assert run_final(settings, calls_path, prices_dir, page, checks) == 1
    assert "rating_ok, target_ok, date_ok, prices_ok not yes" in (
        capsys.readouterr().out)
    assert run_final(settings, calls_path, prices_dir, page) == 1
    assert "--final needs --checks" in capsys.readouterr().out
    assert not page.exists()


def test_final_page_has_no_draft_banner(settings, tmp_path):
    """With every check passed the page is written without the banner."""
    calls_path, prices_dir = final_setup(settings, tmp_path)
    checks = tmp_path / "checks.csv"
    write_checks(checks, calls_path, 50)
    page = tmp_path / "index.html"
    assert run_final(settings, calls_path, prices_dir, page, checks) == 0
    text = page.read_text(encoding="utf-8")
    assert "Bản nháp" not in text
    assert "Đã kiểm tra tay 50 khuyến nghị" in text
    assert "một phần" not in text
    assert saved_final(tmp_path) is True


def test_final_refuses_a_symbol_without_prices(settings, tmp_path,
                                               capsys):
    """A called symbol without prices blocks the final page."""
    calls_path, prices_dir = final_setup(settings, tmp_path)
    checks = tmp_path / "checks.csv"
    write_checks(checks, calls_path, 50)
    with calls_path.open("a", encoding="utf-8") as file:
        file.write(calls_path.read_text().splitlines()[1]
                   .replace("AAA", "ZZZ") + "\n")
    page = tmp_path / "index.html"
    assert run_final(settings, calls_path, prices_dir, page, checks) == 1
    assert "no prices for ZZZ" in capsys.readouterr().out
    assert not page.exists()
    assert saved_final(tmp_path) is False


def test_check_counts_distinct_calls_and_reads_dates_strictly():
    """A repeated row counts once; a date Excel rewrote is reported."""
    calls = make_calls([("X", "UP", "Buy", f"2025-01-{day:02d}")
                        for day in (2, 3, 6)])
    checks = pd.DataFrame({
        "broker": "X", "symbol": "UP",
        "published": ["2025-01-02", "2025-01-02", "2025-01-03",
                      "06/01/2025"],
        "rating_ok": ["yes", "no", "yes", "yes"], "target_ok": "yes",
        "date_ok": "yes", "prices_ok": "yes"})
    enough = "\n".join(check_problems(checks, calls, n=2))
    assert "needed" not in enough
    assert "X UP 2025-01-02: rating_ok not yes" in enough
    assert "row 5: date '06/01/2025' is not YYYY-MM-DD" in enough
    short = "\n".join(check_problems(checks, calls, n=3))
    assert "2 checked calls of this run, 3 needed" in short
    assert passed_checks(checks, calls) == 1
