# The product: what it looks like

Status: **plan, 2026-12-10, for discussion.** It describes what a user sees
and does. The why is in the [brief](README.md), the rules of scoring in
[experiments](experiments.md#scoring-method-for-experiment-a) and the data
format in [ledger.md](ledger.md). The timeline is not decided: see
[Timeline options](#timeline-options-to-discuss).

**Guiding rule: easy to use beats fast to build.** A feature that takes
longer but removes a step for the user is worth the time.

## In one paragraph

market-radar is a **website**, in Vietnamese, built for phones first. Anyone
can open it, with no account, to see how often each broker's calls beat
VN-Index. Users who sign in with **Google** can add their own trades (a file
exported from their broker, typed in by hand, or simulated orders) and see,
after fees and tax, whether they did better than the same money, on the same
days, would have done just following VN-Index, and where the gap comes from. It never says what to buy.

## Two stages

| | Stage 1: public web | Stage 2: web with Google sign-in |
|---|---|---|
| **When** | Now, for experiment A (post by 12/12) | After the gate on 20/12, if experiment B passes |
| **Who** | Anyone, no account | Signed-in users |
| **What** | Broker scorecard, symbol lookup, method page, email sign-up, sample-data demo | Own ledgers, "why the gap", portfolio, simulated orders, weekly email |
| **Personal data** | Only an email, if the user signs up | Trades, stored on a server under the user's account |
| **Built with** | A static page and a form | A web app, a database and the Python ruler on a server |

Before the gate, experiment B runs by hand: volunteers send their export
through a Google Form (which asks them to sign in with Google), and the
author makes each review in the notebook. If only A passes, stage 1 stays
and the scorecard is sent by email; stage 2 waits.

The Telegram bot is dropped as a user channel: many Vietnamese investors do
not use Telegram, and a Google sign-in is more familiar than chat commands.
The author's private daily report stays on Telegram.

## How people use it

![User flow](../figures/product/flow.svg)

**1. Someone who reads broker recommendations** (stage 1)

1. Sees a post in an investor group: "2025–2026: how often did these
   brokers' BUY calls beat VN-Index?"
2. Opens the scorecard; taps a broker to see each call and the link to the
   original report; looks up a stock they hold.
3. Leaves an email to get the scorecard every Monday.

**2. Someone who wants to know their real result** (stage 2)

1. From the scorecard, taps "Bạn có thật sự thắng thị trường?" and tries the
   sample data without signing in.
2. Signs in with Google; reads and accepts the data terms once.
3. Picks their broker, follows the step-by-step export guide, uploads the
   file; checks the trades the site read and fixes what it asks about (for
   example shares held before 1 January); saves.
4. Sees their year against VN-Index and why the gap is there; comes back
   when the weekly email arrives.

**3. Someone who has not invested yet** (stage 2)

1. Signs in, places simulated orders under the real rules (lots of 100,
   T+2, price limits, fees, tax).
2. Compares the simulated ledger with VN-Index and with following a broker.

**4. The author** (user zero): uses the same site as soon as it exists; until
then, the command line and the notebook on the Mac.

## Screens

### Stage 1: the public home page

![Public home page](../figures/product/web.svg)

Public pages, no sign-in:

| Page | What it shows |
|---|---|
| Home: scorecard | Each broker: number of calls, how many beat VN-Index after 3 months, the base rate of a random stock, average excess return; "not enough data" below 30 calls |
| Broker | Every call: date, stock, rating, target, result after 3 months, link to the original report |
| Stock | Who covers it, their calls and results |
| Method | The scoring rules, published before scoring, and how a broker can reply |
| Demo | Stage 2 screens filled with sample data, so the value is visible before signing in |

### Stage 2: getting started on a phone

![Sign in and add trades](../figures/product/app-start.svg)

1. **Sign in:** one button, "Tiếp tục với Google"; a link to the demo.
2. **Data terms, first time only:** what is kept, what is not, how to
   export or delete everything. One checkbox.
3. **Add real trades:** pick the broker; a short guide with screenshots for
   that broker's app; upload; or type trades by hand; or start with
   simulated orders.
4. **Check before saving:** the trades read from the file, account number
   and name already removed; plain-language questions for anything missing,
   such as shares held before the history starts.

### Stage 2: daily use on a phone

![Ledgers, why, simulated orders, portfolio](../figures/product/app-use.svg)

5. **My ledgers:** one big number, the user's return this year, with the
   VN-Index benchmark in one sentence ("the same money on the same days, if
   it had only moved with VN-Index: +14.0%, so you trail by 3.8 points"); then the simulated
   ledger, following a broker, and VN-Index.
6. **Why the gap:** the gap split into fees and tax, timing and stock
   choice; how long winners and losers were held. Past only, no advice.
7. **Simulated order:** stock, buy or sell, quantity rounded to lots of 100;
   before confirming, the fill session, the estimated fee and the first day
   it can be sold (T+2).
8. **Portfolio:** holdings with cost, current price, gain and days held;
   weights. Description only, no buy or sell hints.

The same pages on a computer:

![Desktop overview](../figures/product/web-overview.svg)

## Features

| Feature | Stage | For whom | Done when |
|---|---|---|---|
| Broker scorecard, broker and stock pages, method page | 1 | Everyone | Scores match the notebook; every call links to its source |
| Email sign-up and weekly scorecard email | 1 | Everyone | Subscribers receive it every Monday |
| Sample-data demo | 1–2 | Everyone | A visitor sees a full "my ledgers" page without signing in |
| Google sign-in and data terms | 2 | Users | Sign-in in one tap; terms accepted once and stored with a date |
| Upload a broker file, with a guide per broker and a preview | 2 | Users with real trades | A new user saves a file without help, for each supported broker |
| Type trades by hand | 2 | Users whose broker export fails | A trade is added in under 30 seconds |
| Simulated orders | 2 | Everyone, including non-investors | An order follows lots, T+2, price limits, fees and tax |
| My ledgers and why the gap | 2 | Users | Final positions match the broker statement |
| Portfolio | 2 | Users | Holdings match the ledger |
| Follow a broker ("if I had followed X") | 2 | Users | Uses the same scores as the public page |
| Weekly summary email | 2 | Users who opt in | Sent every Monday; one-click unsubscribe |
| Export and delete all my data | 2 | Users | Export works; deletion completes within 7 days |

## What makes it easy to use

- **One sign-in, no password:** Google. Others (Zalo, email link) only if users ask.
- **Phone first:** every screen designed for a phone, then widened.
- **Value before sign-in:** the scorecard and the demo need no account.
- **Plain language:** "beat VN-Index 34 times out of 62", not "excess return";
  terms such as T+2 explained where they appear.
- **No dead ends at upload:** a guide per broker, a preview, questions in
  plain words when something is missing, and typing by hand as a fallback.
- **One number first:** each screen leads with the answer, details below.
- **Checked with people:** before launch, five people each add their trades
  and read the result aloud, without help; whatever they stumble on is fixed
  first.

## Inside

![System](../figures/product/system.svg)

- The ledger format and the ruler are the same as in the brief; only the
  inputs and outputs move to the web.
- **Server:** the web app, the Python ruler behind an API, and a database
  holding each user's ledgers under their account. Prices come from Arena.
- **Crawler:** runs weekly for the scorecard; the forecaster's log stays
  private to the author.

## Measuring use

| What | How |
|---|---|
| Visits and where they came from | Web analytics with campaign links (`?src=fb`, `?src=f319`); tool not chosen |
| Email sign-ups, lookups | Form and site events |
| Sign-ins, uploads, simulated orders, reports opened | Events stored with a random user ID |
| Coming back | Sessions per user per week (A) and a second review within 30 days (B) |
| Where people give up | Steps reached in the upload flow: chose broker → uploaded → saved |

## Personal data in stage 2

Stage 2 keeps trades on a server, which changes the rule used in
experiment B (delete by default). Proposed, to be agreed before building:

- The original file is deleted once read; account numbers and names are
  never stored.
- Normalised trades are kept while the account exists, since tracking needs
  them; deleting the account removes everything within 7 days.
- The user can export all their data at any time.
- Data is encrypted on the server; only aggregates over at least 10 users
  are ever published.
- Before launch: check the Personal Data Protection Law 2025 and Decree
  356/2025, in particular whether securities-account data is sensitive.

## Decisions to make

| Decision | Options | Recommendation |
|---|---|---|
| Web technology | (a) Streamlit, all Python, fastest, plainer on phones; (b) a web front end (for example Next.js) with Supabase for Google sign-in and the database, and the Python ruler as an API | (b): better on phones, which the guiding rule favours; more to learn |
| Hosting | A small cloud server; a managed platform | Decide with the technology |
| Which brokers get a guide first | From the brokers of experiment B's volunteers | The two most common |
| Second sign-in option | Zalo, email link | Only if users ask |

## Timeline options (to discuss)

Rough effort for stage 2, after the core (`feat/ledger`) is done:

| Part | Effort |
|---|---|
| Sign-in, data terms, export and delete, hosting | about 1 week |
| Upload with guides and preview, typing by hand | 1–1.5 weeks (depends on how different the broker files are) |
| My ledgers, why the gap, portfolio | about 1 week |
| Simulated orders | about 0.5 week |
| Phone polish and the five-person test, with fixes | about 1 week |
| **Total** | **about 4.5–5 weeks** |

Starting after the gate (21/12), stage 2 is ready around the end of January.
Three ways to fit it:

1. **Keep 31/01 as the end:** launch a smaller stage 2 around 18/01
   (upload, my ledgers, why the gap); simulated orders and portfolio after.
   Two weeks of use to measure.
2. **Move the end later:** full stage 2 around 01/02, measure through
   February. Needs the 31/01 date to be movable.
3. **Start stage 2 before the gate:** build sign-in and upload now, alongside
   the experiments. Faster, but builds before knowing if B passes.

## Editing the figures

The sources are Excalidraw files in `docs/excalidraw/product/`;
the pages link to the `.svg` exports in `docs/figures/product/`. Open a
`.excalidraw` file in VS Code with the Excalidraw extension, edit it, then
export it to the `.svg` of the same name in `docs/figures/product/` so this
page shows the change. All
numbers in the figures are illustrations, not real results.
