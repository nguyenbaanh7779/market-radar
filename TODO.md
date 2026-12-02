# TODO

Work plan for DX6000 (2026-11-02 to 2027-01-31), following the
[research design](docs/strategy/README.md). One branch per item, from the
latest `main`.

**Product first** (since 2026-11-26): the goal is real users opening the
newsletter every trading day; the report is extracted from the product.
A product change is done when it is tested, documented, in the changelog,
running on the Mac and seen by a real user.

Priority: **P0** product foundations · **P1** forecasting and research ·
**P2** product features · **P3** extensions.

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
- W1 = 2026-11-02, so W5 = 30/11, W6 = 7/12, W7 = 14/12, W8 = 21/12,
  W9 = 28/12

[gfm]: https://github.github.com/gfm/#task-list-items-extension-
[cc]: https://www.conventionalcommits.org

## Now (W4, 23–29/11)

- [ ] **Ask Arena about cloud access** (you, W4) — can `/eod/market-bars`
  be used from GitHub Actions?
  - Register an agent on ckai.vn and ask for an API key or an allow-list;
    GitHub's runners currently get HTTP 403
  - Done when: the `daily` workflow is enabled again, or the Mac stays the
    runner with Arena's answer recorded in docs/strategy

- [ ] **Get an SSI FastConnect Data key** (you, W4–5) — the broker key
  that vnstock 6 needs
  - vnstock 4.x/5.x and the personal `vnstock_…` key stopped working on
    2026-11-10 (Decree 363/2026)
  - Register FastConnect **Data** (not Trading) through your SSI broker or
    a branch, and confirm by email
  - Create the connection on iBoard → Dịch vụ API; save ConsumerID and
    ConsumerSecret (shown once)
  - Install vnstock 6 in `.venv`, then run `vnstock keys set ssi`,
    `vnstock keys check ssi` and `vnstock doctor` (docs/guide Section 4)
  - Done when: `vnstock keys check ssi` passes

## P0 — Product foundations

- [ ] **Learn product thinking** (you, W5) — read and note what applies
  - *The Mom Test* (Rob Fitzpatrick): interviewing users without leading
    them
  - *Inspired* (Marty Cagan): product discovery; value, usability,
    feasibility and viability risks
  - *Hooked* (Nir Eyal): trigger → action → reward → investment, for a
    daily habit
  - *Shape Up* (Basecamp, free online): fixed time, variable scope
  - Done when: a one-page note of the ideas you will use is in
    `docs/product/`

- [ ] **`docs/product-brief`** (W5) — one page in `docs/product/README.md`
  - Target user (an individual investor on the Vietnamese market) and the
    job they need done every evening after the close
  - Value promise, and what the product will not do (no trading, no
    personal investment advice)
  - North-star metric: daily active users (users who open or react to the
    newsletter on a trading day)
  - Supporting metrics: activation (first useful evening), retention
    D1/D7/D30, weekly usefulness score
  - Risks to test first: value, usability, legal (investment-advice rules)
  - How the DX6000 report is extracted from the product
  - Done when: the brief is written and the supervisor has seen it

- [ ] **User discovery** (you, W5–6) — talk to 5–8 individual investors
  - Follow *The Mom Test*: their evening routine, the sources they read,
    what they act on, what they would look at daily
  - Store anonymised notes in `docs/product/interviews.md`
  - Done when: the top three needs are ranked and the newsletter plan is
    updated from them

- [ ] **`chore/reliability`** (W6) — the newsletter arrives the same
  evening on every trading day (run at 21:00 ICT, retry every 30 minutes)
  - An alert to you when the run fails or is late
  - A dry run to your own chat before sending to users
  - A content checklist: numbers match the data, no broken sections
  - An incident log in `docs/product/`
  - Done when: 20 consecutive trading days on time

