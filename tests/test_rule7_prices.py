"""Tests of rule-7 prices, the CafeF and calendar parsers and sampling."""

from __future__ import annotations

import datetime as dt

import numpy as np
import pandas as pd
import pytest

from market_radar.calendar import TradingCalendar
from market_radar.config import TradingSettings
from market_radar.scorecard.cafef import _years, parse_history
from market_radar.scorecard.checks import CHECK_COLUMNS, sample_for_check
from market_radar.scorecard.prices import (
    board_factor,
    fill_gaps,
    rule7_closes,
    share_events,
    unmatched_cash,
)
from market_radar.scorecard.run import StalePricesError, _check_fresh
from market_radar.scorecard.score import Costs, score_calls
from market_radar.scorecard.vietstock import parse_cash_dividends

DATES = pd.bdate_range("2025-03-03", periods=20)


def make_history(reference_is_close: bool = True) -> pd.DataFrame:
    """Build prices with a cash and a share event.

    Day 3 goes ex a cash dividend of 1 (close 20 -> 19); day 6 goes ex
    a 25 % stock dividend (19 -> 15.2). Closes do not move otherwise.
    The reference is the last close (HOSE) or, when
    ``reference_is_close`` is false, an average a little off it
    (UPCoM).
    """
    close = np.array([20.0] * 3 + [19.0] * 3 + [15.2] * 14)
    factor = np.array([0.95 * 0.8] * 3 + [0.8] * 3 + [1.0] * 14)
    reference = np.concatenate([[20.0], close[:-1]])
    reference[3] = 19.0
    reference[6] = 15.2
    if not reference_is_close:
        reference = reference * 1.004
    return pd.DataFrame({"date": DATES, "close": close,
                         "adjusted": close * factor,
                         "reference": reference})


def make_cash() -> pd.DataFrame:
    """Return the cash dividend of :func:`make_history`."""
    return pd.DataFrame({"symbol": ["AAA"], "ex_date": [DATES[3]],
                         "cash": [1.0]})


@pytest.mark.parametrize("reference_is_close", [True, False])
def test_share_events_split_cash_from_shares(reference_is_close):
    """The cash ex-date has no share part; the stock one is 1/1.25."""
    events = share_events(make_history(reference_is_close), make_cash())
    assert list(events["date"]) == [DATES[3], DATES[6]]
    assert events["share_ratio"].tolist() == pytest.approx([1.0, 0.8])
    assert not events["unexplained"].any()
    assert set(events["source"]) == {
        "reference" if reference_is_close else "adjusted"}


def test_reference_catches_an_event_the_adjusted_price_missed():
    """On HOSE the reference shows a stock dividend CafeF left out."""
    history = make_history()
    history["adjusted"] = history["close"]
    events = share_events(history, make_cash())
    assert events["share_ratio"].tolist() == pytest.approx([1.0, 0.8])


def test_missing_session_gives_no_false_event():
    """A gap in the history is not read as an ex-date."""
    history = make_history()
    history["close"] = 20.0 + 0.5 * np.arange(len(history))
    history["adjusted"] = history["close"]
    history["reference"] = history["close"].shift(1).fillna(20.0)
    gappy = history.drop(index=10).reset_index(drop=True)
    gappy.loc[10, "reference"] = history.loc[10, "close"]
    assert share_events(gappy, None, sessions=DATES).empty
    assert not share_events(gappy, None).empty


def test_other_adjusted_series_fills_a_missed_event():
    """Off HOSE, a second adjusted series supplies the missed event."""
    history = make_history(reference_is_close=False)
    other = history.set_index("date")["adjusted"]
    history["adjusted"] = history["close"]
    alone = share_events(history, make_cash())
    both = share_events(history, make_cash(), other)
    assert alone["share_ratio"].tolist() == pytest.approx([1.0])
    assert both["share_ratio"].tolist() == pytest.approx([1.0, 0.8])


def test_unlisted_small_drop_is_flagged():
    """A 1 % drop with no dividend listed is kept and flagged."""
    history = make_history()
    history.loc[3, "reference"] = 19.8
    history.loc[3:, "close"] = history.loc[3:, "close"] * 0.99 / 0.95
    events = share_events(history, None)
    first = events.iloc[0]
    assert first["share_ratio"] == pytest.approx(0.99)
    assert first["unexplained"]


def test_rule7_closes_keep_the_cash_drop():
    """Before the stock event closes are scaled; cash is not undone."""
    history = make_history()
    events = share_events(history, make_cash())
    closes = rule7_closes(history, events)
    assert closes.tolist() == pytest.approx(
        [16.0] * 3 + [15.2] * 17)
    assert board_factor(history, events).tolist() == pytest.approx(
        [0.8] * 6 + [1.0] * 14)


