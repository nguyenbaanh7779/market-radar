# Product process and timeline

How market-radar goes from investors' needs to a product people use.
Decided on 2026-12-17: **one product timeline, built MVP-style.** The
thesis is not on this timeline; it is written later from the product.
It is still a necessary condition, so every phase delivers a product
feature **and** a data-science result that can become a thesis chapter.

The method follows the **Double Diamond** (discover → define → develop →
deliver) and, once users are in, the **Lean Startup** loop (build →
measure → learn). Work runs in *Shape Up* cycles of 5–6 weeks with a
cool-down between them. Each phase ends with a **gate**: a written output
and a check. The next phase starts only when the gate is passed, or the
reason for skipping it is written down.

## The MVP

The core is the **broker recommendation scorecard** (input A of the
[brief](README.md)): a public website that shows how often each broker's
BUY calls beat VN-Index, against picking at random among the stocks that
broker covers, with a link to every original report. No sign-in, no
personal data, no server.

The review of one's own results (B), simulated orders, the portfolio page
and Google sign-in are parked (see [Parked](#parked-and-when-they-reopen)).

## Timeline

| Phase | Dates | Product | Data science | Gate |
|---|---|---|---|---|
| **0. Validate** | 2026-12-17 → 2027-01-11 | Static page, form and one post ([experiment A](experiments.md)) | Scoring method fixed before scoring; 50 calls checked by hand (the first gold set) | Thresholds in experiments.md: ≥ 30 subscribers and ≥ 10 lookups in 7 days |
| **1. MVP v1** | 01-11 → 03-07: build to 02-05, launch 02-22 | Scorecard of 2–4 brokers, broker, stock and method pages, weekly email | Collection pipeline; LLM extraction from PDF reports with precision and recall; confidence intervals | Numbers set at gate 0 from the experiment's results |
| *Tết* | 02-06 → 02-21 | No work planned | | |
| **2. Depth** | 03-08 → 04-18 | Price reaction after a call; fair ranking | Event study; empirical Bayes shrinkage; **call-level model v1** (price only → + call features → + report text); press news collected in the background; persistence of scores if time allows | Users use the new pages (clicks, weekly return) |
| *Cool-down* | 04-19 → 05-02 | Fixes, technical debt | | |
| **3. Forecast and news** | 05-03 → 06-13 | Consensus per stock; news and price on stock pages; the model internal first, public only as descriptive base rates after a legal check | News linked to tickers and sessions; news features added to the same model; monthly news index against sectors and VN-Index; target-price accuracy and herding | Out-of-sample results written down against the baselines, good or bad |

Dates after phase 1 are a plan: each phase starts only after its gate.

**Rescheduled on 2026-12-21.** Experiment A was not posted by 12-19 and
no call was scored, so the plan is sized to the time actually available:
about 24 hours a week (evenings of Monday, Thursday, Friday and Saturday,
and Sundays; none on Tuesday and Wednesday), and no work on 12-25 → 12-27.
The launch moves after Tết, so its two weeks of measurement do not fall
in the holiday, and the 2026 top picks have their full 12 months by then.

## Phase details

**0. Validate (to 2027-01-11).** The experiment A page is the hand-made
MVP.

| Days | Work |
|---|---|
| Mon 12-21, Thu 12-24 | The 24/12 report; Vietstock's terms; choose the two brokers |
| 12-25 → 12-27 | No work (travel) |
| Mon 12-28, Thu 12-31 | Collect the calls of two brokers |
| Fri 01-01, Sat 01-02 | Check 50 calls by hand; score them in the notebook |
| **Sun 01-03** | The page and the form; **post** |
| 01-04 → 01-10 | Count for 7 days; answer lookups by hand; the small news pilot |
| **Mon 01-11** | Gate 0 |

- The post was due by 2026-12-19 for a gate no later than 12-27; that rule
  is broken, and the reason is written in the results. The thresholds do
  not change
- Two brokers with at least 30 scored calls each, scored in a notebook by
  the [method](experiments.md#scoring-method-for-experiment-a), with the
  base rate after the same costs as the calls and a confidence interval
  on every rate
- The form: subscribe, ask for a stock lookup, and tick "tell me when I
  can review my own results" (a waiting list for B; no review is promised)
- Count a funnel, not only totals: clicks on `?src=` links → subscribers →
  lookups → waiting-list ticks
- Three talks with investors using the [interview guide](interviews.md)
- **Gate:** pass → phase 1. Missed because few people saw the post → one
  more post on another channel and the gate moves 7 days, once. Missed
  with enough reach → stop A, interview, and reconsider B from the
  waiting list and the talks

**1. MVP v1 (2027-01-11 to 03-07).**

| Weeks | Work |
|---|---|
| 01-11 → 01-24 | HNX → HOSE transfer in the universe. Collect 2024–2026 reports of 2–4 brokers, starting from experiment A's data: rules on titles, an LLM on the PDFs. Extend the hand-checked set to ~100 calls and measure precision and recall. Read SSI's terms and check whether its API has raw closes |
| 01-25 → 02-05 | The ruler as code for source ledgers (call → scored result); bootstrap confidence intervals clustered by month. Static site from Jinja templates on GitHub Pages, rebuilt weekly by the Mac's launchd job |
| *02-06 → 02-21* | *Tết: no work planned* |
| **02-22** | **Launch.** Opening piece: "Top picks 2026 of the brokers: how many beat VN-Index?", with their full 12 months; its method is published before scoring |
| 02-22 → 03-07 | Measure for two weeks; fix what users stumble on. The weekly email lists the week's new calls, each with its broker's record. More brokers after launch |

Not in the MVP: sign-in, uploads, simulated orders, portfolio, database,
web framework.

**2. Depth (2027-03-08 to 04-18).** Make the scores trustworthy and
start the forecast on the data phase 1 collected:

- Abnormal returns from 5 sessions before to 1, 5, 20 and 63 after a
  call, with T+2, price limits and pre-publication drift; they choose the
  horizons and features of the model
- Shrink small-sample hit rates (beta-binomial) and rank only where
  differences are real; test whether a broker's score persists from one
  year to the next
- **Call-level model v1:** each call's excess return over VN-Index, in
  nested steps: price features only → + call features (the broker's
  shrunk record, upside to target, rating change or reiteration,
  momentum, size, sector) → + features from the report text. The
  forecaster's walk-forward with purge and embargo, DM tests between the
  steps
- In the background: collect press news metadata (CafeF sitemaps, about 9 days of machine time at one request per second); volume and foreign trading from SSI, if its terms allow

**3. Forecast and news (2027-05-03 to 06-13).** Press news and HOSE
disclosures linked to tickers and mapped to sessions; news features added
as the last step of the same model; a monthly news index against sectors
and VN-Index for the long term ([research directions](../research/directions.md)).
Product: news and price on stock pages, consensus per stock; target-price
accuracy and herding. A probability on a BUY call is close to advice, so
the model stays internal until a legal check.

## Data science and the thesis

**Thesis question** (2026-12-20): does public information, broker
recommendations first and press news second, forecast the excess return
of Vietnamese stocks over VN-Index better than prices alone, at which
horizon (1 to 63 sessions) and for which kind of information? The
product shows the measured past; the thesis tests the forecast. "Does
not help" is also an answer, so the test is fixed before it is run.

| Data-science part | Product feature | Thesis chapter |
|---|---|---|
| Collection and LLM extraction from Vietnamese PDF reports; precision, recall, F1; news linked to tickers and sessions | A scorecard covering many brokers | Data and extraction |
| Base rate, confidence intervals, shrinkage, persistence | Ranking only where differences are real | Evaluation method |
| Event study with Vietnamese market rules | Price reaction after a call | Analysis: horizons and features |
| Event-level forecasting: price only → + calls → + report text → + news | Internal first | Main result |
| Real usage numbers | The whole product | Product evaluation |

Rules that keep the thesis a necessary condition without taking over the
product:

1. A task is done when the feature runs **and** its evaluation numbers
   are written down
2. Every method is fixed before it is run
3. Raw reports, extracted calls and hand labels are versioned, so every
   result can be reproduced

## Parked and when they reopen

| Item | Reopens when |
|---|---|
| B: review of one's own results | The waiting list passes the number set at gate 0; the first version is made by hand, not as a web app |
| Simulated orders, portfolio page, Google sign-in | Only once B reopens |
| Daily newsletter and forecaster | Keep running privately for the author; no new work |

## Weekly rhythm

Each Friday from launch: read the metrics and feedback, choose one change
with a one-week appetite, and note the decision and its evidence in
`docs/product/log.md`.
