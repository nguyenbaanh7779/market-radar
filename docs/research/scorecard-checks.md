# Checks on the draft scorecard (2026-12-22, updated 2026-12-23)

Checks run on the draft scorecard of MBS and KBSV (calls from 01/2025 to 09/2026, scored up to 2026-12-21) before the 50 hand checks. All figures are drafts: they are not checked by hand and must not be published. The method of experiment A is unchanged; these checks only make sure the tool applies it.

## 1. Sample for the hand checks

`market-radar scorecard ... --check-sample 50` draws 50 calls with a fixed seed (20261222), spread over broker and rating group in proportion to their size, leaving out pending calls: KBSV 19 scored and 7 neutral, MBS 20 scored and 4 neutral, 26 from 2025 and 24 from 2026. The file `data/results/scorecard/check_sample_<date>.csv` has the link of each report, and the entry and exit closes as shown on a price board.

## 2. Prices (rule 7)

**Finding.** Arena's bars are not "partly adjusted", as [experiments.md](../product/experiments.md) assumed: they equal CafeF's adjusted price (largest gap 0.04 % on most symbols), which takes out cash dividends as well as share events. TCB closed at 27.30 on 2025-03-05; Arena gives 17.37. Rule 7 wants both sides without cash dividends, and VN-Index is a price index, so Arena's bars favoured the stocks. They also made targets look out of reach: a target set in board prices was compared with adjusted closes.

**Fix.** The scorecard now starts from CafeF's raw closes and applies share events only (bonus shares, stock dividends, rights issues, splits):

- On HOSE and HNX the reference price equals the last close except on ex-dates, so `reference / last close` on consecutive sessions is the exchange's own adjustment. On UPCoM (the reference is the average price) CafeF's adjustment factor is used, or Arena's when only Arena shows a drop above 3 %.
- The cash part of each drop comes from Vietstock's event calendar (158 cash dividends of 65 symbols, 12/2024 to 12/2026) and is not applied.
- Targets are scaled by the factor of their publication day, so a target set before a split is compared on the new scale. Two share events fall on the entry day itself, the session after publication (MBS on IJC, 2025-09-15, and on REE, 2025-06-10); both PDFs price the target against the board before the event (IJC: upside of 41 % on 15.9; REE: market price 77,100), so the publication day's factor is the right one. Neither reaches its scaled target, so no figure changes.
- VN-Index stays on Arena's bars.

**Data problems found on the way.**

| Problem | Effect | Handling |
|---|---|---|
| CafeF has no 2025-02-03 (first session after Tết) | No close that day; the next day looked like an ex-date on about 30 symbols | Only consecutive sessions are compared; the 104 missing closes are filled from Arena at the last ratio |
| CafeF's VN-Index close of 2026-03-04 is 1,767.46; its own next reference and Arena say 1,818.27 | Wrong benchmark on one session | VN-Index from Arena |
| CafeF did not adjust GMD's 50 % stock dividend of 2026-10-07; Arena did | A +30 % jump in the series | Read from the reference price |
| Arena and CafeF adjusted prices differ over most of the history on BID, BMP, FPT, GEX, GMD, KDH, MWG and POW | One of them applied an event the other did not | Not used: the rule-7 series rests on raw closes and reference prices |
| Two drops of about 2.2 % with no dividend in the calendar (BWE 2026-07-23, HHV 2025-12-25) | Treated as share events | Flagged as `unexplained`. Both are rights issues in Vietstock's calendar (BWE 7:1 at 37,000 VND, HHV 10:1 at 10,000 VND); the theoretical ratios, 0.9785 and 0.9764, match the reference prices (0.9787 and 0.9778), so they are share events |

Three safeguards were added on 2026-12-23 after review. A listed cash dividend with no price drop on its ex-date is now reported, since a date one session off would turn the cash drop into a share event without a warning: on this data every listed dividend inside a history matches (157 of 158; the other, FPT on 2024-12-02, is the first day of the series). Gaps are filled from Arena only inside a CafeF history, and a history that ends before the stored bars stops the run; none does here, and the 104 filled closes are all 2025-02-03. The price-limit flag now reads the move from CafeF's reference price, so a large cash dividend on the entry day is not taken for a move to the floor; the six flagged entries stay the same.

After the fix, 95 share events were found on 58 of the 83 symbols. No daily move in the rule-7 series exceeds the price limit except four that are real: large cash dividends of DGC (8,000 VND on 2026-09-14) and MSH (4,000 VND on 2026-11-26), and two UPCoM sessions of ANT and PHP, whose ±15 % limit runs from the average price.

## 3. Company reports without a rating in the title

All 43 PDFs were read. None carries a rating, so none is a call under rule 1:

| Kind | Reports |
|---|---|
| Results updates (MBS "Báo cáo cập nhật KQKD") | 21 |
| AGM notes | 10 |
| Investor meeting notes | 6 |
| Quick notes (KBSV "First to Market") | 3 |
| IPO notes, target "n/a" (HPA, DMX) | 2 |
| Sector report (matched because its title starts with "MBS :") | 1 |

Two pairs are the same document listed twice, so 40 distinct company reports are left out. One MBS note on PNJ (2026-07-06) gives a fair value of 86,900 VND and calls the price "attractive", but no rating. The review is in `data/calls/unrated_reviewed.csv`.

## 4. Robustness (BUY calls)

| Variant | MBS beat VN-Index | MBS base rate | KBSV beat VN-Index | KBSV base rate |
|---|---|---|---|---|
| Arena prices, 63 sessions (old draft) | 26/104 (25 %) | 29 % | 29/96 (30 %) | 32 % |
| **Rule-7 prices, 63 sessions (main)** | **24/104 (23 %, CI 16–32 %)** | **27 %** | **27/96 (28 %, CI 20–38 %)** | **29 %** |
| Rule-7, 21 sessions | 36/105 (34 %) | 36 % | 28/98 (29 %) | 30 % |
| Rule-7, 126 sessions | 18/95 (19 %) | 25 % | 22/85 (26 %) | 23 % |
| Rule-7, 63 sessions, without entries near the limit | 23/98 (23 %) | 27 % | 27/96 (28 %) | 29 % |

Every variant folds repeats over the same 63 sessions (rule 6), so all score the same calls; n is smaller at 126 sessions only because the latest calls are still pending. Until 2026-12-23 the window followed the horizon, so the 21- and 126-session rows compared other sets of calls (224, 203 and 173 kept BUY calls at 21, 63 and 126 sessions). The table is made by `scripts/scorecard_robustness.py` and saved in `data/results/scorecard/robustness.csv`.

The conclusion holds in every variant: neither broker's BUY calls beat its own coverage by more than chance. The hit rate sits 1–6 points under the base rate, except KBSV at 126 sessions, 3 points over, all well inside the intervals. Median excess return at 63 sessions is about −10 points for both.

One figure moved a lot: the share of BUY targets reached within 12 months went from 19–26 % on Arena's prices to 60–61 % on rule-7 prices. Spot checks on board prices confirm the new figure (TCB, target 36.2 set on 2025-03-04, closed at 41.55 on 2025-08-21; FPT, target 141.1, peaked at 127.1). Targets are often reached at some point within a year while the stock still trails the index at 63 sessions.
