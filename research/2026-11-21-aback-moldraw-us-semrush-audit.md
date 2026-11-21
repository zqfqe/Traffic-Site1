# 2026-11-21: Aback Tools vs MolDraw Semrush US source audit and niche screening

Status: **PENDING_NEW_ENTRANT_VALIDATION**, no domain purchase. Screenshot report date Aback global Nov20 / US Positions Nov19, Moldraw global Nov20 / US Positions Nov19. Values are third-party Semrush estimated monthly search traffic, not GSC actual clicks. Earlier public Searchange connected-GSC sitewide visits not country-level and not the figures here.

## Original user files and source hashes
- Aback global screenshot 屏幕截图 2026-11-21 081433.png SHA256 23086ba37d46c84c2066f13da34a67dcaf7727e3e66b65a13f4511e69028f56f
- Aback US Positions screenshot 屏幕截图 2026-11-21 081509.png SHA256 7fab09d89dce42a199271ee53f9cdc225ece00c103f5a5e0da557a52d1e61863
- Aback 100-row raw tab-separated no-header 粘贴的文本 (1)(1).txt SHA256 d2a5dd6fed736683777a5da88964a326034a3860c1f6333f5bff2469639ece23
- Moldraw US Positions screenshot 屏幕截图 2026-11-21 081539.png SHA256 40f9d3ed9b1e83362f4f7af5485381fe17cd8201246794e192e1b4abf0721357
- Moldraw global screenshot 屏幕截图 2026-11-21 081608.png SHA256 15ac8aae383768754f1015b332f6a2af23e93f535e106e25b35a98d21648dcaf
- Moldraw 100-row raw tab-separated no-header 粘贴的文本 (2).txt SHA256 a971f8c63834b048f830754fdbec7fdf6cdfa6df6a294baea15d961b64984114

## Domain-level comparison (scope must be exact)

| Estimated metric | Aback Tools | MolDraw |
|---|---:|---:|
| GLOBAL organic monthly traffic | 55.9K (Nov20) | 21.2K (Nov20) |
| US organic monthly traffic | 8.2K (Nov19) | 9.8K (Nov19) |
| US organic ranking keywords | 15.3K | 3.1K |
| GLOBAL organic ranking keywords | 58.8K | 7K |
| Authority Score (global overview) | 27 | 19 |
| Referring domains | 1.2K | 2.1K |
| Backlinks | 8.6K | 3.2K |
| ES country organic from global panel | 8K (3.6K keywords) | not in visible top-country list |
| FR country organic from global panel | 2.2K | 1.5K |

Both sitewide organic graphs show growth into late 2026, but this is not automatically proof of a domain's precise launch date or reproducible backlink distribution. Aback ES 8K is an important target market signal, yet ES tool ranking URLs and nonbrand traffic have **not** been exported; don't reuse US rank metrics to assert ES opportunity.

## Raw US Positions first-100 audit
Each original TXT contains 100 headerless 10-column rows: keyword, intent, rank, SERP features, estimated traffic, traffic %, keyword volume, KD, URL, last seen. Normalize lowercased trimmed keyword + trailing-slash-normalized URL; keep row with maximum estimated traffic for duplicate Keyword+URL. The SERP features produce repeated rank records. No raw original text is stored in GitHub; only hash/aggregate audit at data/audits/aback-moldraw-us-20261119.json.

| Sample metric | Aback | MolDraw |
|---|---:|---:|
| Raw rows | 100 | 100 |
| Unique keyword strings | 96 | 95 |
| Unique keyword+URL records | 97 | 96 |
| Unique destination URLs | 64 | 44 |
| Raw row estimated traffic sum | 6195 | 7422 |
| Dedup row estimated traffic sample | 6142 | 7282 |
| KD<=29 rows and sample | 65 / 3340 (54.4%) | 53 / 3658 (50.2%) |
| KD30-59 rows and sample | 18 / 2337 (38.0%) | 41 / 3029 (41.6%) |
| KD>=60 rows and sample | 14 / 465 (7.6%) | 2 / 595 (8.2%) |

