# Product thinking notes

Starter notes on the four books in the TODO, each reduced to what we will
actually do in market-radar. Read the books; replace these notes with your
own as you go.

## The Mom Test — Rob Fitzpatrick

Ask about their life, not your idea. People are polite and will praise an
idea; past behaviour does not lie.

- Ask what they did last time, not what they would do: "How did you
  choose the last stock you bought?", not "Would you use a scorecard?"
- Talk about specifics, money and time already spent: paid groups, broker
  subscriptions, their own return this year.
- Do not pitch until the end; then ask for a commitment (subscribe in the
  bot, send a trade export). A compliment is not a signal, a commitment
  is.
- Write notes right after each talk; three facts beat ten opinions.

**Applied:** [interview guide](interviews.md) and the commitments counted
in the [experiments](experiments.md).

## Inspired — Marty Cagan

Discovery decides *what* to build; delivery builds it right. Test four
risks before building: **value** (will they use it), **usability** (can
they), **feasibility** (can we), **viability** (does it work for the
business, here: legal and the thesis).

- Prototype cheaply first: a review made by hand in a notebook for one
  user beats a week of code.
- Measure outcomes (weekly active users), not output (features shipped).
- Start from the problem, not the solution: list the investor's jobs and
  pains before naming a product.

**Applied:** the risk list in the [brief](README.md#risks-to-test-first).

## Hooked — Nir Eyal

A habit forms through **trigger → action → reward → investment**.

| Step | In market-radar |
|---|---|
| Trigger | The weekly scorecard or the Friday review; later the internal trigger "is this call worth trusting?" before a trade |
| Action | Look up a stock, add a paper order, send the week's trades |
| Variable reward | How a source's calls turned out; where your result stands against VN-Index |
| Investment | Each recorded decision makes the next comparison richer: more trades, more sources, a longer record |

The rhythm is weekly, not daily: the jobs (choosing a stock, reviewing
results) do not happen every day, so a daily habit would be forced.

Ethics check: the reward must be real information, not a gamble; never
push the user to trade.

## Shape Up — Basecamp

Fix the time, vary the scope.

- **Appetite** first: decide how much time an idea is worth (e.g. one
  week), then shape a solution that fits.
- **Shape** before building: rough, solved at the right level, bounded
  (what is out of scope).
- **Cool-down** between cycles for fixes and exploration.

**Applied:** each weekly product review picks one shaped change with a
one-week appetite; if it does not fit, cut scope, not quality.
