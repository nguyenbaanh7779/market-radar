# TODO

Work plan for market-radar, following the
[product process and timeline](docs/product/process.md), the
[product brief](docs/product/README.md) and the
[forecasting and data design](docs/strategy/README.md). One branch per
item, from the latest `main`.

**One product timeline, MVP first** (decided 2026-12-17): the core is the
public broker recommendation scorecard; the review of one's own results
(B), simulated orders and sign-in are parked. The thesis is not on this
timeline: it is written later from the product, so every phase also
delivers a data-science result that can become a thesis chapter. A change
is done when it is tested, documented, in the changelog, running, and its
evaluation numbers are written down.

Phases (rescheduled 2026-12-21, see [process.md](docs/product/process.md#timeline)):
**0** validate (to 2027-01-11) · **1** MVP v1 (01-11 → 03-07, build to
02-05, Tết 02-06 → 02-21, launch 02-22) · **2** depth (03-08 → 04-18) ·
**3** forecast and news (05-03 → 06-13). About 24 hours a week: evenings
of Mon, Thu, Fri, Sat and Sundays; nothing on Tue and Wed.
A phase starts only after the gate of the one before. A new feature must
pass one of the [three doors](docs/product/README.md#the-feature-rule-three-doors);
otherwise it goes to Parked.

## Format

Based on [GFM task lists][gfm], [Conventional Commits][cc] branch
prefixes and a Definition of Done:

```markdown
- [ ] **`feat/short-name`** (you, W6) — what it delivers
  - Short phrase, no full stop; one level of nesting at most
  - Done when: a condition anyone can check
```

- `you` only when you do it yourself; a condition replaces the week when
  the start depends on someone else
- Items ordered by week, then dependency; one blank line between them
- When finished, tick it and move it to Done with its PR number
- W1 = 2026-11-02, so W6 = 7/12, W7 = 14/12, W8 = 21/12, W9 = 28/12,
  W10 = 4/1, W11 = 11/1, W12 = 18/1, W13 = 25/1

[gfm]: https://github.github.com/gfm/#task-list-items-extension-
[cc]: https://www.conventionalcommits.org

## Phase 0 — Validate (to 2027-01-11)

- [ ] **Experiment A** (you, post Sun 03/01) — the hand-made MVP
  - Calls collected (22/12). After the session of Thu 31/12: update the prices, then score again; Fri 01/01, Sat 02/01: check and score; Sun 03/01: page, form, post
  - Read the terms and `robots.txt` of the sources first; send the Vietstock letter (`docs/research/vietstock-letter.md`, drafted 22/12)
  - Tools (22/12, reviewed 23/12, merged in #12): `market-radar collect-calls <broker>` (Vietstock rows), `collect-prices` (CafeF closes, cash dividends), `market-radar scorecard <calls.csv> --page ... --final --checks <check_sample.csv>` (scores and the HTML page); guide in `docs/guide/scorecard.md`. On 02/01, `scripts/fill_post.py` fills the post from the final summary, one file per venue. Bars of the 97 called symbols updated to 21/12. Draft run, MBS and KBSV, not checked by hand, on raw closes without cash dividends (rule 7; Arena's bars take them out, fixed 22/12): 23 % and 28 % of BUY calls beat VN-Index over 3 months, against 27 % and 29 % for the stocks they cover; checks in `docs/research/scorecard-checks.md`
  - Left: the 50 hand checks (`data/results/scorecard/check_sample_20261221.csv`, drawn 22/12; also compare the date on Vietstock with the date in the PDF), the form, where to post. The 43 reports without a rating in the title were read: none gives a rating, 40 distinct company reports are left out
  - Brokers confirmed 22/12: MBS and KBSV (Vietcap the reserve, see `docs/product/experiments.md`)
  - Tell the brokers first (`docs/research/broker-letters.md`): Mon 28/12, email 1 to MBS and KBSV (answers by Sat 02/01) with their list of calls, no scores; Sun 03/01, email 2 with the page and their own score
  - If Vietstock has not answered by 02/01: post on 03/01 anyway; link to the broker's own page where possible (check in a browser whether KBSV's report pages link to the PDFs; a plain fetch shows no link); say on the page that the list of calls comes from Vietstock; no bulk news collection until Vietstock answers
  - Still yours: choose where to post
  - Before 03/01: pass the page's `?src=` on to the form (today the form link is fixed, so sign-ups cannot be counted per venue), and check that each venue shows Markdown tables
  - Two brokers with at least 30 scored calls each, 50 checked by hand
    (the first gold set for extraction), scored in a notebook by the
    method in `docs/product/experiments.md`
  - Base rate after the same costs as the calls; a confidence interval
    on every rate
  - A static page and a form: subscribe, ask for a lookup, join the B
    waiting list (no review promised); lookups answered by hand
  - One factual post with the table in the post itself and `?src=` links
  - Done when: 7 days of funnel counts (clicks, subscribers, lookups,
    waiting-list ticks) are in `docs/product/experiments.md`

- [ ] **Three investor talks** (you, before the gate) — the
  [guide](docs/product/interviews.md), past behaviour only
  - Done when: anonymised notes are in `docs/product/interviews.md`

- [ ] **News and market exploration** (you; yields to experiment A) —
  feeds phase 3 and the supervisor's topic
  - Read Tetlock 2007, Heston & Sinha, Công Thương 2026 and write their entries in `docs/research/literature.md`; the reading order there also puts the look-ahead papers (Glasserman & Lin, He et al., Gao, Jiang, Yan) before LLM labelling
  - Data check: CafeF done 18/12, Vietstock and HOSE done 21/12. Open: ask Vietstock before a bulk crawl; read HOSE terms in a browser; find disclosure times for 2019–2024 (HOSE has 2025 on)
  - Small pilot during A's count (04/01 → 10/01): 5 VN30 stocks, news
    mapped to sessions, abnormal return over VN-Index from −1 to +5
    sessions, descriptive only; skipped if collection is blocked
  - Done when: `docs/research/news-data-check.md` answers whether the data
    exist, what the pilot shows, and whether news should move earlier
    than phase 3

- [ ] **Report of 24/12** (you, draft Mon 21/12, send Thu 24/12) —
  `docs/report/20261224.md`
  - Thesis core, the new timeline, experiment A not yet posted, the news
    exploration, the correction of the 10/12 report
  - Questions for the supervisor: news source, level, horizon;
    recommendations as the first event type
  - Done when: the report is sent

- [ ] **Gate 0** (you, Mon 2027-01-11, after 7 full days of counting)
  - The rule "no later than 2026-12-27" is broken: write why in the
    results; the thresholds do not change
  - Apply the rule in `docs/product/process.md`; set the numbers for
    gate 1 and for reopening B from the experiment's results
  - Done when: the decision and its reasons are in the experiments file

## Phase 1 — MVP v1 (2027-01-11 to 03-07, launch 02-22)

- [ ] **`feat/recommendation-data`** (01-11 → 01-24) — calls of 2–4
  brokers for 2024–2026
  - Vietstock's terms read first; rules on report titles, an LLM on the
    PDFs for what titles lack
  - About 100 calls checked by hand; precision and recall per field
  - Raw reports, extracted calls and labels versioned outside git
  - Done when: the dataset and its precision and recall are documented

- [ ] **`docs/ssi-check`** (01-11 → 01-24, before `feat/source-ruler`) — can SSI FastConnect serve the scorecard?
  - Read the FastConnect terms, and ask SSI before any SSI-derived figure goes on the public page
  - Call the API once for closes not adjusted for corporate actions; if it has them, it may replace CafeF for rule 7 from phase 1, after a comparison on the calls of experiment A
  - Not for experiment A: rule 7 was fixed on 2026-12-08, and CafeF's raw closes were noted as its prices on 2026-12-22
  - Done when: the terms and the raw-close answer are in docs/strategy Section 5

- [ ] **`chore/hnx-transfer`** (01-11; config in #9) — all 299 listed HNX stocks move to HOSE on 2026-12-28 (last HNX session 2026-12-23, halted 12-24 and 12-25)
  - [x] Move SHS, MBS, PVS and IDC to HOSE in `config/universe.yaml`, with `{exchange: HNX, until: "2026-12-23"}` in their `exchange_history`
  - [x] The first session is ±7 %, not the ±20 % of `first_session_limit_pct`: a per-transfer override
  - [x] Record the transfer in `docs/architecture/data_dictionary.md` §1.1
  - HNX-Index and HNX30 stop; the stocks join VN-Index from 12-28
  - [ ] After the price update of experiment A (session of 31/12; prices stay at 21/12 until then): `market-radar check`, and look at SHS, MBS, PVS and IDC (no flagged move that is real; copies on 24 and 25/12 if Arena fills the halt)
  - Done when: `market-radar check` flags no legitimate move of these stocks after the transfer

- [ ] **`feat/source-ruler`** (01-25 → 02-05) — the ruler for source
  ledgers
  - Call → entry at the next close → excess return over VN-Index at 1, 3
    and 6 months after costs; base rate of the stocks the broker covers
  - Bootstrap confidence intervals clustered by month; no rank below 30
    calls
  - Done when: scores match the notebook of phase 0, with tests

- [ ] **`feat/scorecard-site`** (01-25 → 02-05) — the public website
  - Static pages from Jinja templates: scorecard, broker, stock, method;
    base rate marked on each bar; a way for a broker to reply
  - GitHub Pages, rebuilt weekly by the Mac's launchd job; analytics with
    campaign links
  - Done when: the site rebuilds from the latest data without manual steps

- [ ] **Launch** (you, Mon 02-22, after Tết) — "Top picks 2026 of the
  brokers: how many beat VN-Index?"
  - Its 12-month method published before scoring
  - Weekly email: the week's new calls, each with its broker's record
  - Done when: two weeks of usage numbers are recorded

- [ ] **Weekly product review** (you, every Friday from launch) — one
  change per week, chosen from evidence
  - Note it in `docs/product/log.md`
  - Done when: it has run for four weeks in a row

## Phase 2 — Depth (2027-03-08 to 04-18, after gate 1)

- [ ] **`feat/event-study`** — abnormal returns from 5 sessions before to
  1, 5, 20 and 63 after a call
  - T+2, price limits, pre-publication drift; by rating change and broker
  - Done when: the results are documented and the broker and stock pages
    show the price reaction

- [ ] **`feat/fair-ranking`** — shrink small-sample hit rates
  (beta-binomial) and test whether scores persist year to year
  - Done when: the scorecard ranks only where differences are real

- [ ] **`feat/call-model`** — model v1 of each call's excess return over
  VN-Index, the thesis's main result
  - Nested steps: price features only → + call features (the broker's
    shrunk record, upside to target, rating change, momentum, size,
    sector) → + features from the report text
  - The forecaster's walk-forward with purge and embargo, DM tests between
    the steps; company names hidden when an LLM is used; internal until a
    legal check
  - Done when: out-of-sample results of every step are documented, good
    or bad

- [ ] **`chore/news-crawl`** (background) — press news metadata from the
  CafeF sitemaps, 2019–2026, one request per second
  - Metadata, links and times only; text kept for research, never
    published
  - Done when: the crawl is complete and its counts per month are recorded

- [ ] **`feat/ssi-data`** (background, after `docs/ssi-check`) — volume and foreign trading from SSI, next to Arena and not in its place
  - Rebase `feat/ssi-source` (02/12: direct API v3 calls, no vnstock); besides `sources.py` and its tests it needs `config.py`, `config/settings.yaml`, `--source ssi` in `cli.py` and `.env.example`; expect a conflict in `docs/strategy/README.md`
  - Compare its adjustment with Arena's where they disagree (FPT and BVH 0 %, ACB, HPG, VNM about 70 % of sessions within 0.1 %); Arena stays the price reference until then
  - Store daily volume (a liquidity flag on the scorecard) and foreign trading since 2019-10-21 (a feature for the call model) in their own tables
  - Done when: the comparison is in docs/strategy Section 5, and both tables update with the daily job

## Phase 3 — Forecast and news (2027-05-03 to 06-13, after gate 2)

- [ ] **`feat/news-link`** — press news and HOSE disclosures linked to
  tickers and mapped to sessions ([research directions](docs/research/directions.md))
  - Done when: news is context on stock pages and the last step of the
    call model, with a monthly news index against sectors and VN-Index

- [ ] **`feat/targets-consensus`** — accuracy and optimism of target
  prices; consensus and herding per stock
  - Done when: stock pages show the consensus and the results are
    documented

## Running in the background

- [ ] **`chore/run-alert`** — a message to you when the daily job fails
  or is late
  - Done when: a failed test run sends the alert

- [ ] **Ask Arena about cloud access** (you, optional) — can
  `/eod/market-bars` be used from GitHub Actions?
  - Done when: the `daily` workflow is enabled again, or the Mac stays the
    runner with Arena's answer recorded in docs/strategy

## Parked (2026-12-17)

Revisit only when the reopening condition in
[process.md](docs/product/process.md#parked-and-when-they-reopen) is met.
Full descriptions are in git history.

- B, the review of one's own results: `feat/ledger` (real ledgers and
  broker import), `chore/personal-data`, `feat/ledger-upload`, experiment
  B — reopens when the waiting list passes the number set at gate 0
- `feat/paper-ledger`, `feat/ledger-report`, alerts on your own rules,
  simulated orders, portfolio page, Google sign-in — only once B reopens
- `docs/backtest-engines` — only if the ruler grows beyond source ledgers
- `feat/forward-analysis` — the forecaster keeps running privately
- `feat/holdout-split`, `feat/forecaster-v1`, `feat/explain-ablation`,
  `feat/paper-trading-v1`, `chore/universe-history`, `feat/arena`,
  `feat/signals-v1`, `chore/reliability`, `feat/multi-user-bot`,
  `feat/dashboard`, `feat/email-delivery` (parked 2026-12-06)
- Thesis report and slides — written later from the product, not on this
  timeline

## Done

- [x] **`feat/walking-skeleton`** (W3, #1) — runnable end-to-end agent
  - Data layer (Arena, optional vnstock v6), Module 1 signals, Module 2
    forecaster with walk-forward evaluation and DM test, Module 3 paper
    trading and backtest
  - Daily pipeline with newsletter and Telegram, CI, design docs

- [x] **Start the forward test on the Mac** (W3, #3) — running daily since
  2026-11-18
  - launchd job from `~/market-radar-runner`

- [x] **`feat/data-understanding`** (W4, #6) — notebook
  `01_data_understanding`
  - Price limits follow the exchange of the day (14 transfers, checked
    against the press)
  - Copied bars void labels; highs and lows beyond the limit are reported
  - Arena's adjustment is partial; PNJ's July 2026 fall is genuine
  - θ stays at 0.2%; the sample stays from 2023 (2020 better but p ≈ 0.1)
  - VN30 verified (BVH → VPL)
  - Arena vs vnstock not compared yet (no broker key)

- [x] **`docs/product-brief`** (W7, #7) — the product docs and this timeline
