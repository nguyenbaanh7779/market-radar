# TODO

Work plan for DX6000 (2026-11-02 to 2027-01-31), following the
[research design](docs/strategy/README.md). One branch per item, from the
latest `main`.

**Product first** (since 2026-11-26; direction changed 2026-12-06): one
tool that records every investment decision — real trades, simulated
trades, the calls of the sources you read — and scores them with one
ruler against VN-Index ([brief](docs/product/README.md)). The core serves
the author first; which input is opened to other investors is decided at
the gate on 2026-12-20 ([experiments](docs/product/experiments.md)). The
report is extracted from the product. A product change is done when it
is tested, documented, in the changelog, running on the Mac and used by
a real user.

Priority: **P0** core and discovery · **P1** research questions · **P2**
market inputs (after the gate) · **P3** extensions. A new feature must
pass one of the [three doors](docs/product/README.md#the-feature-rule-three-doors)
(core, market, personal); otherwise it goes to Parked.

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

## Now (W6, 7–13/12)

- [ ] **Export your trade history** (you, W6) — the first real ledger
  - From your broker's app or web: the 2026 trade history (lịch sử khớp
    lệnh), plus the statement if the trades lack fees or tax
  - Write down your guess of your 2026 return and VN-Index's first
  - Note how long the export takes, the file type and the columns
  - Keep it outside the repo, e.g. `~/market-radar-data/`
  - Done when: the file is there and its columns are listed for
    `feat/ledger`

- [ ] **Agree the direction with the supervisor** (you, W6–7) — the
  product changed on 2026-12-06
  - Show the [brief](docs/product/README.md) and the proposed research
    questions
  - Done when: the answer is recorded in docs/strategy and
    `docs/rq-reframe` is unblocked or dropped

## P0 — Product core and discovery

- [ ] **Learn product thinking** (you, W5) — read and note what applies
  - *The Mom Test* (Rob Fitzpatrick): interviewing users without leading
    them
  - *Inspired* (Marty Cagan): product discovery; value, usability,
    feasibility and viability risks
  - *Hooked* (Nir Eyal): trigger → action → reward → investment
  - *Shape Up* (Basecamp, free online): fixed time, variable scope
  - Done when: a one-page note of the ideas you will use is in
    `docs/product/`

- [ ] **`docs/product-brief`** (W5–6) — the product docs
  - Brief, market and needs, interviews, experiments, process
  - Done when: the docs are merged and the supervisor has seen the brief

- [ ] **`chore/personal-data`** (W6) — personal ledgers can never reach
  git
  - Ignore patterns for broker exports and ledger files
  - A test that fails if such a file is tracked; the `data` branch holds
    only the model's forecasts
  - The ledger directory is a setting pointing outside the repo
  - Done when: the test runs in CI

- [ ] **`feat/ledger`** (W6) — the core: one ledger format and one ruler
  - Ledger format (real, paper, source) fixed from your real export
  - Importer for your broker; a second one when experiment B brings it
  - Ruler on `PaperBroker`'s rules (lots, T+2, price limits, fees, 0.1 %
    tax, oldest lots first): return after costs, the VN-Index twin, fee
    and tax drag, holding periods of winners and losers
  - Stock dividends and splits from the broker's statement; Arena prices
    only to value open positions
  - `market-radar review <ledger>` and a notebook for experiment B
  - Done when: your 2026 review's final positions match the broker
    statement, with tests for lots, T+2, fees, tax and a stock dividend

- [ ] **User interviews** (you, W6) — 5–8 talks with the
  [new guide](docs/product/interviews.md)
  - Done when: anonymised notes are in `docs/product/interviews.md` and
    the hypotheses are counted

- [ ] **Experiment A** (W6–7) — a public scorecard pilot
  - Read the terms and `robots.txt` of the sources first
  - Calls of 2–3 brokers for 2025–2026, 50 checked by hand, scored with
    `feat/ledger`
  - One factual post; subscribe and `/ma <symbol>` in the bot
  - Done when: 7 days of counts are in `docs/product/experiments.md`