def test_fill_gaps_uses_the_last_ratio():
    """A missing close is the other close times the last ratio."""
    days = pd.bdate_range("2025-02-03", periods=3)
    closes = pd.DataFrame({"AAA": [10.0, np.nan, 12.0]}, index=days)
    other = pd.DataFrame({"AAA": [8.0, 9.0, 9.6]}, index=days)
    filled, count = fill_gaps(closes, other)
    assert filled["AAA"].tolist() == pytest.approx([10.0, 11.25, 12.0])
    assert count == 1


def make_cash_drop() -> pd.DataFrame:
    """Build a HOSE history that goes ex a 4,000 VND dividend on day 10.

    The close is 50 before and 46 from day 10 on, and the reference
    follows the last close, so the whole drop is the dividend.
    """
    close = np.array([50.0] * 10 + [46.0] * 10)
    reference = np.concatenate([[50.0], close[:-1]])
    reference[10] = 46.0
    return pd.DataFrame({"date": DATES, "close": close,
                         "adjusted": close, "reference": reference})


def test_cash_dividend_a_session_off_is_reported():
    """A dividend listed a day late is taken out of the series, so it
    is reported instead of passing silently."""
    history = make_cash_drop()
    late = pd.DataFrame({"symbol": ["AAA"], "ex_date": [DATES[11]],
                         "cash": [4.0]})
    events = share_events(history, late)
    drop = events[events["date"] == DATES[10]].iloc[0]
    assert drop["share_ratio"] == pytest.approx(0.92)
    assert not drop["unexplained"]
    closes = rule7_closes(history, events)
    assert closes[DATES[10]] / closes[DATES[9]] == pytest.approx(1.0)
    missed = unmatched_cash(history, late, events)
    assert missed["ex_date"].tolist() == [DATES[11]]
    right = late.assign(ex_date=DATES[10])
    assert unmatched_cash(history, right,
                          share_events(history, right)).empty


def test_dividend_below_the_noise_counts_as_matched():
    """300 VND on 120,000 moves the price less than rounding."""
    close = np.array([120.0] * 10 + [119.7] * 10)
    reference = np.concatenate([[120.0], close[:-1]])
    reference[10] = 119.7
    history = pd.DataFrame({"date": DATES, "close": close,
                            "adjusted": close, "reference": reference})
    cash = pd.DataFrame({"symbol": ["AAA"], "ex_date": [DATES[10]],
                         "cash": [0.3]})
    events = share_events(history, cash)
    assert (events["total_ratio"] == 1.0).all()
    assert unmatched_cash(history, cash, events).empty


def test_fill_gaps_leaves_the_tail_after_cafef_ends():
    """Arena's closes past CafeF's last day would hide the dividend."""
    history = make_cash_drop()
    closes = history.set_index("date")[["close"]].rename(
        columns={"close": "AAA"})
    arena = closes.copy()
    arena.loc[DATES[:10], "AAA"] = 46.0
    cut = closes.copy()
    cut.loc[DATES[8]:, "AAA"] = np.nan
    cut.loc[DATES[5], "AAA"] = np.nan
    filled, count = fill_gaps(cut, arena)
    assert count == 1
    assert filled.loc[DATES[5], "AAA"] == pytest.approx(50.0)
    assert filled.loc[DATES[8]:, "AAA"].isna().all()
    with pytest.raises(StalePricesError, match="collect-prices"):
        _check_fresh(cut, arena)
    assert _check_fresh(closes, arena) == (DATES[-1], DATES[-1])


def test_target_uses_the_factor_of_the_publication_day():
    """A share event on the entry day still scales the target."""
    days = pd.bdate_range("2025-01-02", periods=300)
    calendar = TradingCalendar(days)
    closes = pd.DataFrame({"VNINDEX": 1000.0, "AAA": 15.0}, index=days)
    factors = pd.DataFrame({"VNINDEX": 1.0, "AAA": 1.0}, index=days)
    factors.loc[days[:3], "AAA"] = 0.8
    call = pd.DataFrame({"broker": ["B"], "symbol": ["AAA"],
                         "rating": ["MUA"], "group": ["positive"],
                         "published": [days[2]], "target_price": [18.0],
                         "source_url": [""]})
    costs = Costs.from_settings(TradingSettings())
    scored = score_calls(call, closes, calendar, costs, 10,
                         board_factors=factors)
    assert scored.loc[0, "entry"] == days[3]
    assert scored.loc[0, "target_reached"]


