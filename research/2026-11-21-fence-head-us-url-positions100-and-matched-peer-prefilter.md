# 2026-11-21 | Fence Calculator — original US exact-URL Semrush 100-row audit + same-task peer prefilter (Playbook v1.7)

## Executive decision
**Project `fence-material-quantity-us`: `PENDING_NEW_ENTRANT_VALIDATION`, low commercial priority, NO new domain purchase.** Unlike prior whole-domain screenshot, this is a user-provided **US, exact URL** Semrush `https://www.inchcalculator.com/fence-calculator/` Organic Research → Positions. Head free tool has **499 US ranked keyword rows/terms shown on UI and modeled organic traffic ~843/month** as of **2026-11-19**. Actual head tool URL user task (wood fence posts, rails, boards/pickets, materials, gate/multipliers) is confirmed. Search intent matching and lowKD keyword evidence are reasonably positive for a modest *single* tool, but head only ~843 US modeled monthly visits and relies on giant domain AS81: standalone ad site economics are not validated.

**Scope warning**: This does NOT make `inchcalculator.com` entire US 4.5M/mo domain natural traffic a Fence page. Domain-level US original Nov20 4.5M/month and unfiltered domain top100 original previously audited separately `research/2026-11-21-inchcalculator-us-domain-positions100-versus-fence-url-gap.md`.

## User original private evidence
- Screenshot `屏幕截图 2026-11-21 112221.png`, SHA256 **`62840d825a626b691cc4954bcd88dc1cc7c0477ed0b6b0a7e76daaee50c4f054`**, source id `semrush-inchcalculator-fence-url-us-screen-20261119`; top panel US report date **2026-11-19**, **499 ranking keywords, ~843 modeled US monthly organic visits**, **US$1.8K traffic cost is replacement paid-search cost, NOT AdSense/publisher income**. The tool URL is the exact `/fence-calculator/`.
- Original complete **top100 only** headerless 11-column TSV `粘贴的文本 (1)(20261121-032228).txt`, SHA256 **`9e6686205462b419e89d46ee1524e03929380f34443bd317ec65f46adf6f77c4`**, source id `semrush-inchcalculator-fence-url-us-positions100-20261119`. All 100 records rank to the exact tool URL; **not the full 499 US keyword positions**. Do not publish original private rank data on GitHub.
- Standard fields: Keyword / Intent / Position / SERP Features / Semrush rank-row estimated Traffic / Traffic% / Search Volume / KD% / CPC / URL / Last Seen.

## Reproducible dedup math and qualifiers
- Casefold, trim, collapse keyword spaces; normalize exact ranking URL to lowercase + trailing-slash equivalent; duplicate `(normalized keyword, normalized URL)` rows arising from AIO, image pack, sitelink etc → keep **maximum Traffic**; if equal choose conventional numbered result when present, not AI-only. This preserves largest Semrush keyword rank-estimate, not visits.
- Original first100 raw rows / sum rank-traffic estimates **100 / 816** → de-duplicated **88 unique keyword+URL / estimated sum764**. Twelve duplicated SERP-feature rows across nine duplicated keyword groups: e.g. board on board fence calculator has 4 rows; image and AIO must not inflate keyword/traffic.
- Of these 88 dedup pairs, **82 have numeric traditional rank position** (including sitelink-marked placements), summed rank-traffic **748**; **6 AI Overview-only feature positions**, summed rank-traffic **16**. Thus 843 panel metric is not equal to 764 dedup sample; remaining ≈411 ranks unexamined (499 count may also be report-level keyword count and feature duplication). Do NOT call 843 true GSC visits or equate rank sample with all page modeled traffic.
- For numeric traditional eligible 82 words / traffic sample748, **60 have Semrush KD≤29, sum607**, **607/748=81.15%** of the *rank-row sample*. This is a much better low-KD distribution than the mature Mulch page (where 87.8% of sample on KD45 `mulch calculator`).
- Remove irrelevant third-party navigational queries `home depot` / `lowe's` (5 numeric ranking words, 17 estimated visits). The retained numeric nonbranded sample **77 words /731 rank traffic**, KD≤29 still607, **83.04%**. User's target is genuine product task, not ranking for other retailers' branded keywords.
- **Sitelink caution**: 50 of 82 numeric ranking rows carry `站点子链` suffix and contribute **558/748=74.60%** sampled traffic. These are reported numeric positions marked sitelinks, **not** independently verified individual organic blue-link CTR; don't claim 81% of all actual clicks are easy low-KD search results. Excluding third-party brand terms and sitelink placements leaves 27 numeric rows /173 rank-sample, KD≤29 111/173=64.16%; this is only a sensitivity check not the canonical v1.7 primary estimate.
- Top20 highest rank-row numeric terms: **520/748=69.52%**; the leading `picket fence calculator` 123/748=16.44%, nowhere near Mulch's one-head-word 88%. All top100 ranks target EXACT /fence-calculator/.

## Main real US Semrush keyword evidence (2026-11-19; NOT third-party KWS KD)
| Exact phrase | US keyword volume/month | Semrush KD | Old head position (record type) | Old tool keyword estimated traffic |
|---|---:|---:|---|---:|
| picket fence calculator | 1,900 | 16 | #4 sitelink | 123 |
| fence board calculator | 390 | 24 | #2 sitelink | 51 |
| fencing calculator | 880 | 43 | #5 | 38 |
| how many fence boards do i need | 590 | 28 | #2 sitelink | 38 |
| board on board fence calculator | 480 | 17 | #2 sitelink | 31 |
| picket calculator | 210 | 22 | #2 | 27 |
| wood fence calculator | 1,000 | 24 | #6 sitelink | 24 |
| fence calculator material | 90 | 27 | #1 | 22 |
| fence post calculator | 880 | 16 | #6 sitelink | 21 |
| fence picket estimator | 260 | 29 | #3 sitelink | 21 |
| wood fence cost calculator | 720 | 34 | #4 sitelink | 21 |
| fence estimator | 880 | 17 | #7 sitelink | 19 |
| calculate board on board fence | 170 | 1 | #2 sitelink | 13 |

