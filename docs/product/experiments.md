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
2. Score them with the ruler: share right on direction, excess return over
   VN-Index at 1 and 3 months, share of targets reached
3. Post one short, factual piece ("2025–2026: how often were these
   brokers' BUY calls right?") in two or three investor groups (Facebook,
   F319, Threads), linking to the bot
4. In the bot: subscribe to a weekly scorecard; `/ma <symbol>` shows who
   covers the stock and their score
5. Count for 7 days after the post

**Passes if** ≥ 30 people subscribe **and** ≥ 10 look up at least one
stock within 7 days.

## Experiment B: review of one's own results (W6–W7)

**Question:** will investors export and send their real trades, and come
back for more?

1. Invite about 15 investors (the interviewees, then friends who invest)
2. Each writes down a guess of their 2026 return and VN-Index's
3. Send a one-page guide to exporting the trade history; ask them to
   remove the account number and name; written consent first (purpose,
   storage, deletion; see the [brief](README.md#personal-data)), with the
   choice "delete after my review" (default) or "keep to track me until
   the thesis is assessed"
4. Within 48 hours, send back "Your 2026": return after fees and tax,
   against the VN-Index twin, where the gap comes from (fees and tax,
   stock choice, timing), holding periods of winners and losers. Made by
   hand in the notebook
5. A short follow-up: what surprised them; would they send next month's
   file; would they introduce a friend
6. Delete the original files once their trades are read. Keep the
   normalised trades under a random ID only for those who chose it; for
   the others, delete them once the review is sent and keep aggregates
   only. Delete anyone's trades on request

**Passes if** ≥ 5 of 15 send a real export **and** ≥ 3 ask for the next
review or share it. Also record: how many choose to keep their trades
(evidence for continuous tracking), the gap between guess and actual, the
time to export, and the brokers used.

## The gate (2026-12-20)

| Result | Decision |
|---|---|
| A passes | Build the source input for others (`feat/recommendation-ledger`) |
| Only B passes | Build uploads from others (`feat/ledger-upload-bot`); rewrite the research questions towards personal results |
| Both pass | A first (no personal data), B after on the same core |
| Neither passes | Interview again before building for others; the core and the author's own use continue |

Whatever the result, the core (`feat/ledger`) and the author's paper
ledger and report go ahead: they serve user zero.

Record the counts, the decision and one paragraph of reasons below, then
update the [brief](README.md) and tell the supervisor.

## Results

Filled in on 2026-12-20.

| | Counts | Passed? |
|---|---|---|
| Step 0 | | |
| A | | |
| B | | |

**Decision:**
