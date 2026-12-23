r"""Write the experiment A post filled from the final scorecard run.

One file per venue, next to the summary, outside git. Run from the
repository root after the run with ``--final --checks``:

    .venv/bin/python scripts/fill_post.py \
        data/results/scorecard/scorecard_20261231_h63_rule7.csv \
        --url https://example.org/bang-diem --src voz --src fb

``--draft`` previews a run that is not final, as ``post_draft_...``.
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from pathlib import Path

import pandas as pd

from market_radar.scorecard.post import (
    check_run,
    fill_post,
    post_template,
    tag_link,
)

POST = Path("docs/product/experiment-a-post.md")


def build_parser() -> argparse.ArgumentParser:
    """Return the parser of the command line."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("summary", type=Path,
                        help="scorecard_<stamp>.csv of the final run")
    parser.add_argument("--url", required=True,
                        help="address of the scorecard page")
    parser.add_argument("--src", action="append", required=True,
                        help="venue tag for ?src=, once per venue")
    parser.add_argument("--post", type=Path, default=POST,
                        help="drafts file holding the post")
    parser.add_argument("--draft", action="store_true",
                        help="preview a run that is not final")
    parser.add_argument("--force", action="store_true",
                        help="overwrite posts already written")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Fill the post once per ``--src`` tag and write each file.

    Args:
        argv: Arguments; the command line when ``None``.

    Returns:
        0, or 1 when nothing was written because a check failed.
    """
    args = build_parser().parse_args(argv)
    try:
        stamp = check_run(args.summary, args.draft)
        template = post_template(args.post.read_text(encoding="utf-8"))
        summary = pd.read_csv(args.summary)
        prefix = "post_draft" if args.draft else "post"
        posts = {
            args.summary.parent / f"{prefix}_{stamp}_{src}.md":
            fill_post(template, summary, tag_link(args.url, src))
            for src in args.src}
        existing = [str(path) for path in posts if path.exists()]
        if existing and not args.force:
            raise ValueError(f"already written: {', '.join(existing)}; "
                             "pass --force to overwrite")
    except ValueError as error:
        print(f"No post written: {error}")
        return 1
    for path, text in posts.items():
        path.write_text(text + "\n", encoding="utf-8")
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
