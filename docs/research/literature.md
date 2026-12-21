# Literature notes

Reading notes for the thesis review chapter. One entry per paper, filled in when the paper is read in full. Until then an entry holds only the link, what the abstract says (as summed up in [research directions](directions.md)) and why it matters here. Do not cite a finding marked *abstract only* as if the paper had been read.

Status: **nothing read in full yet** (2026-12-21).

## How to write an entry

```markdown
### Author, year: short title

Status: abstract only | read YYYY-MM-DD. Link: <url>. Needed for: phase N, gap N.

- **Question:** what the paper asks.
- **Data:** market, period, sources, sample size.
- **Method:** model, features, how it tests (in sample, out of sample, walk-forward).
- **Result:** the main numbers, with the horizon.
- **Limits:** what it does not show, or how it could be wrong.
- **For the thesis:** what we reuse, what we do differently.
```

## Reading order

| When | Papers | Why then |
|---|---|---|
| Before phase 2 (to 03/2027) | Lv 2025; arXiv 2411.13813; the four Vietnamese studies of recommendations | Call features and the baseline of phase 2 |
| Before phase 3 (to 05/2027) | Tetlock 2007; Heston & Sinha; Công Thương 2026; Ke, Kelly, Xiu | Horizons and news features |
| Before LLM labelling (phase 3) | Glasserman & Lin; He et al.; Gao, Jiang, Yan | How to control look-ahead bias |
| When writing the review | The rest | Context |

## Broker recommendations

### Lv, 2025: analyst report text and returns

Status: abstract only. Link: <https://arxiv.org/abs/2502.20489>. Needed for: phase 2, level 2 (report text).

- **Abstract says:** an LLM reading analyst report text forecasts 12-month returns.

### arXiv 2411.13813: information in analyst reports

Status: abstract only. Link: <https://arxiv.org/abs/2411.13813>. Needed for: phase 2, level 2.

- **Abstract says:** analyst report text carries information on returns.

### Vietnamese studies of recommendations

Status: abstract only. Needed for: phase 2, the scorecard's related work.

- [Optimism bias](https://sciedupress.com/journal/index.php/rwe/article/view/19866)
- [No better than random picking](https://docs.google.com/document/d/1IzLClCwV_mLWbXHLu78kjnXSXdXsjCFa/export?format=pdf)
- [Target price errors](https://keep.hcmiu.edu.vn/handle/123456789/3719)
- [JIEM](https://vjol.info.vn/jiem/article/download/132309/108721/)
- **Abstracts say:** all descriptive, on past data; none uses report text or forecasts.

## News and returns

### Tetlock, 2007: media pessimism and the market

Status: abstract only. Link: <https://www.columbia.edu/~pt2238/papers/Tetlock_Media_Sentiment_JF.pdf>. Needed for: phase 3, horizons.

- **Abstract says:** press pessimism for the whole market brings price pressure, then a reversal.

### Heston & Sinha: news versus sentiment, and horizons

Status: abstract only. Link: <https://www.federalreserve.gov/econresdata/feds/2016/files/2016048pap.pdf>. Needed for: phase 3, horizons.

- **Abstract says:** one news item moves one stock for 1–2 days (fresh news about 4 days); weekly news flow predicts returns for about a quarter.

### Bybee, Kelly, Manela, Xiu: topics the press covers

Status: abstract only. Link: <https://www.nber.org/papers/w29344>. Needed for: phase 3, the monthly news index.

- **Abstract says:** news topics track the business cycle and move markets over months.

### Ke, Kelly, Xiu: sentiment learnt from text and returns

Status: abstract only. Link: <https://www.nber.org/papers/w26186>. Needed for: phase 3, news features (fresh versus repeated news).

- **Abstract says:** sentiment learnt jointly from text and returns; fresh news acts about 70 % more on day one.

### Lopez-Lira & Tang: can ChatGPT forecast stock returns

Status: abstract only. Link: <https://arxiv.org/abs/2304.07619>. Needed for: phase 3, LLM labels.

- **Abstract says:** LLM scores of headlines predict next-day returns, more in small stocks and after bad news, fading as LLMs spread.

### Chen, Kelly, Xiu: LLMs on news in many markets

Status: abstract only. Link: <https://jacobslevycenter.wharton.upenn.edu/wp-content/uploads/2024/09/Kelly-WhartonJL.pdf>. Needed for: phase 3, emerging markets and other languages.

- **Abstract says:** 16 markets, 13 languages; prices respond slowly to news.

## Look-ahead bias of LLMs

### Glasserman & Lin: look-ahead bias in GPT sentiment

Status: abstract only. Link: <https://arxiv.org/abs/2309.17322>. Needed for: gap 6, phase 3.

- **Abstract says:** hiding company names reduces the bias.

### He et al.: point-in-time models

Status: abstract only. Link: <https://arxiv.org/abs/2502.21206>. Needed for: gap 6, phase 3.

- **Abstract says:** with models trained only up to a date, the bias is small.

### Gao, Jiang, Yan: a test for look-ahead bias

Status: abstract only. Link: <https://arxiv.org/abs/2512.23847>. Needed for: gap 6, phase 3.

- **Abstract says:** proposes a test; the bias can be large. This disagrees with He et al., so the thesis checks the bias itself (hidden names, PhoBERT as a comparison, periods after the model's cutoff).

## Vietnamese news studies

### Tạp chí Công Thương, 2026: investor sentiment and returns

Status: abstract only. Link: <https://tapchicongthuong.vn/tac-dong-cua-cam-xuc-nha-dau-tu-den-bien-dong-gia-va-loi-suat-co-phieu--bang-chung-tu-thi-truong-chung-khoan-viet-nam-519821.htm>. Needed for: phase 3; gaps 3 and 5.

- **Abstract says:** PhoBERT fine-tuned on CafeF news with CafeF's ticker tags; daily sentiment index; HOSE 2019–2026, 10 stocks; the effect lasts 1–2 days and bad news acts about 1.7 times more; regression in sample.
- **To check when read:** whether price limits are handled (gap 5 assumes not).

### Others

Status: abstract only. One line each in the [research directions](directions.md#what-exists-in-vietnam): VNU 2022, IJFS 2023, Thang Long University, VNUHCM JELM 2026, Emerald JED (news negativity and financial distress; to check whether look-ahead bias is handled).
