# Research directions

Status: **ideas closed on 2026-12-16; re-ordered on 2026-12-18; core
set on 2026-12-20** to match the [product timeline](../product/process.md).
No new ideas are added until the data check below is done.

## The core (2026-12-20)

**Question:** does public information, broker recommendations first and
press news second, forecast the excess return of Vietnamese stocks over
VN-Index better than prices alone, at which horizon (1 to 63 sessions)
and for which kind of information?

| Layer | Work | Product | Thesis |
|---|---|---|---|
| Data | Collection; LLM extraction from PDF reports with precision and recall; news linked to tickers, mapped to sessions, duplicates merged | Scorecard with a link to every source | Data chapter |
| Measure | Excess return from 5 sessions before to 63 after; base rate; confidence intervals; shrinkage | Scorecard, price reaction, later news and price | Analysis: horizons and features |
| Forecast | One model per event in nested steps: price only → + call features → + report text → + press news; walk-forward with purge and embargo, DM tests between steps | Internal (public use is close to advice) | Main result |

The product shows the measured past; the thesis tests the forecast. "News
does not help" is also an answer, since the test is fixed before it is
run. The core does not depend on experiment A: recommendations and news
are public, so the thesis stands even if the product changes direction.
Most sources were read as abstracts or excerpts only: read the full text
before citing them in the thesis.

## Why this document

The supervisor asked for a problem with more technical depth (data
processing, a forecasting model) that can later become a research thesis,
and pointed to one topic: **collecting news and measuring its relation to
the market and to stocks**, studied in Vietnam but not in depth. He also
said news tends to act over the long term, and that the short term can be
tried. Still to confirm with him: news, social media or both; the market or
single stocks; long term only or both horizons.

## Press news (phase 3) and Vietnamese stocks

The last step of the model, and the supervisor's topic: how much does
press news move Vietnamese stock prices, for how long, and does it add to
the forecast?

### What exists in Vietnam

| Study | Done | Where it stops |
|---|---|---|
| [Tạp chí Công Thương, 2026][vn-ct] | Fine-tuned PhoBERT on CafeF news tagged by ticker; daily news sentiment index; HOSE 2019–2026 | Effect lasts 1–2 days; bad news ~1.7× stronger. In-sample regression, 10 stocks, relies on CafeF's own tags |
| [VNU Economics and Business, 2022][vn-vnu] | ~70,000 articles from four papers; next-day VN-Index direction with SVM and random forest | 60.1 % accuracy; index only, no tickers, classical models |
| [IJFS, 2023][vn-ijfs] | PhoBERT on ~40,000 articles, over 81 % accuracy | No significant price response; bad news changes only volatility |
| [Thang Long University, HOSE 2018–2022][vn-tl] | Press sentiment against Facebook sentiment | Press moves returns in the same period, Facebook does not; no forecast |
| [VNUHCM JELM, 2026, in press][vn-jelm] | News sentiment with technical indicators; next-day VN-Index direction; news 2019–2025 | Index only, short term |
| [Emerald JED][vn-jed] | Prompted LLM on over 80,000 Vietnamese articles; firm-level negativity | Forecasts financial distress, not returns |
| Leakage studies ([insider pre-announcements][leak-ins], [stock splits][leak-split], [M&A and dividends][leak-ma]) | Prices move before announcements | Single event types, small samples |

Labelled Vietnamese financial text is scarce ([12,000 banking samples][ds-vjst],
[5,126 sentences on foreign trading][ds-fi], [1,000 CafeF titles][ds-gh]); no
open dataset links news to tickers, publication times and prices.

### What the field cares about now

- **LLMs reading news to forecast returns:** [Lopez-Lira & Tang][llm-lt]
  (stronger in small stocks and after bad news, fading as LLMs spread);
  [Chen, Kelly, Xiu][llm-ckx] (16 markets, 13 languages, slow price response).
- **Look-ahead bias of LLMs**, still debated: [Glasserman & Lin][lab-gl]
  (anonymise company names), [He et al.][lab-he] (point-in-time models, small
  bias), [Gao, Jiang, Yan][lab-gao] (a test; bias can be large).
- **Fresh versus repeated news:** [Ke, Kelly, Xiu][kkx] learn sentiment from
  text and returns jointly; fresh news acts ~70 % more on day one.
- **Text with time series:** [MTBench][mtbench], [Fidel-TS][fidel]; text helps
  only under some conditions ([2506.21611][mm-when]).
- **Event extraction and ticker linking:** linking names to tickers is
  [still open][link].
- **Low-resource languages and emerging markets** are rarely studied
  ([Pakistan, Urdu and English][psx]).

### Short or long term

| Level | How long | Evidence |
|---|---|---|
| One item, one stock | 1–2 days; fresh news ~4 days | [Heston & Sinha][hs]; Vietnam: [Công Thương][vn-ct] |
| News flow by week | About a quarter | [Heston & Sinha][hs] |
| Press mood, whole market | Pressure, then reversal | [Tetlock, 2007][tetlock] |
| Topics the press covers | Months, business cycle | [Bybee, Kelly, Manela, Xiu][bkmx] |