- [ ] **Experiment B** (you, W6–7) — hand-made reviews for about 15
  investors
  - Written consent with a keep-or-delete choice (delete by default),
    guesses first, the review within 48 hours; original files deleted once
    read; trades kept under a random ID only for those who chose it
  - Done when: the counts are in `docs/product/experiments.md`

- [ ] **The gate** (you, 2026-12-20) — which input is opened to others
  - Apply the rule in `docs/product/experiments.md`
  - Done when: the decision and its reasons are in the experiments file
    and the brief, and the supervisor has been told

- [ ] **`feat/paper-ledger`** (W7) — simulated trades on the same ruler
  - Paper orders from a CSV or a bot command, filled at the next close
    under VN rules
  - Done when: you have kept a paper ledger for two weeks

- [ ] **`feat/ledger-report`** (W8) — ledgers side by side
  - Real, paper, following a source (the forecaster is one) and the
    VN-Index twin
  - A weekly Telegram report; the private newsletter reads holdings from
    the real ledger instead of the portfolio file
  - Done when: you have used it in your Friday review two weeks in a row

- [ ] **Weekly product review** (you, every Friday from W7) — one change
  per week, chosen from evidence
  - Read the metrics and the feedback, pick one change for next week
  - Note it in `docs/product/log.md`
  - Done when: it has run for four weeks in a row

- [ ] **`feat/product-metrics`** (W9) — measure use
  - Log uploads, paper orders, lookups, report buttons and subscriptions
    per user (a bot cannot see reads, so only actions count)
  - Weekly active users (recorded or reviewed a decision); return within
    30 days
  - Done when: the numbers are reported every week for 4 weeks

## P1 — Research questions

- [ ] **`docs/rq-reframe`** (after the supervisor agrees) — research
  questions around the ruler
  - Rewrite docs/strategy Section 2 following the brief: the
    recommendation version if A wins, the personal-results version if
    only B wins
  - Add the change to "Changes from the proposal"
  - Done when: docs/strategy and the brief agree

