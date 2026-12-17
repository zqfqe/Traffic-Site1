---
name: traffic-site-playbook
description: 免费 Google SEO 展示广告工具站选题、后来者验证、商业决策与建站交接。适用于寻找流量站、继续研究、Semrush 竞品核验、购域名、市场本地化与发布验收。
---

# Traffic Site Playbook v3.0

## 权威规则与边界

本文件是唯一现行研究流程；[policy.json](policy.json) 是唯一数值配置（版本、阈值、市场比例、工作顺序）。
references 只说明本步骤的取证方法，模板只收集结果；历史研究及 CHANGELOG 不定义现行规则。
用户最新明确指令优先；若与配置冲突先明确本轮范围，记录例外，不默默改变长期标准。
目标是免费 SEO 工具站广告净利润，不是目录数量、词数或流量数字；按配置目标做情景测算，不承诺收入或 GO 数量。
纯浏览器本地计算、Cloudflare Pages、GitHub 免费静态部署；不使用付费 API、后端、数据库、Workers/Cron 或高频人工维护。
禁止复制专有代码、文案、商标、受保护设计；相似功能不是抄袭证据。风险、版权、广告合规不可放宽。

## 固定工作流（policy.workflow 顺序）

0. **去重与接收证据 (dedupe)：** 查四张台账、原始报告、既有资产与已关闭检查；以国家/语言、任务、关键词集群、工具 URL 为单位。同域不同任务可查。旧报告接收/复用允许在抗 AI 之前；不是新查市场。
0A. **抗 AI 第一关 (ai_precheck)：** 先用 [ai-resilience.md](references/ai-resilience.md) 评估原始用户任务、相同输入输出、AI 路径和真实独立价值。FAIL → NO_GO；UNKNOWN/PENDING → PENDING_OTHER_EVIDENCE；均不新查流量、不索取 Semrush。前置 PASS 才开始市场研究，不能用虚构功能提高抗性。
1. **寻找成熟流量站 (mature_discovery)：** [discovery-engine.md](references/discovery-engine.md)。默认 mature-first，优先美国成熟独立免费工具站；国别明示，达到配置流量发现线才进优先队列。流量只证明线索，不证明成熟/工具价值。B 路线用 commercial profile 独立、有明确商业理由才查；非本专项机会仍可按 A/B 研究，绝不混入高流量名单。
2. **验证成熟站的需求 (demand)：** [semrush-evidence.md](references/semrush-evidence.md)，国别 Domain Overview → Pages → 精确工具 URL Positions；分离品牌、无关页面、普通自然结果。记录实际非品牌工具流量及来源。
3. **成熟站方向的基础 SEO (serp)：** 真实排名词、代表性词群的 KD/CPC（USD）、目标国 Google 自然前十、意图、可进入性、AI 摘要与点击空间。KD/CPC 优先值见 policy；不拿单个异常高 CPC 词代表全群。猜词和公开非定向搜索仅线索。
4. **技术、维护、广告 (feasibility)：** 本地实现、低维护、合规、成本及 [ad-monetization.md](references/ad-monetization.md) 初步盈利；用真实 SERP 复核抗 AI，同输入输出比较实际工具与 AI，并记录三类风险。无独立价值或无可行路径早停。
5. **短名单门禁 (shortlist)：** 只有上述阶段全过才深查后来者；没有决定性数据换方向，不能先列相似新站再让用户查询。
6. **寻找严格同方向后来者 (serp_follower)：** SERP-first，从成熟精确 URL 的实际非品牌排名词反查同国 Google 自然结果前十或可核查的同国共同排名报告（须能证明前十）。验证同任务、独立域名、较晚上线及可观察自然表现；无合格后来者则 PENDING_NEW_ENTRANT_VALIDATION。
7. **先核实同关键词 (keyword_match)：** [matched-follower-keyword-overlap.md](references/matched-follower-keyword-overlap.md)，两实际工具 URL、同国同语、精确同词。按 policy 计算词数和重合流量两个比例，必须双达标。截断/漏样/不足有效词保持 UNVERIFIED；同义词不计分子。
8. **验证后来者成功与失败 (growth_cohort)：** 同任务实际较晚上线（非注册日期）、独立性、同国非品牌页级流量历史、3/6/12月观察、同词弱增长对照。缺失不升级 A；排除旧域迁移、品牌/付费/社媒及站群干扰。对较短站龄记录不可得历史和合理边界，不虚构完整12月数据。
9. **最终可超越路径 (commercial_final)：** 真实功能与关键词/URL 矩阵、SERP 可进入、A/B 收益、运营现金成本、开发投入/工时、基准及 AI 压力情景和生存余量；实际或可核查保守假设。最终抗 AI PASS、合理利润及合规/技术条件必须成立。
10. **输出决策和购域名门槛 (decision)：** 数据和结构化验证齐全才 GO；未知使用 PENDING_OTHER_EVIDENCE 或 PENDING_NEW_ENTRANT_VALIDATION，实质反证 NO_GO。GO 只是商业通过，不等于购域名推荐；后者须 [Starter 主动缺陷闭环及购域名验收](https://github.com/chenmu2024/Website-Starter-Standard/blob/main/RELEASE-GATE-POLICY.md#proactive-defect-closure-and-domain-recommendation-owner-directive-2026-12-15)，先免费非索引预览验证批准功能及关键词、修复重大缺陷并复测，用户明确授权提前购买除外。

## 每轮执行

- 无指定方向按 policy 市场分配、[category-rotation.md](references/category-rotation.md) 轮换；默认不连续同大类。用户指定市场优先；非英语按 [local-language-markets.md](references/local-language-markets.md)，本土国别与真实语言独立取证。不主动选择 policy 排除市场。
- 启动：`python scripts/research_round.py --country US --profile mature-first`（替换本轮国家/profile）。无本地执行能力，按同口径人工检查真实资料并说明。
- 先审收到的报告和可推进缺口，再开新方向；队列与目录仅线索，必须通过阶段0A后才能展开新市场取证。有已授权 SEO 来源优先自行查；无授权不可称实时 Semrush。
- 每轮约定预算见 policy；没有可靠证据则换种子/赛道，不凑数、不重复索取。研究队列的空数据表示缺输入，不是市场没有机会。
- 给用户的报告请求须先按 Semrush SOP 检查历史国别、URL、范围及日期，默认数量遵循 policy；后来者必须先满足阶段1–6及真实共同词排名、后发和自然增长信号。具体说明一项决定性报告为何改变结论；无证据不请求。
- 每轮报告实际变化：新有证据的成熟域、关键词簇、独立有效后来者、推进项目、淘汰/冻结、用户查询和耗时。不要把运行脚本、目录数、写规则当成果。
- 按 [research-round.md](references/research-round.md) 记录真实轮次、阶段与增量；按 [research-register.md](references/research-register.md) 复用原始数据；暂缓需实质新证据才重开。

## 交付与经营闭环

- 用 [候选模板](templates/candidate-report.md) 记录证据和决定；新 A/GO 必须提交 `data/verification.json` 对应结构化证明，运行 `python scripts/traffic_site.py validate`；说明证据来自有权访问的真实来源。字段/断言校验不能认证外部事实。
- Semrush 是第三方估算，非 GSC 实际点击；排名样本估算不能当 Pages/Domain 或真实PV；未知为空而非0；CPC 不等于 RPM。保留原件定位、日期和内容哈希，私有原件不入 GitHub。
- 有授权才开发与推送；按 [build-and-release.md](references/build-and-release.md) 独立验收 LOCAL/GITHUB/CLOUDFLARE/SEO_LIVE/ADS；提交和 CI 不是实际部署、索引或广告收入。
- 每个获准建站的 GO 项目按 [建站竞品外链交接](https://github.com/chenmu2024/Website-Backlink-Engine/blob/main/standards/BACKLINK-INTAKE.md) 移交已验证同任务竞品及真实引用；复用原报告，缺报告标 awaiting_reports。不买链、不交换、不垃圾提交、不邮件外联。
- 新增语言由用户明确批准；同域目录与独立域名按实际本土需求、增量成本与收益对比，不擅自发布语言路由。
- 用 [operating-feedback.md](references/operating-feedback.md) 实际经营数据校准 RPM、增长和选题效率；不上传私有收入/访问数据至公开仓库、不新增付费服务。
- 最新主分支增量保存，不覆盖历史记录或并行工作；普通研究数据提交不触发 Actions，规则/代码/测试变更触发回归，保留月度及手动校验。

## 按任务读取支持资料

- 市场与发现：discovery-engine、category-rotation、local-language-markets。
- 证据：semrush-evidence、matched-follower-keyword-overlap；核查字段见 [verification-spec.md](references/verification-spec.md)。
- 商业：ai-resilience、ad-monetization、operating-feedback。
- 执行与交付：research-round、build-and-release；历史资料按需读，不加载历史版本规则。