So the horizon is measured, not chosen: abnormal return at 1, 5, 20 and 63
sessions.

### Gaps in the Vietnamese work

1. Only good, bad or neutral: no event types, no ticker linking of its own,
   no merging of the same story across sites.
2. Daily only: publication time is not mapped to the session (before the
   open, during, after the close).
3. Correlation in sample on a few stocks: no walk-forward test, no comparison with a price-only model, no fees, T+2 or price limits.
4. Direction of cause untested at scale: how much of the move happens before
   the news is published.
5. Price limits ignored: a limit hit truncates the reaction and spreads it
   over several sessions.
6. No study found of LLMs on Vietnamese news with look-ahead controls.
7. No study found that tests news at monthly or quarterly horizons out of
   sample, the horizon where the supervisor expects the effect. Work is
   crowding into the short term (next-day index direction, 2026).

### Plan in three parts

1. **Data:** collect CafeF, Vietstock and HOSE/HNX disclosures (the source,
   with exact times); merge duplicates and mark fresh news; link to tickers;
   map times to sessions; classify event type and sentiment (PhoBERT as the
   baseline, an LLM as a comparison). Output: an open dataset of news linked
   to tickers, times and prices.
2. **Impact:** abnormal return against VN-Index from 5 sessions before to
   1, 5, 20 and 63 sessions after; by event type, sentiment, freshness and
   limit hits; news aggregated by week and month against VN-Index and sectors
   for the long term.
3. **Forecast:** add news features to the [price-only forecaster][strategy]
   (accuracy 0.447 against 0.420 for the baseline); same walk-forward with
   purge and embargo, Diebold–Mariano tests, a backtest with fees, T+2 and
   price limits; company names hidden when an LLM is used.

Scope: press first, social media later; VN30 first, then VN100; 2019–2026.

Link to the product: in phase 3, news linked to tickers becomes context on
each stock page ("news and price", description, no advice) and a feature of
the call-level model. Broker recommendations, the product's core, are the
first and cleanest event type in the news stream, scored with the same
ruler; press news extends them.

### LLM cost (estimated 2026-12-21)

The thesis needs no paid model: rules, PhoBERT and a free Colab GPU cover every step, and an LLM is a comparison. Where an LLM helps is extraction, which is less exposed to look-ahead bias than sentiment, because the facts are in the text.

| What | When | Volume | Haiku 5.5, batch | Sonnet 5.5, batch |
|---|---|---|---|---|
| Calls from broker reports: ticker, broker, date, rating, target and price | Phases 1–2 | About 7,300 reports, first page about 3,000 tokens | About $1–2 | About $25 |
| News: tickers, event type, fresh or repeated, sentiment | Phase 3 | About 500,000 articles, title and lead about 400 tokens, 30 tokens out | About $14 | About $275 |
| LLM against PhoBERT, look-ahead checks | Phase 3 | A sample of 10,000–20,000 articles | A few dollars | Tens of dollars |

Prices from the list of 2026-11-03 (per million tokens, input / output): Haiku 5.5 $0.10 / $0.50, Sonnet 5.5 $2 / $10, Opus 5.5 $4 / $20; the Batch API halves them. Check them before a run. Full articles instead of the lead (about 1,500 tokens) multiply input by about four; Opus 5.5 always thinks and bills thinking as output; Vietnamese text may take more tokens than English.

To keep it low: rules first (HOSE puts the ticker in the title, Vietstock lists related tickers, report titles often carry the rating and target); send only articles that name a listed company; hand-label about 200 reports and 300 articles, compare Haiku with Sonnet on them, and keep Haiku if it is accurate enough (the same sample gives the extraction accuracy the thesis reports); run 100 items first and read the real bill. Expected total for the thesis: under $100, most of it in phase 3.

## Alternatives (not studied yet)

Kept as a reserve. Literature not checked except where noted.

| # | Problem | Technical part | Data |
|---|---|---|---|
| 1 | Detect pumped or manipulated stocks | Anomaly detection on price, volume and rumours; labels from the State Securities Commission's public sanctions | Needs volume, which Arena lacks |
| 2 | Score and read broker research reports | Extract rating, target and arguments from PDFs; target accuracy, optimism, herding; which reports turn out right | Vietstock PDF archive; continues experiment A |
| 3 | News spillover across related stocks | Graph of parent, subsidiary, owner and supply links; graph neural network | Ownership from annual reports |
| 4 | Forecast limit hits and limit streaks | Rare-event classification; magnet effect | Daily prices only: possible now |
| 5 | Forecast large market drops | Press mood, margin debt, foreign flows; monthly | Margin debt is quarterly: few points |
| 6 | Nowcast quarterly earnings | Sector news and macro series; price reaction to the surprise | Financial statements; per sector |
| 7 | Foreign and proprietary flows and prices | Time-series models, out-of-sample causality | Daily net flows; less new |

