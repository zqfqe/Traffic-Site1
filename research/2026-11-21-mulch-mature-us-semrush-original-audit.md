# 2026-11-21 | Mulch Calculator 成熟站验证 — 美国原始 Semrush 100 行审计 (v1.7)

## 结论/状态
**项目：`mulch-quantity-us`；决定：`PENDING_OTHER_EVIDENCE`，新建单一通用 Mulch SEO 广告域名降低优先级/现阶段早停。**
- v1.7 第1步成熟免费工具存在：已证实。
- 第2步成熟站目标国非品牌工具页自然需求：**已证实**。第3步基础 Google SERP/KD 可进入性：**高风险，尚无可信低难度高流量突破路径**。第4步纯浏览器量和袋数数学可行，但实测广告/RPM、AdSense 及季节性运营未验证。
- **不要顺序倒置地先搜大量较新站**，也不要由单次 SERP/有类似网站就升级同词后来者成功。早停并改查另一个成熟站；重新打开条件是独立的新证据显示低权重自然排名的新站可以在这个主词或足够大的长尾群赢得持续非品牌流量。

## 来源（用户原始材料，私有，不公开推送截图或 TSV）
| Source ID | 报告/日期 | 原始文件名 | SHA256 |
|---|---|---|---|
| `semrush-mulch-us-domain-overview-screen-20261120` | Domain Overview US/global, 2026-11-20 | `屏幕截图 2026-11-21 110531.png` | `8dca0aa32bb4849e8e8caba009a0295f1078f88c853ba3a3794ca22d5a203be3` |
| `semrush-mulch-us-positions-screen-20261119` | Organic Research Positions US domain top100 screenshot, 2026-11-19 | `屏幕截图 2026-11-21 110614.png` | `b0b977cfa91920bc67f317e457734d8b544d085240ad8bdde4f24d90fec7c32e` |
| `semrush-mulch-us-pages-screen-20261119` | Organic Research Pages US all four URLs, 2026-11-19 | `屏幕截图 2026-11-21 110701.png` | `cf156c3036fa9336afafc8e2819f8607ce24f9e17169cfa4e99b08017f62dab0` |
| `semrush-mulch-us-positions100-20261119` | Positions US complete domain top100 11-column raw TSV, 2026-11-19 | `粘贴的文本 (1)(9).txt` | `75e7565b8f0e9dceff30887da5e4f9bdfae2a00552ee5287070ff29c28eedf0b` |

截图实际文件保存于当前用户 ChatGPT 会话；这是原始字节的 SHA256 摘要，GitHub 仓库不保存完整 Semrush 私有原件。历史公开数据与截图本轮数字分开记录。

## 成熟站真实目标国自然搜索需求（用户截图）
- Mature site `https://www.landscapecalculator.com/`, 美国 **Semrush Google organic 8.2K/month**, 776 有排名词，AS 26，引荐域名 **2.3K**，2026-11-20。全球 Google organic9.2K/month / 848 terms。两者不能相加。
- US 品牌/非品牌分布：界面显示 **非品牌自然流量100%、品牌0%**（估算分类，不是 GSC 查询归因）。Google 自然 SERP 97.2%、AI Overview 2.8%（截图的 Semrush 分类）。
- **US Organic Research Pages** Nov19: 4 个 URL；`https://www.landscapecalculator.com/calculators/mulch` **约7.7K/月、占93.31%、676排名词**；`/calculators/mow` **299/月、3.62%、53词**；homepage **248/月、3.01%、28词**；`/calculators/flower` **4/月、0.04%、19词**。图表时间跨度 1 年，季节性/波动存在，不能推断过去12月稳定快速增长。四个百分比按截图小数已四舍五入。
- 该站虽设 `Pro ($20/yr.)`，免费 Mulch/Mow 工具真实可用；不能把付费版当作站点免费工具需求不存在。

