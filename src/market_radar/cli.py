"""Command-line interface: ``market-radar <command>``."""

from __future__ import annotations

import argparse
import datetime as dt
import logging
import sys
from pathlib import Path

import pandas as pd
import requests

from market_radar import __version__, pipeline
from market_radar.config import Settings, load_settings
from market_radar.data.quality import quality_report
from market_radar.data.sources import SourceAccessDenied
from market_radar.scorecard.cafef import fetch_history
from market_radar.scorecard.calls import read_calls
from market_radar.scorecard.checks import (
    check_problems,
    passed_checks,
    sample_for_check,
)
from market_radar.scorecard.page import render_page
from market_radar.scorecard.prices import CASH_FILE
from market_radar.scorecard.run import (
    ScorecardResult,
    StalePricesError,
    run_scorecard,
    run_stamp,
    save_scorecard,
)
from market_radar.scorecard.score import BENCHMARK
from market_radar.scorecard.vietstock import (
    SOURCE_IDS,
    fetch_cash_dividends,
    fetch_rows,
    rows_to_calls,
)
from market_radar.signals.tickers import ticker_flags

logger = logging.getLogger("market_radar")
EXIT_DATA_NOT_READY = 3
EXIT_ACCESS_DENIED = 4


def build_parser() -> argparse.ArgumentParser:
    """Define the commands and their options.

    Returns:
        The argument parser.
    """
    parser = argparse.ArgumentParser(
        prog="market-radar",
        description="VN stock signals, direction forecasts and paper "
                    "trading.")
    parser.add_argument("--version", action="version",
                        version=f"%(prog)s {__version__}")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="debug logging")
    commands = parser.add_subparsers(dest="command", required=True)

    update = commands.add_parser("update", help="download new daily bars")
    update.add_argument("--symbols", type=_symbols,
                        help="comma-separated symbols (default: universe)")
    update.add_argument("--start", type=dt.date.fromisoformat,
                        help="first date for symbols without bars")
    update.add_argument("--source", choices=["arena", "vnstock"],
                        help="override data.source")

    commands.add_parser("check", help="data-quality report")
    commands.add_parser("signals", help="market, sector and ticker "
                                        "signals of the latest session")

    evaluate = commands.add_parser("evaluate",
                                   help="walk-forward model evaluation")
    evaluate.add_argument("--horizons", type=_ints,
                          help="comma-separated horizons (default: all)")
    evaluate.add_argument("--models", type=_symbols_lower,
                          help="comma-separated models (default: all)")

    commands.add_parser("backtest", help="paper-trade the out-of-sample "
                                         "forecasts against VN30")

    scorecard = commands.add_parser(
        "scorecard", help="score broker calls against VN-Index")
    scorecard.add_argument("calls", type=Path,
                           help="CSV of calls (config/calls.example.csv)")
    scorecard.add_argument("--horizon", type=int, default=63,
                           help="sessions from entry to exit (default 63)")
    scorecard.add_argument("--out", type=Path,
                           help="output folder (default: "
                                "data/results/scorecard)")
    scorecard.add_argument("--page", type=Path,
                           help="also write the public HTML page here")
    scorecard.add_argument("--form-url", default="#",
                           help="sign-up and lookup form, with ?src=")
    scorecard.add_argument("--contact", default="email trên trang",
                           help="where brokers can reply")
    scorecard.add_argument("--unrated", type=int, default=0,
                           help="company reports left out because "
                                "they give no rating")
    scorecard.add_argument("--prices", choices=["rule7", "arena"],
                           default="rule7",
                           help="rule7: CafeF closes without cash "
                                "dividends (default; run collect-prices "
                                "first); arena: stored bars")
    scorecard.add_argument("--prices-dir", type=Path,
                           help="CafeF folder for rule7 (default: "
                                "data/raw/cafef, as collect-prices --out)")
    scorecard.add_argument("--check-sample", type=int, default=0,
                           metavar="N",
                           help="also draw N calls to check by hand")
    scorecard.add_argument("--final", action="store_true",
                           help="drop the draft banner of the page; needs "
                                "--checks and every cash dividend "
                                "matched")
    scorecard.add_argument("--checks", type=Path,
                           help="filled check_sample_*.csv: 50 calls of "
                                "this run, every *_ok column yes "
                                "(needed with --final)")

    collect = commands.add_parser(
        "collect-calls", help="collect a broker's calls from Vietstock")
    collect.add_argument("broker", choices=sorted(SOURCE_IDS),
                         help="broker to collect")
    collect.add_argument("--start", type=dt.date.fromisoformat,
                         default=dt.date(2025, 1, 1),
                         help="first publication date (default 2025-01-01)")
    collect.add_argument("--end", type=dt.date.fromisoformat,
                         default=dt.date(2026, 9, 30),
                         help="last publication date (default 2026-09-30)")
    collect.add_argument("--out", type=Path,
                         help="output folder (default: data/calls)")

    prices = commands.add_parser(
        "collect-prices",
        help="download raw closes and cash dividends for rule 7")
    prices.add_argument("calls", type=Path,
                        help="CSV of calls whose symbols to download")
    prices.add_argument("--start", type=dt.date.fromisoformat,
                        default=dt.date(2024, 12, 1),
                        help="first date (default 2024-12-01)")
    prices.add_argument("--end", type=dt.date.fromisoformat,
                        default=dt.date.today(),
                        help="last date (default today)")
    prices.add_argument("--out", type=Path,
                        help="output folder (default: data/raw/cafef)")
    prices.add_argument("--refresh", action="store_true",
                        help="download again symbols already saved")

    daily = commands.add_parser("daily", help="run the agent once")
    daily.add_argument("--state-dir", type=Path,
                       help="forward-test state folder (default: state/)")
    daily.add_argument("--today", type=dt.date.fromisoformat,
                       help="local run date (default: today)")
    daily.add_argument("--no-update", action="store_true",
                       help="use the stored bars as they are")
    daily.add_argument("--send", action="store_true",
                       help="send the newsletter to Telegram")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the CLI.

    Args:
        argv: Arguments (default: ``sys.argv[1:]``).

    Returns:
        Process exit code: 3 when the data is not published yet, 4 when
        the data source refuses this machine.
    """
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        stream=sys.stderr)
    pd.set_option("display.width", 160)
    pd.set_option("display.max_columns", 20)
    settings = load_settings()
    try:
        return COMMANDS[args.command](settings, args)
    except pipeline.DataNotReady as error:
        logger.warning("%s", error)
        return EXIT_DATA_NOT_READY
    except SourceAccessDenied as error:
        logger.error("Data source denied access: %s", error)
        return EXIT_ACCESS_DENIED


def cmd_update(settings: Settings, args: argparse.Namespace) -> int:
    """Download bars and print the update report.

    Args:
        settings: Run settings.
        args: Parsed arguments.

    Returns:
        0 when every symbol updated, 1 when some failed.
    """
    report = pipeline.update_data(settings, args.symbols, args.start,
                                  args.source)
    print(report.to_string(index=False))
    failed = report[report["status"] != "ok"]
    if not failed.empty:
        print(f"\n{len(failed)} symbols without data: "
              f"{', '.join(failed['symbol'])}")
    return 0 if failed.empty else 1


def cmd_check(settings: Settings, args: argparse.Namespace) -> int:
    """Print the data-quality report and suspect bars.

    Args:
        settings: Run settings.
        args: Parsed arguments (unused).

    Returns:
        0.
    """
    data = pipeline.load_market_data(settings)
    raw = data.bars[data.bars["source"] != "basket"]
    report = quality_report(raw, data.calendar.sessions, settings.universe)
    print(report.to_string(index=False))
    print(f"\nSessions: {data.calendar.sessions[0].date()} to "
          f"{data.asof.date()} ({len(data.calendar.sessions)})")
    print(f"Volume available: {data.has_volume}")
    counts = data.suspect["reason"].value_counts().to_dict()
    print(f"Bars that void labels ({len(data.suspect)}; {counts}):")
    print(data.suspect.tail(20).to_string(index=False))
    return 0


def cmd_signals(settings: Settings, args: argparse.Namespace) -> int:
    """Print the Module 1 signals of the latest session.

    Args:
        settings: Run settings.
        args: Parsed arguments (unused).

    Returns:
        0.
    """
    data = pipeline.load_market_data(settings)
    asof = data.asof
    print(f"Market state on {asof.date()}:")
    print(data.market.loc[asof].to_string())
    rotation = data.rotation[data.rotation["date"] == asof]
    print("\nSector rotation:")
    print(rotation.drop(columns="date").to_string(index=False))
    rows = data.panel[(data.panel["date"] == asof)
                      & data.panel["symbol"].isin(settings.universe.stocks)]
    flags = ticker_flags(rows.set_index("symbol"), settings.signals)
    flagged = flags[flags["flag"] != "neutral"].sort_values("flag")
    print("\nTicker flags:")
    print(flagged.to_string())
    return 0


def cmd_evaluate(settings: Settings, args: argparse.Namespace) -> int:
    """Run walk-forward validation and print the tables.

    Args:
        settings: Run settings.
        args: Parsed arguments.

    Returns:
        0.
    """
    data = pipeline.load_market_data(settings)
    horizons = tuple(args.horizons) if args.horizons else None
    models = tuple(args.models) if args.models else None
    tables = pipeline.evaluate(settings, data, horizons, models)
    print("Out-of-sample metrics:")
    print(tables["metrics"].round(4).to_string(index=False))
    print("\nDiebold-Mariano test on daily log loss "
          "(negative statistic = candidate better):")
    print(tables["significance"].round(4).to_string(index=False))
    print(f"\nSaved to {pipeline.results_dir(settings)}")
    return 0


def cmd_backtest(settings: Settings, args: argparse.Namespace) -> int:
    """Backtest the trading rules and print the summary.

    Args:
        settings: Run settings.
        args: Parsed arguments (unused).

    Returns:
        0.
    """
    data = pipeline.load_market_data(settings)
    result = pipeline.backtest(settings, data)
    equity = result.equity
    print(f"Backtest {equity['date'].min().date()} to "
          f"{equity['date'].max().date()} "
          f"({settings.models.primary}, h={settings.trading.horizon}):")
    print(result.summary().round(3).to_string())
    print(f"\nSaved to {pipeline.results_dir(settings)}")
    return 0


def cmd_daily(settings: Settings, args: argparse.Namespace) -> int:
    """Run the agent once and print the newsletter.

    Args:
        settings: Run settings.
        args: Parsed arguments.

    Returns:
        0.
    """
    outcome = pipeline.daily(
        settings, args.state_dir or settings.state_dir, args.today,
        update=not args.no_update, send=args.send)
    print(outcome.report)
    print(f"[{outcome.new_predictions} new predictions, "
          f"{outcome.resolved} resolved, {outcome.sent} messages sent; "
          f"report saved to {outcome.report_path}]")
    return 0


def cmd_scorecard(settings: Settings, args: argparse.Namespace) -> int:
    """Score a calls file and print the scorecard.

    Args:
        settings: Run settings.
        args: Parsed arguments.

    Returns:
        0, or 1 when some called symbols have no prices, the prices
        are stale, or a page is asked for that the run cannot give.
    """
    if args.page and (args.horizon != 63 or args.prices != "rule7"):
        print("--page is for the main run only: --horizon 63 "
              "--prices rule7")
        return 1
    prices_dir = None
    if args.prices == "rule7":
        prices_dir = (args.prices_dir
                      or settings.data_dir / "raw" / "cafef")
        if not (prices_dir / CASH_FILE).exists():
            print(f"No rule-7 prices in {prices_dir}; run "
                  "`market-radar collect-prices <calls.csv>` first, or "
                  "pass --prices arena")
            return 1
    try:
        result = run_scorecard(settings, args.calls, args.horizon,
                               prices_dir)
    except StalePricesError as error:
        print(error)
        return 1
    out_dir = args.out or settings.data_dir / "results" / "scorecard"
    checks = _read_checks(args.checks)
    problems = (_final_problems(result, args.checks, checks)
                if args.final else [])
    paths = save_scorecard(result, out_dir,
                           final=args.final and not problems)
    print(f"Scored up to {result.last_session.date()}, horizon "
          f"{args.horizon} sessions, {result.prices} prices\n")
    print(result.text)
    counts = result.calls["status"].value_counts().to_dict()
    print(f"\nCalls by status: {counts}")
    if result.prices == "rule7":
        unexplained = (int(result.events["unexplained"].sum())
                       if not result.events.empty else 0)
        print(f"Rule-7 prices: {len(result.events)} ex-dates, "
              f"{unexplained} small drops without a listed dividend, "
              f"{result.filled} closes filled from Arena")
        for row in result.unmatched.itertuples(index=False):
            print(f"  Cash dividend without a price drop: {row.symbol} "
                  f"{row.ex_date:%Y-%m-%d} ({row.cash:g} thousand VND); "
                  "check the ex-date")
    print("Saved: " + ", ".join(str(path) for path in paths))
    if problems:
        print("Not final:\n" + "\n".join(f"  - {line}"
                                           for line in problems))
        return 1
    if args.page:
        args.page.parent.mkdir(parents=True, exist_ok=True)
        args.page.write_text(render_page(
            result, args.form_url, args.contact, args.unrated,
            draft=not args.final,
            checked=(passed_checks(checks, result.calls)
                     if checks is not None else None)),
            encoding="utf-8")
        print(f"Page: {args.page}")
    if args.check_sample:
        sample_path = out_dir / f"check_sample_{run_stamp(result)}.csv"
        sample_for_check(result.calls, args.check_sample).to_csv(
            sample_path, index=False)
        print(f"Calls to check by hand: {sample_path}")
    if result.missing:
        fix = ("`market-radar collect-prices <calls.csv>`"
               if result.prices == "rule7"
               else "`market-radar update --symbols ...`")
        print(f"No prices for {len(result.missing)} symbols: "
              f"{', '.join(result.missing)}; run {fix} first")
        return 1
    return 0


def _read_checks(path: Path | None) -> pd.DataFrame | None:
    """Read the filled check sample, or return None without one."""
    if path is None or not path.exists():
        return None
    return pd.read_csv(path, dtype=str, keep_default_na=False)


def _final_problems(
    result: ScorecardResult,
    checks_path: Path | None,
    checks: pd.DataFrame | None,
) -> list[str]:
    """List what keeps a run from giving the final page.

    Args:
        result: Output of ``run_scorecard``.
        checks_path: The path given to ``--checks``, or ``None``.
        checks: The check sample read from it, or ``None``.

    Returns:
        One line per problem; empty when the run can be final.
    """
    problems = []
    if result.missing:
        problems.append(f"no prices for {', '.join(result.missing)}")
    if not result.unmatched.empty:
        problems.append(f"{len(result.unmatched)} cash dividends without "
                        "a price drop")
    if checks_path is None:
        problems.append("--final needs --checks <check_sample.csv>")
    elif checks is None:
        problems.append(f"no check file at {checks_path}")
    else:
        problems += check_problems(checks, result.calls)
    return problems


def cmd_collect_calls(settings: Settings, args: argparse.Namespace) -> int:
    """Collect one broker's calls from Vietstock into a calls CSV.

    Args:
        settings: Run settings.
        args: Parsed arguments.

    Returns:
        0.
    """
    rows = fetch_rows(SOURCE_IDS[args.broker], args.start, args.end)
    calls, unrated = rows_to_calls(rows, args.broker)
    out_dir = args.out or settings.data_dir / "calls"
    out_dir.mkdir(parents=True, exist_ok=True)
    calls_path = out_dir / f"{args.broker}.csv"
    unrated_path = out_dir / f"{args.broker}_unrated.csv"
    calls.to_csv(calls_path, index=False)
    unrated.to_csv(unrated_path, index=False)
    print(f"{args.broker}: {len(rows)} reports, {len(calls)} calls with "
          f"a rating in the title, {len(unrated)} company reports "
          "without one (check their PDFs)")
    print(f"Saved: {calls_path}, {unrated_path}")
    return 0


def cmd_collect_prices(settings: Settings, args: argparse.Namespace) -> int:
    """Download CafeF histories and cash dividends of called symbols.

    Args:
        settings: Run settings.
        args: Parsed arguments.

    Returns:
        0, or 1 when some symbols could not be downloaded.
    """
    out_dir = args.out or settings.data_dir / "raw" / "cafef"
    out_dir.mkdir(parents=True, exist_ok=True)
    symbols = sorted(set(read_calls(args.calls)["symbol"]))
    session = requests.Session()
    failed = []
    for number, symbol in enumerate([BENCHMARK, *symbols], 1):
        path = out_dir / f"{symbol}.parquet"
        if path.exists() and not args.refresh:
            continue
        try:
            history = fetch_history(symbol, args.start, args.end, session)
        except requests.RequestException as error:
            print(f"{symbol}: {error}")
            failed.append(symbol)
            continue
        history.to_parquet(path, index=False)
        print(f"{number}/{len(symbols) + 1} {symbol}: {len(history)} rows")
    cash = fetch_cash_dividends(symbols, args.start, args.end)
    cash.to_csv(out_dir / CASH_FILE, index=False)
    print(f"{len(cash)} cash dividends of {cash['symbol'].nunique()} "
          f"symbols; saved in {out_dir}")
    if failed:
        print(f"Failed: {', '.join(failed)}; run again to retry")
        return 1
    return 0


COMMANDS = {
    "update": cmd_update,
    "check": cmd_check,
    "signals": cmd_signals,
    "evaluate": cmd_evaluate,
    "backtest": cmd_backtest,
    "daily": cmd_daily,
    "scorecard": cmd_scorecard,
    "collect-calls": cmd_collect_calls,
    "collect-prices": cmd_collect_prices,
}


def _symbols(text: str) -> list[str]:
    """Parse a comma-separated list of symbols.

    Args:
        text: E.g. ``vcb,fpt``.

    Returns:
        Upper-case symbols.
    """
    return [item.strip().upper() for item in text.split(",") if item.strip()]


def _symbols_lower(text: str) -> list[str]:
    """Parse a comma-separated list of names.

    Args:
        text: E.g. ``logistic,gbdt``.

    Returns:
        Lower-case names.
    """
    return [item.strip().lower() for item in text.split(",") if item.strip()]


def _ints(text: str) -> list[int]:
    """Parse a comma-separated list of integers.

    Args:
        text: E.g. ``1,5``.

    Returns:
        The integers.
    """
    return [int(item) for item in text.split(",") if item.strip()]


if __name__ == "__main__":
    sys.exit(main())