def test_limit_flag_reads_the_move_from_the_reference():
    """An 8 % cash drop on the entry day is not a move to the floor."""
    history = make_cash_drop()
    calendar = TradingCalendar(pd.bdate_range(DATES[0], periods=40))
    sessions = calendar.sessions
    closes = pd.DataFrame({"VNINDEX": 1000.0, "AAA": 46.0},
                          index=sessions)
    closes.loc[DATES[:10], "AAA"] = 50.0
    limits = pd.DataFrame({"AAA": 7.0}, index=sessions)
    rows = history.set_index("date")
    moves = (rows["close"] / rows["reference"] - 1.0).to_frame("AAA")
    call = pd.DataFrame({"broker": ["B"], "symbol": ["AAA"],
                         "rating": ["MUA"], "group": ["positive"],
                         "published": [DATES[9]], "target_price": [60.0],
                         "source_url": [""]})
    costs = Costs.from_settings(TradingSettings())
    old = score_calls(call, closes, calendar, costs, 10, limits)
    new = score_calls(call, closes, calendar, costs, 10, limits,
                      moves=moves.reindex(sessions))
    assert old.loc[0, "limit_at_entry"]
    assert not new.loc[0, "limit_at_entry"]


def test_targets_are_scaled_and_board_closes_reported():
    """A target of 18 set before the split is 14.4 on the new scale."""
    days = pd.bdate_range("2025-01-02", periods=300)
    calendar = TradingCalendar(days)
    closes = pd.DataFrame({"VNINDEX": 1000.0, "AAA": 15.0}, index=days)
    factors = pd.DataFrame({"VNINDEX": 1.0, "AAA": 1.0}, index=days)
    factors.loc[days[:5], "AAA"] = 0.8
    call = pd.DataFrame({"broker": ["B"], "symbol": ["AAA"],
                         "rating": ["MUA"], "group": ["positive"],
                         "published": [days[2]], "target_price": [18.0],
                         "source_url": [""]})
    costs = Costs.from_settings(TradingSettings())
    with_factors = score_calls(call, closes, calendar, costs, 10,
                               board_factors=factors)
    without = score_calls(call, closes, calendar, costs, 10)
    assert with_factors.loc[0, "target_reached"]
    assert not without.loc[0, "target_reached"]
    assert with_factors.loc[0, "entry_close"] == pytest.approx(18.75)
    assert with_factors.loc[0, "exit_close"] == pytest.approx(15.0)


def test_parse_history_reads_prices():
    """CafeF rows become dated raw, adjusted and reference prices."""
    payload = {"Data": {"Data": [
        {"Ngay": "05/03/2025", "GiaDongCua": 27.3, "GiaDieuChinh": 17.37,
         "GiaThamChieu": 27.5}]}}
    frame = parse_history(payload)
    assert frame.iloc[0].tolist() == [pd.Timestamp("2025-03-05"), 27.3,
                                      17.37, 27.5]
    assert parse_history({"Data": None}).empty


def test_years_split_at_new_year():
    """A range is split so no query crosses a year."""
    assert _years(dt.date(2024, 12, 1), dt.date(2025, 2, 1)) == [
        (dt.date(2024, 12, 1), dt.date(2024, 12, 31)),
        (dt.date(2025, 1, 1), dt.date(2025, 2, 1))]


def test_parse_cash_dividends_keeps_cash_only():
    """Cash events give an amount and a Vietnam ex-date."""
    payload = [[
        {"Code": "TCB", "ChannelID": 13,
         "GDKHQDate": "/Date(1759165200000)/",
         "Note": "Trả cổ tức năm 2024 bằng tiền, 1,000 đồng/CP"},
        {"Code": "TCB", "ChannelID": 15,
         "GDKHQDate": "/Date(1793206800000)/",
         "Note": "Trả cổ tức bằng cổ phiếu, tỷ lệ 100:50"},
    ], [2]]
    frame = parse_cash_dividends(payload)
    assert frame.to_dict("records") == [
        {"symbol": "TCB", "ex_date": pd.Timestamp("2025-09-30"),
         "cash": 1.0}]


def test_sample_for_check_covers_every_group():
    """Each broker and group is drawn, pending calls never."""
    scored = pd.DataFrame({
        "broker": ["A"] * 40 + ["B"] * 20,
        "group": (["positive"] * 30 + ["neutral"] * 10
                  + ["positive"] * 20),
        "status": (["scored"] * 30 + ["neutral"] * 10
                   + ["scored"] * 18 + ["pending"] * 2),
        "published": pd.bdate_range("2025-01-02", periods=60),
    })
    for column in ["symbol", "rating", "target_price", "source_url",
                   "entry", "exit"]:
        scored[column] = ""
    scored["entry_close"] = 114.99999999999999
    scored["exit_close"] = np.nan
    sample = sample_for_check(scored, n=12, seed=1)
    assert len(sample) == 12
    assert (sample["status"] != "pending").all()
    assert set(zip(sample["broker"], sample["status"], strict=True)) == {
        ("A", "scored"), ("A", "neutral"), ("B", "scored")}
    assert sample.equals(sample_for_check(scored, n=12, seed=1))
    assert set(CHECK_COLUMNS) <= set(sample.columns)
    assert (sample["entry_close"] == 115.0).all()
