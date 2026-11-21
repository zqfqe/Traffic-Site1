# 2026-11-21 | inchcalculator.com 美国整域 Semrush 验证：不能把 4.5M 计入 Fence URL

**Playbook：v1.7 成熟站 → 实际非品牌工具 URL → KD/SERP/成本 → 后来者。**
**项目：`fence-material-quantity-us`，状态：`PENDING_OTHER_EVIDENCE`，不买新域名。**
**新增原始证据日期：US Domain Overview 2026-11-20、US Positions 2026-11-19。**

## 1. 原始来源（用户资料，不将截图/整份 TSV 放入仓库）
| Source ID | 原件 | SHA256 |
|---|---|---|
| `semrush-inchcalculator-us-overview-20261120` | `屏幕截图 2026-11-21 111730.png`，截图包含 Global、US 国家分布 | `262f6a03f2fc23bc2d54e9e594fa3c039abe58afd0dbd4d065350b3c90fad75c` |
| `semrush-inchcalculator-us-positions-screen-20261119` | `屏幕截图 2026-11-21 111818.png`，US Organic Research Positions 前100预览 | `bbf14177145d8b3abf89910e9c821b848abe38c25494920fe2903e731d25c3e7` |
| `semrush-inchcalculator-us-positions100-20261119` | `粘贴的文本 (1)(10).txt`，100行11列原始无表头 TSV | `2fad7000d5e44f4f1bb05b7a1c6473380b093648449cfcd71af8478408340067` |

Source snapshot globally: `inchcalculator.com` **10.6M modeled Google organic/month (GLOBAL)**, **3.3M ranking terms**; **US 4.5M modeled Google organic/month, 1.4M ranking terms**, as of 2026-11-20 (metric labels based on Semrush Domain Overview screenshot). AS **81**, referring domains **19.2K**, backlinks **155.6K**; traffic from US shown **4.5M**. Those are domain values; not Fence page or Page reports, not GSC analytics.

User provided US Positions screenshot as of 2026-11-19: **1.4M keywords**, modeled monthly US domain organic **4.5M** and **Traffic Cost US$422.4K**, where traffic cost is NOT ad earnings. Screenshot first100 and TSV are same country/time report, not two independent traffic confirmations. Earlier Oct2026 PUBLIC global all-channel 6.37M and a different global organic model11.23M are distinct source/report/date and must NOT be combined with November user's original 10.6M organic or used to derive specific URL.

## 2. Raw original 100x11 rank row audit

Columns: `keyword, intent, position, SERP features, rank traffic, traffic %, monthly keyword volume, KD, CPC, ranking URL, last update`.

Dedup by `normalized lowercase collapsed-space keyword + normalized ranking URL`, retain max Semrush row rank traffic for same combination, never add duplicate SERP feature rows:
- **100 original raw rows, traffic sample 552,257** → **99 unique keyword+ranking URL rows, sample 548,742**. One repeated `6 inches 5` key, conventional numeric position vs AI-Overview-only, difference3,515; keep numeric higher row 5,346.
- Path/function grouping in **top100 rank sample only**:
  - **Date/time tools:** **55 pairs / 393,454 (71.70%)**. Date-today, day/year, days-from, weeks-from, hours/minutes, calendar. Example `what is today date` rank2 traffic30,176 KD60 and `28 days from today` rank1 traffic14,520 KD23. Keyword set is extremely broad and many dates are distinct dynamic landing pages.
  - **Unit/height conversion tools:** **38 pairs / 126,543 (23.06%)** (e.g. how many feet in mile, cm/feet, ounce/liter, foot/inch).
  - **Other non-fence tools:** **6 pairs / 28,745 (5.24%)** (general area/volume/stone/SAE/elevation).
- In **top100 raw or 99 dedup**, **zero rows have keyword containing `fence` and zero rows rank URL `https://www.inchcalculator.com/fence-calculator/`**. Given 1.4M sitewide US keywords, this is **NOT evidence that Fence URL has zero search traffic**; the top100 is simply dominated by much larger unrelated intent groups.
- Top100 keyword rank-traffic sample548,742 is not 4.5M site US Organic Research total; not a US Pages report and not a reliable whole-domain category mix.

