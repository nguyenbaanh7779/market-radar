# Product process

How market-radar goes from investors' needs to a product people use,
2026-11-30 to 2027-01-31. It follows the **Double Diamond** (Design
Council: discover → define → develop → deliver) and, once users are in,
the **Lean Startup** loop (build → measure → learn).

Each stage ends with a **gate**: a written output and a check. We do not
move on until the gate is passed, or we write down why we skip it.

## Two tracks

- **Personal track:** the core (ledger and ruler), the author's paper
  ledger and the comparison report. It serves user zero and both market
  inputs, so it starts in W6 whatever the gate decides.
- **Market track:** which input is opened to other investors. It waits
  for the gate on 2026-12-20.

## Stages

| Stage | Weeks | Question | Output | Gate |
|---|---|---|---|---|
| 1. Needs | W5 | What do investors struggle with, and who serves them? | Jobs, pains, evidence and competitors in [market.md](market.md) | Every pain has a source; competitors per input written down |
| 2. Opportunities | W5 | Which needs are worth serving, and can we? | Scores in [market.md](market.md#opportunities) | Need and feasibility scored apart; two candidates chosen |
| 3. Interviews | W6 | What do investors actually do when they choose a stock and review results? | Notes in [interviews.md](interviews.md) | 5–8 talks; hypotheses counted |
| 4. Experiments | W6–W7 | Will people act: subscribe, look up, send their trades? | Counts in [experiments.md](experiments.md) | Thresholds fixed before the start |
| 5. Decide | 2026-12-20 | Which input is opened to others? | Decision in experiments.md and the brief | Supervisor informed |
| 6. Build | W6–W9 | Can the core score every ledger correctly, and can others use the chosen input? | `feat/ledger`, `feat/paper-ledger`, `feat/ledger-report`, then the market input | Tested, documented, in the changelog |
| 7. Launch | W10 | Do real users join? | The input opened to investors | Users join from the posts and invitations |
| 8. Measure and improve | W10–W12 | Do they come back? | Weekly review notes | Weekly active users each week; one change per week |
| 9. Extract the report | W12–W13 | What did we learn? | DX6000 report chapters from these files | Every claim backed by a file here |

W1 = 2026-11-02, so W6 = 7/12, W7 = 14/12, W8 = 21/12, W9 = 28/12,
W10 = 4/1, W12 = 18/1, W13 = 25/1.

## Stage details

**1–2. Needs and opportunities.** The investor's jobs from learning to
reviewing results; pains with sources; what serves them today; the gap.
Scores are judgment from desk evidence: they narrow the field, the
experiments decide.

**3. Interviews.** Past behaviour only; the ideas are described in the
last five minutes and only commitments count.

**4–5. Experiments and decision.** A: a public scorecard pilot. B: a hand-
made review of real trades. The decision rule is in
[experiments.md](experiments.md#the-gate-2026-12-20).

**6. Build.** Core first, then the market input that passed, then
personal features under the [three doors](README.md#the-feature-rule-three-doors).
Definition of Done: tested, documented, in the changelog, running on the
Mac, used by a real user.

**7–8. Launch, measure, improve.** Each Friday: read the metrics and
feedback, choose one change with a one-week appetite (*Shape Up*), note
the decision and its evidence in `docs/product/log.md`.

**9. Report.** Problem and users from stages 1–3, method from the code,
evaluation from the scores, the forward test and the product metrics.
