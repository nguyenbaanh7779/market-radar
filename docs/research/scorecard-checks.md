# Checks on the draft scorecard (2026-12-22)

Checks run on the draft scorecard of MBS and KBSV (calls from 01/2025 to 09/2026, scored up to 2026-12-21) before the 50 hand checks. All figures are drafts: they are not checked by hand and must not be published. The method of experiment A is unchanged; these checks only make sure the tool applies it.

## 1. Sample for the hand checks

`market-radar scorecard ... --check-sample 50` draws 50 calls with a fixed seed (20261222), spread over broker and rating group in proportion to their size, leaving out pending calls: KBSV 19 scored and 7 neutral, MBS 20 scored and 4 neutral, 26 from 2025 and 24 from 2026. The file `data/results/scorecard/check_sample_<date>.csv` has the link of each report, and the entry and exit closes as shown on a price board.

## 2. Prices (rule 7)

**Finding.** Arena's bars are not "partly adjusted", as [experiments.md](../product/experiments.md) assumed: they equal CafeF's adjusted price (largest gap 0.04 % on most symbols), which takes out cash dividends as well as share events. TCB closed at 27.30 on 2025-03-05; Arena gives 17.37. Rule 7 wants both sides without cash dividends, and VN-Index is a price index, so Arena's bars favoured the stocks. They also made targets look out of reach: a target set in board prices was compared with adjusted closes.

**Fix.** The scorecard now starts from CafeF's raw closes and applies share events only (bonus shares, stock dividends, rights issues, splits):

- On HOSE and HNX the reference price equals the last close except on ex-dates, so `reference / last close` on consecutive sessions is the exchange's own adjustment. On UPCoM (the reference is the average price) CafeF's adjustment factor is used, or Arena's when only Arena shows a drop above 3 %.
- The cash part of each drop comes from Vietstock's event calendar (158 cash dividends of 65 symbols, 12/2024 to 12/2026) and is not applied.
- Targets are scaled by the same factor, so a target set before a split is compared on the new scale.
- VN-Index stays on Arena's bars.

**Data problems found on the way.**

| Problem | Effect | Handling |
|---|---|---|
| CafeF has no 2025-02-03 (first session after Tết) | No close that day; the next day looked like an ex-date on about 30 symbols | Only consecutive sessions are compared; the 104 missing closes are filled from Arena at the last ratio |
| CafeF's VN-Index close of 2026-03-04 is 1,767.46; its own next reference and Arena say 1,818.27 | Wrong benchmark on one session | VN-Index from Arena |
| CafeF did not adjust GMD's 50 % stock dividend of 2026-10-07; Arena did | A +30 % jump in the series | Read from the reference price |
| Arena and CafeF adjusted prices differ over most of the history on BID, BMP, FPT, GEX, GMD, KDH, MWG and POW | One of them applied an event the other did not | Not used: the rule-7 series rests on raw closes and reference prices |
| Two drops of about 2.2 % with no dividend in the calendar (BWE 2026-07-23, HHV 2025-12-25) | Treated as share events | Flagged as `unexplained`; check them |

After the fix, 95 share events were found on 83 symbols. No daily move in the rule-7 series exceeds the price limit except four that are real: large cash dividends of DGC (8,000 VND on 2026-09-14) and MSH (4,000 VND on 2026-11-26), and two UPCoM sessions of ANT and PHP, whose ±15 % limit runs from the average price.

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
| Rule-7, 21 sessions | 36/107 (34 %) | 36 % | 30/117 (26 %) | 29 % |
| Rule-7, 126 sessions | 18/87 (21 %) | 25 % | 16/66 (24 %) | 24 % |
| Rule-7, 63 sessions, without entries near the limit | 23/98 (23 %) | 27 % | 27/96 (28 %) | 29 % |

The conclusion holds in every variant: neither broker's BUY calls beat its own coverage. The hit rate sits 0–4 points under the base rate, well inside the intervals. Median excess return at 63 sessions is about −10 points for both.

One figure moved a lot: the share of BUY targets reached within 12 months went from 19–26 % on Arena's prices to 60–61 % on rule-7 prices. Spot checks on board prices confirm the new figure (TCB, target 36.2 set on 2025-03-04, closed at 41.55 on 2025-08-21; FPT, target 141.1, peaked at 127.1). Targets are often reached at some point within a year while the stock still trails the index at 63 sessions.