## 3. Correct same-task mature free tool

Free URL `https://www.inchcalculator.com/fence-calculator/` is publicly accessible; user inputs wood fence length, rails, picket spacing/width etc to compute posts, rails, pickets, concrete and materials. Source https://www.inchcalculator.com/fence-calculator/ inspected 2026-11-21. Same mature domain has dedicated `https://www.inchcalculator.com/post-hole-concrete-calculator/` and `https://www.inchcalculator.com/fence-stain-calculator/`. Actual Google SERP/organic traffic, page keyword footprint and growth of **each URL** not in user-supplied data. Domain's large US organic is **only site market-presence evidence**, not niche page-demand proof.

Thirdparty KWS Trends US sampled `fence calculator` Nov12 https://www.kwstrends.com/keywords/us/fence-calculator: US search volume9,000/month, proprietary KD32 (not Semrush), plus concrete/stain/spacing variants lower KWS KD. Search-result mix includes local merchants and one little free-tool site but their rankings do not prove later age or nonbrand natural traffic. Disambiguate supplier lead-gen from free ad-only SEO.

Related publicly live late-2026 new Fence calculators include `https://diycalclab.com/fencing/fence-calculator/`, `https://measurethenbuild.com/exterior/fence-calculator/`, `https://toolgix.com/fence-calculator/`, but no verified target-US page organic and 3/6/12-month history; **NOT allowed to count as successful or failed same-keyword followers yet**. Playbook v1.7 says **do not initiate large follower study before the mature URL traffic and Stage3 feasibility are established**.

## 4. Gate outcome
| Gate | Result |
|---|---|
| Actual mature free tool exists | **YES** |
| Mature US WHOLE DOMAIN organic traffic | **YES**, 4.5M/mo model; broad dates and conversions dominate top sampled ranks |
| Specific mature `/fence-calculator/` US organic | **UNKNOWN**, not in domain top100 does not mean zero |
| Specific `/fence-calculator/` nonbrand URL rank+KD | **UNKNOWN** (no URL-filtered US report / Pages) |
| Search demand and KD | KWS thirdparty US main9K KD32; **Semrush exact URL keyword clusters pending** |
| No paid API / client-side | Conceptually feasible for quantity math; compliance/frostline/post-depth and cost assumptions careful |
| Strict newer same-keyword/age growth cohort | **NOT STARTED**, since mature niche tool still unverified |
| Domain purchase | **NO**, `PENDING_OTHER_EVIDENCE` |

**Next and only decision-impactful new report if user chooses to assist**: `inchcalculator.com`, **US**, Semrush **Organic Research → Positions**, URL exact **`https://www.inchcalculator.com/fence-calculator/`**, export **top50** (if fewer export all), columns **Keyword, Position, Estimated Traffic, Volume, KD, URL, Intent, SERP Features**, report date. This URL-level output directly reveals whether target task genuinely ranks for usable keywords; optional `Organic Research → Pages` filtered to that exact URL gives its modeled monthly page visits, not inferable from Positions sample. **DO NOT** request domain Overview or unfiltered domain Positions100 again — both given in originals and stored with hashes.

**Alternative no-data action**: consider another *mature niche-focused* free Fence website with independently available **US organic tool URL traffic**, rather than claiming `inchcalculator.com` is a 4.5M/mo fence website. If actual Fence URL traffic weak or KD/SERP concentrated at too-high levels, early-stop this niche and move on; if strong with competitive niche, only then enter stage6 follower discovery. New standalone fence domain now lacks GO proof.

## Historical source provenance and audit limit
All data as observed Nov19–20 2026 user screenshots. Public SEMrush Oct2026 analysis different source/date. No falsified 2026 US Pages result. Repository CSV schema audit can validate field number and ID existence but is NOT an independent Semrush, Google SERP or CI pass.
