"""Checks on scored calls before the scorecard is published.

A random sample of calls is checked by hand against the broker's PDF
and a price board; the sample is drawn with a fixed seed so it can be
drawn again.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

CHECK_SEED = 20261222
CHECK_CALLS = 50
CHECK_COLUMNS = ["rating_ok", "target_ok", "date_ok", "prices_ok",
                 "note"]
OK_COLUMNS = CHECK_COLUMNS[:-1]
_KEY = ["broker", "symbol", "published"]
_SHOWN = ["broker", "symbol", "published", "rating", "target_price",
          "source_url", "status", "entry", "entry_close", "exit",
          "exit_close"]


def sample_for_check(
    scored: pd.DataFrame, n: int = CHECK_CALLS, seed: int = CHECK_SEED
) -> pd.DataFrame:
    """Draw calls to check by hand, spread over brokers and groups.

    Pending calls are left out. Each broker and rating group gets a
    share of ``n`` in proportion to its size (largest remainder), and
    at least one call when it has any.

    Args:
        scored: Output of ``score_calls``.
        n: Calls to draw.
        seed: Random seed.

    Returns:
        The drawn calls, sorted by broker and date, with empty check
        columns to fill in.

    Raises:
        ValueError: ``n`` is larger than the calls that can be drawn.
    """
    pool = scored[scored["status"] != "pending"]
    if n > len(pool):
        raise ValueError(f"Asked for {n} calls, only {len(pool)} done")
    sizes = pool.groupby(["broker", "group"]).size()
    quotas = _allocate(sizes, n)
    rng = np.random.default_rng(seed)
    drawn = []
    for key, rows in pool.groupby(["broker", "group"]):
        picks = rng.choice(len(rows), size=quotas[key], replace=False)
        drawn.append(rows.iloc[np.sort(picks)])
    sample = pd.concat(drawn).sort_values(["broker", "published"])
    sample = sample[_SHOWN].reset_index(drop=True)
    for column in ("entry_close", "exit_close"):
        sample[column] = pd.to_numeric(sample[column]).round(2)
    for column in CHECK_COLUMNS:
        sample[column] = ""
    return sample


def _allocate(sizes: pd.Series, n: int) -> pd.Series:
    """Split ``n`` over strata by size, at least one each."""
    quotas = pd.Series(1, index=sizes.index)
    left = n - len(sizes)
    if left < 0:
        raise ValueError(f"{n} calls cannot cover {len(sizes)} groups")
    share = (sizes - 1) / (sizes - 1).sum() * left
    quotas += np.floor(share).astype(int)
    remainder = (share - np.floor(share)).sort_values(ascending=False)
    for key in remainder.index[:n - int(quotas.sum())]:
        quotas[key] += 1
    return quotas.clip(upper=sizes)


def check_problems(
    checks: pd.DataFrame, calls: pd.DataFrame, n: int = CHECK_CALLS
) -> list[str]:
    """List what keeps the hand checks from passing.

    The checks pass when at least ``n`` rows are calls of this run and
    every one of them has ``yes`` in all four ``*_ok`` columns.

    Args:
        checks: The filled sample (see :func:`sample_for_check`).
        calls: The scored calls of the run.
        n: Rows needed.

    Returns:
        One line per problem; empty when the checks pass.
    """
    missing = [column for column in [*_KEY, *OK_COLUMNS]
               if column not in checks]
    if missing:
        return [f"check file lacks {', '.join(missing)}"]
    rows = checks.copy()
    rows["published"] = pd.to_datetime(rows["published"])
    known = rows.merge(calls[_KEY].drop_duplicates(), on=_KEY,
                       how="inner")
    problems = []
    if len(known) < n:
        problems.append(f"{len(known)} checked calls of this run, "
                        f"{n} needed")
    answers = known[OK_COLUMNS].astype(str).apply(
        lambda column: column.str.strip().str.lower())
    for index in known.index[~(answers == "yes").all(axis=1)]:
        row = known.loc[index]
        failed = [column for column in OK_COLUMNS
                  if answers.at[index, column] != "yes"]
        problems.append(f"{row['broker']} {row['symbol']} "
                        f"{row['published']:%Y-%m-%d}: "
                        f"{', '.join(failed)} not yes")
    return problems
