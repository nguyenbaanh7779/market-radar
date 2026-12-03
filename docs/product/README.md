# Product brief

Status: **draft, updated 2026-12-03**. Every line marked *(assumption)*
is to be checked in [user discovery](interviews.md) before we build on
it.

Read in this order, following the [product process](process.md):

1. [Market and competitors](market.md): size, demand, competitors, legal
   limits (stage 1)
2. [User interviews](interviews.md): guide, desk research on users,
   findings (stage 2)
3. This brief: user, promise, positioning, goals (stages 3–4)
4. [Product thinking notes](thinking.md): the four books behind the
   method

## The user

**Who:** an individual investor on the Vietnamese market who holds a few
stocks, works a day job and catches up on the market in the evening,
after work. *(assumption)*

**Job to be done:** "Tonight, tell me in two minutes what today's
session meant and whether tomorrow needs my attention, and why."
*(assumption)*

**What they do today:** Facebook and Zalo groups, the broker app's price
board and evening push, CafeF/Vietstock. *(assumption)*

| Segment | Fit |
|---|---|
| **After-work holder** *(start here)*: the user above | Best: short, evening, about their holdings |
| New investor: account opened in the last year or two | Later: needs the plain language most, but most likely to want "what to buy" |
| Active trader: trades several times a week, watches the board | Poor: has intraday tools; an evening read is too late |
| Long-term saver: buys a few times a year | Poor: no daily need, so no DAU |

**Who decides:** the investor alone; most Vietnamese investors manage
their own money and seldom pay for advice ([demand](market.md#demand)).

## Value promise

One Telegram message on the evening of every trading day, by 22:00
*(assumption)*, that says:

1. how the market stands (trend, breadth, sectors gaining or losing
   money);
2. what the model expects for the next session and the next five, with
   an honest confidence;
3. what changed for the stocks **you** hold.

Plain Vietnamese, meaning first, numbers in brackets
([how to read it](../guide/newsletter-vi.md)).

**Why the evening** (decided 2026-12-01): a morning issue on yesterday's
session is a day late; the evening issue reports the session that just
closed, so the reader can plan before the open. SSI FastConnect has the
session the same evening, Arena only the next morning (the fallback);
run times are in the [research design](../strategy/README.md).

## Positioning

Three words, used the same way in every issue, post and reply:

| Word | Meaning in the product | Against |
|---|---|---|
| **Short** (ngắn gọn) | One message, read in two minutes; meaning first, numbers in brackets | Data apps (FireAnt, Simplize) with many screens |
| **Objective** (khách quan) | Conclusions rest on the numbers: describes the market and the model's probabilities; every forecast published before the outcome, with its track record; no broker, no tips, nothing to sell | Broker reports and tip groups, which have something to sell |
| **Personal** (cá nhân) | Built on the stocks the reader holds: what changed for *their* list | Notes that are the same for everyone |

"Easy to use" was dropped: every product claims it, and a message has
little to use. "Easy to understand" is part of *short*. "Timely" was
dropped too: sending in the evening is a delivery choice (see above), not
a promise that sets the product apart; early alerts are a later feature.

> **The evening brief: two minutes, objective, on today's session.**
> For individual investors who follow the market after work. Unlike
> broker reports and tip groups, every forecast is published in advance
> and scored in the open.

**Where the idea comes from:** a *customer problem* (no time to read the
market; free sources are late, noisy or selling) met with *old demand +
new tech* (the market note is old; a model scored daily and brokers'
data APIs are new). It follows the **open** model: forecasts published
before the outcome and public code, which is what makes "objective"
believable.

## What the product will not do

- No orders, no broker connection, no real money.
- No personal investment advice: it describes signals and probabilities,
  never "buy X". Every message carries the disclaimer.
- No promise of returns; the track record is shown, good or bad.

## Business model

| Concept | market-radar |
|---|---|
| **Revenue model** | None during the thesis (free, 10 users). After it, in order of realism: B2B, a white-label evening brief for a broker or a media site; freemium on *tools* (more holdings, alerts, history), never on advice; sponsorship clearly marked. Paid stock picks are ruled out (licence) |
| **Make or buy** | **Make (core):** signals, forecasts and their track record, the plain-language explanation. **Buy (non-core):** market data (Arena, SSI FastConnect), delivery (Telegram), hosting |
| **Costs** | A personal Mac and free data during the thesis; licences before any public launch ([legal limits](market.md#demand)) |

## Channels

| Channel | Question | market-radar |
|---|---|---|
| **Acquisition** | How do investors hear of it and sign up? | Not decided. Candidates: friends and classmates who invest (first 10 users), investor groups on Facebook and Zalo, F319 and similar forums, short posts on Threads or TikTok showing a real issue and the track record, referrals. Test two, count sign-ups per channel |
| **Delivery** | Where do they receive it? | Telegram, one message per trading day; ask in interviews whether they use Telegram or only Zalo |

Acquisition is the gap: DAU stays at zero, however good the issue, if
nobody hears of it. Every post shows a real issue and the track record,
with no buy/sell calls and no promise of returns.

## Metrics

| Metric | Definition |
|---|---|
| **North star: DAU** | Users who open or react to the newsletter on a trading day |
| Activation | A new user rates their first week's newsletter useful (≥ 4/5) |
| Retention | Share of users still active on day 1, 7 and 30 after joining |
| Usefulness | Weekly mean of the 1–5 score and the 👍/👎 ratio |
| Reliability | Share of trading days delivered by 22:00 |

Target for 2027-01-31: **10 users, 5 of them active on a typical trading
day**, 20 consecutive on-time days. *(assumption; revise after
discovery)*

## Risks to test first

Following Cagan's four risks, in this order:

1. **Value:** do investors want a model's forecast at all, or only the
   market summary and their own holdings? → interviews, then 👍/👎 per
   section.
2. **Usability:** can a non-specialist read it in two minutes? → watch
   two users read one issue aloud.
3. **Legal:** where does "signal" end and "investment advice" begin? →
   describe, never recommend; keep the disclaimer; licences before any
   public launch ([legal limits](market.md#demand)).
4. **Feasibility:** delivery from a personal Mac; SSI data the same
   evening, with one key and occasional timeouts → the
   `chore/reliability` item, Arena as the fallback.

## How the DX6000 report comes out of the product

| Report part | Product source |
|---|---|
| Problem and users | [market.md](market.md), this brief and the interview findings |
| Method (RQ1–RQ4) | The forecaster and trader modules, as running |
| Evaluation (RQ5) | The forward-test log on the `data` branch |
| Product evaluation | DAU, retention and feedback from `feat/product-metrics` |

The thesis needs no separate work: each product decision is written down
when it is made, with its evidence, and the report collects them.