- [ ] **Weekly product review** (you, every Friday from W6) — one change
  per week, chosen from evidence
  - Read the metrics and the feedback, pick one change for next week
  - Note it in `docs/product/log.md`
  - Done when: it has run for four weeks in a row

- [ ] **`feat/multi-user-bot`** (W6–7) — a Telegram bot others can join
  - `/start` with consent and the disclaimer, `/portfolio` to set their
    own holdings, `/stop`
  - Per-user data stays private (never in git)
  - Done when: 5 real users get the newsletter every trading day

- [ ] **`feat/product-metrics`** (W7) — measure how users use the
  newsletter
  - Log deliveries, opens (link or button), 👍/👎, a usefulness score 1–5
    and commands per user
  - A weekly view of DAU, retention and feedback
  - Done when: DAU and D7 retention are reported every week for 4 weeks

## P1 — Forecasting and research questions

- [ ] **`feat/holdout-split`** (W5, before `feat/forecaster-v1`) — keep a
  final test period untouched by model selection
  - Today every walk-forward test block (01/2024–11/2026) is used for
    evaluation and there is no validation set (hyperparameters are fixed
    in `config/settings.yaml`); choosing models on these blocks would bias
    the reported results upwards
  - Split: walk-forward dev 01/2024 → ~05/2026 (model comparison and
    tuning), holdout ~06/2026 → 11/2026 (run once with the chosen model),
    forward test 11/2026 → 01/2027 (truly unseen, RQ5)
  - Add `walk_forward.holdout_start` to `config/settings.yaml`; `evaluate`
    runs only the folds before it, `evaluate --holdout` the rest
  - Tuning uses an inner validation block inside each fold's training
    window, never the fold's test block
  - Done when: docs/strategy Section 8.3 describes the three periods and
    the holdout has not been looked at before the model is chosen

- [ ] **`feat/forecaster-v1`** (W5–6) — notebook `03_modeling` (RQ2)
  - Survey model families first: trees (XGBoost, LightGBM), recurrent
    networks (LSTM, GRU), Transformer-based time-series models; pick the
    ones worth comparing
  - Hyperparameter tuning inside the walk-forward (inner validation block,
    see `feat/holdout-split`); class weights or a threshold on P(SIDEWAY)
  - Probability calibration (isotonic or Platt on an inner block); keep
    only if Brier improves without hurting log loss
  - Separate index models (VNINDEX, VN30, BANKS) vs the shared panel
  - Training from 2020 instead of 2023: lower log loss on the dev folds
    but not significant (p = 0.09 at h = 1, 0.11 at h = 5; docs/strategy
    Section 5.4); retest with the chosen model
  - Binary variant for the trading horizon: UP (`r > θ`) vs not UP, all
    rows kept; compare with the 3-class model on the log loss of P(UP) and
    in the backtest
  - Keep 3 classes as the label definition and for the 1-session index
    forecasts (SIDEWAY is 20–21% of their labels, and Arena scores 3
    classes); if the binary variant is adopted for trading, add it to
    "Changes from the proposal" in docs/strategy
  - Done when: one model is chosen with a DM p-value against both
    baselines for h = 1 and h = 5

- [ ] **`feat/explain-ablation`** (W6) — notebook `04_explainability` (RQ3)
  - SHAP summary of the chosen model
  - Ablation by feature group: drop one group at a time, walk-forward log
    loss and DM test
  - Done when: a table ranks the signal groups by contribution