One key absence: generic `fence calculator` main phrase is not among this exact tool URL top100, even though public KWS US main term est9K/m, proprietary KD32. It can be outside the first100 (and/or targeting other sites). **Not having it in top100 cannot establish zero ranking at full499**.

## v1.7 staged decision
- **Stage 1–2 mature tool task + US URL demand: PASS** based on the ORIGINAL target URL 843 modeled organic/month and 499 ranked keywords.
- **Stage 3 basic keywords/SERP: PASS FOR LIMITED DISCOVERY only, not GO**: real KD≤29 rank sample 81.15%, but marked sitelinks 74.6%, 843/mo niche head page low, and need independent US actual Google SERP for `picket fence calculator`, `fence board calculator`, `board on board fence calculator`. Current public KWS main SERP `fence calculator` (Nov12) retailer/service dominated, not the same niche words. Early optimism about broader `fence post concrete` and `fence stain` needs their OWN established free-tool URL Pages/Positions, not this Fence page.
- **Stage4 engineering**: STATIC browser-only board/picket/rail/post material quantity with real product widths, gaps/board-on-board overlap, corner and gate accounting, and client print/PDF possible. Engineering code/ground utilities/frost depth not inferred; no unverified safety recommendations. Avoid always-current contractor and material prices. Ads: likely very limited monthly revenue for ~843 visits even at mid display RPM; *do not claim any specific earnings without measured RPM*. Lots of new near-identical single-purpose templates in live 2026 web results increase low-value/duplicate competition risk.
- **Stage6 narrow peer discovery, NOT success evidence**: Public actual **same task**, from search 2026-11-21:
  1. `https://toolwick.com/fence-picket-calculator/` : fence length + picket width/gap/board-on-board overlap; outputs count, waste, rails, etc, formula worked examples; live. Actual independent URL age, registration, Semrush US organic 3/6/12 months **unknown**; not validated newer success.
  2. `https://buildrefs.com/calculators/framing-structure/fence-picket/`: same task but more specialized picket page; live and reviewed 2026-07-11, review date != first published. No US URL keyword overlap or growth.
  3. `https://picketcalc.com/picket-fence-calculator/` : same length/width/gap materials and counts; site claims small independent free fencing tools; dates and US ranking/traffic growth unknown. Dedicated site may do prices/cost which isn't pure same task, compare ONLY picket tool URL.
  4. `https://utilitiesbunker.com/tools/fence-calculator` : broader posts+rails+pickets concrete same umbrella tool, site page updated 2026-10, first-live unknown.
- Other indexed sites include `fencecalculator.us`, `measurethenbuild.com`, `diycalclab.com`, `fencecalculator.app`, many very recent; **a website existing or having 2026 update says nothing about later successful nonbrand SEO**. No page Google GSC or credible head-to-follower exact-word comparison. Search returned **NO independently verified rising same task follower**, and no matched mature weak/failure cohort. Do not classify any 2026 one-month old site as failure.

**Pair match `UNVERIFIED`; follower A-grade `NO`; decision `PENDING_NEW_ENTRANT_VALIDATION`.** Despite better KD structure, the only verified mature tool URL here has **843 modeled organic/month**. This is inadequate evidence for a **new standalone ad-only domain** carrying meaningful revenue; prioritize wider/higher-tool-page-traffic mature niches rather than collecting numerous reports for a small candidate.

## What changes the decision, if chosen (do not automatically ask for everything)
- No need to request again `inchcalculator.com` US Domain Overview (Nov20), US unfiltered domain first100 (Nov19), or **now provided exact Fence URL top100 (Nov19)**.
- If after prioritization the user opts to make Fence the next specialized validation, first verify independently one truly *younger* relevant follower's age, then **one** US Domain Overview organic/month + 12m trend for that domain: shortlist `picketcalc.com` or `toolwick.com` specifically (not both blind). If 0 or tiny US organic, stage-stop; if meaningful and rising, collect its tool URL filtered Positions top20/50 and head exact positions (already first100; enough for top20 keyword match if head missing longtails maybe later all499) for >=70% Top20 count and >=70% weighted follower tool ranking estimated traffic, then matched weak cohort and actual keyword SERP.
- **Do not purchase** a new Fence domain, do not conflate sitewide or KWS search volume with tool visits, and do not treat user-owned `woodcalchub.com` as a distinct new-domain opportunity. An accurate picket/board calculator could someday be evaluated as existing site's woodworking extension but check repo before recommendation.

## Citable public pages (live 2026-11-21)
- https://www.inchcalculator.com/fence-calculator/
- https://toolwick.com/fence-picket-calculator/
- https://buildrefs.com/calculators/framing-structure/fence-picket/
- https://picketcalc.com/picket-fence-calculator/
- https://utilitiesbunker.com/tools/fence-calculator
- https://www.kwstrends.com/keywords/us/fence-calculator (2026-11-12 main word and third-party SERP, **not** same metric as user Semrush URL).
