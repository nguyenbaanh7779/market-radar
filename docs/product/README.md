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

## Customer segments

| Segment | Who | Fit |
|---|---|---|
| **After-work holder** *(start here)* | Holds a few stocks, has a day job, checks the market in the evening, decides alone | Best: short, evening, about their holdings |
| New investor | Opened an account in the last year or two, still learning the terms | Good later: needs the plain-language explanation most, but also the most likely to want "what to buy" |
| Active trader | Trades several times a week, watches the board during the session | Poor: already has intraday tools; an evening recap is too late for them |
| Long-term saver | Buys a few times a year, rarely reads the market | Poor: no daily need, so no DAU |

**Who decides:** the investor alone. Industry surveys report that most
Vietnamese investors manage their own money and seldom pay for advice
([VCCI, 7/2025](https://www.vcci.com.vn/tin-tuc/xuong-tien-theo-thoi-quen-va-thich-tu-lo-nha-dau-tu-viet-thieu-niem-tin-vao-chuyen-gia-tu-van)),
so there is no adviser or employer to convince. *(assumption; the
segments and their sizes are checked in the interviews)*

## Where the idea comes from

Of the course's sources of ideas, two apply:

- **Customer problems:** an investor with a day job has no time to read
  the market, and the free sources are either a day late, noisy or
  selling something.
- **Old demand + new tech:** the evening market note is an old product;
  a model scored every day on public data, and brokers' data APIs, make
  it possible to send one that is personal and checked in the open.

It also follows the **open** model: every forecast is published before
the outcome and the code is public, so the track record can be checked
by anyone. Openness is what makes "objective" believable.

## Timing

Same-day evening, not the next morning (decided 2026-12-01). A morning
issue on yesterday's session is a day late; the evening issue reports
the session that just closed and gives the forecast for tomorrow, so the
reader can plan before the open.

- Needs bars the same evening. Arena publishes them around 04:30 the
  next day, so the evening issue depends on the SSI FastConnect source
  (`feat/ssi-source`). On 2026-12-02 SSI had the session at 23:53 but not
  at 17:51; the run is planned for **21:00 with a retry every 30
  minutes**, and Arena stays the fallback (a late issue, flagged).
- Competes head-on with broker evening pushes (SSI around 17:45); the
  difference is the forecast for tomorrow, your holdings and the track
  record, not the recap.

## Value promise

One Telegram message on the evening of every trading day, by 22:00
*(assumption)*, that says:

1. how the market stands (trend, breadth, sectors gaining or losing money);
2. what the model expects for the next session and the next five, with an
   honest confidence;
3. what changed for the stocks **you** hold.

Plain Vietnamese, meaning first, numbers in brackets
([how to read it](../guide/newsletter-vi.md)).

## Positioning

Three words, used the same way in every issue, post and reply:

| Word | What it means in the product | Against whom |
|---|---|---|
| **Short** (ngắn gọn) | One message, read in two minutes; meaning first, numbers in brackets | Data apps (FireAnt, Simplize) with many screens and numbers |
| **Objective** (khách quan) | Describes the market and the model's probabilities; publishes every forecast before the outcome, with its track record; no broker, no tips, nothing to sell | Broker reports and tip groups, which have something to sell |
| **Timely** (kịp thời) | Arrives the evening of the session, not the next morning | Morning notes that report a session already a day old |

"Easy to use" was considered and dropped: every product claims it, and
a Telegram message has little to use. "Easy to understand" is part of
*short*.

> **The evening brief: two minutes, objective, on today's session.**
> For individual investors who follow the market after work. Unlike
> broker reports and tip groups, every forecast is published in advance
> and scored in the open.

## Business model

| Concept | market-radar |
|---|---|
| **Value proposition** | The positioning above: an objective two-minute read of today's session the same evening, plus what changed for your holdings |
| **Revenue model** | None during the thesis (free, 10 users). Options after it, in order of realism: B2B, a white-label evening brief for a broker or a media site; freemium on *tools* (more holdings, alerts, history), never on advice; sponsorship clearly marked. Paid stock picks are ruled out (licence) |
| **Make or buy** | **Make (core):** signals, the forecast and its track record, the plain-language explanation. **Buy (non-core):** market data (Arena, SSI FastConnect), delivery (Telegram), hosting |
| **Costs** | A personal Mac and free data during the thesis; data redistribution needs a licence before any paid or public launch |

## Channels

"Channel" covers two separate questions:

| Channel | Question | market-radar |
|---|---|---|
| **Acquisition** | How do investors hear of it and sign up? | Not decided. Candidates: friends and classmates who invest (first 10 users), investor groups on Facebook and Zalo, F319 and similar forums, short posts on Threads or TikTok showing one real issue and the track record, referral by current users. Test two and count sign-ups per channel |
| **Delivery** | Where do they receive it? | Telegram, one message per trading day |

Acquisition is the gap: DAU stays at zero, however good the issue, if
nobody hears of it. Rules for every acquisition post: show a real issue,
show the track record, no buy/sell calls, no promise of returns.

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
| Reliability | Share of trading days delivered by 22:00 |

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
   stock picks addressed to a person. Investment advice needs a licence
   from the State Securities Commission, and redistributing exchange data
   needs a data licence; both are checked before any public launch.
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
