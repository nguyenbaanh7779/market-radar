# Experiments

Stages 4–5 of the [product process](process.md): two cheap behavioural
tests in W6–W7 decide which input of the [product](README.md) is opened to
other users. The thresholds are fixed here **before** the tests start, so
the decision follows what people do, not what the author prefers.

A compliment is not a signal; a commitment is (*The Mom Test*). Each test
therefore counts actions: subscribing, looking up, sending a file, coming
back, referring a friend.

## Step 0: the author first (W6)

Before asking anyone else for their trades, run the review on your own:

1. Write down your guess: your 2026 return, and VN-Index's
2. Export your trade history from your broker; note how long it takes,
   the file type and the columns
3. Score it with the ruler in a notebook (`feat/ledger`); check that the
   final positions match the broker statement
4. Compare the result with your guess

This fixes the ledger format on a real file and tells whether B's export
step is easy (a file with date, symbol, side, quantity, price and fee) or
hard (screenshots, manual entry). Keep the file outside the repo.

## Experiment A: recommendation scorecard (W6–W7)

**Question:** do investors care how often a source has been right?

1. Collect the calls of 2–3 brokers for 2025–2026 from public report
   pages (symbol, rating, target, date); check 50 by hand
2. Score them with the ruler by the [scoring method](#scoring-method-for-experiment-a)
   below, fixed before any number is run
3. Post one short, factual piece ("2025–2026: how often were these
   brokers' BUY calls beating VN-Index?") in two or three investor groups
   (Facebook, F319, Threads), linking to a public page with the scores
   and the method
4. On that page, a form: subscribe to a weekly scorecard by email, optionally name a stock to look up, and optionally
   tick "tell me when I can review my own results" (the waiting list for
   B; since 2026-12-17 no review is promised, see the
   [process](process.md#parked-and-when-they-reopen)) or "I would talk for 20 minutes" (the interview
   list). The author
   answers each lookup by hand within 24 hours: who covers the stock and
   their score. No bot is built
5. Count for 7 days after the post, and also record the post's views, so
   a miss can be told apart from a post that nobody saw

**Passes if** ≥ 30 people subscribe **and** ≥ 10 look up at least one
stock within 7 days.

### Schedule for experiment A

The count needs 7 full days after the post. The first plan (post by 2026-12-12, gate on 12-20, no later than 12-27) was missed: the post did not go out by 12-19 and no call was scored. Rescheduled on 2026-12-21 to the time available, with the day-by-day plan in [process.md](process.md#phase-details): **post on Sunday 2027-01-03**, count 01-04 → 01-10, **gate on Monday 2027-01-11**. The thresholds do not change, and this reason goes in the results.

Cuts that keep the test honest: two brokers, each with at least 30 scored calls, instead of three; a page and a form instead of a bot; hand answers instead of `/ma`.

### Brokers for experiment A

Confirmed on 2026-12-22: **MBS and KBSV**. They are chosen by the number of positive calls with the rating in the title on Vietstock, 95 and 97 over 01/2025–09/2026 in a first count (in [broker-sources.md](../research/broker-sources.md#counted-on-vietstock-2026-12-22), which also explains why the collected file has 105 and 98). The criterion was set before any call was scored. Vietcap (76 positive calls) is the reserve, used only if one of the two has fewer than 30 scored calls. The pair is not changed because of the results.

### Scoring method for experiment A

Fixed on 2026-12-08, **before** any call is scored, so that no broker can
say the method was chosen after the results were seen. It is published
with the piece, with a way for a broker to reply.

1. **A call** is one broker, one symbol, one rating, one date. Only
   reports with a clear rating count; the target price is recorded when
   given.
2. **Ratings map to three groups**, and the table is published:
   positive (Buy, Outperform, Overweight), neutral (Hold, Watch),
   negative (Sell, Underperform, Underweight).

   *Note added 2026-12-22, before any figure was published; the three groups are unchanged.* The published table also maps the synonyms and Vietnamese labels the brokers use: positive also Strong Buy, Accumulate, Add, Mua, Mua mạnh, Khả quan, Tích lũy; neutral also Neutral, Market Perform, Nắm giữ, Trung lập, Theo dõi, Phù hợp thị trường; negative also Strong Sell, Reduce, Bán, Kém khả quan, Giảm tỷ trọng.

3. **Entry** is the close of the session **after** the publication date,
   because reports usually come out after the close and same-day prices
   would favour the broker. This matches how the paper ledger fills.
4. **Horizon** is fixed at 3 months (63 sessions) for every call. 1 and
   6 months are secondary figures. No "hold until the broker changes the
   rating": brokers update at different rhythms. Only calls with a full
   horizon are scored.
5. **A call is right** when:
   - positive: the stock beats VN-Index over the same 3 months, after
     fees and tax;
   - negative: the stock trails VN-Index;
   - neutral: not scored; only counted.
6. **No double counting.** The same broker repeating the same rating on
   the same symbol within 63 sessions is one call. A changed rating is a
   new call.

   *Note added 2026-12-23, before any figure was published; the rule is unchanged.* "The same rating" is read as the same group of rule 2, so "Mua" after "Khả quan" from one broker is a repeat (each of MBS and KBSV uses one word for its positive calls, so this changes nothing in their data). The 63 sessions are fixed by this rule: the secondary 1- and 6-month figures fold repeats over the same 63 sessions and so score the same calls.
7. **Prices** of the stock and VN-Index are both price series without
   cash dividends, so the two sides are treated alike. Stock dividends
   and splits must be adjusted; Arena adjusts only partly, so they are
   checked by hand within the 50 checked calls.

   *Note added 2026-12-22, before any figure was published; the rule is unchanged.* Arena's bars take out cash dividends too (on most symbols they match CafeF's adjusted price), so they do not meet the rule. To follow it, the scorecard uses CafeF's raw closes adjusted for share events only, with cash dividends from Vietstock's event calendar (see [the guide](../guide/scorecard.md#5-limits-to-keep-in-mind) and [scorecard-checks.md](../research/scorecard-checks.md)).

**Fairness checks**

- **Compare with the base rate, not with 50 %.** In 2025 only about 17 %
  of stocks beat VN-Index. Each broker's row therefore shows the share of
  *all stocks that broker covers* that beat VN-Index over the same 3-month
  windows, next to the broker's own hit rate.
- **Minimum sample.** A broker's score is shown only with at least 30
  scored calls; every figure carries its n. Below that: "not enough
  data", no ranking.
- **Secondary figures:** average and median excess return; share of
  targets reached within 12 months, for calls that are 12 months old.
- **Not used:** share right on direction. With VN-Index up about 41 % in
  2025 almost every Buy call is "right", so it measures the market, not
  the broker.

Format of one row (illustration, **not real numbers**):

```text
Broker X · 62 BUY calls (01/2025–09/2026) · 3 months, after fees and tax
  Beat VN-Index: 34/62 (55 %)   · All stocks it covers: 38 %
  Excess return: mean +1.8 points, median +0.6
```

## Experiment B: review of one's own results (W6–W7)

**Question:** will investors export and send their real trades, and come
back for more?

1. Invite up to about 15 investors who ticked the review box on the
   experiment A page (strangers from the investor groups; add friends who
   invest only if there are any); record where each came from, since
   friends are kinder than strangers. No interviews come first: see
   [interviews](interviews.md)
2. Each writes down a guess of their 2026 return and VN-Index's
3. Send a one-page guide to exporting the trade history; ask them to
   remove the account number and name; written consent first (purpose,
   storage, deletion; see the [brief](README.md#personal-data)), with the
   choice "delete after my review" (default) or "keep to track me until the pilot ends"
4. Within 48 hours, send back "Your 2026": return after fees and tax,
   against the VN-Index benchmark, where the gap comes from (fees and tax,
   stock choice, timing), holding periods of winners and losers. Made by
   hand in the notebook
5. A short follow-up: what surprised them; did they borrow on margin and
   how much (the ruler does not count margin interest yet); would they
   send next month's file; would they introduce a friend
6. Delete the original files once their trades are read. Keep the
   normalised trades under a random ID only for those who chose it; for
   the others, delete them once the review is sent and keep aggregates
   only. Delete anyone's trades on request

**If fewer than 15 volunteer,** the thresholds stay (≥ 5 exports), and a miss
caused by too few volunteers is written down as "not enough people
reached", not as "people do not want it".

**Passes if** ≥ 5 of 15 send a real export **and** ≥ 3 ask for the next
review or share it. Also record: how many choose to keep their trades
(evidence for continuous tracking), the gap between guess and actual, the
time to export, and the brokers used.

## The gate (Monday 2027-01-11)

First planned for Sunday 2026-12-20, no later than 2026-12-27; moved to
Monday 2027-01-11, after 7 full days of counting from the post on
2027-01-03.

Since 2026-12-17 the gate follows the [product timeline](process.md):
A is the MVP and B is parked behind a waiting list.

| Result | Decision |
|---|---|
| A passes | Phase 1: MVP v1 of the scorecard |
| A missed, few people saw the post | One more post on another channel; the gate moves 7 days, once |
| A missed with enough reach | Stop A; interview and reconsider B from the waiting list and the talks |

Record the counts, the decision and one paragraph of reasons below, then
update the [brief](README.md).

## Results

Filled in on the day of the gate (2027-01-11).

| | Counts | Passed? |
|---|---|---|
| Step 0 | | |
| A | | |
| B | | |

**Decision:**
