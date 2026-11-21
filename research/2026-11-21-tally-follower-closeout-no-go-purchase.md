# Tally Counter 后来者验证续研：停止泛重复查、锁定真实缺口（2026-11-21）

## 本轮基于的原始材料
- 用户此前上传的两个真实 Semrush US Positions first100 原文件（非网站摘录）：
  1. `tallycount.app` `粘贴的文本 (1)(20261121-034253).txt`，原件哈希 `cff496ce37f6030ec90cdd63e0db920b0a8847a08347810dd1e03ee4311a9b37`。
  2. `tallycountertool.com` `粘贴的文本 (1)(20261121-034941).txt`，哈希 `665dafbb84af569fd630ec670a7ba0214e6013ddc4ef1243b7ce893193791da6`。
- 用户 US Organic Research Pages 截图（最重要）：`屏幕截图 2026-11-21 114221.png`（头部US页面2026-11-19）；`屏幕截图 2026-11-21 114903.png`（后进入者 US Pages 主报告**2026-10**，但在12月之前就已显示**2026-11**月曲线气泡数值）。原件留在私有对话，不推送仓库。
- 参考审计：`data/audits/tallyhead-vs-tallycountertool-us-oct-nov2026.json`；仓库 `data/sources.csv` 已记载精确来源和哈希。本次复查了两个原始 TSV 的 11 字段、全部100行，含重复 SERP Feature、正确 URL、KD、实际排名。

## 1. 已通过的「成熟站 US 工具页自然流量」证据
`https://tallycount.app/` 本身就是加减计数器、免费即时结果，美国 Semrush Pages **45.1K/月（2026-11-19）**，占域名自然流量99.92%，895首页关键词。不是博客流量；但不可把全部45.1K当纯非品牌，因为 `tallycount app` 等品牌词在排名表中实际存在。
原始 rank row 样本前100：94组去重（keyword+actual URL），估算排名行流量33,319；普通数值结果91行/29,518，KD≤29普通数值19行1,445（**4.90%**）。核心 `counter` KD62、`tally counter` KD54，长尾低KD贡献有限。行业需求证据 PASS；「低KD可复制SEO增长」不通过。

## 2. 较晚独立站有美国自然工具页流量，但是最近不是一路上升
2026-10 美国 Semrush Pages `https://tallycountertool.com/` **估算1.6K/月**（官网免费计数工具 URL 本身约占99.80%，500关键词），不是博客；同张截图悬浮 **2026-11：US natural 1,086**（当前模型月度数据，不等于11月最终GSC准确点击）。11月20日 Global Domain Overview 拆US约1.1K（与同月tooltip方向一致），全球约7.3K，其中印度约2K并不作为目标市场收益。**这不支持“现在仍持续增长”的表述**。原因尚不能归因算法/竞争/获链，最晚一个点也可能仍在更新。
`tallycountertool.com` Verisign RDAP注册日2025-05-05，2026-07-31 SideProjectors有真实站点出售记录；其真正首次上线、旧域历史/链接迁移未经独立确证。引荐域名948，AS11；既不能将948当高质量，也不能没有链接清单就断言垃圾链接或付费作弊。

## 3. 同工具 URL 关键词匹配复算
- 头部用户100行全在 `/`；去重后94行。
- 后进入者100行中有1行 `total counter` 实际 URL 进博客，严格工具首页仅**99原行、96去重关键词、排名流量样本1,421**；普通数值93行流量1,407；**KD≤29仅26行流量129（9.17%）**。
- 后进入者有效前20关键词与头部**目前提供的前100**精确词重合 **13/20=65%（确定下限）**，这些词贡献该20词样本1,082/1,192=90.77%的估算排名流量。有效前100可见工具页样本中1,197/1,419=84.36%的估算排名流量来自已确认头部100词交集，但**不是完整500词加权流量重合比例**，也非 US Pages 1.6K。
- 7个未在头部前100中找到的有效Top20词：`3 counter`、`multiple tally counter`、`multi counter`、`multiple counters`、`multiple tally counter online`、`multiple counter`、`counter clicker`。若头部另外795个排名词中只需**至少一个**与这7词精确匹配，则后来者前20计数达14/20=70%。未读完头部实际895词，不得宣布70%“已通过”或“已失败”。故状态**UNVERIFIED**。
- 口径注意：`locounter` 或 `tele counter` 可能是其它品牌/语义；剔除后的统计要同时重建“有效关键词Top20”，此前粗略敏感性分析不能当严格最终分母。并且 head November与follower October不同报告月份。双方 homepage 明确同一手工计数任务，不是泛行业误匹配。