- [ ] **`docs/backtest-engines`** (W7, supervisor's request 2026-11-17) —
  survey existing backtest engines before extending the ruler
  - Candidates: backtrader, vectorbt, backtesting.py, zipline-reloaded,
    bt, NautilusTrader, QuantConnect LEAN; check maintenance status and
    licence
  - Compare on what the ruler needs: daily bars, board lots, T+2
    settlement, ±7/10/15 % price limits, fee and selling-tax models,
    fills at the next close, several ledgers at once, metrics and reports
  - Cross-check: replay one ledger in one or two engines and compare with
    the ruler (should match within rounding when the rules are aligned)
  - Decide: keep the custom engine, adopt one, or keep both (one as a
    reference check); record it in docs/strategy Section 9
  - Done when: a comparison table, the decision and the cross-check result
    are in docs/strategy

- [ ] **`chore/hnx-transfer`** (W9, after HOSE publishes the limit) — all
  HNX stocks move to HOSE on 2026-12-28 (last HNX session 2026-12-23)
  - Move SHS, MBS, PVS and IDC to HOSE in `config/universe.yaml`
  - Add `{exchange: HNX, until: "2026-12-23"}` to their `exchange_history`
  - Done when: `market-radar check` flags no legitimate move of these
    stocks after the transfer

- [ ] **`feat/forward-analysis`** (W10–11) — notebook `06_forward_test`
  (RQ5)
  - Scores of the calls made in the live period vs their history, for
    every source, the forecaster included
  - Done when: RQ5 is answered with the number of sessions and calls
    stated

## P2 — Market inputs (after the gate; build only what passed)

- [ ] **`feat/recommendation-ledger`** (W8–9, if A passes) — the public
  scorecard
  - Calls of 6–8 brokers for 2024–2026, extracted by an LLM agent
    (symbol, rating, target, date); 100 checked by hand for precision and
    recall
  - Scores at 1, 3 and 6 months with confidence intervals; no rank below
    a minimum number of calls
  - `/ma <symbol>` and the weekly scorecard in the bot; a published method
    and a way for a broker to reply
  - Done when: 30 subscribers receive the weekly scorecard

- [ ] **`feat/ledger-upload-bot`** (W8–9, if B passes) — reviews for other
  investors
  - The bot takes a broker export, returns the review and deletes the
    original file once read; consent at `/start` with the keep-or-delete
    choice, delete by default
  - A deletion command removes all of a user's records within 7 days
  - Importers for the brokers the testers use
  - Done when: 10 users' reviews match their broker statements, and a
    deletion request removes every record of the user

- [ ] **Launch** (you, W10) — open the chosen input to investors
  - Posts showing real results, no buy or sell calls
  - Done when: users join from the posts and the invitations

## P3 — Extensions

- [ ] **`chore/run-alert`** (W7) — a message to you when the daily job
  fails or is late
  - Done when: a failed test run sends the alert

- [ ] **Alerts on your own rules** (personal door) — a stock over X % of
  the portfolio, a loss held over N days, too many trades in a week
  - Start only after you have used `feat/ledger-report` weekly for two
    weeks
  - Done when: you act on an alert at least once

- [ ] **Get an SSI FastConnect Data key** (you, optional) — adjusted
  prices (`ClosePriceAdjusted`) would help long horizons and stock
  dividends
  - Register FastConnect **Data** (not Trading) through your SSI broker;
    create the connection on iBoard → Dịch vụ API and save ConsumerID and
    ConsumerSecret (shown once)
  - Install vnstock 6 in `.venv`; run `vnstock keys set ssi`,
    `vnstock keys check ssi` and `vnstock doctor` (docs/guide Section 4)
  - Done when: `vnstock keys check ssi` passes

- [ ] **`feat/vnstock-source`** (after the SSI key) — second data source
  through vnstock 6 with `source="ssi"`
  - Check history start, adjusted or raw prices, rate limits; compare
    with Arena on the 2021 stock dividends, TCX and FPT in 2026-09, PNJ in
    2026-07
  - Done when: the comparison and the decision are recorded in
    docs/strategy Section 5

- [ ] **Ask Arena about cloud access** (you, optional) — can
  `/eod/market-bars` be used from GitHub Actions?
  - Done when: the `daily` workflow is enabled again, or the Mac stays the
    runner with Arena's answer recorded in docs/strategy

## Parked (2026-12-06)

Frozen when the direction changed; revisit only if the supervisor keeps
the forecasting questions or a door opens for them. Full descriptions
are in git history before 2026-12-06.

- `feat/holdout-split`, `feat/forecaster-v1`, `feat/explain-ablation` —
  the forecaster becomes one scored source; its daily forecasts keep
  running
- `feat/paper-trading-v1`, `chore/universe-history` — strategy tuning
  and VN30 membership for the forecaster's backtest
- `feat/arena` — submitting forecasts to Arena
- `feat/signals-v1`, `chore/reliability` (evening delivery, 20 on-time
  days), `feat/multi-user-bot`, `feat/dashboard`, `feat/email-delivery` —
  newsletter features; the newsletter is now a private report

## Report (W11–13)

The report is extracted from the product: the scores, the forward-test
logs, and the user metrics and feedback.

- [ ] **`docs/report`** (W11–13) — LaTeX report in English
  - Structure from docs/strategy; figures exported by the notebooks
  - Done when: submitted on 2027-01-31

- [ ] **`docs/slides`** (W12–13) — Beamer slides in English with the HUST
  theme
  - Theme vendored as in customer-churn-prediction
  - Done when: the defence deck is ready and rehearsed once

## Done

- [x] **`feat/walking-skeleton`** (W3, #1) — runnable end-to-end agent
  - Data layer (Arena, optional vnstock v6), Module 1 signals, Module 2
    forecaster with walk-forward evaluation and DM test, Module 3 paper
    trading and backtest
  - Daily pipeline with newsletter and Telegram, CI, research design and
    docs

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
