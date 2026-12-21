# Market and needs

Stages 1–2 of the [product process](process.md). Desk research,
2026-11-30 to 2026-12-05. Prices and features change, so check the
linked page before quoting.

## Method

1. List the jobs an individual investor does, from learning to reviewing
   results, with the pains, the evidence, what they use today and the
   gap. No product in mind.
2. Pick the jobs with a high gap as the opportunities.
3. Treat the choice as judgment from desk evidence: it picks the
   candidates, and the [experiments](experiments.md) decide between them.

Rule: a number from a survey or an article is a hypothesis until a user
confirms it; record the source and date next to it.

## Market size

| Level | Definition | Estimate |
|---|---|---|
| **TAM** | Individual trading accounts in Vietnam | 14.67 million at 2026-11-30 (281,000 opened in November), 14.61 million of them domestic; 99.8 % of domestic accounts are individuals ([VSDC via Thời báo Tài chính][acc-nov], [CafeF][acc2]). An upper bound: one person can hold several accounts, many are dormant |
| **Weight** | Individuals' share of trading | Over 80 % of market value in 2024 ([FiinTrade via VnEconomy][fiin]) |
| **Active** | Investors who really take part | About 6 % of the population, ~6 million people, by one analyst ([24hMoney][active]); no official count |
| **SAM** | Investors who read recommendations (A) or trade often enough to review (B) | Unknown; the experiments give the first numbers |
| **SOM** | Users the product can reach first | Not estimated: no basis before launch; the experiments give the first numbers |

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

**Whether investors know their own results is untested.** The only study
found is on German investors, so it is not used here; interview and
experiment B record each investor's guess against the actual result.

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

The two jobs with a **high gap** are the opportunities:

- **A. Score broker recommendations**, under "find ideas".
- **B. Review one's own results** against VN-Index, under "review
  results".

A and B share one engine (VN rules, costs, a benchmark), so the product
is built on that engine with both as inputs ([brief](README.md#the-core-one-ledger-format-one-ruler)).
The other jobs are crowded, close to licensed advice, or not a pain. A
simulator for beginners is not a point of difference: it becomes the
paper ledger for the author, not a market claim. This is judgment from
desk evidence; the [experiments](experiments.md) decide which input is
opened to others.

## Competitors by input

"Not found" means not found on public pages or in searches; confirm by
using the apps.

**Recommendations (A)**

| Who | What they offer | Gap |
|---|---|---|
| Vietstock report pages | Each report with symbol, rating and target in a fixed title format ([example][vs-report]) | A library, not a score |
| Simplize | Reports per stock with date, source, rating and target; the full table in the app ([reports][simplize-rep]) | A library, not a score; it holds the data to add one |
| Stockbiz | Ratings of several brokers per stock ([VCB][sbiz]) | Side by side, not scored |
| Brokers' own reports and pushes | Some show their call history (DSC, [ABS][abs-review]); FPTS reports its strategy portfolios against VN-Index, with mixed results (one at −12.5 % while VN-Index rose 9.5 %, [FPTS][fpts]); SSI pushes "close BUY call" messages | Self-reported and selective; not comparable across brokers |
| Press, blogs | Republishes calls ("CTCK khuyến nghị gì"); one blogger pooled 7,315 reports of 12 brokers to track valuations ([24hMoney][rep7315]) | No follow-up, no score |
| Research | At least four studies: optimism bias, no better than random picking, target-price errors ([JIEM][jiem]; list in [research directions](../research/directions.md)) | Descriptive, older data; not a running score |
| Abroad | [TipRanks][tipranks] (US) ranks analysts by success rate, average return and statistical significance over one year; [Trendlyne][trendlyne] (India) tags each report "target met" | Not for Vietnam; proves the category |

No public scoring of Vietnamese broker calls was found (2026-12-20).
Having the data is not the advantage, since Simplize already does; the
method (base rate, costs, confidence intervals, rules fixed before
scoring) and independence are.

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

## Market structure (checked 2026-12-20)

- **HNX → HOSE:** 299 listed HNX stocks trade on HOSE from 2026-12-28,
  at ±7 % from the first session (not the ±20 % of a new listing); last
  HNX session 12-23, halted 12-24 and 12-25; HNX-Index and HNX30 stop;
  the stocks join VN-Index in their first session; HOSE splits into a
  Prime and a Standard board ([24hMoney][hnx-7], [Báo Pháp Luật][hnx-300]).
- **FTSE:** Vietnam is a Secondary Emerging market from 2026-09-21; index
  weight phases in over four steps to 2027-09-20 ([Báo Pháp Luật][ftse]).
  Inclusion dates are information events too.
- **T+0 and short selling:** not before the second half of 2027, possibly
  2028, per VSDC in 2026-06 ([Người Quan Sát][t0-date]); the ruler keeps
  T+2.

## Legal limits

- **Advice:** investment advice needs a licence from the State Securities
  Commission ([24hMoney][ssc]); since 2026-05 it watches brokers' staff on
  social media more closely ([The Leader][ssc-2026]), and fines follow
  Decree 155/2020. No rule specific to AI was found. The product describes past decisions and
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
[acc-nov]: https://thoibaotaichinhvietnam.vn/thi-truong-chung-khoan-co-hon-14-66-trieu-tai-khoan-giao-dich-208011.html
[simplize-rep]: https://simplize.vn/analysis-report
[abs-review]: https://www.abs.vn/wp-content/uploads/2026/01/202601-BCCL-Thang-1.pdf
[fpts]: https://file.fpts.com.vn/FileStore2/File/2026/02/12/SectorMomentumFeb2026_1f11bf58.pdf
[rep7315]: https://24hmoney.vn/news/7315-bao-cao-phan-tich-he-lo-dieu-gi-c30a2766689.html
[tipranks]: https://www.tipranks.com/glossary/h/how-analysts-are-ranked
[trendlyne]: https://trendlyne.com/posts/4178052/chart-of-the-week-the-biggest-hits-and-misses-by-analysts-over-the-past-year
[hnx-7]: https://24hmoney.vn/news/hose-thong-nhat-bien-do-7-sau-khi-tiep-nhan-co-phieu-niem-yet-hnx-c1a2869515.html
[hnx-300]: https://doanhnhan.baophapluat.vn/gan-300-co-phieu-chuyen-tu-hnx-sang-hose-tu-ngay-28-12-ap-dung-bien-do-gia-7-ngay-phien-dau.html
[ftse]: https://doanhnhan.baophapluat.vn/chinh-thuc-ftse-russell-xac-nhan-nang-hang-chung-khoan-viet-nam-len-thi-truong-moi-noi-tu-thang-9-2026.html
[t0-date]: https://nguoiquansat.vn/lanh-dao-vsdc-tiet-lo-thoi-diem-trien-khai-t-0-va-ban-khong-297283.html
[ssc-2026]: https://theleader.vn/ubck-yeu-cau-cong-ty-chung-khoan-kiem-soat-moi-gioi-khuyen-nghi-tren-mang-xa-hoi-d45893.html