## 4. 新找到的第三方有日期佐证同任务新站，用作后续对照候选而非“失败样本”
- **`tapcounter.app`** 的第三方建站侦测记录 <https://firstsited.com/launch/sextyhn4/free-online-tap-tally-counter-tap-counter>：2026-09-07发现、**2026-09-08在线**、09-09实际扫描，有站点结构和网络信息；相较仅域名注册时间，这是更强的公开存在时点证据。注意“发现当天”未必是确切工具首发日，且该 FirstSited 记录对应 **`tapcounter.app` 而不是`taptapcounter.com`**，后者的2025博客不能套用。
- 真实相同手动计数工具 URL：<https://tapcounter.app/counters/tally-counter/>；可直接加减、设置目标、本地保存。网站另有其它工具，因此**只允许以该URL而非全域自然流量**参与后来者比较。
- **缺失**：该 URL 的US Google自然流量和Top20词、3/6/12月增长。网站2026-09才上线，短期未见公开流量排名不等于失败；现在不能将其归入严格同词成功/失败队列。此对照是真实、发布时间接近的新进入者，后续比随意找旧站更有价值。
- 公开网站 <https://tallycountertool.com/> 有免费工具和多篇博客；2026-07-31卖家自行披露Google自然点击8-9K/月、AdSense $35/月，数字**未被独立核验**，现有 US Semrush 1.6K/1.1K不等于广告收入；不以 $35 计算真实RPM或预期收入。其功能不缺多组计数、CSV、自动保存等，UI美化不是已经存在的SEO突破路径。

## 5. 决策和停止规则
**项目正式 `PENDING_NEW_ENTRANT_VALIDATION`，研究优先级降低，当前明确 NO BUY。** 已有一个后注册独立域名取得同任务US工具URL自然流量的B级正证据，因双70尚未证实且最新美国SEO估算低于10月高点、948引荐域名无法归因、缺年龄匹配弱增长对照、不具备实现月净利$300–$800的可验证广告商业论证，**不足以GO，也不是适合买域名的项目**。
- 已取得的两站首页Pages与原始前100词**不准重复向用户索取**。
- 只有继续查确实能改变结论时，按优先级：P1 `tallycount.app/` US Organic Research Positions 101–895（非已经提供的100行）或Semrush关键词差距工具只查上述7个精确词；P2 `tapcounter.app/counters/tally-counter/` US Pages及前20 Positions，以便判断同任务弱增长队列；P3 后站948引荐域名质量、历史转址及3/6/12月同URL增长。与美国同任务关键词搜索意图实际SERP门槛结合后才谈GO。若不能自助拿到则接受未知、存档停止无效追查并转下一个成熟工具方向。
- 研究重点不应继续无限扩大Tally PENDING名单；除域名外尽量零固定成本可行，但“免费技术容易做”本身既不是SEO壁垒也不是广告变现可行性的证据。

## 本轮证据性质
用户 Semrush 原始截图与导出= `ORIGINAL_AVAILABLE`（日期和US报告类型明确）；
第三方首次发现新站= `PUBLIC_VERIFIABLE`（不是第一次真实上线或SEO增长保证）；
卖家收入= `SELLER_CLAIM_ONLY`，非已审计GSC/AdSense；
缺真实流量的另一个新站= `UNKNOWN`，不得当0。
