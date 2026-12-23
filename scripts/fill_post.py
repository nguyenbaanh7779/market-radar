r"""Write the experiment A post filled from a scorecard summary.

One file per venue, next to the summary, outside git. Run from the
repository root after the final scorecard run:

    .venv/bin/python scripts/fill_post.py \
        data/results/scorecard/scorecard_20261231_h63_rule7.csv \
        --url https://example.org/bang-diem --src voz --src fb
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from market_radar.scorecard.post import fill_post, post_template

POST = Path("docs/product/experiment-a-post.md")


def main() -> None:
    """Fill the post once per ``--src`` tag and write each file."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("summary", type=Path,
                        help="scorecard_<stamp>.csv of the final run")
    parser.add_argument("--url", required=True,
                        help="address of the scorecard page")
    parser.add_argument("--src", action="append", required=True,
                        help="venue tag for ?src=, once per venue")
    parser.add_argument("--post", type=Path, default=POST,
                        help="drafts file holding the post")
    args = parser.parse_args()

    template = post_template(args.post.read_text(encoding="utf-8"))
    summary = pd.read_csv(args.summary)
    stamp = args.summary.stem.removeprefix("scorecard_")
    for src in args.src:
        text = fill_post(template, summary, f"{args.url}?src={src}")
        out = args.summary.parent / f"post_{stamp}_{src}.md"
        out.write_text(text + "\n", encoding="utf-8")
        print(out)


if __name__ == "__main__":
    main()
