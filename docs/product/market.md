# Market and needs

Stages 1–2 of the [product process](process.md). Desk research,
2026-11-30 to 2026-12-05. Prices and features change, so check the
linked page before quoting.

## Method

1. List the jobs an individual investor does, from learning to reviewing
   results, with the pains, the evidence, what they use today and the
   gap. No product in mind.
2. Score the opportunities on **need** and on **feasibility** separately,
   so what is easy to build cannot raise a need score.
3. Treat the scores as judgment from desk evidence: they pick the
   candidates, and the [experiments](experiments.md) decide between them.

Rule: a number from a survey or an article is a hypothesis until a user
confirms it; record the source and date next to it.

## Market size

| Level | Definition | Estimate |
|---|---|---|
| **TAM** | Individual trading accounts in Vietnam | 14.38 million at 2026-10-31, up 2.5 million since January; 99.8 % of domestic accounts are individuals ([VSDC via Thời báo Tài chính][acc], [CafeF][acc2]). An upper bound: one person can hold several accounts, many are dormant |
| **Weight** | Individuals' share of trading | Over 80 % of market value in 2024 ([FiinTrade via VnEconomy][fiin]) |
| **Active** | Investors who really take part | About 6 % of the population, ~6 million people, by one analyst ([24hMoney][active]); no official count |
| **SAM** | Investors who read recommendations (A) or trade often enough to review (B) | Unknown; the experiments give the first numbers |
| **SOM** | Users served during the pilot (to 2027-01-31) | Set at the gate on 2026-12-20 |

## What investors struggle with

**The index rises, the accounts do not.**

- In 2025 VN-Index rose about 41 %, yet only about 17 % of stocks beat
  it, the lowest share in over 25 years ([VnEconomy][dc17],
  [VTC News][vtc]).
- Dragon Capital *estimates*, from talks with brokers, that over 90 % of
  individual accounts made no profit or less than 10 % in 2025
  ([VietnamFinance][dc90]).
- In 2026 the index stays around 1,700–1,800 while hundreds of stocks
  fall sharply ("xanh vỏ, đỏ lòng"; [VnBusiness][xvdl]); the press calls
  investors "exhausted" ([VnExpress][tired]).
- Professionals do no better: 17 of 19 large equity funds trailed
  VN-Index in 2025 ([VnEconomy][funds]).

**Trust is missing, not data.**

- TVS survey 2026 (1,000 people, five cities): the barrier to advice is
  not its cost; 55 % see no need, 41 % trust themselves, 36 % do not want
  to share financial information, and trust is moving towards a demand
  for transparency ([Tạp chí Kinh tế Tài chính][tvs], [VnEconomy][tvs2]).
- 41 % prefer to manage their assets themselves, yet 77 % report
  difficulties doing so ([VCCI, 7/2025][self]).
- Paid tip rooms charge millions of VND a month ([Tuổi Trẻ, 2023][rooms]);
  the State Securities Commission acts against unlicensed advice
  ([24hMoney][ssc], [VietnamFinance][t0]).
- More investors now ask AI for stock picks; the press asks who bears
  the loss ([Báo Pháp Luật, 11/2026][ai-trend], [24hMoney][ai-pick],
  [Vietstock, 10/2026][ai-loss], [Dân trí, 8/2026][ai-liab]).

**Investors do not know their own results.** Investors' estimates of
their past returns ran 11.5 points a year above the actual ones and were
almost unrelated to them, so they cannot learn from their mistakes
([Glaser & Weber, 2007][gw]).

**Not a pain:** tax. The 0.1 % tax on each sale stays under the 2025
Personal Income Tax Law from 2026-07-01 and the broker withholds it
([Thư viện Pháp luật][tax]).

## The investor's jobs

