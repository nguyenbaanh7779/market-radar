# News data check

Status: **CafeF checked on 2026-12-18; Vietstock and HOSE disclosures checked on 2026-12-21.** Part of the news exploration in [TODO](../../TODO.md) and of the [research directions](directions.md).

Questions for each source: is the publication time given to the minute,
how far back does the archive go, do the terms allow collection, and how
are items linked to tickers?

## CafeF

**Method.** About 20 requests, one per second: `robots.txt`, the sitemap
index and two sitemap files (03/2019, 12/2026), one article page, one
disclosure page, and the per-ticker news list for HPG (paged back to 2009)
and for VCB, FPT, MWG, SSI and PLX (first page only).

| Question | Finding |
|---|---|
| Access | `robots.txt` allows every agent on every path and lists the sitemaps |
| Terms | No terms-of-use page found; the footer says © VCCorp, licence 2216/GP-TTĐT, and links a privacy policy only. Text is copyrighted: keep text for research, publish only derived figures and links |
| Archive, all articles | Sitemaps in 5-day files from 2016-01 to today: about 760 URLs per file in 03/2019 and 2,000 in 12/2026, all sections, not only markets |
| Archive, per ticker | `/du-lieu/Ajax/Events_RelatedNews_New.aspx?symbol=<SYM>&floorID=0&configID=0&PageIndex=<n>&PageSize=30&Type=2` (30 items at most per page); HPG reaches back to 07/2009 |
| Time of articles | `article:published_time` to the minute, Vietnam time (`2026-12-15T20:48:00`) |
| Time of disclosures | Items under `/du-lieu/<sym>-<id>/` carry the date only (`00:00`): exact times must come from HOSE |
| Time in the URL | The numeric ID encodes a time (`…20190314163226164`) that is not the publication time (an article with ID time 20:36:55 was published at 20:48): do not use it |
| Night posts | Several articles at 00:00–00:07: scheduled posts, to be mapped to the next session's pre-open |
| Tickers | The per-ticker list mixes articles and disclosures. Its tags are noisy (a Vingroup article sits in HPG's list) and sparse for some stocks (below). Articles carry `keywords` and `news_keywords` meta tags (`điện máy xanh, dmx, …`) that help linking |

Per-ticker list, first 30 items (2026-12-18):

| Symbol | Days covered | Items per month | Of the 30: disclosures |
|---|---|---|---|
| FPT | 34 | 26 | 1 |
| MWG | 84 | 11 | 14 |
| SSI | 92 | 10 | 27 |
| VCB | 144 | 6 | 22 |
| PLX | 166 | 5 | 13 |

**What this means**

- CafeF is usable for 2019–2026 with minute-level times for articles.
- The per-ticker lists are enough for the small pilot, but they under-count:
  VCB has 8 articles in 144 days, while bank news is daily. A study needs its
  own ticker linking over the sitemap crawl, with CafeF's lists as a check.
- Disclosures need their exact time from HOSE before they can be mapped to
  sessions.
- A full crawl of 2019–2026 is about 800,000 URLs (150–400 a day): about 9
  days at one request per second, less after filtering to the market and
  business sections. The goal of an *open* dataset conflicts with the
  copyright on text: open metadata, links and labels, not text.

**Pilot (during experiment A's count, 04/01 → 10/01/2027; first planned for Tue 22/12):** per-ticker lists of FPT, HPG, MWG, SSI and VCB for one
month, articles only; map each to a session (before the open, during, after
the close); abnormal return over VN-Index from −1 to +5 sessions;
descriptive only.

## Vietstock

**Method (2026-12-21).** About 10 requests, one per second: `robots.txt`, the sitemap, the privacy and about pages, two articles (12/2026 and 03/2019), the per-ticker news page of FPT and its script.

| Question | Finding |
|---|---|
| Access | `robots.txt` blocks only `/*.js`, `/*.css`, `/manager`, `/export` and `/cache`; article paths are allowed; no crawl delay; one sitemap |
| Terms | No terms-of-use page (`/dieu-khoan-su-dung.htm` is empty). The privacy policy (updated 19/12/2026) refers to terms it does not link. Footer: "© Bản quyền thuộc về Vietstock". Contacts on the site: data@vietstock.vn, info@vietstock.vn. No permission or ban on collection found: ask before a bulk crawl |
| Archive, all articles | One `sitemap.xml` of 38 MB with about 199,000 article URLs, `vietstock.vn/YYYY/MM/<slug>-<id>.htm`, from 03/2019 to today: about 1,400–2,000 a month (14,000 in 03–12/2019, 23,400 in 2026; 58,800 in 2023 looks like a duplicate or a backfill, to check). Nothing before 03/2019 in the sitemap |
| Archive, per ticker | `finance.vietstock.vn/<SYM>/tin-tuc-su-kien.htm` loads its list by POST to `/data/getnewsbycode` (`code`, `types`, `page`, `pageSize`) with an anti-forgery token from the page: possible, but more fragile than the sitemap |
| Time of articles | `article:published_time` and JSON-LD `datePublished` to the second, Vietnam time (`2026-12-21T21:29:39+07:00`); also on a 2019 article (`2019-03-11T08:06:51+07:00`). `dateModified` can be earlier than `datePublished` (20:27 vs 21:29): scheduled posts, use `datePublished` |
| Tickers | Each article ends with "MÃ CHỨNG KHOÁN LIÊN QUAN (n)" and links to `finance.vietstock.vn/<SYM>-<name>.htm`; also a `keywords` meta tag (`FPT, Pasqal, máy tính lượng tử, …`). A market wrap lists 47 tickers, so the links need a filter (count, place in the title) |
| Login | Articles are free; some data in VietstockFinance needs a paid plan |

**What this means**

- Vietstock is a second press source for 03/2019–2026 with times to the second and ticker links that are richer than CafeF's. A sitemap crawl is about 200,000 URLs: about 2–3 days at one request per second.
- The terms are silent. Before a bulk crawl, write to the site; until then, collect only small samples for the pilot. The same question applies to the recommendation sources on Vietstock.

## HOSE disclosures

**Method (2026-12-21).** About 25 requests, one per second. hsx.vn is a JavaScript app; its script names the API (`https://api.hsx.vn/n/api/v1/1/news/...`, where `1` is the language). The list of listed-company news is `/news/cate?aliasCate=tin-tuc/tin-to-chuc-niem-yet&startDate=YYYY-MM-DD&endDate=YYYY-MM-DD&pageIndex=&pageSize=`, which answers without login.

| Question | Finding |
|---|---|
| Access | `robots.txt` of www.hsx.vn has an empty `Disallow`: every path allowed |
| Terms | A `/dieu-khoan-su-dung` page exists but loads its text by script: not read, to read in a browser |
| Time | `postedDate` to the second (49 of 50 items in 12/2026 have seconds; items of early 2025 to the minute). It is Vietnam time stored as if it were UTC: `1797877560` reads 01:26 UTC on 22/12, which is 18:26 on 21/12 in Vietnam. Read it as UTC, then label it Vietnam time |
| Archive | Only since about **02/2025**: 68,654 items in all, the oldest page is 02/2025, and weeks in 2019, 2021, 2022 and 03/2024 return nothing. The site's config also sets "Thời gian (năm) giới hạn tìm kiếm tin tức" to 5 years |
| Volume | 1,027 items in 14–21/12/2026, including funds, covered warrants and bonds: about 3,000 a month |
| Tickers | The ticker is the prefix of the title (`DCL: Báo cáo kết quả giao dịch…`, `FUEABVND: …`); the list of a ticker is `/news/securities/<id>/<type>` |
| Other portals | The SSC portal (`congbothongtin.ssc.gov.vn`) did not resolve and HNX's certificate failed to verify: not checked |

**What this means**

- HOSE gives exact times for disclosures, but only for 2025–2026. This fits the forecasting phase, where events after the launch are scored, and the start of ticker linking ("start with HOSE disclosures, which carry tickers").
- For 2019–2024, disclosures have the date only (CafeF) unless another archive with times is found (Vietstock's disclosure pages, the SSC portal): to check in the pilot. Until then, a study of 2019–2024 maps disclosures to the next session, not to before or after the close.
