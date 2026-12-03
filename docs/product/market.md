# Market and competitors

Stage 1 of the [product process](process.md). Desk research, 2026-11-30;
prices and features change, so check the linked page before quoting.

## Market

- AI is now part of how retail investors read the market, and trust is
  the open problem: press in 2026 reports losses from following AI advice
  and asks who is liable ([Vietstock, 10/2026][ai-loss],
  [Dân trí, 8/2026][ai-liab], [Dân trí, 11/2026][ai-use]).

## Market size

Rough funnel, to be refined; only the top line has a source.

| Level | Definition | Estimate |
|---|---|---|
| **TAM** | Individual trading accounts in Vietnam | 14.38 million accounts at 2026-10-31, up 2.5 million since January, 99.8 % of domestic ones held by individuals ([VSDC via Thời báo Tài chính][acc], [CafeF][acc2]). An upper bound: one person can hold several accounts, and many are dormant |
| **SAM** | Individuals who trade at least monthly, follow the market after work and read Telegram | Unknown. One analyst puts the investors who really take part at 5.8–6 % of the population ([24hMoney][active]), i.e. about 6 million people; no official count of active accounts exists. Telegram is only the fourth messaging app in Vietnam after Zalo, WhatsApp and QQ ([VnExpress][msg]), so the Telegram share of them is smaller still |
| **SOM** | Users we can serve and support during the thesis | 10 users, 5 active on a typical trading day, by 2027-01-31 (the brief's target) |

The SAM is the number that matters for a business case; it stays an
order of magnitude until the interviews and an active-account figure
narrow it.

## Demand

| Factor | What we know | What it means for the product |
|---|---|---|
| **Substitutes** | The broker app's price board and evening push, Facebook and Zalo groups, CafeF/Vietstock, AI chatbots; 41 % of investors prefer to manage their assets themselves, yet 77 % report difficulties doing so ([VCCI, 7/2025][self]) | The need is a self-directed investor who wants help reading the market, not someone to decide for them |
| **Behaviour change** | Retail investors now ask AI about stocks, and the press reports losses and the question of liability ([Market](#market)) | An honest track record and "no buy/sell calls" are what an AI chatbot does not give |
| **Seasonality** | Volume falls before Tết (HNX traded value −23.6 % in 2/2026, 15 sessions) ([VnEconomy][tet]), in summer and during the 2026 World Cup ([CafeF][wc]), and in tight-credit spells such as Q2 2026 ([VnEconomy][q2]) | DAU will dip in quiet months for reasons that are not the product: compare DAU with market volume, and read retention over at least a quarter |
| **Laws and infrastructure** | Investment advice needs a licence from the State Securities Commission, which is acting against unlicensed advice on social media and has fined a company for it ([24hMoney][ssc], [VietnamFinance][t0]); data redistribution needs a licence; brokers now offer data APIs to clients (SSI FastConnect) | Describe, never recommend; personal-use data during the thesis; a data licence before any public launch |

## Market intelligence

Where each kind of fact comes from, following the four groups of the
course cheat sheet.

| Group | Sources | Used for |
|---|---|---|
| **Market** | VSDC monthly account counts, HOSE/HNX monthly trading reports, DataReportal Digital Vietnam, the State Securities Commission | Size, seasonality, rules |
| **Competitors** | Their own sites and price pages, broker market-share reports, app-store reviews, using their apps for a week | The competitor table, the gap |
| **Customers** | Interviews and the survey ([interviews](interviews.md)), the 👍/👎 and 1–5 scores in the newsletter, DAU and retention | Needs, segments, every product decision |
| **Other** | Industry surveys (TVS, TVAM), academic papers on Vietnamese retail investors, the business press | Context and hypotheses, checked in interviews before use |

Rule: a number from a survey or an article is a hypothesis until a user
confirms it; record the source and date next to it.

## Competitors

| Product | What it offers the daily reader | Price | Weakness for our user |
|---|---|---|---|
| SSI iBoard Pro push notifications (seen 2026-12-01) | ~17:45: end-of-day market recap ("Cầu chủ động dẫn dắt…"); iResearch buy/close calls ("Đóng khuyến nghị MUA BID – Chốt lời"); marketing in the same channel (referral gifts, "Mua định kỳ") | Free for clients | Recap of a session already over, not a plan for the next; same text for every client; calls without their hit rate; ads mixed in train users to ignore the channel |
| Other broker daily reports (DSC, VNDirect, …) | Market comment and stock ideas, PDF or web ([DSC example][dsc]) | Free for clients | Long, generic, one per broker; recommendations without a track record |
| Financial press (CafeF, Vietstock, Tin nhanh Chứng khoán, Banker) | News and morning briefs ([Banker][banker]) | Free, ads | Volume without a filter; not about *your* holdings |
| FireAnt | Price board, charts, news, community; paid tiers ([plans][fireant]) | Free; paid ≈ 97–390k VND/month on 24-month plans | A tool to explore, not a two-minute brief; needs skill |
| Simplize | Stock valuation and analysis "in 3 minutes" ([site][simplize]) | Freemium (not checked) | Stock by stock; no daily market view |
| 24hMoney | News, community posts, market data | Freemium (not checked) | Social feed, mixed quality |
| Broker AI assistants (VPBankS StockGuru, DNSE chatbot) | Chat answers, portfolio news ([StockGuru][stockguru], [VTV][vtv]) | Free for clients | Tied to one broker; answers on demand, no daily habit; liability unclear |
| General chatbots (ChatGPT, Gemini, Claude) | Any question, increasingly with live data | Free or paid | Not built for Vietnamese data; no audited record |
| Tip groups on Zalo, Telegram, Facebook | "Hot stock" calls before the open | Free or fee | Unlicensed, often manipulation; warned against by the SSC ([24hMoney][ssc]) |

## Brokers in detail

Brokers are the closest competitors: free, already on the user's phone.
Top 10 by HOSE brokerage share, Q3 2026: VPS 11.54%, SSI 11.09%, TCBS
10.03%, then Vietcap, HSC, MBS, VNDirect, KIS, Mirae Asset, VPBankS
([Thời báo Tài chính][share]). App features from [CafeF, 11/2026][apps]
unless linked otherwise.

| Broker (app) | What it gives retail clients | AI | Gap for market-radar |
|---|---|---|---|
| VPS (SmartOne) | Largest client base; trading focus, agreed-price trades | None reported | No daily brief found |
| SSI (iBoard Pro) | Evening recap push, iResearch buy/close calls, configurable home screen | None reported | See the SSI row above: after the close, generic, ads mixed in |
| TCBS (TCInvest) | iCopy (copy other investors), iTracker strategy portfolios, bonds and funds | None reported | Strategies, not a daily read; recommendations come with no public hit rate ([example][tcbs]) |
| VNDirect (DGO) | Daily PDF market report with tables of target prices ([example][vnd]); chat or call an adviser in the app | None reported | Long PDF for desktop, not a phone read |
| MBS (MBS Mobile) | Dolphin AI ("Cá heo bạc tỷ"): Q&A, stock assessment, sector money flow; Pro-Advice adviser choice | Yes | Answers when asked; no push habit |
| DNSE (Entrade X) | Free trading; Ensa AI assistant (indicators, portfolio review, 24/7 news); "Ý tưởng đầu tư" stock ideas ([DNSE][dnse]) | Yes | Closest to us: portfolio review plus news; still broker-tied, no audited forecast record |
| VPBankS | StockGuru agentic AI adviser ([Báo Đầu tư][stockguru]) | Yes | Chat on demand, liability questions |
| Vietcap, HSC, KIS, Mirae Asset | Research reports for clients | Not found | Not checked in detail |

**What this means**

- Every broker covers *market data and recommendations*; the AI ones
  (MBS, DNSE, VPBankS) are chat you have to open. None was found sending
  a short, personal daily brief with a forecast for the next session and
  a public track record.
- DNSE Ensa is the one to watch: portfolio review and news are close to
  our "your holdings" section. Try it before the interviews.
- A broker's push channel also carries marketing (seen at SSI), and its
  business is trading fees; a neutral brief is a real difference.

## The gap

No product in the tables is all three of the
[positioning](README.md#positioning) words, and personal on top:

1. **Short:** a two-minute read pushed to the phone, with the forecast
   for tomorrow.
2. **Objective:** forecasts published before the outcome with their full
   track record (the forward test on the `data` branch); not tied to a
   broker, no tips, nothing to sell.
3. **Timely:** the evening of the session, not the next morning.

Plus **personal**: what changed for the stocks *I* hold. These are what
the interviews test.

## Threats

- **Brokers** reach millions of clients for free, and their AI is
  improving. Brokerage is dominated by giants with loyal clients (the
  top three hold 32.7 % of HOSE brokerage value in Q3 2026), so the
  product stays a niche: the neutral evening read beside any broker
  app, not a replacement for it. We compete on neutrality and
  transparency, not reach.
- **Legal:** a forecast per stock can be read as a recommendation; keep
  the disclaimer and the experiment framing ([laws](#demand)).
- **Model quality:** the edge is small (1-session DM p = 0.003, none at 5
  sessions); the honest track record is the product, not a promise of
  returns.

## Next

- Use the apps for a week (FireAnt free, Simplize, one broker report, one
  AI assistant) and note what you read and skip.
- Confirm prices for Simplize and 24hMoney on their own pages.
- Ask in interviews which of these they use and why they would switch.

[acc]: https://thoibaotaichinhvietnam.vn/so-luong-tai-khoan-nha-dau-tu-dat-14-4-trieu-tai-khoan-tinh-den-cuoi-thang-10-2026-206477.html
[acc2]: https://cafef.vn/viet-nam-co-them-25-trieu-tai-khoan-chung-khoan-tu-dau-nam-188261105151047551.chn
[active]: https://24hmoney.vn/news/tai-khoan-chung-khoan-vuot-13-trieu-vi-sao-thanh-khoan-van-chua-bung-no-c1a2798452
[msg]: https://e.vnexpress.net/news/tech/tech-news/whatsapp-viber-emerge-as-vietnam-s-two-most-downloaded-applications-5001483.html
[self]: https://www.vcci.com.vn/tin-tuc/xuong-tien-theo-thoi-quen-va-thich-tu-lo-nha-dau-tu-viet-thieu-niem-tin-vao-chuyen-gia-tu-van
[tet]: https://vneconomy.vn/thang-22026-thanh-khoan-tren-hnx-giam-2359.htm
[wc]: https://cafef.vn/chuyen-gia-mirae-asset-thanh-khoan-mua-world-cup-hut-hoi-nhung-dong-tien-tren-ttck-khong-bien-mat-vi-dieu-nay-188260614225629012.chn
[q2]: https://vneconomy.vn/giam-doc-acbs-nen-uu-tien-tien-mat-de-giai-ngan-vung-re.htm
[ai-loss]: https://vietstock.vn/2026/10/nha-dau-tu-chung-khoan-ngam-trai-dang-vi-tin-loi-ai-3355-1502562.htm
[ai-liab]: https://dantri.com.vn/kinh-doanh/dung-ai-tu-van-mua-co-phieu-nha-dau-tu-thua-lo-ai-chiu-trach-nhiem-20260821183529336.htm
[ai-use]: https://dantri.com.vn/kinh-doanh/vn-index-lao-doc-nha-dau-tu-dung-ai-phan-tich-co-phieu-sao-de-bot-thua-lo-20261120184430517.htm
[dsc]: https://dsc.com.vn/bao-cao-phan-tich/chung-khoan-hom-nay-bao-cao-cap-nhat-hang-ngay
[banker]: https://www.banker.vn/chung-khoan-7-6
[fireant]: https://fireant.vn/goi-hoi-vien
[simplize]: https://simplize.vn/
[stockguru]: https://baodautu.vn/stockguru---ai-advisor-dau-tien-duoc-thiet-ke-rieng-cho-thi-truong-chung-khoan-viet-nam-d330446.html
[vtv]: https://vtv.vn/ai-tro-thanh-tro-ly-cua-nha-dau-tu-100260625150817526.htm
[t0]: https://vietnamfinance.vn/ubcknn-nhieu-hoi-nhom-tren-zalo-facebook-loi-keo-nha-dau-tu-giao-dich-co-phieu-t0-d82115.html
[ssc]: https://24hmoney.vn/news/ubcknn-tuyen-chien-voi-van-nan-tu-van-chui-tren-mang-xa-hoi-c1a2773453.html
[share]: https://thoibaotaichinhvietnam.vn/thi-phan-moi-gioi-quy-iii-vps-giu-ngoi-dau-ssi-va-tcbs-bam-sat-204889.html
[apps]: https://cafef.vn/vua-thi-phan-chua-chac-la-vua-trai-nghiem-6-app-chung-khoan-tung-vu-khi-cai-ten-nao-se-chiem-linh-man-hinh-dien-thoai-cua-nha-dau-tu-188261119080620009.chn
[tcbs]: https://bnews.vn/khuyen-nghi-tang-ty-trong-co-phieu-tch-pvs-nam-giu-pvt-va-ctr/442709.html
[vnd]: https://vndirect.com.vn/cmsupload/beta/Format-tieng-viet-bao-cao-daily-ngay-05.02.2026.pdf
[dnse]: https://www.dnse.com.vn/
