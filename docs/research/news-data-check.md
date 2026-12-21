# News data check

Status: **CafeF checked on 2026-12-18**; Vietstock and HOSE disclosures to
do. Part of the news exploration in [TODO](../../TODO.md) and of the
[research directions](directions.md).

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

To do: `robots.txt`, terms, time precision, archive depth, ticker links.

## HOSE disclosures

To do: whether disclosures can be collected with their exact time, and
how far back.
