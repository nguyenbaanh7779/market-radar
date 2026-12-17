# Ledger format (draft v0)

One file format for every stream of decisions in the [brief](README.md#the-core-one-ledger-format-one-ruler):
the user's real trades, simulated trades, and the calls of a source. It is
a **draft**: it is fixed after reading a real broker export (step 0 in
[experiments](experiments.md#step-0-the-author-first-w6), TODO
`feat/ledger`). Anything marked **(check)** depends on that export.

## Principles

1. **One row is one event, and rows are never edited.** A correction is a
   new row that points to the row it replaces (`corrects`). This is the
   value promise in the brief.
2. **Store what the source said, compute the rest.** A real row keeps the
   broker's price and fee. A paper or source row has no price: the ruler
   fills it by the rules, so every ledger is scored by the same fill rule.
3. **Blank is not zero.** A blank fee means "unknown, estimate it with the
   rules and flag it"; `0` means the broker charged nothing.
4. **Plain files.** CSV, UTF-8, `.` as decimal separator, no thousands
   separator, ISO dates. Readable in Excel and diffable.
5. **No personal identifiers.** No account number or name, ever. A real
   book is labelled by broker and a nickname; another user's book by a
   random ID.

## Where files live

Outside the repo, never in git or on the `data` branch (see
[personal data](README.md#personal-data)):

```text
~/market-radar-data/ledgers/<kind>/<book_id>.csv      kind = real | paper | source
```

One file per book. Original broker exports stay beside them in
`~/market-radar-data/imports/` and are deleted for other users once read.

## Columns

| Column | Type | Required | Meaning |
|---|---|---|---|
| `event_id` | text | yes | Stable unique ID. For an import, a hash of the broker row, so importing the same file twice adds nothing |
| `ledger` | `real` \| `paper` \| `source` | yes | Kind of book |
| `book_id` | text | yes | Which book in that kind: `ssi-main` (real), `ideas-2026` (paper), `vcbs`, `forecaster` (source) |
| `date` | `YYYY-MM-DD` | yes | Real: the trading session of the fill. Paper: the session the order was placed. Source: the publication date of the call |
| `event` | see below | yes | What happened |
| `symbol` | text | yes | Ticker, upper case (`HPG`); a bare ticker, no exchange |
| `quantity` | integer | for share events | Shares, always positive |
| `price` | number | real: yes | VND per share, as brokers print it (`25500`, not `25.5`). Blank for paper and source: the ruler fills it |
| `fee` | number | no | Brokerage fee in VND. Blank = estimate |
| `tax` | number | no | Selling tax in VND. Blank = estimate (0.1 % of sale value) |
| `rating` | `positive` \| `neutral` \| `negative` | for `call` | Mapped rating (mapping table is in [experiments](experiments.md#scoring-method-for-experiment-a)) |
| `rating_raw` | text | no | The wording as published: "Khả quan", "BUY" |
| `target_price` | number | no | Broker's target, VND per share |
| `ref` | text | for `call` | URL or report ID of the original call; no report text is copied |
| `corrects` | `event_id` | no | The row this one replaces |
| `recorded_at` | ISO timestamp | yes | When the row was written. For the forecaster, it proves the call was logged before the outcome |
| `note` | text | no | Free text, for the user |

**Events**

| `event` | Used in | Meaning |
|---|---|---|
| `buy`, `sell` | real, paper | A fill of `quantity` shares at `price` |
| `opening` | real | Shares and average cost held when the history starts. Needed because a 2026 export begins with positions bought in 2025; without it a first sale looks like selling shares never owned. `date` is the day before the history starts, `price` the average cost |
| `stock_dividend`, `split` | real | New shares for free, or a split. `quantity` is the shares added; price stays blank. Brokers print these on a statement, not in the trade list **(check)** |
| `call` | source | One call: symbol, rating, target, date. No quantity; the ruler scores the call itself, not a portfolio |

Reserved for later, not written by v0:

- `cash_dividend`: the VN-Index benchmark has no dividends, so v0 leaves cash
  dividends out and the comparison slightly favours the ledger, as the
  brief says.
- `margin_interest`: the ruler does not count it yet; experiment B asks who
  borrows.
- `deposit` and `withdrawal`: not needed, because the VN-Index benchmark
  follows the trades' own dates and amounts.

## Rules the importer and the ruler apply

- **Quantity.** Real rows may hold odd lots (under 100 shares), which brokers
  trade separately; paper rows must be whole lots of 100.
- **Fills for paper and source rows.** At the close of the session **after**
  `date`, the same as the paper trader today. Real rows are never refilled.
- **Fees and tax.** Taken from the row when present; otherwise estimated
  from `config/settings.yaml` (`buy_fee_pct`, `sell_fee_pct`,
  `sell_tax_pct`) and flagged `fee_estimated` in the output. A broker's
  actual rate and discounts may differ from the setting.
- **Units.** The ledger is in VND. The bars are in thousand VND, so the
  ruler multiplies bar prices by 1000 where it meets the ledger, and
  nowhere else.
- **Validation on import (hard errors):**
  - a sale larger than the shares held (usually a missing `opening` row);
  - a sale before T+2 settlement from the buy;
  - a price outside the daily limit of that stock's exchange that day;
  - a duplicate `event_id`;
  - `corrects` pointing to an unknown row.
- **Reconciliation.** The final positions of a real book must match the
  broker's statement (target ≥ 95 % of books). This is the test that the
  format and the importer are right.
- **Returns without cash data.** With no deposits or withdrawals, the
  ruler treats each buy as money out, each sale as money in, and the final
  value of open positions as money in on the last date. The VN-Index
  benchmark receives the same flows; the report compares the two on the same dates
  (an internal-rate-of-return and a terminal-value gap). The exact formula
  belongs to the ruler design.

## Example

```csv
event_id,ledger,book_id,date,event,symbol,quantity,price,fee,tax,rating,rating_raw,target_price,ref,corrects,recorded_at,note
r-9f3a,real,ssi-main,2025-12-31,opening,HPG,500,26200,,,,,,,,2026-12-10T09:00:00+07:00,average cost from the statement
r-a1b2,real,ssi-main,2026-03-05,sell,HPG,200,28400,8520,5680,,,,,,2026-12-10T09:00:00+07:00,
r-c3d4,real,ssi-main,2026-04-14,buy,FPT,100,118000,17700,0,,,,,,2026-12-10T09:00:00+07:00,
p-0001,paper,ideas-2026,2026-12-10,buy,VCB,300,,,,,,,,,2026-12-10T20:10:00+07:00,try a bank
s-0001,source,vcbs,2026-06-18,call,MWG,,,,,positive,KHẢ QUAN,92000,https://example.invalid/report/123,,2026-12-10T09:00:00+07:00,
```

(The prices, fees and URL are invented for illustration.)

## Open questions for the real export

1. Is the price in VND or thousand VND, and does it include the fee?
2. Is there one row per matched fill or one per order? An order matched in
   several pieces should become one row per piece, or one row at the
   average price: pick whichever the statement reconciles with.
3. Are fee and tax on the row, in a separate statement, or absent?
4. How are odd lots, stock dividends, rights issues and splits shown?
5. Does the history reach back to 01/01/2026, so that an `opening` row is
   needed, and does the statement give the opening average cost?
6. Does the file mix margin trades with cash trades, and is interest
   listed?
7. How long does the export take, and which file type does it give (the
   B recruitment depends on this)?
8. For source rows: does every public report carry a clear rating and a
   publication date? Reports with neither are skipped, not guessed.
