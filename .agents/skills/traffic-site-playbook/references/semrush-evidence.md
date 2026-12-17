# Semrush 取证与报告复用

按 [SKILL.md](../SKILL.md) 阶段执行，范围和请求数量见 [policy.json](../policy.json)。本页仅描述数据操作。

## 按研究阶段使用不同的 Semrush 报告

### 阶段 A：成熟站的需求与基础可行性（必须先做）

1. **Domain Overview / 目标国**：自然流量/月、自然排名关键词数、过去12个月自然趋势、主要国家分布。先确认成熟网站是否有足够的真实自然搜索需求。
2. **Organic Research → Pages / 同一国家**：policy 指定数量的流量页面、完整 URL、估算流量、关键词数、占比；把具体免费工具页与博客、品牌、营销等其他页面隔离。**成熟站整域大流量不足以通过此关。**
3. **Organic Research → Positions / 头部免费工具 URL**：按工具实际排名 URL 过滤的policy 指定数量或可复核样本，含 Keyword、Position、Volume、KD、CPC（USD）、Estimated Traffic、URL、Intent、SERP Features，核查非品牌工具主词与排名，结合真实 Google SERP 前10和意图聚类判断基础入场机会。
4. **技术与运营成本排雷**：浏览器本地可否实现、长期数据/服务器/API 费用、版权、AdSense 适配。技术明显不可行时立即停止，**不要进入后来者研究**。

首次短名单按 policy 的请求上限选择已通过初筛的成熟站，不默认为每个发现的站都需要用户查完整套报告。已有历史报告必须直接复用。

### 阶段 B：成熟站方向通过后，才研究较新同类站

5. **后来者发现阶段**：先从已确认的成熟站具体工具 URL 的实际非品牌排名词反查目标国自然 SERP/共同排名报告，发现较晚**独立域名**；初查真实功能、推出时间、独立性、非品牌排名和自然流量或增长证据。仅功能相关的网站保留为未筛选线索，不转交用户。
6. **后来者 Domain Overview**（仅满足 SKILL 的请求资格后才可请用户协助）：目标国当前自然流量、关键词、12个月趋势（含3/6/12月变化），排除无有效同任务自然需求、品牌博客站及卖家无法核实的总访问宣称；不能仅因流量较小排除 B 类高商业价值候选。
7. **后来者 Organic Research → Pages / Positions**：仅对有增长迹象的候选取 Pages 前20和对应**具体工具 URL**的 Positions 前50（必要时全部有效行），验证非品牌工具页实际贡献。
8. **同词同任务 URL 交叉验证**：对成熟站与后来者同国家相同功能 URL 进行 policy 配置的精确词数与共同词排名流量占比双验证；不以整域 Top100 替代 URL 明细，不同任务不得算同方向。
9. **Backlink Analytics、年龄、历史和失败者**：仅对有希望通过的后来者看来源域名、旧域迁移、最早上线（非单纯注册时间）、同任务弱增长对照及具体可复制路径。之后结合实际 SERP/KD、工程成本才给研究结论（购域名另按 SKILL 工程验收）。

### 一次性最小查询清单格式

| 研究阶段 | 优先级 | 完整域名 | 国家库 | Semrush 报告及精确范围 | 用途 |
|---|---|---|---|---|---|
| A 成熟站 | P1 | 经验证的成熟站完整域名 | US/目标国 | Domain Overview，顶部自然指标 + 过去12月 | 验证成熟站真实目标国自然需求 |
| A 成熟站 | P1 | 同上 | 同上 | Organic Research → Pages，前20条流量页 | 确认主力确实是免费工具页 |
| A 成熟站 | P1 | 同上 | 同上 | Organic Research → Positions，限定真实工具 URL，前50条（或全部必要行） | 非品牌词、KD、SERP/页面意图 |
| B 后来者 | P1 | 满足现行请求资格的独立域名 | 同上 | Domain Overview，12月趋势及当前自然指标 | 先确认后来者是否有搜索增长 |
| B 后来者 | P2 | 同上 | 同上 | Pages 前20；Positions 按工具 URL 前50/必要全部；必要时 Backlink Analytics | 验证同词工具增长、弱增长队列及可复制性 |

**表内只是填写格式，不能把示例当作已经发现的真实候选。实际向用户索取时必须换成真实完整域名、国家库、报告、日期、精确 URL 筛选、行数/字段、用途及优先级。** 先查 `data/sources.csv` / `data/evidence.csv` / `data/audits/` 和本会话附件去重，禁止再次索取同域、同国、同报告、同范围的已提供材料。没有获授权的 Semrush 会话/连接器时说明能力边界，不能用公开流量估算伪装成 Semrush。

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

## 报告请求与复用
按 domain + country + report + date + row range 及精确 URL 查已存来源、审计与附件；收到即审，不重复索取。
缺 Pages 不用 Positions 冒充；无授权 Semrush 则说明能力限制，先自行查合法公开证据或其他已验证种子。
后发者补证前按结构化 verification-spec 的 request 条目记录共词排名、实际 URL、上线/独立/正面信号、拟查报告、已有报告检查、信息增益。
已请求未收到、已关闭、已拒绝或明确冻结的项目不自动重试；只有新周期/实质反证或用户指定才复核。