| Job | Pain and evidence | Used today | Gap |
|---|---|---|---|
| Learn, get started | Weak basics; 2.5 million new accounts in 2026 | YouTube, TikTok, courses, brokers | Low: free and plentiful |
| Find ideas ("what to buy") | Overload, no way to tell whom to trust; tip rooms, scams, AI picks | Broker calls, press, groups, chatbots | **High for checking sources:** no one scores calls in the open |
| Analyse a stock | Financial statements are hard | Simplize, FireAnt, Vietstock, broker AI | Low: crowded, AI is filling it |
| Place orders | — | Brokers | None (needs a licence) |
| Follow the market daily | Time, noise | Broker apps and pushes, press, Finhay, DNSE Ensa | Low: crowded, free |
| Cut losses, use margin | Hard to cut losses; exhaustion | Margin alerts, conditional orders | Medium; close to advice |
| **Review results** | Behind the index without knowing why | Realised P/L per broker app, home-made Excel | **High:** no neutral tool found across brokers and against the index; brokers earn on trading and margin |
| Pay tax | Withheld by the broker | Brokers | None |
| Allocate long term (funds, ETFs) | 76 % lean to property and gold (TVS 2026) | Fmarket, Finhay, funds | Medium; close to advice |

## Opportunities

Scores 1–5. **Need** = pain · evidence · gap · frequency · willingness to
pay. **Feasibility** = data · legal · effort in 8 weeks · fit with the core ·
reach.

| Opportunity | Need | Feasibility | Total |
|---|---|---|---|
| **A. Score recommendations** (brokers, AI) | 4·3·4·3·2 = 16 | 3·4·3·5·4 = **19** | **35** |
| **B. Review one's own results** against VN-Index | 5·4·4·2·2 = **17** | 3·3·3·3·3 = 15 | 32 |
| Investment simulator for beginners | 3·3·2·3·2 = 13 | 4·5·4·2·3 = 18 | 31 |
| Daily newsletter with forecasts | 2·2·2·5·1 = 12 | 4·2·5·4·2 = 17 | 29 |
| Scam check | 5·4·2·1·1 = 13 | 3·4·4·2·3 = 16 | 29 |
| AI assistant that analyses stocks | 3·3·1·4·2 = 13 | 3·2·3·4·2 = 14 | 27 |

- B has the strongest need; A is the most feasible, mainly because it
  fits the core and users need not send personal data.
