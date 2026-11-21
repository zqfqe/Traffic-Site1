# 2026-11-21 Tally Counter 同任务较晚进入者：美国真实 SEO、关键词精确重合与收入声明核查

**研究项目**：`tally-counter-us`  
**成熟免费工具**：https://tallycount.app/  
**独立后进入者候选**：https://tallycountertool.com/  
**国家**：US，英语  
**正式结论**：`PENDING_NEW_ENTRANT_VALIDATION`（没有 A 级匹配增长样本，暂不买域名）。  
**证据基础**：用户 2026-11-21 提供该后来者 Semrush 全球 Overview 截图、**2026-10** 美国 Organic Research → Pages 与 Positions 截图、美国 Positions 前100条原始 TSV；与此前 `tallycount.app` **2026-11-19** 美国原始 Semrush 截图与100条词表逐项比对。完整去重元数据见 [data/audits/tallyhead-vs-tallycountertool-us-oct-nov2026.json](../data/audits/tallyhead-vs-tallycountertool-us-oct-nov2026.json)。四份新原件只存储**路径定位与SHA-256**，不向公开 GitHub 上传源文件。

## 1. 验证成熟市场需求（已完成，复用既有原件，禁止重查）
`tallycount.app/` 免费即时手动加减计数，US Semrush 2026-11-19 Organic Research Pages：**45.1K/月自然流量估算**，占全站 **99.92%**，该 URL **895 个自然排名词**。免费主工具获得主要流量已证实，博客/付费页非核心来源。**不等于所有45.1K都为非品牌**。原始 USA Positions 前100行去重成94组、rank-row流量样本33,319，普通数值排名91组、样本29,518，其中Semrush KD≤29只有19组、样本1,445（**4.895%**）。主词 `counter` KD62，`tally counter` KD54，这不是轻松的低KD市场。勿与公开 Website Traffic channel 指标混用。

## 2. 后来者真实美国 Google 自然工具页流量（本轮通过）
### A. 2026-11-20 Global Domain Overview 截图
`tallycountertool.com` 全球 Google Organic估算 **7.3K/月**，全域自然词约 **1.6K**，AS **11**，引荐域名 **948**，反向链接约1K。国家：印度约 **2K**，US **1.1K**，FR **226**；其余国家约4K（合计为模型粗取整，不做精确合计）。本项目定位美国，不将印度/全球流量冒充 US。全球品牌词估算0%，不能直接认定美国首页全部非品牌。RD948具体质量、购买/网络来源未知，不能推断“低外链新站就能复制”。

### B. 2026-10 US Organic Research → Pages（官方）
2026-10 网站美国 Google 自然流量约 **1.6K/月**（网站估算，截图 UI 四舍五入）；自然登陆页7个。免费手动计数器首页 `https://tallycountertool.com/` **占99.80%**、约1.6K/月、**500排名词**；首个博客页约3/月，其余列出博客页0。这次真实验证**有美国同功能工具 URL 自然流量**，不是卖家自述，也不是博客驱动。2026-10 UI 显示自然流量 +25.44%（对比期取决于平台）；2026-11-20 全球 Overview 美国1.1K，则**不能说从10月持续上涨至11月**，既不同报告日期，也不宜拿圆整值计算月增长率。

### C. 2026-10 US Organic Research → Positions
全域US排名词 **544**；取用户原始前100条（11列，无标题）。这100原行中**99行 URL 是免费计数首页**，另1行 `total counter`、流量样本3，实际落到 `/blogs/the-best-free-online-tool-to-count-anything-instantly`。严格样本**必须剔除这行博客**：
- 全域100原始行 rank-traffic 简单和1,518；严格同工具首页99行，原始和1,515；
- 同词 + URL + SERP features 去重取最大rank traffic：首页**96组**，去重rank-traffic样本**1,421**；
- 首页普通数值排名**93组**、样本**1,407**，仅AIO的3组样本14；
- 主页普通数值排名 Semrush **KD≤29 的26组**，样本**129**，占主页普通数值排名样本 **9.17%**；
- 前两项（已去重）分别 `tally counter` position6、KD52、rank traffic434；`tele counter` position7、KD48、rank traffic398。两条合计832，约占普通排名首页样本1,407的**59.13%**；此为流量样本份额，不能自动解释为全站Pages估算占比。核心来自 KD较高的词。
- `multiple tally counter` 等小词KD约3–18且排名前5，但单词搜索量仅70–170左右，在样本中贡献很有限；不能把它们当高流量突破口。

## 3. 严格同词重合审计：**UNVERIFIED**，不是已通过70/70，也不能判定真正失败
两站 URL 均是首页即时加减计数工具，输入/输出和主词 `tally counter` 相同；按Unicode NFKC / 小写 / 连续空格归一化后 exact keyword + actual tool URL 交叉检查；重复SERP features按每个词与URL最大rank traffic保留。不混博客、不混登录、不把AIO与数值结果重复相加。

