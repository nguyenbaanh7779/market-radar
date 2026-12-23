# Scoring broker calls (experiment A)

`market-radar scorecard` scores a file of broker calls by the method fixed on 2026-12-08 in [experiments.md](../product/experiments.md#scoring-method-for-experiment-a). Nothing in the method can be changed after the first call is scored.

## 1. Collect or write the calls file

For brokers whose reports Vietstock lists with the rating in the title (MBS, KBSV, Vietcap, ACBS; see [broker-sources.md](../research/broker-sources.md)):

```bash
market-radar collect-calls MBS                 # 01/2025 to 09/2026 by default
market-radar collect-calls KBSV --start 2025-01-01 --end 2026-09-30
```

It writes `data/calls/<broker>.csv` in the format below and `data/calls/<broker>_unrated.csv`, the company reports without a rating in the title. Open their PDFs before leaving them out: for MBS and KBSV (checked 2026-12-22) all 43 were meeting notes, results updates, quick notes or IPO notes with no rating, two were the same document listed twice and one was a sector report, so 40 company reports are left out; say how many on the page. One request a second, about 15 per broker; `data/` stays out of git. Join the brokers' files into one CSV before scoring.

Otherwise write the file by hand.

One row per report, as CSV (copy [config/calls.example.csv](../../config/calls.example.csv)):

| Column | Required | What to write |
|---|---|---|
| `broker` | yes | The same spelling for every row of one broker |
| `symbol` | yes | Ticker, e.g. `FPT` |
| `rating` | yes | As written in the report: `Buy`, `Khả quan`, `Nắm giữ`, `Underperform`… An unknown rating stops the run: add it to `RATING_GROUPS` in `src/market_radar/scorecard/calls.py`, and to the published table, first |
| `published` | yes | Publication date, `YYYY-MM-DD` |
| `target_price` | no | In thousand VND, like the bars (`160.0` for 160,000 VND) |
| `source_url` | no | Link to the report, so every call can be checked |

Keep the raw file outside git if the source does not allow republishing it (see [vietstock-letter.md](../research/vietstock-letter.md)), e.g. in `~/market-radar-data/calls/`.

## 2. Update the prices

Two price sources are needed. Arena's bars give the calendar and the price limits; CafeF's history gives the raw closes that rule 7 wants (Arena's bars are adjusted for cash dividends too, see section 5):

```bash
market-radar update --symbols VNINDEX,FPT,HPG,...   # symbols outside the universe too
market-radar collect-prices data/calls/MBS_KBSV.csv  # raw closes and cash dividends
```

`collect-prices` saves one `data/raw/cafef/<symbol>.parquet` per symbol (VN-Index included) and `cash_dividends.csv` from Vietstock's event calendar. CafeF serves 30 rows a request, so expect one to two minutes a symbol; a symbol already saved is skipped (`--refresh` downloads it again), so an interrupted run can be started again. The scorecard lists the symbols without prices and exits with code 1 until they are fetched. It also stops when a CafeF history ends before the symbol's stored bars: after a new `update`, run `collect-prices ... --refresh`. With `collect-prices --out`, pass the same folder to `scorecard --prices-dir`.

## 3. Score

```bash
market-radar scorecard ~/market-radar-data/calls/calls.csv            # 63 sessions
market-radar scorecard ~/market-radar-data/calls/calls.csv --horizon 21   # secondary: 1 month
market-radar scorecard ~/market-radar-data/calls/calls.csv --horizon 126  # secondary: 6 months
```

It prints one block per broker and rating group and saves to `data/results/scorecard/` (or `--out`) `calls_scored_<stamp>.csv` (one row per kept call), `scorecard_<stamp>.csv` and `scorecard_<stamp>.txt`, where the stamp is the scoring date, the horizon and the prices (`20261231_h63_rule7`), so the secondary runs do not overwrite the main one. `metadata/<stamp>.json` records how the run was made: horizon, rule-6 window, prices, costs, the calls file and its SHA-256, the span of CafeF last dates, closes filled, cash dividends without a drop, the git commit, and whether the run passed `--final`. `--prices arena` scores on Arena's bars instead, only to compare. The table of variants in [scorecard-checks.md](../research/scorecard-checks.md#4-robustness-buy-calls) is made by `scripts/scorecard_robustness.py data/calls/MBS_KBSV.csv`.

To draw the calls to check by hand, add `--check-sample 50`: it writes `check_sample_<stamp>.csv`, drawn with a fixed seed over brokers and rating groups (pending calls left out). For each row, open `source_url` and fill `rating_ok`, `target_ok` and `date_ok` against the PDF, and `prices_ok` against a price board (`entry_close` and `exit_close` are board prices, in thousand VND, on the `entry` and `exit` sessions), with `yes` or `no` and a `note` when it is no. Where a check fails, fix the calls file and score again; keep the filled sample, it is what `--final` reads.

To build the public page as well (one self-contained HTML file, Vietnamese, with the scorecard, the method, the rating table, the limits and every call linked to its report):

```bash
market-radar scorecard data/calls/MBS_KBSV.csv --page site/index.html \
    --form-url "https://forms.gle/...?src=page" --contact "email@..." \
    --unrated 40            # company reports without a rating, from *_unrated.csv
```

The page is made only by the main run (63 sessions, rule-7 prices). It carries a "Bản nháp" banner until `--final --checks <check_sample.csv>` is given. `--final` refuses, and lists why, unless the filled sample has at least 50 calls of this run with `yes` in all four `*_ok` columns, every listed cash dividend matches a price drop and every called symbol has prices. With `--checks` the page says how many calls passed all four checks (duplicate rows count once; dates must stay `YYYY-MM-DD` if the file is saved from a spreadsheet); without it, that no call is checked yet. The sample is passed by path, not found by name, because the final run may be scored on a later date than the draw.

To fill the post of [experiment-a-post.md](../product/experiment-a-post.md) from the final run, one file per venue:

```bash
.venv/bin/python scripts/fill_post.py data/results/scorecard/scorecard_<stamp>.csv \
    --url "https://..." --src voz --src fb
```

It writes `post_<stamp>_<src>.md` next to the summary, with the brokers in alphabetical order, the period of their BUY calls and `src=<src>` added to the link. The first line of each venue is still yours to change, so a file already written is kept unless you pass `--force`. It writes nothing, and says why, when:

- `metadata/<stamp>.json` next to the summary is missing, or says another horizon than 63 sessions, other prices than rule 7, or a run that did not pass `--final`;
- there are not exactly two brokers, one has fewer than 30 scored calls, or a figure is empty;
- the draft's placeholders or table rows are not the expected ones.

To preview the text before the final run, add `--draft`: it only skips the `--final` condition and writes `post_draft_<stamp>_<src>.md`. To try it on a copy, copy the metadata file along with the summary.

## 4. What the tool does

- **Repeats** (rule 6): the same broker giving the same group on the same symbol within 63 sessions of its last kept call is folded into it (`repeats` counts them); a changed group is a new call. "The same rating" of rule 6 is read as the same group, and the 63 sessions do not follow `--horizon`.
- **Entry and exit** (rules 3 and 4): entry at the close of the first session after the publication date; exit `horizon` sessions later. A call without a full horizon is `pending`; a call whose symbol has no close on those days is `no_data`.
- **Right or wrong** (rule 5): a positive call is right when its return **after** buy fee, sell fee and tax beats VN-Index; a negative call is right when the stock's return before costs (no trade is made) trails VN-Index; neutral calls are counted, not scored.
- **Base rate**: for each scored positive call, every stock the broker covers is checked over the same window, after the same costs; the share that beat VN-Index is shown next to the hit rate.
- **Minimum sample**: below 30 scored calls a row says "Not enough data" and shows no rate; every rate has a 95 % Wilson interval.
- **Flags, not rules**: `limit_at_entry` marks entries whose close moved within 0.5 point of the price limit from the reference price (a ceiling may not have been buyable); `target_reached` says whether a close reached the target within 252 sessions, for calls that old, with the target on the board of the publication day. Neither changes the score, because the fixed method has no rule for them.

## 5. Limits to keep in mind

- Prices (rule 7): Arena's bars are adjusted for cash dividends as well as share events (on most symbols they match CafeF's adjusted price), while VN-Index is a price index; that would favour the stocks. The tool therefore starts from CafeF's raw closes and applies share events only (bonus shares, stock dividends, rights issues, splits). On HOSE and HNX each drop is the reference price over the last close; on UPCoM it is read from the adjusted prices. The cash dividend Vietstock lists for the ex-date is taken out of the drop, and only the rest is applied. Targets are scaled by the factor of their publication day, VN-Index stays on Arena's bars, and sessions missing inside a CafeF history are filled from Arena (never past its last day, where Arena's closes would bring the cash dividends back). A listed cash dividend with no price drop on its ex-date (and too large to hide in the rounding of the price) is printed (`Cash dividend without a price drop`): the calendar is probably a session off and the drop was read as a share event, so fix the date in `cash_dividends.csv`. A small drop with no listed dividend is kept as a share event and flagged (`unexplained`); look it up in the event calendar (the two found so far, BWE and HHV, are rights issues). The checks behind this are in [scorecard-checks.md](../research/scorecard-checks.md).
- Bars on this machine end where the last `update` stopped: the scoring date is the last VN-Index session, printed at the top of every run.
