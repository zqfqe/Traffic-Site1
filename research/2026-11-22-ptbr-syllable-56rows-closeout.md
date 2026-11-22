# 巴葡音节拆分：56 条 Positions 后续核验归档（2026-11-22）

> 本文是**既有材料的结案整理**，不是新的实时搜索或独立原始数据复核。用户已要求停止继续研究。不得将此记录升级为 GO 或再次要求相同 Semrush 导出。

## 既有成熟站证据（来源已在仓库归档）
- 目标：BR / pt-BR，免费浏览器工具，展示广告变现。
- 成熟站实际工具 URL：https://www.separaremsilabas.com/
- 2026-11-20 用户原始 Semrush BR Organic Research Pages：**整域估算 91,700/月，免费工具首页估算 18,500/月（20.17%）**，其余页面约 79.83%（大量 `/index.php?p=word` 单词页）。此处均是 Semrush 估算，不是 GSC 或服务器日志。既有来源：`src:orig-ptsyll-br-pages-screen1-20261120`。
- 成熟站 BR Positions 原始前 100 条已归档：`src:orig-ptsyll-br-headpositions100-20261120`；它不是成熟站首页所有排名关键词的完整导出。

## 后来者 URL 及已有页面证据
- 同任务 URL：https://textoeditable.com.br/separador-de-silabas/
- 用户 2026-11-20 Semrush BR Organic Research Pages：该 URL **467/月估算自然搜索**、56 个排名词（Pages 口径）、占当时 BR 整域估算约 11.75%；对应已归档来源 `src:ptbr-syllable-followup-textoeditable-br-pages-20261120`。
- **467 是第三方 Pages 估算，不是独立实测自然访问量**；整域其他文本工具的排名与流量不能归给本工具页。后来者工具实际首发日期、独立所有权、旧域迁移排除、同 URL 的 3/6/12 个月非品牌自然流量增长，均未证实。

## 已完成的 56 行 Positions 派生整理
- 上一轮深度研究报告基于用户提供的 BR Positions 56 条记录及截图，报告称按关键词**严格原样字符串**去重后为 **35 个不同关键词文本**。同关键词多次出现的 Organic / AI Overview 等 SERP feature 记录不应累加流量。这里记录的是**报告结论**，本次未重新打开原始 56 行文件、未重新运行字节级审计或验证原始导出 SHA-256。
- 上一轮报告计算的 **11/20 = 55% 精确同词交集**，分母是“先按最佳自然排名、同名次按估算流量”排序的后来者 20 个词，与成熟站**已归档的首页样本**比较。这个结果说明两者有真实同词竞争，**但不是 Playbook v1.6 所要求的‘按工具 URL 排名行估算流量排序的 Top20’**。成熟站样本还可能截断；因此不得将 55% 直接判作正式双 70% 门禁失败，更不得写作通过。
- 正式门禁：`count_ratio=UNVERIFIED`、`traffic_ratio=UNVERIFIED`、`matched_follower_status=UNVERIFIED`。需要按非品牌工具页 Rank Traffic 降序，双方 URL 关键词一致口径复算后才能给出 `PARTIAL_OVERLAP` 或 `EXACT_KEYWORD_MATCH_VERIFIED`。**本次按用户要求不继续研究或追加数据请求。**
- 上一轮报告可见自然排名 3–8 的多条相关词，但**未取得 2026-11-22 Google BR 实时 SERP/AIO 验证**；AI Overview 标记只代表所给 Semrush 历史快照，不能当作实时 Google 蓝链排名。
- 上一轮报告没有可审计的该 URL 上线时间、增长曲线、原始 GSC、日志或 GA，因此没有 A 级成功后来者。

## 风险和处理决定
- 竞争：成熟站工具首页已有较高估算自然流量，且整域大量程序化单词页；新站复制一个单页 UI 不等于可复制其索引与权重。
- 技术：客户端分音节基本功能可低固定成本实现，但葡语例外、重音、词典准确率、薄内容和广告政策仍需工程与 SEO 验收；不编造 RPM/收入。
- **最终状态：PENDING_NEW_ENTRANT_VALIDATION**。需求证据已有，后来者具备相关 URL 的 Semrush 排名与页面流量估算；但未通过严格同词双 70% 和后来者真实上线/增长门禁，且 Google BR live 未验证。
- **不购域名；停止在本候选上重复请求用户数据。** 按 v1.7 的早停原则，将该方向保留为历史候选；后续仅在出现可信的独立后进入者成功证据时重启。正常工作流转向其他成熟免费工具方向，而非把此 PENDING 无限延长。

## 来源与口径
- 仓库 Skill：`.agents/skills/traffic-site-playbook/SKILL.md`（v1.7）和 `references/matched-follower-keyword-overlap.md`（v1.6）。
- 用户原始 Pages 与成熟站 Positions 参见以上既有 `source_id`；2026-11-22 的 56 行去重及 55% 是上一轮 Deep Research **派生报告结论**，本归档不声称取得其原始文件 SHA-256。
- 本记录的来源级别：`DERIVED_DOCUMENT`，不得作为原始 Semrush 文件或 A 级成功案例使用。
