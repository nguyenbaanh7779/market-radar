# Product brief

Status: **draft, 2026-11-30**. Every line marked *(assumption)* is to be
checked in [user discovery](interviews.md) before we build on it.

## The user and the job

**Who:** an individual investor on the Vietnamese market who holds a few
stocks, works a day job and catches up on the market in the evening,
after work. *(assumption)*

**Job to be done:** "Tonight, tell me in two minutes what today's
session meant and whether tomorrow needs my attention, and why." *(assumption)*

What they do today *(assumption, to confirm in interviews)*: scroll
Facebook and Zalo groups, broker morning notes, CafeF/Vietstock, the
broker app's price board.

## Timing

Same-day evening, not the next morning (decided 2026-12-01). A morning
issue on yesterday's session is a day late; the evening issue reports
the session that just closed and gives the forecast for tomorrow, so the
reader can plan before the open.

- Needs bars soon after the 15:00 close. Arena publishes them around
  04:30 the next day, so the evening issue depends on the SSI
  FastConnect source (`feat/vnstock-source`).
- Competes head-on with broker evening pushes (SSI around 17:45); the
  difference is the forecast for tomorrow, your holdings and the track
  record, not the recap.

## Value promise

One Telegram message on the evening of every trading day, by 18:00
*(assumption)*, that says:

1. how the market stands (trend, breadth, sectors gaining or losing money);
2. what the model expects for the next session and the next five, with an
   honest confidence;
3. what changed for the stocks **you** hold.

Plain Vietnamese, meaning first, numbers in brackets
([how to read it](../guide/newsletter-vi.md)).

## What the product will not do

- No orders, no broker connection, no real money.
- No personal investment advice: it describes signals and probabilities,
  never "buy X". Every message carries the disclaimer.
- No promise of returns; the model's track record is shown, good or bad.

## Metrics

| Metric | Definition |
|---|---|
| **North star: DAU** | Users who open or react to the newsletter on a trading day |
| Activation | A new user rates their first week's newsletter useful (≥ 4/5) |
| Retention | Share of users still active on day 1, 7 and 30 after joining |
| Usefulness | Weekly mean of the 1–5 score and the 👍/👎 ratio |
| Reliability | Share of trading days delivered by 18:00 |

Target for 2027-01-31: **10 users, 5 of them active on a typical trading
day**, 20 consecutive on-time days. *(assumption; revise after discovery)*

## Risks to test first

Following Cagan's four risks, in this order:

1. **Value:** do investors want a model's forecast at all, or only the
   market summary and their own holdings? → interviews, then 👍/👎 per
   section.
2. **Usability:** can a non-specialist read it in two minutes? → watch two
   users read one issue aloud.
3. **Legal:** where does "signal" end and "investment advice" begin under
   Vietnamese securities rules? → read the rules, keep the disclaimer, no
   stock picks addressed to a person.
4. **Feasibility:** delivery on a personal Mac; data from Arena only → the
   `chore/reliability` item and the SSI source.

## How the DX6000 report comes out of the product

| Report part | Product source |
|---|---|
| Problem and users | This brief and the interview findings |
| Method (RQ1–RQ4) | The forecaster and trader modules, as running |
| Evaluation (RQ5) | The forward-test log on the `data` branch |
| Product evaluation | DAU, retention and feedback from `feat/product-metrics` |

The thesis does not need separate work: each product decision is written
down when made (in [log.md](log.md) from the first weekly review), and the
report collects them.

## Related

- [Product process](process.md)
- [Market and competitors](market.md)
- [Product thinking notes](thinking.md)
- [User interviews](interviews.md)
- [Research design](../strategy/README.md)
