# 2026-11-21 | v1.7 成熟站优先初筛：US Fence Materials + Board & Batten 可行性

## 核心结果
**成熟工具站优先 → 基础可行性 → 仅通过后才寻找后来者。** 本轮读取仓库当前 SKILL v1.7 和四张 CSV，排除已经查过的 `mulch-quantity-us`、`paver-material-us`、`roofing-calculator-2026`、`word-cloud-generator` 及用户已有 `woodcalchub.com`，不回头追问 Mulch US Domain/Pages/Positions。

- **新增独立候选 `fence-material-quantity-us`：`PENDING_OTHER_EVIDENCE`，当前没有 GO，不买域名。** 搜索需求及 US 搜索样本 SERP 的较低等级域名工具线索已见；成熟站有搜索渠道，但本单一 URL 的美国非品牌自然流量和 Semrush KD 仍未核实，v1.7 第2步尚未通过。**不把新上线的 fence clone 作为已验证后来者。**
- **`board-and-batten-layout` 方向仅做现有 `woodcalchub.com` 可选功能扩展，不新买独立域名。** 公共 KWS 主词 5.4K US/month KD22，SERP中有大型旧站和小工具站同任务页，实际有潜力但在用户已建木工域的覆盖范围内；没有独立的目标国单页自然流量证据。
- **早停**：US `paint calculator` KWS main 24K/mo KD42、零售品牌主导；`resistor color code calculator` US 3.2K/mo KD48 且全球最大国家为印度27%（不主动选该市场）；`aquarium volume calculator` US 3.2K/mo KD18 但 Google Ads CPC仅 $0.05，单词规模和广告变现信号较弱（Google Ads CPC本身不能推AdSense RPM）。这些不是完整 NO_GO，只是相对这轮入围的研究优先级更低。

## 阶段1：成熟站和对应真实免费工具

1. `https://www.inchcalculator.com/fence-calculator/` — mature multi-calculator site, real free wood-fence materials calculator, length/spacing/height/board dimensions -> posts, rails, pickets, concrete/hardware; companion actually live `https://www.inchcalculator.com/post-hole-concrete-calculator/` and `https://www.inchcalculator.com/fence-stain-calculator/`. Main domain mature and publicly significant organic search channel; user task is accurate material *quantity*, not SaaS subscription.
2. Public Semrush October2026 `https://www.semrush.com/website/inchcalculator.com/overview/`: GLOBAL all-channel modeled visits **6.37M**, US all-channel **3.66M** (57.49% global), traffic journey Google organic **34.7%** of visits; separately **global Organic Search Traffic 11.23M** in Organic/Paid section. These metrics **use different models** and are NOT additive or interchangeable; neither is the US /fence-calculator/ tool page's organic traffic. Top US organic site keywords from free preview are generic `what is today` and date terms. AS80, referring domains18.41K, strong mature-domain advantage. Existing `paver-material-us` already registered same mature domain and same public report, **do not request it again**. URL page first launched date unverified.
3. US `fence calculator` dated 2026-11-12 KWS Trends public sampled Google organic Top10: #1 `https://ls-usa.com/fence-calculator` third-party domain score29 (fence supplier), #2 Lowe's PDF, #3 Everbilt Fence vendor score21, #4 Ironcraft Fences calculator score20, #5 UK garden fence supplier, #6 Illinois Fencing score19, #7 FenceMaster Houston score13, #8 Northwest Cedar vendor14, #9 Reddit, #10 `https://diycalctools.com/fence-calculator/` score9. These are **KWS proprietary provider scores**, NOT Semrush Authority Score, and a single snapshot is not verified persistent rankings or certified new entrant success. It suggests mixed SERP with smaller providers, but many of them monetize fencing leads/sales instead of ads. *Not* all results are independent free-tools-first sites; ad-only entry advantage remains unproven.
4. Full actual `Inch Calculator` fence page is indexed and free; it may not appear in KWS Top10 despite KWS AI Overview citation of that same page, illustrating that an AI Overview cited source is NOT necessarily top ten organic blue link. A larger site's general organic figures CANNOT be attributed to this page.

## 阶段3基础机会：第三方 US keyword estimates (NOT Semrush)
Source `https://www.kwstrends.com/keywords/us/fence-calculator` US Nov12 2026: **9,000 estimated monthly searches**, USA82% worldwide, proprietary KD**32**, Google Ads CPC estimate **$3.00** for main term (NOT AdSense publisher RPM). Related queries:
| Keyword | US modeled monthly searches | KWS 3rd-party KD | Task / UX |
|---|---:|---:|---|
| fence calculator | 9000 | 32 | posts+rails+pickets basic materials tool |
| fence post depth calculator | 2900 | 3 | *conditional*: local frost depth/permit/structural requirements; **not** universal one-number safety guidance |
| fence post concrete calculator | 1400 | 9 | posts and cylindrical annular post-hole volumes/bags |
| fence post spacing calculator | 650 | 17 | visual layout by panels/corners and gates |
| fence post distance calculator | 590 | 0 | same spacing task, **NOT another thin SEO page** |
| fence stain calculator | 1100 | 9 | fence face area, coats, coverage and picket gaps |
| wood fence calculator | 1000 | 28 | same primary task, integrate primary URL |
| chain link fence calculator | 800 | 19 | **different material bill-of-materials** may justify separate tool only if actual demand/SERP validates |
| fence cost calculator | 2000 | 21 | separate price quotes and labor location; maintenance/privacy/ad risk, avoid live quotes, editable user unit costs only |
| fence post calculator | 1100 | 23 | same core wood post count intent |
| fence post concrete calculator | 1400 | 9 | related to mature standalone Inch concrete tool |
These are **query volume estimates**, not site traffic, not verified Semrush KD. Do not sum close variants or multiply CPC into AdSense income. KWS ads demand and geographical seasonal patterns do not guarantee actual ad RPM.