**Critical:** The sum of rank-row estimated traffic in top 100 is a SAMPLE, NOT the official Domain Overview, Organic Research Pages visits, a forecast for our site, or measured Analytics/GSC clicks. Do not populate tool_page_traffic_est from these sums. The sample is useful for ranking keyword clustering and evidence of nonbrand tool intent, nothing more.

## Aback: rank-row sample is distributed across functional tools
- Top-100 sample on /tools/* URLs: 5634 / 6142 = 91.7%, 83 unique keyword+URL rows (not 83 different tools). Thus sitewide growth has credible free-tool nonbrand evidence, not just generic homepage branding.
- 64 distinct URLs within sample, of which some are localized category directories rather than a functioning tool. No Aback brand keywords appear as top sampled US ranking rows.
- Date add/subtract tool URL /tools/math/calculators/date-add-subtract-calculator has sample estimated 448 across add date calculator KD0 rank1, add to date KD0 rank8, add dates KD0 rank13. The site openly describes browser-local exact date math and business-day mode: https://abacktools.com/tools/math/calculators/date-add-subtract-calculator. No annual database required if public holidays excluded, but timezones, DST, month clamping and business day rules require rigorous tests. Other date-add tools exist, their age and SEO growth remain unknown.
- WAV compressor URL /tools/audio-video/audio/wav-compressor has sample estimated 186 from 5 phrases, e.g .wav compressor KD8 rank2, wav compressor KD8 rank7, compress wav KD17 rank4; its limited keyword group has genuine standalone intent. Public similar tools: https://www.runconvert.com/wav-compressor, https://whisperweb.dev/compress/wav, https://soniclab.io/tools/wav-compressor. No verified later-entrant ages/growth for these competitors. WAV PCM usually not entropy compressed by itself. Lowering sample rate/bit depth/channels yields smaller WAV but may degrade audio; converting to MP3/FLAC is a separate output intent. Browser decoding and large-file memory limits matter. MDN media codecs/containers: https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Containers.
- Prime number checker URL sample 700 **rank30**, KD49, volume one million: very large volume is generic; do not interpret that one modeled row as a realistic new entrant attainable low KD target. Morse translator URL sample 570 but main head term KD40/rank20 (other related term KD6 rank2). LCM and slope main head KD52/58, difficult.
- Aback 2026 high-volume initial growth + 1200 RDs and 8600 links must be audited for existing domain networks, directory promotions, or cross-domain brands. Do not assume 3000 created pages are independent high traffic tools or all eligible for Ads.
- Suspicious JPG-to-RAW conversion should NOT be a build plan: embedding converted JPEG into DNG is not restoration of RAW sensor data. Avoid false functional claims even if search ranks exist.

## MolDraw: do not mistake all growth for chemical drawing editor
- 96 unique keyword+URL records on 44 distinct URLs; homepage estimated rank-row sample 2432 / 7282 = 33.4%, including 1512 (20.8% whole sample) clear brand/near-brand phrases 'mol draw' (1040) and 'moldraw' (472). Other homepage searches include generic chemistry drawing and competitor-alternative terms, but exact intent breakdown requires Page and branded reports.
- Tools directory URLs collectively 2615 sample (~35.9%). Individual notable tools: interactive periodic table 1057 sample (six rank rows but KD59-71 for some head terms); AP Chemistry score calculator 590 (6 rows, mostly KD<=7); significant-figures calculator 379; SMILES to Structure 248 from one US KD28 term at rank1. These are actually different search intents and distinct functional tools.
- /elements/* element reference information totals approx 1380 rank-row sample, and /molecules/* approximately 421. These informational records must not be counted as the chemical drawing product's tool SEO. Large sitewide figure does not mean online chemistry drawing tool alone earns 9.8K US/month.
- AP Chemistry score calculator: US 590 estimated rank-row sample from six rank texts (AP chem score calculator family), low-KD phrases. Browser-local formula possible; but official scoring cutoffs vary by test form/year and public scores are estimates, requiring annual review and never claiming guaranteed official 1-5 score. Official 2026 AP subject score distribution https://apstudents.collegeboard.org/about-ap-scores/score-distributions. Competing tools https://scholarly.so/tools/ap-chemistry-score-calculator and https://apscoretool.com/tools/ap-chemistry-score-calculator exist; their organic success/age unverified.
- SMILES to 2D structure: single clear nonbrand US term 'smiles to structure', KD28, rank1, sampled 248. Can use RDKit.js local browser WebAssembly (BSD-3-Clause license https://github.com/rdkit/rdkit-js); but stereochemistry/aromaticity and SVG sanitization require tests. The MolDraw tool offers PubChem lookups, which if reproduced may need network APIs and maintenance. Competitors https://freechemdraw.com/en/smiles-to-structure/ and https://wavespeed.ai/free-tools/smiles-to-structure exist, without verified follower traffic data.
- MolDraw 2.1K referring domains significantly raises acquisition/reproducibility uncertainty. Hybrid Pro/AI business is not evidence that a standalone free AdSense version earns income.

## Shortlist of *intent* opportunities (no GO)

| Candidate intent | Concrete US B-grade rank evidence | Engineering/fixed cost | Missing follower validation | Status |
|---|---|---|---|---|
| Date add/subtract calculator | Aback ~448 sampled visits/3 terms, KD0 subset | Static and browser-local, exact calendar edge cases | independent younger peer Pages/Positions and rankable Google top10 | PENDING_NEW_ENTRANT_VALIDATION |
| WAV compressor | Aback ~186 sample/5 phrases, KD8/13/17 | Local downsample/channel reduce feasible but precise WAV semantics and codecs needed | independent follower success and SERP KD/source verification | PENDING_NEW_ENTRANT_VALIDATION |
| AP chemistry score estimator | MolDraw ~590 sample/6 related terms, core KD1–7 | Static but exam-format and cutoff provenance update annually; seasonality | independent successful newer niche peer and anti-survivorship control | PENDING_NEW_ENTRANT_VALIDATION |
| SMILES to Structure | MolDraw ~248 sample, rank1 KD28 | Static WASM possible but chemical validity, exports and external lookup risk | proven newer independent niche peer; SERP/tech audit | PENDING_NEW_ENTRANT_VALIDATION |

These are research leads, not separate website domain recommendations. Reject easy generic claims of outperforming by merely doing prettier UI. Existing user sites Pay Raise, Convert Units, Piano etc make broad generic calculator/music directions less interesting. Page-by-page ranking success with numerous links has not yet been shown replicable by a new small standalone domain.

## Exact minimum next Semrush batch
1. **abacktools.com / ES**: Domain Overview already shows ~8K ES organic. Ask **Organic Research → Pages top20** (URL, monthly traffic share, keyword count) and **Positions top50** (keyword, rank, volume, KD, est traffic, URL, intent) to see what actually ranks in user-priority Spanish market. Do not rerun US Positions100.
2. To validate standalone niche beyond host domain, ask **runconvert.com / US** (WAV), **calcometry.com / US** (date add), **scholarly.so / US** (AP score) initially **Domain Overview + 12mo organic graph only**. These are functionally matched public peers; registration and launch dates, independent SEO success or failure NOT yet verified. Only if meaningful natural growth and matching tool URLs are present ask Pages20/Positions50 and independent RDAP/launch proof. No more than 2 domains first.
3. **moldraw.com / US Organic Research → Pages top20 only**, to distinguish free functional tools vs elements/molecules/blog and branded homepage, already have US 100 Positions. If free chemical editor is not leading pages, do NOT buy a chemical-drawing domain on sitewide figures.
4. For any frontrunner: **Backlink Analytics referring domains total, 12mo trend, top30 quality sources**, and manual Google Top10 specific keyword locale. Never call follower A until independent launch age and nonbrand tool-page growth documented.

## Final gates (2026-11-21)
- General-utility-benchmark: **PENDING_NEW_ENTRANT_VALIDATION**; site has genuine US organic nonbrand tool ranks, but no matched single-niche entrant success/failure cohort, no independent page totals or backlink acquisition replication.
- Chemical-structure-drawing: **PENDING_NEW_ENTRANT_VALIDATION**; rank footprint largely mixed, and branded share/chemistry references require disaggregation. No general online chemistry editor GO.
- Date/WAV/AP/SMILES subclusters: exploration leads only, **PENDING_NEW_ENTRANT_VALIDATION**. **Do not buy domains.**