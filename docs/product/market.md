# Market and competitors

Stage 1 of the [product process](process.md). Desk research, 2026-11-30;
prices and features change, so check the linked page before quoting.

## Market

- 14.38 million trading accounts at 2026-10-31, 99.8% of domestic ones
  held by individuals ([details](interviews.md#desk-research-2026-11-30)).
- AI is now part of how retail investors read the market, and trust is
  the open problem: press in 2026 reports losses from following AI advice
  and asks who is liable ([Vietstock, 10/2026][ai-loss],
  [Dân trí, 8/2026][ai-liab], [Dân trí, 11/2026][ai-use]).

## Competitors

| Product | What it offers the morning reader | Price | Weakness for our user |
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

## The gap

No product in the table combines all four:

1. **Short:** a two-minute read before 09:00, pushed to the phone.
2. **Personal:** what changed for the stocks *I* hold.
3. **Honest:** forecasts with their full track record, published before
   the outcome (the forward test on the `data` branch).
4. **Neutral:** not tied to a broker, no stock tips, no selling.

This is the positioning to test in the interviews:

> For individual investors who check the market before work, market-radar
> is a morning brief that tells you in two minutes what matters for the
> market and your holdings; unlike broker reports and tip groups, every
> forecast it makes is published in advance and scored in the open.

## Threats

- **Brokers' AI** reaches millions of clients for free; we compete on
  neutrality and transparency, not reach.
- **Legal:** a forecast per stock can be read as a recommendation; keep
  the disclaimer and the experiment framing.
- **Model quality:** the edge is small (1-session DM p = 0.003, none at 5
  sessions); the honest track record is the product, not a promise of
  returns.

## Next

- Use the apps for a week (FireAnt free, Simplize, one broker report, one
  AI assistant) and note what you read and skip.
- Confirm prices for Simplize and 24hMoney on their own pages.
- Ask in interviews which of these they use and why they would switch.

[ai-loss]: https://vietstock.vn/2026/10/nha-dau-tu-chung-khoan-ngam-trai-dang-vi-tin-loi-ai-3355-1502562.htm
[ai-liab]: https://dantri.com.vn/kinh-doanh/dung-ai-tu-van-mua-co-phieu-nha-dau-tu-thua-lo-ai-chiu-trach-nhiem-20260821183529336.htm
[ai-use]: https://dantri.com.vn/kinh-doanh/vn-index-lao-doc-nha-dau-tu-dung-ai-phan-tich-co-phieu-sao-de-bot-thua-lo-20261120184430517.htm
[dsc]: https://dsc.com.vn/bao-cao-phan-tich/chung-khoan-hom-nay-bao-cao-cap-nhat-hang-ngay
[banker]: https://www.banker.vn/chung-khoan-7-6
[fireant]: https://fireant.vn/goi-hoi-vien
[simplize]: https://simplize.vn/
[stockguru]: https://baodautu.vn/stockguru---ai-advisor-dau-tien-duoc-thiet-ke-rieng-cho-thi-truong-chung-khoan-viet-nam-d330446.html
[vtv]: https://vtv.vn/ai-tro-thanh-tro-ly-cua-nha-dau-tu-100260625150817526.htm
[ssc]: https://24hmoney.vn/news/ubcknn-tuyen-chien-voi-van-nan-tu-van-chui-tren-mang-xa-hoi-c1a2773453.html