**Basic zero-cost engineering**: static Cloudflare Pages and local JS for length/spacing/gate/board actual width, configurable waste, posts/rails/pickets, concrete circular annulus with user-configured dimensions, optional stain gallons; no paid API, storage, database or live data. Disclaimer that post depth/spacing and local codes, underground utilities and frost line must be verified locally; fence engineering and safety claims outside scope. Avoid unverified 2026 material prices; user-entered unit prices only. AdSense may treat duplicate thin pages as low value, use functional genuinely distinct calculations and formula disclosures.

## 其他首轮筛查及现有站冲突

**Board and Batten**: `https://www.inchcalculator.com/board-and-batten-layout-calculator/` is mature actual working tool that lays out battens by wall width, batten width, desired spacing/count with diagram. KWS Trends US Nov08 `https://www.kwstrends.com/keywords/us/board-and-batten-calculator` **5,400 US/month** 86% global, *proprietary* KD22, Google Ads CPC$9.42 (again NOT ad revenue). Sampled organic results: Inch Calculator #1 domain score80; `https://www.wallpanelplanner.com/tools/batten-spacing-calculator` #4 score10 with real live equal-gap batten spacing calculator; `https://homebyalley.com/board-and-batten-calculator/` #6 score19; `https://itshoneydone.com/the-best-board-and-batten-calculator/` #7 score15. Some results are articles and even unrelated Texas.gov or Rewiring America pages, so KWS SERP snapshots are imperfect and need actual Google spot checks before any GO. Smaller rankings don't establish their organic traffic or later first-live. The tool is technically trivial, but overlaps the user's `woodcalchub.com` woodworking site; **do not recommend new separate domain**. It may be considered as function expansion after existing site's URL inventory/SEO is audited, which is separate from new traffic-site discovery task.

US aquarium volume term `https://www.kwstrends.com/keywords/us/aquarium-volume-calculator` 3,200 monthly 3rd-party KD18 US29% global; different website traffic data absent; weak potential display ad value, P3. Paint `https://www.kwstrends.com/keywords/us/paint-calculator` US24K KD42 brand retail first. Resistor `https://www.kwstrends.com/keywords/us/resistor-color-code-calculator` 3,200 US KD48; global India27% > US18%, outside proactive regions. Do not waste user Semrush efforts.

## v1.7 gate results and actionable next research
| Gate | Fence outcome |
|---|---|
| Mature actual free tool URL | YES, Inch Calculator actual /fence-calculator/ and companion tools |
| Mature target country ORGANIC site | Public global search channel evidence; **US exact URL natural keyword traffic UNKNOWN** |
| Nonbrand page-level Pages/Positions | **UNKNOWN**, cannot call mature tool-page demand proven |
| Core US keyword demand | KWS third-party model 9K/month KD32; Semrush KD not supplied |
| Actual SERP and entrants | Dated US 2026-11-12 third-party 10 URLs many vendors; current live Google and US positions/links still unknown |
| Low-maintenance engineering | Browser local and static technically feasible, caveat building-code/estimation disclaimers |
| Strict same keyword later entrants | **NOT STARTED** because mature page and SEO feasibility need verification first |
| Domain purchase | **NO**, `PENDING_OTHER_EVIDENCE` |

**Next highest information-gain data (only when needed):** since this **same domain's sitewide PUBLIC Semrush global Traffic Analytics already on record for Paver**, don't ask for it again. Instead US **Organic Research → Pages** URL exact `https://www.inchcalculator.com/fence-calculator/` (one row with organic traffic, ranking keyword count, date, page traffic share). If Semrush page filter makes URL finding hard, US **Organic Research → Positions** exact same URL top50 rows with Keyword, Position, Traffic, Volume, KD, SERP Features, Intent and date is alternative. Only if target exact free page has meaningful nonbrand SEO AND actual US Fence Post Concrete/Stain SERPs look contestable should more matching followers be found. One such URL report, not a blind batch of assorted domains. **No re-request of older paver InchCalculator whole-domain Overview.**

Potential other head site exact to check later: `ls-usa.com/fence-calculator` is a fence products supplier with top keyword sampled SERP #1; its Google traffic may be vendor lead-driven, not ad-only calculator site. Avoid early allocating its entire domain organic to its tool page.

## Research method/source quality warnings
- All public site metrics are website/global all-channel except the separately labeled global organic. No source here provides target URL US organic. Avoid assigning site visit model to tool pages.
- KWS Trends methodology combines Google Trends, Ads Planner and a second keyword database; source https://www.kwstrends.com/methodology, its SERP authority badges are NOT Semrush AS. Even domain score9 cannot itself prove website has traffic.
- First seen URL date/copyright/update time does NOT prove domain/site launch date; no false “young successful entrant”.
- Old head multi-tool domain high AS80 and RDs18.4K, so entry risk is substantial; don't claim KD <=29 for target until Semrush validation.

## Decision: `PENDING_OTHER_EVIDENCE`
Keep Fence as **one** next mature-stage priority candidate without user domain purchase. Do not start new clone cohort studies until US organic for actual free tool plus valid SERP and Semrush KD allow passing preliminary feasibility. If this also fails, immediately move to a distinct niche rather than requiring repeated reports.

Current user project history: `woodcalchub.com` existing; do not assume it has Board & Batten without checking repository content, and do not open a new domain for that without separate reason.