## Original US top100 Positions: 重复和意图审计
原始私有 TSV 100 行×11列，标准列：`Keyword,Intent,Position,SERP Features,Traffic,Traffic %,Search Volume,KD,CPC,URL,Last Update`。Casefold/strip 空白标准化后 `normalized keyword + exact normalized ranking URL` 去重；同词/URL 不同 SERP features 优先保留传统数字排名和较高排名流量。**100行 → 95不同 keyword+URL**，5行特性重复；原始估计排名流量合计8215，去重 **8192**，非纯AI特性数字排名 **94个/8187**。这些均为前100行 keyword rank-traffic 样本，不等于页面官方估流或 GSC 实际点击。
- `/calculators/mulch`: 78原始行 → **76去重关键词 / 样本7652**，占前100去重样本93.41%。其中主词 `mulch calculator` 传统第1名，**单词流量样本6720**、US keyword volume**27100**、**Semrush KD45**。主词占 Mulch URL rank sample **6720/7652=87.82%**（全站前100 rank-sample 82.03%）。另一AI Overview-only 重复记录的Traffic12不得与6720叠加。
- `/calculators/mow`: 16原始 → **14去重关键词 / 样本293**（完整Pages299），全部可数 KD≤29；如 `acres per hour calculator` #4 traffic84 KD9 volume1300; `mowing calculator` #1 traffic79 KD12 volume320; `mowing time calculator` #1 traffic27 KD4 volume110。低 KD 不等于整个同类独立域名有大流量；同站另一个方向。
- homepage: 4 去重词，sample243；`/calculators/flower`: 1词/sample4。
- **Mulch工具页低 KD≤29**：**34/76词，但该组排名流量样本仅374/7652=4.89%**；词多不能代替有量的关键词群。较高样本低KD词包括 `mulch estimator` traffic77 KD29 volume590、`mulch calculator cubic yards` traffic42 KD16 volume320、`mulch calculator yards` traffic38 KD28 volume590、`landscape mulch calculator` traffic27 KD24 volume110。所有这些是同一体积/袋数意图的近似词，不要空增独立页面。
- 全域前100样本共有 **52/95** 去重词KD≤29，共排名流量估计 **911/8192=11.12%**；其中 Mow/品牌看似低难度大部分不会直接变成通用 Mulch 低难度流量。
- 一般 Mulch 高流量词 `how much mulch do i need` KD41，`mulch calc` KD42，`mulch bag calculator` KD44，都加大新站进入壁垒。旧站在全部主力词进前三的先发优势与现有引荐域名不代表新站可快速复制。

## 外部核对（独立公开来源与 Semrush 分开）
- https://www.kwstrends.com/keywords/us/mulch-calculator **2026-10-31** dated US sampled SERP: legacy `landscapecalculator.com/calculators/mulch` #1, `calculator.net/mulch-calculator.html` #2, `mulchcenter.com/yardage-calculator/` #3, `calculatorsoup.com/calculators/construction/mulch-calculator.php` #4, specialized retailers and `inchcalculator.com/mulch-calculator/` #7. KWS Trends proprietary US volume40k and KD35 **DIFFER** from user Semrush US 27.1k and KD45; treat as separate models/dates, do not reconcile arbitrarily or substitute one for the other. Keyword strongly seasonal, KWS estimates April peak100k and winter low.
- Actual head free tool https://www.landscapecalculator.com/calculators/mulch computes area/depth → cubic yards plus 2/3 cubic-foot bags, no live API required for this quantity math. Site has optional Pro $20/year but it is not proof ads or subscription-only user intent.
- Numerous currently indexed very new `mulch calculator` clones/landing pages surfaced in November2026 (e.g. `figureyard.com/landscaping/mulch-calculator/`, `measurethenbuild.com/landscaping/mulch-calculator/`, `rubber mulch` variants). Many are published only weeks prior and **none has verifiable target-US nonbrand tool-page SEO growth from this public search**, so **none may be labeled growing successor or failed matured cohort**. This site discovery was only ancillary SERP scan, not Playbook stage6 strict cohort verification.
- Mowing productivity competitors include live https://calculator.academy/acres-per-hour-mowing-calculator/ (updated Oct14 2026) with formulas, adjustable deck width and efficiency; the head's Mow traffic alone 299/mo doesn't justify new ads-only domain.

## 第3/4阶段基础判断及下一动作
- Demand gate **YES** for mature tool; no longer `demand_verified=no`.
- **Base SEO feasibility not proven** for **new standalone general Mulch calculator**: 87.82% of Mulch sample traffic on KD45 head term, confirmed lowKD subset <5% share, major search is highly seasonal and an older domain has 2.3K RDs. A prettier browser tool alone has no demonstrated Google entry advantage. A specifically differentiated material subtype (rubber/playground) might be separate task, but current old site sample does not prove that subtype gets adequate natural traffic; requires independent mature-tool traffic validation, not a fabricated SEO opportunity.
- **Cost/tech**: pure browser maths feasible without paid API, but publishing dozens of cloned/near-identical keyword doorway pages risks low-value content/ad review; product price defaults need user-provided editable data, not unreliable 2026 live price feeds. Ads earnings not verified.
- **Decision `PENDING_OTHER_EVIDENCE`, de-prioritize / stage3 early-stop for generic Mulch independent domain**. It is not `PENDING_NEW_ENTRANT_VALIDATION` because stage3 is not approved; **do not search later entrants yet**. Reopen only if credible US low-authority SERP entry path/keyword demand from an independently verified mature specialty tool or later robust nonbrand SEO case appears.
- Instead continue **another mature FREE calculator** discovery/verification, not repeated mulch screenshots. Paver category already in candidate ledger, but may similarly have giant head/retail competitors. No new domain purchase now.

## Source-specific restrictions
Original US Semrush rank row sample, Pages official report and Domain Overview separate values; do not add duplicate SERP rows, do not confuse `mulch calculator` model searches with visits, do not infer measured ad revenue from Semrush Traffic Cost US$7.8K. No current verified new entrants => no new domain purchased.
