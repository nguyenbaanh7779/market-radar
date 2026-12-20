# Product brief

Status: **draft, updated 2026-12-18**; since 2026-12-17 the MVP is
the scorecard (A) and B is parked ([timeline](process.md)). Every line marked *(assumption)*
is checked in [interviews](interviews.md) or the
[experiments](experiments.md) before we build on it.

Read in this order, following the [product process](process.md):

1. [Market and needs](market.md): what investors struggle with, the
   evidence and the opportunities (stages 1–2)
2. [Interviews](interviews.md): the guide and the notes (stage 3)
3. [Experiments](experiments.md): the two behavioural tests and the gate,
   8 days after the post and no later than 2026-12-27 (stages 4–5)
4. This brief: the product, users, promise, rules and goals
   ([what it looks like](product.md): screens, flows and features, a plan
   with Google sign-in, for discussion)
5. [Product thinking notes](thinking.md): the four books behind the method

## The problem

Two problems of individual investors on the Vietnamese market, with the
evidence in [market.md](market.md#what-investors-struggle-with):

- **"Which recommendation can I trust?"** Brokers, AI tools and groups
  all publish calls; no one scores them in the open.
- **"Am I actually beating the market, and why not?"** In 2025 VN-Index
  rose about 41 % while only about 17 % of stocks beat it, and most
  individual accounts did not profit; investors also misjudge their own
  returns.

Both need the same machinery: VN trading rules, costs and a benchmark.
The product is built around it.

## The product in one sentence

**market-radar records every investment decision — your real trades,
your simulated trades, and the calls of the sources you read — and
scores them all with one ruler against VN-Index.**

It helps a user simulate, manage their own portfolio and decide, without
telling anyone what to buy.

## The core: one ledger format, one ruler

Everything goes through two shared parts. They are built first, because
both the personal use and the market inputs need them.

**Ledger.** One format for every stream of decisions:

| Ledger | What it holds | Where it comes from |
|---|---|---|
| **Real** | The user's executed trades | Export from the broker (CSV, Excel) |
| **Paper** | Simulated orders the user places | A CSV |
| **Source** | The calls of one source: a broker, our own forecaster | Broker reports, the forward-test log |

The draft format is in [ledger.md](ledger.md); the exact columns are
fixed after reading a real broker export (TODO `feat/ledger`). At least: date, symbol, side, quantity, price, fee, tax,
ledger, note.

**Ruler.** The same rules for every ledger:

- VN trading rules from the paper-trading module: 100-share lots, T+2,
  price limits by exchange, fees, 0.1 % tax on each sale, oldest lots sold
  first
- Real trades use the broker's prices; paper and source ledgers fill at
  the next session's close, as the paper trader does today
- Benchmark: **"if it followed VN-Index"**: the same money, put in and
  taken out on the same days as the ledger, moving only with VN-Index. It
  is a calculation, not a holding: VN-Index is a number and cannot be
  bought. No deposit or withdrawal data is needed. VN-Index is a price
  index with no dividends, so the comparison slightly favours the ledger
- Margin interest is not counted yet; experiment B asks who borrowed and
  how much, and it is added to the ruler if many do
- Outputs: return after costs, return against the VN-Index benchmark, the drag of fees
  and tax, holding periods of winners and losers, and for sources the
  share of calls that beat VN-Index over 3 months next to the base rate
  of the stocks covered, the excess return at 1, 3 and 6 months, and the
  share of targets reached within 12 months (method fixed in
  [experiments](experiments.md#scoring-method-for-experiment-a))

**Report.** Ledgers side by side: *my real trades, my paper trades,
following source X, or just VN-Index — which did better?* The daily
market newsletter stays as a private report and reads holdings from the
real ledger instead of a hand-kept list.

## Users

| User | Need | Input | Status |
|---|---|---|---|
| **The author** (user zero) | Simulate ideas, manage the portfolio, review decisions every week | Real, paper, source | Parked with B ([timeline](process.md)) |
| **Investors who read recommendations**: new and part-time investors who decide for themselves | Know which source to trust | Source ledgers (experiment A) | *(assumption)* decided at the gate |
| **Investors who trade often**: those most behind the index | Know their real result against the market, and why | Real ledgers of other users (experiment B) | *(assumption)* decided at the gate |

**Jobs to be done** *(assumption)*:

- A: "When I see a recommendation on a stock I care about, tell me how
  often that source has been right."
- B: "Tell me what I really made this year compared with simply buying
  VN-Index, and where the money went."
- Simulation: "Let me try an idea with fake money under the real rules
  before I risk real money."

## Value promise

- Every decision is recorded when it is made and scored by the same rule
  later; a recorded decision is never edited, and a correction is added as
  a new entry.
- Results are after fees and tax, against VN-Index.
- The user's data stays theirs: the original broker file is deleted once
  its trades are read; the trades are kept only if the user chooses to,
  and can be deleted at any time.

## Positioning

| Word | Meaning in the product | Against |
|---|---|---|
| **Independent** (độc lập) | Not tied to a broker, nothing to sell, no paid placement | Brokers, whose income is trading fees and margin |
| **Measured** (kiểm chứng) | One ruler for every ledger: real, paper, any source | Self-reported track records, tip groups with no record |
| **Yours** (của bạn) | Built on your own trades and the sources you read | Notes that are the same for everyone |

The difference no one else offers *(assumption; check by using the
apps)*: comparing your real trades, your simulations, a source's calls
and VN-Index **under the same rules**.

## What the product will not do

- No orders, no broker connection, no real money.
- No buy or sell calls of its own. It describes past decisions and
  published calls; it never says "buy X". Every report carries the
  disclaimer.
- No promise of returns. Results are shown good or bad.
- No scoring of people in closed groups (legal risk, no reliable data).
- No public scoring of our own forecaster: it is scored only in the
  author's private report, so the public scorecard never shows picks of
  our own (licence risk).

## The feature rule: three doors

A feature is built only if it passes one door. Otherwise it goes to the
parked list in TODO.

| Door | Condition | Examples |
|---|---|---|
| **Core** | Both the personal use and the market inputs need it | Ledger format, broker import, ruler, comparison report |
| **Market** | Its input passed the gate (no later than 2026-12-27) | Public recommendation scorecard (A), uploads from other users (B) |
| **Personal** | The author used it weekly for two weeks in a row | Alerts on own rules, custom reports |

When time is short: core first, then market (the report needs real
users), then personal.

## Metrics

| Metric | Definition |
|---|---|
| **North star: active users, counted at the rhythm of each input** | A user is active when they record or review at least one decision: an upload, a paper order, a lookup, a report opened through a button. A bot cannot see whether a message was read, so only actions count. **A:** active in the week (calls and scores change weekly). **B:** returned for a second review within 30 days (a review of one's results is a monthly or yearly job, so a weekly count would make B look like a failure) |
| Personal use | The author's Friday review done four weeks in a row |
| A: reach | Subscribers to the weekly scorecard; lookups per week; unsubscribe rate |
| B: activation and return | Share of invited users who send a real export; share who choose to keep their trades for tracking; **share who send a second export within 30 days of the first review** (the B north star) |
| Correctness | Share of real ledgers whose final positions match the broker statement (target ≥ 95 %) |

No user target is set yet: there is no basis to estimate how many people will use it before anyone has. The goal is to have real users; the experiments give the first numbers.

## Risks to test first

Following Cagan's four risks:

1. **Value:** do investors care how often a source was right (A)? Will
   they export and send their trades (B)? → [experiments](experiments.md)
2. **Usability:** can a new investor read an excess return? → say "beat
   VN-Index 4 times out of 10"; watch two users read a report aloud.
3. **Feasibility:** broker exports differ by broker; Arena prices are only
   partly back-adjusted, so long horizons and stock dividends need care;
   extracting calls from reports must be checked by hand.
4. **Viability:** publishing scores of named brokers can lead to disputes;
   other users' trades are personal data.

## Personal data

- The author's ledgers, holdings and settings live **outside the repo**
  (for example `~/market-radar-data/` beside the runner clone), never in
  git and never on the `data` branch, which only holds the model's
  forecasts.
- Other users' trades (experiment B and later):
  - **Consent first:** a written form stating the purpose, what is kept
    and for how long.
  - **Remove identifiers before reading:** account numbers and names are
    stripped from the file, and the original file is deleted once its
    trades are read.
  - **Keeping trades is the user's choice, off by default:** with the
    file, the user picks "delete after my review" (the default) or "keep to track me until the pilot ends". Only in the second case are
    the normalised trades (date, symbol, side, quantity, price, fee, tax)
    kept, under a random ID not linked to a name or account. Tracking over
    time (FIFO, holding periods, weekly reviews) needs them; aggregates
    alone are not enough.
  - **Still personal data:** a random ID does not make trades anonymous,
    since a sequence of trades can point to one person. Kept trades stay
    on an encrypted disk on the author's machine, outside git and never on
    the `data` branch.
  - **When the user chooses deletion:** the trades are deleted once the
    review is sent; only aggregate figures are kept, and reports state that this part cannot be re-run.
  - **After the pilot:** all kept trades are deleted when the pilot ends *(date to be set)*. Going on with
    other users' data needs a legal check first.
  - **Deletion on request:** the user can ask for all their records to be
    deleted at any time, and the request is carried out within 7 days.
  - **Publication:** reports and posts show only aggregates over at least
    10 users; no individual's trades are published.
  - **Rights:** the user can see what is held about them and correct it.

  The Personal Data Protection Law 2025 (Law 91/2025/QH15) and Decree
  356/2025 apply from 2026-01-01. Whether securities-account data counts
  as sensitive is to be checked before collecting any.

## Business model

None during the MVP (phases 0–1, to 2027-01-31). After it, unvalidated and in this order:

- Free scorecard and a free yearly review; paid continuous tracking,
  several accounts, alerts when a well-scored source changes its call on
  a stock you hold
- Data on recommendation accuracy for media, fintechs and funds
- Never money from the sources being scored

## Daily market report

A private report for the author, run every trading day on the Mac: the
market's state, sector money flow, the status of the holdings in the real
ledger, and the forecaster's probabilities. The forecaster logs every
forecast before the outcome is known and is scored as one source, by the
same ruler as any other, in the author's private report only.