- [ ] **`docs/backtest-engines`** (W6, supervisor's request 2026-11-17) —
  survey existing backtest engines before extending Module 3 (RQ4)
  - Candidates: backtrader, vectorbt, backtesting.py, zipline-reloaded,
    bt, NautilusTrader, QuantConnect LEAN; check maintenance status and
    licence
  - Compare on what this project needs: event-driven vs vectorised, daily
    bars, board lots, T+2 settlement, ±7/10/15% price limits, fee and
    selling-tax models, fills at the next close, multi-asset portfolios,
    metrics and reports, speed on ~75 stocks × 2,000 sessions
  - Cross-check: replay the current strategy in one or two engines and
    compare equity curves with `trader/backtest.py` (should match within
    rounding when the rules are aligned)
  - Decide: keep the custom engine, adopt one, or keep both (one as a
    reference check); record it in docs/strategy Section 9
  - Done when: a comparison table, the decision and the cross-check result
    are in docs/strategy

- [ ] **`feat/paper-trading-v1`** (W7) — notebook `05_backtest` (RQ4)
  - Build on the engine chosen in `docs/backtest-engines`
  - Sensitivity to fees, top-k, stop-loss, weights and the 1D vs 5D
    signal; benchmark also against the E1VFVN30 ETF
  - Done when: a strategy vs VN30 table with costs is in docs/strategy,
    with the sensitivity grid in an appendix

- [ ] **`chore/hnx-transfer`** (W9, after HOSE publishes the limit) — all
  HNX stocks move to HOSE on 2026-12-28 (last HNX session 2026-12-23)
  - Move SHS, MBS, PVS and IDC to HOSE in `config/universe.yaml`
  - Add `{exchange: HNX, until: "2026-12-23"}` to their `exchange_history`
  - Done when: `market-radar check` flags no legitimate move of these
    stocks after the transfer

- [ ] **`feat/forward-analysis`** (W10–11) — notebook `06_forward_test`
  (RQ5)
  - Forward metrics vs the walk-forward fold distribution
  - Paper account vs a backtest of the same sessions
  - Done when: RQ5 is answered with the number of sessions stated

## P2 — Product features

- [ ] **`feat/signals-v1`** (W5) — notebook `02_signals`
  - Sanity checks of regime, breadth and rotation against known episodes
  - Tune flag thresholds; add sector flow to the portfolio warnings
  - Done when: the newsletter sections read well on 10 sample days

- [ ] **`feat/dashboard`** (W8) — Streamlit: overview → sector → stock →
  portfolio
  - Reads the `data` branch state
  - Done when: it runs from the state files without retraining

- [ ] **`feat/email-delivery`** (W8–9) — send the newsletter by email as
  well as Telegram
  - Same content and metrics as the Telegram channel
    (`feat/product-metrics`)
  - Done when: a user can choose email and receives it every trading day

## P3 — Extensions and polish

- [ ] **`feat/arena`** (W6–7, optional) — submit predictions and paper
  orders to Arena before 08:05 ICT
  - VN30 1D, BANKING 1D and VNINDEX 5D
  - Start by about 2026-12-15 to reach 30 resolved predictions by the end
  - Done when: the agent appears on the Arena leaderboards

- [ ] **`feat/vnstock-source`** (after the SSI key) — second data source
  through vnstock 6 with `source="ssi"`
  - Run the `VnstockSource` adapter on a few stocks and the indices; fix
    what differs from the live API
  - Check what SSI gives: history start, adjusted or raw prices
    (`ClosePriceAdjusted`), rate limits; volume and value are in DailyOhlc
  - Notebook comparing SSI with Arena: closes, the 2021 stock dividends,
    TCX and FPT in 2026-09, PNJ in 2026-07
  - Decide: keep Arena prices and add SSI volume (re-enable liquidity
    features), or switch; evening run only if SSI has the bars the same day
  - Set the key up on the runner clone only once SSI is adopted
  - Done when: the comparison and the decision are recorded in
    docs/strategy Section 5

- [ ] **`chore/universe-history`** (W9) — point-in-time VN30 membership
  - Rebuild the VN30 list per review period from HOSE's results
    (data_dictionary Section 1.2), to remove survivorship bias
  - Done when: the backtest uses the membership of each date and the
    effect on the result is recorded in docs/strategy

## Report (W11–13)

The report is extracted from the product: the forward-test logs, the
walk-forward results, and the user metrics and feedback.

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
