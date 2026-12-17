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
| **0. Validate** | 2026-12-17 → 12-27 | Static page, form and one post ([experiment A](experiments.md)) | Scoring method fixed before scoring; 50 calls checked by hand (the first gold set) | Thresholds in experiments.md: ≥ 30 subscribers and ≥ 10 lookups in 7 days |
| **1. MVP v1** | 12-28 → 2027-01-31, launch ~01-18 | Scorecard of 4–8 brokers, broker, stock and method pages, weekly email | Collection pipeline; LLM extraction from PDF reports with precision and recall; confidence intervals | Numbers set at gate 0 from the experiment's results |
| *Cool-down (Tết)* | 02-01 → 02-14 | Fixes only, no new features | Write up the method | |
| **2. Depth** | 02-15 → 03-28 | Price reaction after a call; fair ranking; consensus per stock | Event study; empirical Bayes shrinkage; persistence of scores; target-price optimism | Users use the new pages (clicks, weekly return) |
| *Cool-down* | 03-29 → 04-11 | Fixes, technical debt | | |
| **3. Forecast and news** | 04-12 → 05-23 | Internal first; public only as descriptive base rates after a legal check | Call-level forecasting model (walk-forward, DM test); news linked to tickers | The model beats its baselines out of sample |

Dates after phase 1 are a plan: each phase starts only after its gate.

## Phase details

**0. Validate (to 2026-12-27).** The experiment A page is the hand-made
MVP.

- Post by Saturday 2026-12-19 at the latest (gate on 12-27); if the post
  went out on 12-12, the gate stays on 12-20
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

**1. MVP v1 (2026-12-28 to 2027-01-31).**

| Weeks | Work |
|---|---|
| 12-28 → 01-10 | Read Vietstock's terms first. Collect 2024–2026 reports of 4–8 brokers: rules on titles, an LLM on the PDFs. Extend the hand-checked set to ~100 calls and measure precision and recall. HNX → HOSE transfer in the universe |
| 01-11 → 01-17 | The ruler as code for source ledgers (call → scored result); bootstrap confidence intervals clustered by month. Static site from Jinja templates on GitHub Pages, rebuilt weekly by the Mac's launchd job |
| **01-18** | **Launch.** Opening piece: "Top picks 2026 of the brokers: how many beat VN-Index?", timed with the 2027 strategy reports; its 12-month method is published before scoring |
| 01-18 → 01-31 | Measure for two weeks; fix what users stumble on. The weekly email lists the week's new calls, each with its broker's record |

Not in the MVP: sign-in, uploads, simulated orders, portfolio, database,
web framework.

**2. Depth (2027-02-15 to 03-28).** Make the scores trustworthy:
abnormal returns from 5 sessions before to 1, 5, 20 and 63 after a call,
with T+2, price limits and pre-publication drift; shrink small-sample hit
rates (beta-binomial) and rank only where differences are real; test
whether a broker's score persists from one year to the next; accuracy and
optimism of target prices; consensus and herding per stock.

**3. Forecast and news (2027-04-12 to 05-23).** A model of each call's
excess return from its features (the broker's shrunk record, upside to
target, rating change or reiteration, consensus, momentum, size, sector),
on the forecaster's walk-forward with purge, embargo and DM tests; press
news and HOSE disclosures linked to tickers as context and as features
([research directions](../research/directions.md)). A probability on a
BUY call is close to advice, so it stays internal until a legal check.

## Data science and the thesis

| Data-science part | Product feature | Thesis chapter |
|---|---|---|
| Collection and LLM extraction from Vietnamese PDF reports; precision, recall, F1 | A scorecard covering many brokers | Data and extraction |
| Base rate, confidence intervals, shrinkage, persistence | Ranking only where differences are real | Evaluation method |
| Event study with Vietnamese market rules | Price reaction after a call | Results 1 |
| Call-level forecasting with news features | Internal first | Results 2 |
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
