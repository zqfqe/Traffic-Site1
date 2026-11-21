# 2026-11-21 RunConvert US Pages + Positions: WAV hypothesis rejected as follower evidence

## Decision

**WAV compression niche: PENDING_NEW_ENTRANT_VALIDATION — LOW PRIORITY; no domain purchase.** RunConvert is removed as a *verified successful WAV SEO entrant* (it was never A-grade). The broader WAV search intent is real based on Aback US keyword ranks (previously ~186 traffic in *rank row sample*, not a Pages number), but none of the newly supplied RunConvert evidence supports WAV landing-page organic traction. Do not infer exact zero visits or label the entire niche NO_GO from one domain.

**NO repeat request for RunConvert general Domain Overview or top-200 US Positions.** If continuing at all, only a single URL-filtered Semrush Positions report for `https://www.runconvert.com/wav-compressor` would close the last traffic-tail question, but with no visible ranked traffic and other stronger targets, the efficient choice is to **stop spending time on RunConvert WAV and pivot to other low-cost niches**. Aback ES Pages/Positions, MolDraw US Pages, and matched later entrants in date arithmetic/AP score remain open.

## Source integrity: newly supplied *correct* domain rows

- `屏幕截图 2026-11-21 083508.png` SHA-256 `d2688513370f7963c703cb6cdb1a1f06654d1394f34bf1d0cef2af1be7a1d634` — Semrush **Organic Research → Pages**, US, selected **2026-11-19**, sorted by estimated traffic; report shows **389 URLs**, top section. `1.4K` US organic site-wide estimate, plus 379 organic search pages displayed in top summary (Semrush terminology, not independently verified number of truly productive pages).
- `屏幕截图 2026-11-21 083519.png` SHA-256 `57c89167dd1bcd89bcbb2f07780a1f59175cc4089bc21f61ace502c0d98c5829` — continuation of same US Pages sorted table as many rows transition from 1 estimated visit down to 0.
- `屏幕截图 2026-11-21 083524.png` SHA-256 `2f8e3d9b66b1e9e1dafe9e96d08a3ed031e6469e14950869a2ec68ec02b294f5` — continuation of same US Pages table, many URLs with 0 modeled monthly search visits. These three screenshots are **not a full export of 389 page URLs**; do not assert every URL checked.
- `粘贴的文本 (1)(3).txt` SHA-256 `0f6b1686fae3c2c17512c02d41a9603e0e351553d79a7e8f43e3b79595697af7` — full original **200** no-header TSV rank records, exactly **10 columns per row**, all ranked URLs hosted at `www.runconvert.com`. Distinct from previous mixed-domain screenshot (2026-11-21 082341) and erroneous MoldRaw `(3).txt`; this is the corrected valid RunConvert US Positions export. Do NOT copy original export to GitHub.

## Domain USA URLs: official Semrush Pages estimates

Screenshot top ten rows sorted by estimated organic traffic and share:

| URL path | US Pages modeled visits | Screenshot traffic share % |
| --- | ---: | ---: |
| / | 462 | 33.87 |
| /mp4-to-mp4 | 199 | 14.58 |
| /mp4-to-mp3 | 168 | 12.31 |
| /image-converter | 109 | 7.99 |
| /jpg-to-png | 108 | 7.91 |
| /mov-to-mp4 | 59 | 4.32 |
| /font-converter | 54 | 3.95 |
| /mp4-converter | 50 | 3.66 |
| /zh/m4a-to-mp3 | 43 | 3.15 |
| /opus-to-m4a | 22 | 1.61 |

Top10 pages SUM **1,274** modeled visits and **93.35%** of screenshot traffic share (different precision/rounding from overall `1.4K`). This is **not** a standalone-video-MP4-site proof of easy entry; RunConvert has 2.3K referring domains and paid server conversion infrastructure.

The **WAV compressor** URL `/wav-compressor` does **not appear in the shown higher-traffic Pages rows**; the page report is partial, so it is not valid to conclude `0` exact Page traffic or literal non-indexation.

## Correct RunConvert Positions 200-row raw TSV audit

