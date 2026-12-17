# Traffic Site Playbook · v2.9

专为**免费 Google SEO 流量工具站**设计的证据驱动型选题、后来者验证、建站与发布工作流程，以展示广告变现和极低固定成本为目标。

> **购域名前硬性门禁：** 头部老站有流量 ≠ 新站能竞争。必须寻找较晚进入的**同类工具网站**，核验上线时间、非品牌工具页自然流量、增长曲线与可复制的入场路径；若没有可信成功样本，默认 `PENDING_NEW_ENTRANT_VALIDATION`，**不建议买域名**。

> **2026-12-15 购域名决策更新：** 研究 GO 仅表示商业验证通过、可按授权建站。除非用户明确授权提前购买，正式购域名建议须同时通过 [Starter 主动缺陷闭环及购域名验收](https://github.com/chenmu2024/Website-Starter-Standard/blob/main/RELEASE-GATE-POLICY.md#proactive-defect-closure-and-domain-recommendation-owner-directive-2026-12-15)。先用免费预览验证全部批准核心功能及关键词覆盖，修复重大缺陷并复测。未通过工程验收不催买域名。原研究门禁保留，历史 GO 不改写。

## v2.9 · 抗 AI 第一关（2026-12-13，用户明确要求）

适用于所有新增流量站方向、市场本地化和待验证方向续研。历史去重/已收数据接收属于零成本准备，不是市场验证。**先评估原始核心用户任务的抗 AI 替代性，再做成熟站自然流量、Semrush、KD/CPC、SEO SERP、后来者及商业验证。** 禁止为低抗性方向请求用户报告，也禁止先完成 SEO 调研后才补做抗 AI。已有证据可复用，不重复索取。仅为识别任务可查看产品功能，不先搜流量。

按 [抗 AI 规则](.agents/skills/traffic-site-playbook/references/ai-resilience.md) 执行第0A步：列典型任务、相同输入输出、AI 直接回答/执行/生成文件或即时应用的替代路径、独立工具的真实摩擦优势及未来3–5年风险。使用现有100分评分作为诊断，不新增第二套评分或机械分数门禁；75分以上优先，65–74有条件复核，低于65不优先，关键证据未知不得假装通过。核心需求被等效低摩擦替代且没有独立价值 → NO_GO；不确定 → PENDING_OTHER_EVIDENCE；有可信独立价值且无明确致命替代反证 → 前置 PASS（只授权继续研究，不代表最终抗AI PASS或GO）。记录任务、日期、证据/推演、结论和理由；无需长篇报告。不得靠虚构附属功能抬高原始需求抗性。第4步仅用真实关键词、SERP及补充证据复核同一结论，第9步保留压力测试及最终 AI_RESILIENCE=PASS。前置失败或未知均不再投入流量调查或请用户查数据；有决定性新证据才重开。

## v2.7 · 全球高价值市场机会发现（2026-12-12，用户批准）

默认调研资源：英语60%（US/GB/CA/AU），德语15%（DE/AT/CH），荷兰语8%（NL/BE），法语7%（FR/BE/CH/CA），北欧5%（SE/NO/DK/FI），其他非英语5%（JP/IT/ES/PT/BR/MX 等按证据选择）。这是跨轮研究工作量的初始指导，不是建站配额或必须凑齐的数量；用户指定市场优先，按证据和去重后的机会质量动态调节。默认优先研究 DE/NL，再研究 FR/北欧；西葡语仅使用目标本土国家数据库，不借美国西语流量达标；不主动选择印度。

- 每轮先确定目标国家和主要语言，按该国家运行现有 research_round.py、discovery.py；不再默认固定 US。先复用已有报告与现有资产，先成熟独立免费工具站，再从实际工具 URL Positions 提取排名词，然后反查同国 SERP 和较晚进入的同类站。
- 新的高价值非英语候选初筛必须有代表性非品牌工具需求 CPC ≥ USD 1、KD ≤29；优选 CPC ≥2、KD ≤19，B 路线强线索 CPC ≥3。不能靠单个异常高价词、品牌导航、政府查询、博客、电商购买词或其他无关流量达标。缺数据保持 PENDING；明确核心集群不符合则早停。已有 A/B 路线保留，不追溯历史决策；低 CPC A 路线仅在明确独立的盈利证据及用户同意下作为例外，不能混入本专项合格池。
- 成熟站优先目标国自然流量 ≥10K/月，成功后来者优先 AS ≤25；这些为排序指标而非新增硬门禁。小市场及高商业价值 B 类可用有证据的较低流量，严禁混同全球流量与目标国流量。AS 与 DR 不互换。对照当地实际 SERP 前十；US 同任务可作为对照但不要求当地 CPC 高于 US，也不新增必查报告。不能把不同语言的同义词计入后来者双70%。
- 目标月净利润 $300–800；CPC 不等于发布商 RPM。按真实或明确假设的本国 PV、Page RPM、成本进行情景测算，实际付费或可信收入证据优先；不能编造收款。保留抗 AI、版权、广告合规、浏览器本地计算、零新增固定成本、低维护及原购域名门禁。没有可靠后来者和盈利证据不 GO。
- 复用已有计算引擎前先独立验证当地需求，按实际术语、货币、单位、数字格式、当地规范和 SEO/GEO 本地化；优先评估同域语言目录和独立域名的边际成本/收益，不盲目翻译或重复建设。建站、外链及经营管理沿用已有交接，按实际语言国家记录证据，不增加审批、门禁、外部 API 或定时任务。

详见 [非英语市场研究标准](.agents/skills/traffic-site-playbook/references/local-language-markets.md)。

## v2.6 · 优先验证关键证据（2026-12-10）

“继续找流量站”先按 v2.7 选择目标国家，再运行 `python scripts/research_round.py --country DE`（DE 为示例，替换为本轮国家），并按 [每轮执行规则](.agents/skills/traffic-site-playbook/references/research-round.md) 处理已有证据缺口和批量发现。去重移到搜索前，默认先复用已有导出，再从真实工具页的排名词扩展竞争网站。来源缺失时本轮仍换一条证据来源继续发现。购域名全部门禁沿用原规则。

## v2.5 · 研究效率与英文市场优先（2026-12-09）

历史 v2.5 曾以英文70%–80%、非英语20%–30%为默认研究工作量；已由 v2.7 的60:40指导比例取代。用户明确指定市场时优先遵从。原 A/B 双路线及全部购域名门禁保持。

每轮以约30分钟为研究预算，而非承诺后台持续执行。先任务级历史去重与现有资产检查，再批量发现成熟站、筛选实际工具页需求、深入少量高价值方向；20→5→2为工作规划而非强制数量。默认一次仅向用户索取1–2个决定性域名报告；每轮记录实际产出和用户查询成本。详见 [正式 Skill](.agents/skills/traffic-site-playbook/SKILL.md) 与 [Discovery Engine](.agents/skills/traffic-site-playbook/references/discovery-engine.md)。

## v2.4 · 批量候选发现引擎（2026-12-09）

优先执行 `python scripts/discovery.py seeds --country US`，从既有正面成熟站域名估流选择值得扩展竞品网络的种子；批量导入目标国 Competitors 报告，结合历史去重、来源 SHA-256 和时效生成候选队列。详见 [Discovery Engine](.agents/skills/traffic-site-playbook/references/discovery-engine.md)。没有在线 SEO API；不自动提升可信证据或 GO，原有门禁不变。

## v2.3 · 全赛道轮换（2026-12-09）

默认“继续找流量站”先读 [10大领域、60个细分赛道](data/categories.csv) 与 [赛道覆盖及进度](data/category-progress.csv)，再按 [轮换规则](.agents/skills/traffic-site-playbook/references/category-rotation.md) 选择历史研究较少的不同领域。默认不连续两轮研究同一大领域，明确新证据或用户指定时例外。历史去重、真实非品牌工具页自然流量、A/B双路线、抗AI、后来者和购域名门禁不变。进度计数不代表可盈利项目；100站建议分布不是配额。

## 固定研究顺序（v1.7 · 2026-11-21）

**先评估核心任务抗 AI（第0A步），通过后研究成熟免费 Google SEO 流量站，确认需求与基础可行，再找同功能同主要关键词的较新独立站验证成败，最后才考虑购域名。** 这与从「刚出现的新站/卖站页面」倒着研究不同。新站公开自报访问量或一次 SERP 排名只能作为线索，不能作为流量站已成功的证据。

| 顺序 | 阶段 | 必须回答 | 不通过时 |
|---|---|---|---|
| 0 | 历史去重 | 是否已经查过、NO_GO、建过、已有同域同国同报告数据？ | 直接复用/归档 |
| 0A | 抗 AI 任务前置筛选 | 原始任务是否存在可信独立访问价值？ | FAIL / PENDING，不查流量、不请求 Semrush |
| 1 | 找成熟免费工具流量站 | 具体哪个成熟域名和免费工具 URL 真实有 Google 自然搜索流量？ | 淘汰，换成熟站 |
| 2 | 需求与关键词 / URL | Semrush 目标国 Domain Overview → Pages 前20 → 工具 URL Positions；非品牌工具页有贡献吗？ | 停止查后来者 |
| 3 | 基础可行性 | KD≤29 优先、实际 Google SERP、关键词意图聚类、CPC/商业价值与可超越空间存在吗？ | 早停 / PENDING_OTHER_EVIDENCE |
| 4 | 工程/广告/成本排雷 | 能浏览器本地/低维护/低固定成本做吗？有版权、广告、安全风险吗？核心任务是否通过抗 AI 替代性门禁？ | 早停 |
| 5 | 形成短名单 | 是否值得在这个明确方向投入后来者研究？ | 归档并换方向 |
| 6 | 查同方向较新独立域名 | 是否和成熟站同用户任务、同国家、同主要非品牌词、同工具 URL？ | 暂缓，不无限补数据 |
| 7 | 严格同关键词配对 | 后来者 Top20 词数≥70%重合，且共同词贡献的后来者工具排名样本流量≥70%？ | PARTIAL/UNVERIFIED，不算同词成功 |
| 8 | 成功 / 失败对照 | 后来者实际较晚上线、3/6/12个月非品牌工具页增长，并有匹配的弱增长对照吗？ | PENDING_NEW_ENTRANT_VALIDATION |
| 9 | 差异化与最后的 SERP/成本复核 | 我们凭哪些真实功能、页面、市场差异及 SEO 路径可能超越？RPM 情景与成本是否支持盈利？ | PENDING/NO_GO |
| 10 | 决策与购域名 | 需求、同词后来者 A 级、入场路径、运营成本是否全部过门槛？ | 仅 GO 才建议购买 |

**关键修正：后发者成功是买域名之前的硬门槛，但绝不是第一步。** 发现新站 ≠ 后发者已成功；成熟站整域流量大 ≠ 对应免费工具页有流量；用户已给的 Semrush 截图、导出和审计不得重复索取。

研究时以一次研究批次先看成熟站（例如工作目标「约20个成熟站 → 约5个基础可行方向 → 约2个深查后发者 → 争取1个GO」）。数字是效率目标，**不承诺必有GO**。要连续筛选新候选，不要让单一 PENDING 项无限占用用户查询成本。

- [实际操作的 0–10 步门禁](.agents/skills/traffic-site-playbook/references/feasibility-gates.md)
- [Semrush 先老站后新站的取证规则](.agents/skills/traffic-site-playbook/references/semrush-evidence.md)
- [后发者的严格同任务同词验证](.agents/skills/traffic-site-playbook/references/matched-follower-keyword-overlap.md)
- [按调查顺序填写的候选报告](.agents/skills/traffic-site-playbook/templates/candidate-report.md)

## v2.1 · 后来者验证与用户查询门禁（2026-12-07）

**v2.1 用户 Semrush 请求门禁（2026-12-07）：** 成熟方向必须先完成非品牌工具页流量、KD/SERP、A/B 盈利潜力、抗 AI 与低维护初筛；然后由助手从成熟站真实排名词反查目标国 Google 自然 SERP 前10–20或国别明确的共同排名报告。每个拟查后来者须先提供实际共同非品牌关键词、自然排名、具体工具 URL、国家/日期/来源、较晚上线线索、独立性及可核实自然流量或增长信号。仅功能相似、域名新、一次索引/排名或营销自述不得进入用户查询名单。优先自主取证和授权 Semrush；确有决定性缺口才默认请求1–2个最有希望域名，扩大须用户明确要求且逐站说明信息增益。没有合格站就记录缺口并换方向；不要求批量查无信号域名。完整双70%、A 级增长、匹配弱增长对照仍是购域名条件。

详见 [正式 Skill](.agents/skills/traffic-site-playbook/SKILL.md) 与 [Semrush SOP](.agents/skills/traffic-site-playbook/references/semrush-evidence.md)。废止旧的5–8家发现、4–6家查询数量指引，不以数量替代证据。

## v2.2 · 抗 AI 替代性与广告流量生存（2026-12-07）

v2.2 抗 AI 升级：分别验证任务替代、搜索入口流失、Agent 绕过人类页面访问三类风险。第0A步先做核心任务抗 AI 筛选，第4步复核任务对照及目标国 SERP、独立价值评分；第9步用基准及 AI 压力情景复核净利润和生存余量。高 KD、CPC、成熟站/后来者流量及成本属于独立商业门禁，不再混入抗 AI 专项评分。新 GO 必须有独立访问理由、关键任务证据、明确的搜索/Agent 风险和合理压力情景；关键证据不足 PENDING_OTHER_EVIDENCE，核心任务已被更低摩擦等效替代且无独立价值 NO_GO。不得因高分放松原双70%、A 级增长、弱增长对照、低维护、广告合规及用户 Semrush 请求门禁。

原 v1.8 门禁仍适用，新增量化压力测试与证据分层；评分只作诊断，不是成功率或流量预测。

**抗 AI 替代性是新项目的硬性前置门槛，而非加分项。** 第0A步在流量验证前筛选核心任务，第4步基于真实排名与 SERP 复核核心任务是否仍需真实访问网站；第9步复核 AI 搜索、Agent 与人类广告流量风险。直接答案即可完成且没有独立访问价值则 NO_GO，证据不足则 PENDING_OTHER_EVIDENCE；均不买域名。原有门禁全部保留。

详见 [抗 AI 替代性门禁、100分评分与优先方向](.agents/skills/traffic-site-playbook/references/ai-resilience.md)。新 GO 还必须在决策 rationale 记录 `AI_RESILIENCE=PASS` 和证据定位；历史结论不改写。

## v1.9 · 广告盈利导向：双路线筛选（2026-12-01）

**目标是可持续广告净利润，不是最大化自然流量。** A 路线：低竞争、高流量；B 路线：低竞争、高 CPC、适中流量。成熟站 50K、后来者 10K 仅是 A 路线优先线索；B 路线可参考成熟站 5K、后来者 1K、核心非品牌工具词 CPC ≥ $3、Semrush KD ≤29（优先 ≤20）。所有流量/CPC 参考值都不是硬性门槛，不能只因流量较小就淘汰。

先核实同国非品牌工具页需求、CPC、KD、实际 SERP，再用保守/基准/乐观页面 RPM 测算广告收入和净利润。CPC 不等于发布商收入；没有可靠 RPM 时标明假设，不因高 CPC 自动 GO。保留历史去重、抗 AI、同词双70%、A 级后来者、广告合规与低维护购域名门禁。

详见 [广告商业价值双路线与收益测算](.agents/skills/traffic-site-playbook/references/ad-monetization.md)。历史低流量淘汰项仅在有新商业价值证据时重新评估，不自动改写旧决策。

## v2.0 · 高价值非英语市场（2026-12-02）

历史 v2.0 的50:50及 v2.5 的70%–80%英文比例均已被 v2.7 取代。按证据调整；优先 US 英文及德国 DE、荷兰 NL，随后北欧、瑞士/奥地利、法语、日本等市场。以**当地真实非品牌工具词 CPC ≥ $1、KD ≤29 且竞争可进入**为重点发现目标，而非假定所有小语种更容易。先成熟站工具 URL 与真实自然排名词，再作国别 CPC/KD/SERP 对照，然后查同国同语言后来者；不得用翻译猜词或跨语言词义匹配替代真实证据。低维护、抗 AI、双70%、A 级后来者、盈利情景及购域名门禁不变。

详见 [非英语市场研究、比较口径及本地化建站标准](.agents/skills/traffic-site-playbook/references/local-language-markets.md)。已建站优先评估同域独立语言目录，独立域名仍须完整 GO。语言候选、CPC、KD、RPM 均需逐项验证，本次规则更新不新增任何已验证市场或 GO 记录。

## 结构

| 位置 | 用途 |
| --- | --- |
| [Skill 入口](.agents/skills/traffic-site-playbook/SKILL.md) | 可由 Codex 项目级技能发现的主文件 |
| [.agents/skills/traffic-site-playbook/references/](.agents/skills/traffic-site-playbook/references/) | 可行性门禁、Semrush 证据、建站验收、历史经验 |
| [.agents/skills/traffic-site-playbook/templates/](.agents/skills/traffic-site-playbook/templates/) | 竞品报告与上线验收模板 |
| [data/](data/) | 候选、证据、决策和来源台账（4 张 CSV）；可追溯但不是实时数据 |
| [scripts/traffic_site.py](scripts/traffic_site.py) | CLI：去重、证据校验、购域名 GO 门禁、数据过期提醒 |
| [scripts/import_semrush.py](scripts/import_semrush.py) | 将带表头的 Semrush CSV/TSV 转为**待审查**数据，不自动写入可信证据 |
| [scripts/audit_rank_exports.py](scripts/audit_rank_exports.py) | 对已找回的无表头 Semrush 原始导出执行哈希、行数、去重及样本估流复算 |
| [data/original-exports.csv](data/original-exports.csv) | 6 份原始排名导出登记（2,800 行，仅记录指纹与元数据） |
| [data/audits/](data/audits/) | Tap BPM、Piano Chord、Convert Units 三份可复核审计摘要 |
| [tests/](tests/) | 真实和合成案例回归测试 |
| [.github/workflows/validate.yml](.github/workflows/validate.yml) | GitHub Actions 自动校验 |

`SKILL.md` 根目录文件保留兼容旧路径；真正维护的只有 `.agents/skills/traffic-site-playbook/`，避免双版本漂移。

## 使用和命令

将本仓库检出到希望使用 Skill 的 Codex 项目根目录；Codex 可以从 `.agents/skills/traffic-site-playbook/` 发现此技能。它**不会因为 GitHub 私有仓库已建立就自动安装到所有聊天或其他项目**。在不同项目使用时，需复制或安装 Skill 文件夹，或配置对应工具的技能路径。

无需安装 pip 依赖，Python 3.10+ 即可。

```bash
python scripts/traffic_site.py validate
python scripts/audit_rank_exports.py --verify-metadata
python scripts/traffic_site.py lookup taptempo.io
python scripts/traffic_site.py lookup https://www.tapbpmnow.com/some-page
python scripts/traffic_site.py decision tap-bpm
python scripts/traffic_site.py freshness --as-of 2026-11-20 --max-age-days 90
python scripts/import_semrush.py exports/semrush-us.csv --report positions --domain example.com --country US --date 2026-11-20
python -m unittest discover -s tests -v
```

新增候选时先 `lookup` 去重，并在来源台账 `data/sources.csv` 记录原件定位；再追加 `data/candidates.csv`、`data/evidence.csv`、`data/decisions.csv`。旧数据保留原始日期和 `source_reference`，**不默认为当前流量**。详见 [字段规范](data/SCHEMA.md)。

## 数据与决策约束

- `0` 只用于有来源支持的 Semrush **估算零**，未知用空单元格；绝不虚构实时 Google 访问量。
- `success_grade=A` 必须附带独立后发者上线证据、目标国真实工具 URL、估算非品牌工具流量、工具页流量及增长证据；脚本只能检查这些**证据字段是否完整一致**，不能自动证明数据真实性。
- `GO` 要关联同一项目的 A 级后发者证据，并经过需求、SERP、实施、成本、差异化等门禁；无数据用 `PENDING`。
- 不将新出现的同类站与**成功的新站**混为一谈；记录零流量样本，但不凭不明站龄的失败候选推断所有新站必然失败。
- **代码完成 / GitHub CI / Cloudflare 部署 / Google 收录 / AdSense 实际展示** 分别验收；成功一项不表示全部完成。

## V1.2 历史研究和来源追溯

- 2026-11-20 基础导入：**67 条候选记录、26 条证据记录、15 条来源记录**；不是把所有过去聊天自动变成真实可核的数据。旧记录与相邻 SaaS 方向不能作为广告工具站 SEO 成功证据。
- Tap BPM 8 张 Semrush 原始截图已逐个对应域名；`data/sources.csv` 记录其 **Library 文件标识、SHA-256、观察日期和证据级别**。截图原件仍保存在私有文件库，**未将图片二次上传到 GitHub**，减少版权与隐私风险。
- 其他来源分层：`DERIVED_DOCUMENT` 是历史分析文档，`CHAT_SUMMARY_ONLY` 是聊天摘要。此两类不应被当作独立 A 级新站成功证据。`src:<source_id>` 关联 `data/evidence.csv` 与来源台账；保留旧来源备注以避免虚构文件路径。
- 新导出文件使用 `import_semrush.py`：仅在 `staging/semrush/` 生成标准化 CSV、来源哈希、重复记录统计及异常标记。**导入不修改证据台账、不会自动升为 GO**，必须人工复核 Semrush 国家库、来源、页级非品牌流量、上线时间后才转入主库。
- `freshness` 用于识别超过指定时效的证据，属于复核提醒；不会偷偷覆盖旧数据。来源文件 SHA 只能确认内容一致，**不能证明 Semrush 估算准确**。

数据是**历史案例样本**，不是完整的用户历史数据自动同步库。新增 Semrush 截图、CSV 或过去案例需逐条补录，验证结论不能超出证据。


## V1.3 原始 Semrush 导出补证（2026-11-20）

已重新定位并通过 SHA-256 校验 **6 份原始 Semrush 排名导出，共 2,800 行**。它们仍保存在你的私有 Library，仓库只保存可查找的原件标识、SHA-256、审计结果和复核脚本，不上传私有原始排名表。按 `domain + keyword + URL` 去重，保留同一键的最高估算流量记录：

| 研究项目 | 原始行 | 去重排名行 | 不同关键词文本 | 去重样本排名流量估算合计 |
| --- | ---: | ---: | ---: | ---: |
| Tap BPM：3 个竞品 | 600 | 570 | 462 | 42,078 |
| Piano Chord：pianochord.org 两份导出 | 1,600 | 1,186 | 1,142 | 69,606 |
| Convert Units：convert-units.info | 600 | 595 | 546 | 12,949 |

**上述最后一列不是域名总自然流量，也不是单个工具页面流量，绝不能预测我们的新站收入或排名。** 历史 Domain Overview 指标继续单独保存在 `evidence.csv`，这些导出仅补充关键词排名来源。站龄、后来者非品牌流量、独立工具页增长仍未验证，不能因此升级购域名结论。

在已私下恢复原始文件的本机运行（文件名必须与目录清单完全一致）：

```bash
python scripts/audit_rank_exports.py --source-dir /private/semrush-originals --project tap-bpm
python scripts/audit_rank_exports.py --source-dir /private/semrush-originals --project piano-chord
python scripts/audit_rank_exports.py --source-dir /private/semrush-originals --project convert-units
```

CI 仅运行 `--verify-metadata` 检查提交的证据指纹和汇总内部一致性，不可能访问私有 Library 的原始文件。详见 [SCHEMA 与复算说明](data/SCHEMA.md)。

基础证据审计 v1.3：2026-11-20；研究顺序规则 v1.7：2026-11-21。

### 合规外链与真实用户发现（2026-12-07）

在成熟站及严格同任务后来者完成原有核验后，复用其真实第三方引用，寻找与目标工具高度相关、有读者价值且允许提交的资源页。记录具体来源页、目标工具页、适用行业、编辑规则、日期与证据；没有数据标未知，不要求额外付费 API 或重复索取 Semrush 数据。禁止购买、交换、批量生成或自动垃圾提交外链，不发送邮件外联，不因外链数量或权重估值直接判断 GO。该研究用于可复制增长路径与自然推荐，不新增购域名硬门槛、不改变原有研究顺序。已上线项目的统一外链台账及执行规范见私有 [Website-Portfolio-Manager](https://github.com/chenmu2024/Website-Portfolio-Manager/blob/main/docs/BACKLINKS.md)。

## Actions 低消耗规则（2026-12-12）

日常研究、候选及证据 CSV、报告和文档更新不触发 Actions。仅 scripts/**、tests/** 或 validate.yml 的 main push/PR 触发测试；每月1日 02:17 UTC 完整校验，保留手动入口。每次研究批次应在写入前按需离线运行 `python scripts/traffic_site.py validate`，尽量批量提交，校验失败如实记录并修复，不能降低 GO 证据门禁。避免为每条研究记录启动 CI。任务使用标准 Linux Runner，5分钟超时；同 ref 新运行取消旧运行。

## v2.8 执行效率改造（2026-12-12）

本次只调整研究执行效率，不改 v2.7 国别策略、CPC/KD、同词双70%、抗 AI、真实商业证据或 GO 门禁。每轮运行 research_round.py 或用同一口径读取台账：

- `registry_baseline`：查看真实研究覆盖、待补证和轮次记录；没有耗时数据不宣称提速。
- `evidence_worklist`：仅列目标国需求和 SERP 均已核对的待补证项目及原下一步、证据定位。不是自动重启队列；原决定要求暂缓、不重查时必须遵守。优先处理已收到报告、已有 active-checks，禁止重复索取。
- `discovery_queue`：复用已导入的 Competitors/域名发现队列，缺观察数据时明确为空，不造数据。优先从既有成熟站真实 Pages/Positions 出发，批量验证新任务，弱候选立即换站；同轮一次性给出最多1–2个决定性报告（活跃检查默认一项），具体域名/国家/URL/报告/理由，不要求用户验证无证据的域名。
- 不把脚本执行或工作流测试计为研究成果，不新增审批或 Actions 定时任务；研究数据普通提交仍不触发 CI。已有导出优先复用，实际完成研究时登记轮次，不倒填未知用时。

## 国家与语言交接

按目标国家、查询语言与具体工具任务拆分对照。同域多语言候选复用已验证核心功能，不跨国复用搜索量、难度、后来者或收入。沿用 decisions.csv，不改表头。研究记录保留 decision_id、project_id、日期、国家数据库、查询、排名 URL、同任务后来者及原始证据位置。当前结论与过去 GO 冲突时先核对最新决定。

既有交接按页面族标注 family、lang、country、query、decision_id、evidence（含来源提交），写明维持现状、部分扩展、完整扩展或独立产品评估及理由。交接给私有 Portfolio 的 portfolio_locales.py --decisions 读取台账快照。待补证、拒绝和未匹配项不自动加入发布范围。已有站点的语言扩展仍按原职责分工处理。不得将私有经营数据写回公开研究库。

### 如何确定具体新增语言

每次给出“维持现状”对照项，不按固定国家配额添加。先找当地有自然排名的独立工具页，再核对实际检索语言、非品牌查询、同任务前十和低权重后来者。已覆盖的需求、同语种不同国家和潜在新增需求分开记录。不能把国家访问量当作翻译需求。逐一列出推荐、暂缓和排除原因。证据不足时可以零推荐，明确下一项决定性证据。

复用 [Starter 的语言判断方法](https://github.com/chenmu2024/Website-Starter-Standard/blob/main/STATIC-LOCALIZATION.md#是否增加语言) 与已有研究数据。保守收益扣除被分流页面的原收入、当地维护费用，比较一次性投入回收期及同工时新站机会。按语言合并时剔除重复需求。只交接通过的具体任务。候选结果不替代原 GO 决策，存量网站沿用既有扩展职责，不自动新增任何路由。

**新增语言由站主本人决定。** 新站是否多语言、具体语言、目标市场和覆盖工具范围均由用户明确选择。先提交建议、依据、成本和维持现状选项。研究 GO、技术验收、默认配置、沉默、同意继续研究或完善体系均不构成授权。未明确同意前不新增语言页面、启用翻译或发布。范围不清只询问缺失部分，已明确批准的范围不重复询问。扩大范围需另有明确指示。既有页面维护和主语言交付照常进行。
