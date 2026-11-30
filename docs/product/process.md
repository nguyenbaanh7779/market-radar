# Product process

How market-radar goes from an idea to a product people use every day,
2026-11-30 to 2027-01-31. It follows the **Double Diamond** (Design
Council: discover → define → develop → deliver) and, once users are in,
the **Lean Startup** loop (build → measure → learn).

Each stage ends with a **gate**: a written output and a check. We do not
move on until the gate is passed, or we write down why we skip it.

| Stage | Weeks | Question | Output | Gate |
|---|---|---|---|---|
| 1. Market research | W5 | Is there a market, who else serves it? | Desk research and competitor table in [market.md](market.md) | Market size, 5+ competitors, legal limits written down |
| 2. User needs | W5–6 | What do investors actually do and lack each morning? | [interviews.md](interviews.md): 5–8 talks, a survey of 30+ | Top three needs ranked with counts |
| 3. Define | W6 | Which user, which need, which promise? | [README.md](README.md) brief updated from stage 2 | Supervisor has seen the brief |
| 4. Goals | W6 | What does success look like, in numbers? | Metrics and targets in the brief | Targets agreed; metrics can be measured |
| 5. Prototype and test | W6–7 | Does the newsletter solve the top need? | Newsletter v2 sent by hand to 5–10 testers | 4 of 5 testers read it most days of a week |
| 6. Build | W7–9 | Can others join and can we measure use? | `feat/multi-user-bot`, `feat/product-metrics`, `chore/reliability` | Tested, documented, in the changelog |
| 7. Launch | W9 | Do real users join? | Invitation to the recruited users | 10 users joined |
| 8. Measure and improve | W9–13 | Do they stay? | Weekly review in [log.md](log.md) | DAU and D7 retention each week; one change per week |
| 9. Extract the report | W12–13 | What did we learn? | DX6000 report chapters from these files | Every claim backed by a file here |

## Stage details

**1. Market research.** Market size (accounts, investors), existing
products (broker morning notes, FireAnt, Vietstock, Simplize, 24hMoney,
AI chat tools of brokers, Telegram tip groups), what each offers, price
and weakness. Legal rules on investment advice. The gap we can fill.

**2. User needs.** Observe communities, interview, then survey to check
how common the findings are. Methods and schedule in
[interviews.md](interviews.md).

**3. Define.** One target user, one job, one promise; the list of what we
will not do. A one-sentence positioning: *For [user] who [need],
market-radar is [category] that [benefit]; unlike [alternative], it
[difference].*

**4. Goals.** North star DAU, with activation, retention, usefulness and
reliability; a target for 2027-01-31 and how each is measured.

**5. Prototype and test.** Change the newsletter for the top need, send it
by hand, watch two users read it aloud, collect 👍/👎. Cheap changes
first.

**6. Build.** Only what stage 5 showed is needed. Definition of Done:
tested, documented, in the changelog, running on the Mac, seen by a real
user.

**7–8. Launch, measure, improve.** Each Friday: read metrics and
feedback, choose one change with a one-week appetite (*Shape Up*), note
the decision and its evidence in `log.md`.

**9. Report.** Problem and users from stages 1–3, method from the code,
evaluation from the forward test and the product metrics.