- A and B share one engine (VN rules, costs, a benchmark), so the product
  is built on that engine with both as inputs ([brief](README.md#the-core-one-ledger-format-one-ruler)).
- The simulator scores well on feasibility but is not a point of
  difference: it becomes the paper ledger for the author, not a market
  claim.
- The scores are close and are judgment; the [experiments](experiments.md)
  decide which input is opened to others.

## Competitors by input

"Not found" means not found on public pages or in searches; confirm by
using the apps.

**Recommendations (A)**

| Who | What they offer | Gap |
|---|---|---|
| Vietstock report pages | Each report with symbol, rating and target in a fixed title format ([example][vs-report]) | A library, not a score |
| Stockbiz | Ratings of several brokers per stock ([VCB][sbiz]) | Side by side, not scored |
| Brokers' own reports and pushes | Some show their call history (DSC); SSI pushes "close BUY call" messages | Self-reported and selective; not comparable across brokers |
| Press | Republishes calls ("CTCK khuyến nghị gì") | No follow-up |
| Research | One study of target-price errors, on older data ([JIEM][jiem]) | Not a running score |
| Abroad | Analyst rankings such as TipRanks | Not for Vietnam |

No public scoring of Vietnamese broker calls was found.

**Own results (B)**

| Who | What they offer | Gap |
|---|---|---|
| Broker apps | Realised P/L per trade (SSI [P/L history][ssi-pl]); statements exported to Excel ([SSI][ssi-cash]) | One broker at a time; no comparison with VN-Index found |
| Finhay | AI reads the user's own portfolio, P/L of the day ([MCP][finhay-mcp]); alerts on market moves ([alerts][finhay-alert]) | Day-to-day, no review against the index found |
| DNSE Ensa | Portfolio review and news ([DNSE][dnse]) | Tied to one broker |
| Excel, trading journals | Home-made sheets; foreign journal apps | Manual; Vietnamese exports and HOSE rules not handled |

No neutral review across brokers against VN-Index was found.

**Daily market information**

| Who | Offer | Price |
|---|---|---|
| SSI iBoard Pro push (seen 2026-12-01) | ~17:45 recap, iResearch calls, marketing in the same channel | Free for clients |
| Broker daily reports ([DSC][dsc], [VNDirect][vnd]) | Market comment, stock ideas, PDF | Free for clients |
| Press ([Banker][banker], CafeF, Vietstock) | News, morning briefs | Free, ads |
| [FireAnt][fireant], [Simplize][simplize], 24hMoney | Data, charts, community | Freemium; FireAnt ≈ 97–390k VND/month |
| Broker AI ([StockGuru][stockguru], [VTV][vtv], MBS Dolphin) | Chat on demand | Free for clients |

Brokers lead with the top three at 32.7 % of HOSE brokerage value in Q3
2026 ([Thời báo Tài chính][share]); app features in [CafeF, 11/2026][apps].
Their business is trading fees and margin, which is why a neutral
measure of results is unlikely to come from them.

## Legal limits

- **Advice:** investment advice needs a licence from the State Securities
  Commission ([24hMoney][ssc]). The product describes past decisions and
  published calls; it makes no calls of its own.
- **Naming brokers:** scores are factual, from a published method, with
  links to the original reports and a way for a broker to reply. No
  report text is republished.
- **Data:** redistributing exchange data needs a licence; during the pilot prices are for personal and research use, and public pages show
  derived scores only.
- **Personal data:** the Personal Data Protection Law 2025 applies from
  2026-01-01 ([Law 91/2025/QH15][pdp]); see the
  [brief](README.md#personal-data).

## Threats

- A broker can add a yearly review for its own clients; the difference
  left is several brokers, the same ruler and independence.
- If a source's accuracy is not persistent, the scorecard's message
  becomes "no one is right consistently; do not pay for tips". Still
  useful, less engaging.
- Arena prices are only partly back-adjusted: long horizons and stock
  dividends need care.
- Investors who are losing may avoid looking at their results
  *(hypothesis; ask in interviews)*.

## Next

- Use the apps: SSI's P/L and export, one other broker's export, DNSE
  Ensa, Finhay; note whether any compares with VN-Index.
- Read the terms and `robots.txt` of Vietstock, Stockbiz and the brokers'
  research pages before collecting calls.
- Check whether securities-account data is "sensitive" under the 2025
  law and Decree 356/2025.

[acc]: https://thoibaotaichinhvietnam.vn/so-luong-tai-khoan-nha-dau-tu-dat-14-4-trieu-tai-khoan-tinh-den-cuoi-thang-10-2026-206477.html
[acc2]: https://cafef.vn/viet-nam-co-them-25-trieu-tai-khoan-chung-khoan-tu-dau-nam-188261105151047551.chn
[active]: https://24hmoney.vn/news/tai-khoan-chung-khoan-vuot-13-trieu-vi-sao-thanh-khoan-van-chua-bung-no-c1a2798452
[fiin]: https://vneconomy.vn/fiintrade-nha-dau-tu-ca-nhan-mua-rong-gan-78-000-ty-nam-2024-nhung-phan-lon-du-dinh.htm
[dc17]: https://vneconomy.vn/tong-giam-doc-dragon-capital-nam-2025-chi-17-co-phieu-chien-thang-vn-index-muc-thap-nhat-lich-su.htm
[vtc]: https://vtcnews.vn/chung-khoan-tang-hon-40-mot-nam-vi-sao-nhieu-nha-dau-tu-van-thua-lo-ar998903.html
[dc90]: https://vietnamfinance.vn/chung-khoan-tang-manh-nhung-hon-90-nha-dau-tu-khong-co-lai-d139389.html
[xvdl]: https://vnbusiness.vn/vn-index-di-ngang-nha-dau-tu-van-thua-dam-vi-xanh-vo-do-long.html
[tired]: https://vnexpress.net/nha-dau-tu-chung-khoan-kiet-suc-5149348.html
[funds]: https://vneconomy.vn/vi-sao-hieu-suat-17-quy-mo-thua-xa-vn-index.htm
[tvs]: https://tapchikinhtetaichinh.vn/suc-khoe-tai-chinh-nha-dau-tu-viet-khong-chi-la-cau-chuyen-quy-mo-tai-san-161436.html
[tvs2]: https://vneconomy.vn/bat-dong-san-nam-trong-nhom-tai-san-chiem-87-danh-muc-dau-tu.htm
[self]: https://www.vcci.com.vn/tin-tuc/xuong-tien-theo-thoi-quen-va-thich-tu-lo-nha-dau-tu-viet-thieu-niem-tin-vao-chuyen-gia-tu-van
[rooms]: https://tuoitre.vn/nong-cac-hoi-nhom-online-dau-tu-chung-khoan-can-than-bi-xoay-mong-mong-20230806233524315.htm
[ssc]: https://24hmoney.vn/news/ubcknn-tuyen-chien-voi-van-nan-tu-van-chui-tren-mang-xa-hoi-c1a2773453.html
[t0]: https://vietnamfinance.vn/ubcknn-nhieu-hoi-nhom-tren-zalo-facebook-loi-keo-nha-dau-tu-giao-dich-co-phieu-t0-d82115.html
[ai-trend]: https://doanhnhan.baophapluat.vn/xu-huong-dung-ai-tu-van-co-phieu-gia-tang-khi-thi-truong-giam-diem-chuyen-gia-canh-bao-rui-ro-neu-pho-mac-quyet-dinh.html
[ai-pick]: https://24hmoney.vn/news/ai-chon-co-phieu-ai-chiu-lo-c1a2861611.html
[ai-loss]: https://vietstock.vn/2026/10/nha-dau-tu-chung-khoan-ngam-trai-dang-vi-tin-loi-ai-3355-1502562.htm
[ai-liab]: https://dantri.com.vn/kinh-doanh/dung-ai-tu-van-mua-co-phieu-nha-dau-tu-thua-lo-ai-chiu-trach-nhiem-20260821183529336.htm
[gw]: https://ideas.repec.org/p/xrs/sfbmaa/07-70.html
[tax]: https://thuvienphapluat.vn/ma-so-thue/phap-luat-thue/tu-172026-chuyen-nhuong-chung-khoan-nop-thue-tncn-bao-nhieu-phan-tram-218598.html
[vs-report]: https://finance.vietstock.vn/bao-cao-phan-tich/14727/bsr-khuyen-nghi-mua-voi-gia-muc-tieu-25000-dongco-phieu.htm
[sbiz]: https://stockbiz.vn/ko/markets/research?ma=VCB&trang=5
[jiem]: https://vjol.info.vn/jiem/article/download/132309/108721/
[ssi-pl]: https://www.ssi.com.vn/en/individual-customer/pl-history-web
[ssi-cash]: https://www.ssi.com.vn/en/individual-customer/cash-statement-web
[finhay-mcp]: https://www.finhay.com.vn/mcp-chung-khoan-nao-cho-phep-ai-doc-danh-muc-dau-tu-ca-nhan
[finhay-alert]: https://www.finhay.com.vn/en/canh-bao-bien-dong-thi-truong-voi-ai-agent-ready
[dnse]: https://www.dnse.com.vn/
[dsc]: https://dsc.com.vn/bao-cao-phan-tich/chung-khoan-hom-nay-bao-cao-cap-nhat-hang-ngay
[vnd]: https://vndirect.com.vn/cmsupload/beta/Format-tieng-viet-bao-cao-daily-ngay-05.02.2026.pdf
[banker]: https://www.banker.vn/chung-khoan-7-6
[fireant]: https://fireant.vn/goi-hoi-vien
[simplize]: https://simplize.vn/
[stockguru]: https://baodautu.vn/stockguru---ai-advisor-dau-tien-duoc-thiet-ke-rieng-cho-thi-truong-chung-khoan-viet-nam-d330446.html
[vtv]: https://vtv.vn/ai-tro-thanh-tro-ly-cua-nha-dau-tu-100260625150817526.htm
[share]: https://thoibaotaichinhvietnam.vn/thi-phan-moi-gioi-quy-iii-vps-giu-ngoi-dau-ssi-va-tcbs-bam-sat-204889.html
[apps]: https://cafef.vn/vua-thi-phan-chua-chac-la-vua-trai-nghiem-6-app-chung-khoan-tung-vu-khi-cai-ten-nao-se-chiem-linh-man-hinh-dien-thoai-cua-nha-dau-tu-188261119080620009.chn
[pdp]: https://thuvienphapluat.vn/van-ban/Cong-nghe-thong-tin/Luat-Bao-ve-du-lieu-ca-nhan-2025-91-2025-QH15-625628.aspx
