"""Score the calls under the variants of the robustness check.

The table is section 4 of ``docs/research/scorecard-checks.md``: BUY
calls at 21, 63 and 126 sessions, on rule-7 and on Arena prices, and
at 63 sessions without entries near the price limit. Run from the
repository root after ``market-radar update`` and ``collect-prices``:

    .venv/bin/python scripts/scorecard_robustness.py data/calls/MBS_KBSV.csv
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from market_radar.config import load_settings
from market_radar.scorecard.run import ScorecardResult, run_scorecard
from market_radar.scorecard.score import summarize

HORIZONS = (21, 63, 126)
MAIN_HORIZON = 63


def positive_rows(label: str, summary: pd.DataFrame) -> list[dict]:
    """Return one table row per broker for the positive calls.

    Args:
        label: Name of the variant.
        summary: Output of ``summarize``.

    Returns:
        Rows with the variant, n, hits, rate, interval, base rate,
        median excess return and targets reached.
    """
    rows = []
    for row in summary[summary["group"] == "positive"].itertuples():
        rows.append({"variant": label, "broker": row.broker,
                     "n": row.scored, "hits": row.hits,
                     "rate": row.hit_rate, "low": row.ci_low,
                     "high": row.ci_high, "base": row.base_rate,
                     "median_excess": row.excess_median,
                     "targets_reached": row.targets_reached})
    return rows


def without_limit_entries(result: ScorecardResult) -> pd.DataFrame:
    """Summarise the run again without entries near the price limit.

    Args:
        result: A 63-session run.

    Returns:
        The summary of the calls whose entry was not flagged, against
        the base rate of the full run.
    """
    base = result.summary[["broker", "base_pairs", "base_rate"]]
    base = base.dropna().drop_duplicates("broker")
    kept = result.calls[~result.calls["limit_at_entry"]]
    return summarize(kept, base)


def main() -> None:
    """Run every variant and save the table and the main calls."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("calls", type=Path, help="calls CSV")
    parser.add_argument("--prices-dir", type=Path,
                        help="CafeF folder (default: <data>/raw/cafef)")
    parser.add_argument("--out", type=Path,
                        help="output folder (default: "
                             "<data>/results/scorecard)")
    args = parser.parse_args()
    settings = load_settings()
    prices_dir = args.prices_dir or settings.data_dir / "raw" / "cafef"
    out_dir = args.out or settings.data_dir / "results" / "scorecard"
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for prices, folder in (("arena", None), ("rule7", prices_dir)):
        for horizon in HORIZONS:
            result = run_scorecard(settings, args.calls, horizon, folder)
            rows += positive_rows(f"{prices} h{horizon}", result.summary)
            if horizon != MAIN_HORIZON:
                continue
            rows += positive_rows(f"{prices} h63 no limit entries",
                                  without_limit_entries(result))
            result.calls.to_csv(out_dir / f"{prices}_calls_h63.csv",
                                index=False)
            if prices == "rule7":
                result.events.to_csv(out_dir / "rule7_events.csv",
                                     index=False)
    table = pd.DataFrame(rows)
    table.to_csv(out_dir / "robustness.csv", index=False)
    pd.set_option("display.width", 200)
    print(table.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