Parse 10 tab-delimited fields: `Keyword | Intent | Position | SERP Features | Traffic | Traffic% | Volume | KD | URL | LastSeen`. Casefold/trim keyword and strip URL trailing slash; for duplicate Keyword+URL combinations keep the row with the highest estimated Traffic. This protects against same keyword/URL duplications with different SERP features/positions.

- Raw records **200**, unique keyword strings **182**, unique keyword+URL combinations **185**, distinct URL paths **55**. All 200 ranked URLs point to **www.runconvert.com**; **cross-domain leakage fixed** versus previous screenshot.
- Raw rank-row modeled traffic sum **1,364**, deduplicated rank sample **1,300** (NOT Semrush Pages or actual visits).
- KD<=29 **66** unique combinations with sample traffic **646**, KD30–59 **73** with **421**, KD>=60 **46** with **233**. These are a keyword-rank **sample**, not predicted market size nor validated Google Top10 opportunities.
- Sample rank traffic grouped by destination: homepage `/` **454**, `/mp4-to-mp4` **199**, `/mp4-to-mp3` **127**, `/image-converter` **108**, `/jpg-to-png` **107**, `/font-converter` **54**, `/mov-to-mp4` **51**, `/mp4-converter` **49**, `/zh/m4a-to-mp3` **43**. Variations against screenshot Pages estimations reflect incomplete top-200 sample and Semrush model/aggregation; **do not overwrite official Pages numbers**.
- **WAV keyword occurrences: exactly one**. `wav converted` / `https://www.runconvert.com/wav-to-wav`, Position **45**, KD **38**, search volume **90**, modeled traffic **0**. **ZERO `/wav-compressor` URL occurrences** in all 200 raw records. `wav-to-wav` is a distinct URL from the compressor and does not establish same-intent follower success.
- No evidence of *WAV compressor* nonbrand tool-page traffic >0 from this batch. A blank metric is **UNKNOWN/NOT CONFIRMED**, not asserted absolute 0. Do not fill `tool_page_traffic_est` or `nonbrand_tool_traffic_est` with zero without official report data.

## Feature and cost mismatch

The website's `/wav-compressor` publicly offers speech presets 16kHz mono, 22.05kHz mono and 44.1kHz mono WAV (reducing PCM size by resampling/channel reduction, not mathematically lossless). Source: https://www.runconvert.com/wav-compressor .
The broader `wav-converter` page explicitly states heavy conversion processing happens on server https://www.runconvert.com/wav-converter ; `/docs` covers paid server API; cannot copy 3000+ media conversions with only static Pages and no server cost. **Do not conflate `/wav-compressor` with `/wav-converter` or `/wav-to-wav`.** The exact implementation route of the compressor itself was not audited by devtools.

## Follower cohort and selection-bias finding

The two *candidate independent sites* are Aback (`abacktools.com`) and RunConvert (`runconvert.com`). Aback has US `wav compressor` terms in a broad portal, but RunConvert, despite overall site organic growth, does not offer corroborating ranked WAV compressor evidence in this sample. **Neither is yet verified as a newly launched independent standalone WAV specialized site with sustained nonbrand tool-page traffic and affordable links.** RunConvert was *not* a rigorously aged failing niche site either, so failure should not be inferred by absence from top200.

## Next decisions

- Lower WAV niche research priority; **PENDING_NEW_ENTRANT_VALIDATION**, no domain purchase / no dedicated build.
- Preserve **Aback ES 8K organic overview**: next useful data `abacktools.com` → **ES** → Organic Research Pages top20 and Positions top50, not another US page/keyword report.
- Preserve **MolDraw US 9.8K**: next `moldraw.com` → **US** → Organic Research Pages top20, to test whether AP score and SMILES are meaningful free tools rather than content/blog/brand.
- For date arithmetic, `calcometry.com` **US Domain Overview + 12-month natural traffic**, only if a date-calculator matched follower grows before deeper keyword exports. No repeated generic Web data.
- Exclude entire broad RunConvert clone from low-fixed-cost plans, distinct from the narrow browser-local WAV option.