成熟站前100原记录去重94组 vs 后来者严格同URL前100中99原记录去重96组。两份100行词表中原始交集 **47个精确关键词**（交集计数含一个头部品牌导航词，不能全当有效非品牌）。
- 排除显然头部品牌导航 `tally count app` 等后，后来者**前20个去重有效非品牌关键词**中，成熟站已提供的前100里能确证 **13/20 = 65%** 精确同词；这13条占后来者前20去重rank-traffic样本 **1,082 / 1,192 = 90.77%**。
- 不限前20，后来者首页前100里的有效非品牌 rank-traffic 样本总数1,419，其中已知重合词样本**1,197 / 1,419 = 84.36%**。这一加权比例针对**两份截断导出可见的流量样本**，不是所有544词完整贡献，也不是官方 Pages估算。
- `locounter` 可能是其它品牌/别的搜索意图；若审慎剔除，前20 **12/20=60%**，重合流量份额 **89.73%**；在全样本比值 **83.66%**。再同时剔除 `tele counter`（词串同，但意图仍可疑），前20 12/20=60%，前20重合流量 **84.36%**，全样本 **76.90%**。
- **切勿把 65% 视为证实低于70%的最终失败**：成熟站免费首页有895排名词，原件仅前100，另外795里可能还有新站 `multiple tally counter` 等词。对方本次仅导出前100，尚有首页500词。按 Playbook 匹配状态 `UNVERIFIED`。也不能把样本的90.77%/84.36%直接写作`EXACT_KEYWORD_MATCH_VERIFIED`。

## 4. 较晚进入时间线核实
- 成熟 `tallycount.app` 在 AlternativeTo 2021-02-03有独立公开目录条目（不一定是它首次上线）。
- **Verisign 官方 RDAP**：`tallycountertool.com` **注册于2025-05-05T13:15:20Z**；注册商 Hostinger。来源：https://rdap.verisign.com/com/v1/domain/TALLYCOUNTERTOOL.COM ；Whois.com 报相同日期。这可证明后来者**现有域名较晚注册**，不证明当日工具上线。
- 后来者在 SideProjectors **2026-07-31** 的出售广告独立有记录，表明至少那时产品已经公开：https://www.sideprojectors.com/project/87217/free-online-tally-counter-tool-website 。该页自称每月GSC点击8–9K，AdSense月$35，主词排名第6，美国为来源国家首位。**这些都是卖家未经原始GSC、广告账单验证的描述**。本轮US Semrush 2026-10/11确认1.6K与约1.1K；Global Overview 11月约7.3K，与卖家自称的Google clicks本就日期、工具、覆盖国家不同，不等于伪造、也不能证明其声称精确。
- **尚未核实首次工具正式上线日期、旧域重定向与历史外链、所有权关系、3/6/12月同行自然流量增长、同词弱增长队列**。有官网与Semrush增长证据，作为后发样本分级最多暂定 **B级（有证据缺口）**，不是 A。

## 5. 技术/成本/广告和最终关卡
免费手动计数器可 JS localStorage/IndexedDB、纯 Cloudflare Pages 静态站，除域名基本无固定成本，广告布局不要干扰操作；但已有免费竞品覆盖计数器、多组计数、CSV/PWA/离线，用户功能需求已被满足。纯靠「UI更好」不能解释为什么追上已有网站。头部主力 `counter` KD62、`tally counter` KD54；后来者主要 `tally counter` KD52和 `tele counter` KD48，占取样普通排名样本约59%，长尾KD≤29的取样流量不足10%。对新站而言这类高KD、SERP sitelinks/AI Overview与外链壁垒依然明显。

**最重要结论**：旧站免费计数页美国SEO月45.1K确证；较晚独立域名的相同免费工具首页美国SEO 2026年10月约1.6K确证，后者是少见的**后来者存在真实工具页自然流量的实证**。但双70%精确词仍未证实，排名来源和时间线仍有缺口，且广告卖家收入数字并非真实性证据。按正式门禁：
**`PENDING_NEW_ENTRANT_VALIDATION`，继续核实但不购域名。**

**下一轮最小增量验证**：绝不重复索取已给的 `tallycount.app` US Overview/Pages/Positions100，或 `tallycountertool.com` US Overview/Pages/Positions100。若值得进一步验证只需**成熟站首页 URL (`tallycount.app/`) 美国 `Organic Research→Positions` 导出排除已给Top100的后续排名行（101–895），字段 Keyword、URL、Rank Traffic、Position、KD、SERP feature**，以明确新站Top20尚缺的最多七个词是否实际共同排名；必要时补后来者工具 URL后续排名词来校正加权比例。若严格匹配真的≥70，再核查同功能同关键词增长弱站、外链来源和发布日期；否则马上早停。用户未同意再次提交原件时，保留UNVERIFIED并换成熟市场，不催同一报告。

### 来源可复核
- `data/sources.csv` 收录用户新截图与TSV exact SHA256，原始内容留在对话私有目录。
- `data/audits/tallyhead-vs-tallycountertool-us-oct-nov2026.json` 为审计汇总；**不将私有原始词表公开上传**。