Chosen combination (2026-12-18, reframed 2026-12-20 as [the core](#the-core-2026-12-20)):
**2 as the first information type**, since it is the product's scorecard
and its data come structured (ticker, rating, target and date in the
report title); press news as the last step of the model in phase 3; 4 as
a small study on existing data if time allows. Why:

- A news pipeline (collection, merging duplicates, ticker linking,
  mapping times to sessions) takes months.
- Vietnamese work on recommendations stops at description. At least four
  studies exist: [optimism bias][rec-rwe], [no better than random
  picking][rec-ftu], [target-price errors][rec-hcmiu] and [JIEM][rec-jiem];
  all on older data, none uses the report text, none forecasts.
- Abroad, the text of analyst reports read by an LLM forecasts 12-month
  returns beyond the analysts' numbers ([Lv, 2025][rec-lv], 1.2 million
  reports); revisions carry more information than reiterations
  ([2411.13813][rec-info]). The PDFs that phase 1 reads for extraction
  give these features at no extra collection cost.

Plan for 2, by phase of the [timeline](../product/process.md):

1. **Data (phase 1):** reports of 4–8 brokers for 2024–2026, back to 2019
   if the archive allows; rules on titles and an LLM on the PDFs;
   precision and recall on about 100 calls checked by hand.
2. **Impact and model v1 (phase 2):** abnormal returns from 5 sessions
   before to 1, 5, 20 and 63 after a call, with T+2, price limits and
   pre-publication drift; shrinkage of small-sample hit rates and
   persistence of scores; the call-level model in nested steps (price
   only → + call features → + report text), walk-forward with purge and
   embargo, Diebold–Mariano tests.
3. **News (phase 3):** press news and disclosures added as the last step
   of the same model; a monthly news index against sectors and VN-Index;
   accuracy and optimism of target prices; consensus and herding.

## Next steps

1. Present the order to the supervisor: recommendations first as the
   cleanest news event, press news as the extension; confirm source, level
   and horizon for phase 3.
2. Read Vietstock's terms before collecting reports (phase 1).
3. Data check for news, before phase 3: one month of CafeF and Vietstock
   news for VN30; publication time to the minute, depth of the archive,
   terms of use, and whether HOSE disclosures can be collected.
4. The personal ledger (B) is parked behind a waiting list
   ([timeline](../product/process.md#parked-and-when-they-reopen)).

[vn-ct]: https://tapchicongthuong.vn/tac-dong-cua-cam-xuc-nha-dau-tu-den-bien-dong-gia-va-loi-suat-co-phieu--bang-chung-tu-thi-truong-chung-khoan-viet-nam-519821.htm
[vn-vnu]: https://js.vnu.edu.vn/EAB/article/view/4715
[vn-ijfs]: https://ideas.repec.org/a/gam/jijfss/v11y2023i3p101-d1212361.html
[vn-tl]: https://science.thanglong.edu.vn/index.php/vola/article/view/135
[leak-ins]: https://econpapers.repec.org/RePEc:hal:journl:hal-04133742
[leak-split]: https://rzeckhauser.scholars.harvard.edu/resource/stocksplitstoprofitinsidertradingpdf
[leak-ma]: https://pmc.ncbi.nlm.nih.gov/articles/PMC11033142
[ds-vjst]: https://vjst.vast.vn/jcc/article/view/22428
[ds-fi]: https://stdjelm.scienceandtechnology.com.vn/index.php/stdjelm/article/view/1548
[ds-gh]: https://github.imc.re/209sontung/Vietnamese-stock-article-classification
[llm-lt]: https://arxiv.org/abs/2304.07619
[llm-ckx]: https://jacobslevycenter.wharton.upenn.edu/wp-content/uploads/2024/09/Kelly-WhartonJL.pdf
[lab-gl]: https://arxiv.org/abs/2309.17322
[lab-he]: https://arxiv.org/abs/2502.21206
[lab-gao]: https://arxiv.org/abs/2512.23847
[kkx]: https://www.nber.org/papers/w26186
[mtbench]: https://arxiv.org/abs/2503.16858
[fidel]: https://arxiv.org/abs/2509.24789
[mm-when]: https://arxiv.org/html/2506.21611v2
[link]: https://arxiv.org/abs/2407.15788
[psx]: https://arxiv.org/abs/2410.00024
[hs]: https://www.federalreserve.gov/econresdata/feds/2016/files/2016048pap.pdf
[tetlock]: https://www.columbia.edu/~pt2238/papers/Tetlock_Media_Sentiment_JF.pdf
[bkmx]: https://www.nber.org/papers/w29344
[strategy]: ../strategy/README.md
[vn-jelm]: https://stdjelm.scienceandtechnology.com.vn/index.php/stdjelm/article/view/1687
[vn-jed]: https://www.emerald.com/jed/article/27/4/309/1311889/Investor-negativity-derived-from-news-shapes-firm
[rec-rwe]: https://sciedupress.com/journal/index.php/rwe/article/view/19866
[rec-ftu]: https://docs.google.com/document/d/1IzLClCwV_mLWbXHLu78kjnXSXdXsjCFa/export?format=pdf
[rec-hcmiu]: https://keep.hcmiu.edu.vn/handle/123456789/3719
[rec-jiem]: https://vjol.info.vn/jiem/article/download/132309/108721/
[rec-lv]: https://arxiv.org/abs/2502.20489
[rec-info]: https://arxiv.org/abs/2411.13813
