# Semrush 协助查询 SOP

## 默认证据优先顺序

1. **Domain Overview**，目标国家库优先 US：近 12 个月自然流量曲线、自然关键词量、流量成本、自然趋势；可截图。
2. **Organic Research → Pages**：按估算流量排序，**前 20 行**，含完整页面 URL、流量、占比、关键词数量。判断流量是否来自目标免费工具页。
3. **Organic Research → Positions**：**前 50 行**，列 `Keyword / Position / Volume / KD / Estimated Traffic / URL / Intent`；识别非品牌工具词，特别注意首页品牌词、大量无关博客。
4. **Backlink Analytics**：引荐域名数量、趋势、主要高质量来源；判断后发者是依赖大量高权重资源还是自然进入。
5. 后来者专用：域名年龄证据（RDAP、历史快照、最早工具页面）、3/6/12 月趋势截图与头部功能页的历史排名。
6. 后续需要国家差异时查 UK、ES、BR、DE 等目标国；不查印度主库。

## 每次请求用户协助必须直接给出

| 优先级 | 完整域名 | 国家数据库 | 报告名称 | 截图/导出范围 | 验证目的 |
|---|---|---|---|---|---|
| P1 | example.com | US | Domain Overview | 顶部指标 + 12 月曲线 | 新站是否有流量及增长 |
| P1 | example.com | US | Organic Research → Pages | 流量排序前 20 行 | 是否真正靠工具页 |
| P1 | example.com | US | Organic Research → Positions | 前 50 行，含 KD、URL | 品牌/非品牌分离 |
| P2 | example.com | US | Backlink Analytics | 引荐域名总量及趋势 | 排查靠外链堆砌 |

实际工作必须把 `example.com` 换为已经做过初步公开验证的**真实候选**，不要用虚构域名当可查候选。控制请求数量，优先 2–4 个最高可信域名，验证有价值再扩大。

## 判读纪律

- `自然流量 0` 是 Semrush 估算值，**不等于真实访问次数严格为零**；但不能作为 SEO 成功证据。
- `自然关键词 700`、`引荐域名 200` 不自动等于流量；只在 51–100 位的排名不能当作突破。
- 只看 Domain Overview 不够；如果头部工具页无排名流量，降级。
- 对屏幕截图写清国家库、采集日期、数字与单位；同比涨幅与实际水平一起呈现。
- 不让用户对相同已经证伪的候选再次导出同一报告；除非明确有新的数据周期/反证。

## 结构化落库

报告结果需关联 `data/evidence.csv` 的 `evidence_id`，注明 Semrush 国别、数据日期、来源截图/报告标识、工具页 URL 和已核实或未知的非品牌流量。Semrush Domain Overview 的整个域流量不能填为工具页流量。用户提供的截图若没有可公开 URL，可以使用准确的私有证据标识 `source_reference`，不得伪造网页来源链接。


## V1.2 原始证据与自动导入规范

1. 每张可识别 Semrush 域名的截图：记录原始文件名、域名、所选国家、截图日期，优先写入 `data/sources.csv` 的单独 `source_id`；若有真实文件可计算 SHA-256。多个截图混在一个合集但无法逐张对应时，标记 `BUNDLE_NOT_PER_ROW`，不能把合集当特定域名强证据。
2. 一份历史方案文档即使包含 Semrush 数字，仍应标注 `DERIVED_DOCUMENT`，不能假装已经保存原始 Semrush 导出。只有聊天摘要时标 `CHAT_SUMMARY_ONLY`。
3. Semrush CSV/TSV：通过 `python scripts/import_semrush.py 导出文件.csv --report positions --domain example.com --country US --date 2026-11-20` 标准化。`pages` 报告改用 `--report pages`。脚本记录源文件哈希、重复关键词+URL、跨站 URL、缺失字段；不会合计重复排名流量，更不会据此计算本站预期流量。
4. 先人工审查 `staging/semrush` 生成的文件，再追加 `data/evidence.csv` 和来源登记。**必须保留日期、国家、页面 URL 和能重找的原件位置**。导入程序不是 Semrush 连接器，不会实时查排名。
5. `python scripts/traffic_site.py freshness --max-age-days 90` 仅提示旧报告可能过时。不能把过期数据自动改成零，也不能把新上传的旧月份报告记为今天。

## v1.3 原始排名导出复核

历史 6 份源文件为**无表头 TSV**，不能直接使用期望带表头的通用 `import_semrush.py`。先用 `data/original-exports.csv` 核对 SHA-256 和解析列位置，再运行 `scripts/audit_rank_exports.py --project ... --source-dir ...` 做逐文件、跨文件合并后的关键词 + URL 去重。三项目合计 2,800 行，但不许跨不同需求将排名行流量相加预测搜索市场。原文保留在私有 Library；仓库只放元数据。`--verify-metadata` 只审计账本内部一致性，不能代替对私有原始数据逐字节重新计算。

## v1.4 不重复向用户索取

用户提供的截图/CSV/TSV 是长期可复用研究资产。每次提出新请求前，必须先按 domain + country + report + date + row range 查 data/sources.csv、data/evidence.csv、审计 JSON 与历史附件。**相同域名、国家、报告和范围已经有原件时，绝对不再要求用户重复导出。**

- 缺 Pages：标记 Pages 缺失；复用 Positions 识别 URL 和词簇，公开检查落地页及 SERP。不得把 Positions 样本伪装成官方 Pages；也不得把“缺 Pages”自动变成下一轮向用户索取。
- 缺 Positions：先查已有排名导出、Google SERP 与公开可见排名线索；不要求用户重复提交已有 Top100/Top200。
- 缺国家数据库：已有 Global country distribution 时直接保留其估算值，不能称为国家库 Pages/Positions；优先公开交叉核验，不反复索要同一国家报告。
- 用户只说“继续”时：默认助手继续自主研究；未提交的报告作为 gap 留档，先做公开证据、竞品/新进入者队列或其他候选。不要在连续回复中重复相同的 Semrush 请求。
- 仅在该报告会改变最终决策、公开来源无法替代、且用户明确同意再提供 Semrush 数据时，才把未完成项一次性合并成最小清单。用户没有提供就接受未知、维持 PENDING、转下一个候选，不再催问。

## v1.5 更正：Semrush 必要门禁与“禁止重复查询”同时成立

- **无需重复** ≠ **无需 Semrush**。之前 v1.4 对“用户只说继续”默认不请求的规则只适用于不值得进入正式核验的初筛线索；不能用于绕过购域名前必须完成的自然流量、非品牌工具页、KD/SERP、后来者证据门禁。
- 可直接调用授权 Semrush/已登录受控浏览器时由助手自行查，避免用户下载导出。不能访问时**必须实话说明**，不能称数据已核实或以公开流量排行榜替代。
- 应先把历史已给报告做 domain+country+report+date+range 去重，再向用户合并提出**一轮少量明确的新增报告请求**（建议最多 1–2 个已经通过自主预筛的域名；按 Domain Overview → Pages → Positions → Link Quality 分级分批）。不再催问已给数据，也不无休止重发同样清单。
- 不允许仅凭 GSC 整站点击和相似站数量升为 A 级；用户购域名前必备的后来者工具页流量缺失则仍 PENDING。
- 明示验证精度：Semrush 依旧是模型估算，不是 Google Search Console 实际点击；所有结果保留截图日期、国家库、相同功能 URL、自然搜索与品牌/非品牌归因。
