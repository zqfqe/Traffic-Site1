---
name: traffic-site-playbook
description: 研究、筛选、验证、建设和验收免费 Google SEO 流量站（以展示广告变现的浏览器工具站）。遇到“找新的流量站、分析竞品、购域名前可行性、验证后来者/模仿者、新站 SEO 入场机会、Semrush 数据、继续建站、功能关键词全部部署、Cloudflare/AdSense 验收”等任务时使用。要求先验证真实竞争和后发者成功案例，再决定购域名；以证据分级、去重、可复现工程验收为核心。
---

# 流量站全流程操作 Skill（v1.3，2026-11-20）

## 目标与固定原则

用户经营 **免费 Google SEO 工具流量站**，主要靠展示广告获利，不以订阅 SaaS 为默认商业模式。优先纯浏览器、本地计算、低维护、无付费 API、免费静态托管，**除域名外尽量零固定成本**。市场优先美国、欧洲、西班牙语及葡萄牙语；**不主动选择印度市场**。通常优先评估 Semrush KD ≤29 的关键词，但 KD 不是唯一或绝对否决条件。

**最重要的新关卡：后来者成功验证（Mandatory Follower-Success Gate）。** 老牌竞品自然流量很高只能证明需求，**不能单独证明普通新站有机会**。购域名前必须寻找功能高度相似、上线明显较晚的站点，验证这些后来者是否在较短周期内获得了真实的**非品牌、工具页面**自然流量，并解释可复制的增长路径。没有证据时标为 `PENDING_NEW_ENTRANT_VALIDATION`，不能以旧站流量直接给出 GO。

注意：公开网站存在同类功能不等于能证明“抄袭”。用“同类后来者/模仿型产品”，不要无证据指控版权侵权；可以借鉴功能/需求，不复制专有代码、版权文案、商标或受保护设计。

## 根据请求选择阶段

- **选题 / 研究 / 找新站 / 域名购买前：** 执行《references/feasibility-gates.md》的 0–10 步；硬性执行后来者成功验证。
- **Semrush 数据 / 截图协助：** 先用现有证据筛选，确需用户协助才按《references/semrush-evidence.md》提出明确批次；避免反复查询已经验证的域名。
- **已有项目继续开发 / 功能与关键词部署：** 先读取既有方案、关键词原始数据、仓库和项目状态，再依《references/build-and-release.md》完成实际代码修改、测试、推送和远端核验。不要无限拆期；若用户要求一版做完，就执行范围内完整交付。
- **项目总结与新一轮筛选：** 更新仓库 `data/` 中的结构化候选、证据与决策台账（格式见 `../../../data/SCHEMA.md`）；《references/research-register.md》保留历史解释。先查旧记录，跨会话不从零复读。

## 程序化核查（有本地 Python 环境时必须执行）

- 从仓库根目录运行 `python scripts/traffic_site.py lookup <domain>` 去重，再跑 `python scripts/traffic_site.py validate`；需要评估购域名结论时运行 `python scripts/traffic_site.py decision <project_id>`；必要时运行 `python scripts/traffic_site.py freshness --max-age-days 90` 提醒重新取数。
- 所有来源必须记录国家、观察日期、报告或截图依据；优先以 `data/sources.csv` 的 `source_id`、私有文件库定位、原件 SHA-256 和证据级别，关联 `data/evidence.csv` 的 `source_reference=src:<source_id>`。**脚本只检查字段和决策一致性，不能替代 Semrush 真实核验，也不能自动判断新站真正独立。**
- 新的 Semrush CSV/TSV 必须先通过 `python scripts/import_semrush.py <file> --report positions|pages --domain <domain> --country US --date YYYY-MM-DD` 生成待审查文件；不得自动把数据写成 A 级成功案例。
- 根目录 `data/` 为结构化台账；`references/research-register.md` 只是历史快照，不得把旧指标当实时排名。
- GitHub 仓库当前的 Skill 入口是 `.agents/skills/traffic-site-playbook/SKILL.md`，不要在根目录复制维护另一份版本。

## 每个候选必须遵守的执行顺序

1. **去重与范围。** 先核查历史已查、NO GO、已建站或待验证域名。识别用户要免费广告流量站，不自行改成 SaaS。说明数据国家/日期。
2. **需求证明。** 识别搜索意图与工具价值；优先拿到域名级自然流量、排名页及非品牌排名证据；免费竞品是需求证据，**不能因为“免费替代品多”而否决免费流量站**。
3. **头部原始竞品。** 记录真实域名、目标国家、估算自然流量、趋势、工具页流量、品牌/非品牌结构、主要功能及弱点。
4. **后来者成功验证——购域名前强制。** 寻找同类较新独立域名（而非只找新页面），确认首次上线与域名历史；核实 3/6/12 个月增长、非品牌工具页自然流量、引荐域名和具体排名。至少一次主动搜寻“已有成功后来者”和“明显失败后来者”，不能只报告成功者。无法找到证据，则标 `PENDING_NEW_ENTRANT_VALIDATION`，不制造 GO。
5. **SERP 可进入性。** 核实主词和长尾词实际 Google 前 10 位：是否出现可挑战的新站/低权重工具页、域名壁垒、内容质量差距、站点品牌占位；KD≤29 作为优先，但必须结合 SERP 判断。
6. **关键词与 URL 聚类。** 分开“原始关键词排名记录数 / 去重关键词数 / 不同搜索意图数 / 需要的实际页面数”。同意图共用一个好用页面，独立意图要有真实功能和独特内容；严禁批量生成空/重复 SEO 页。
7. **差异化与 AI 替代性。** 写清产品具体比已验证后来者好在哪里，以及这种优势为什么会提高搜索页竞争力，而不是声称“UI 好看就能超越”。
8. **成本 / 实施 / 广告。** 对 Cloudflare Pages、浏览器本地计算、流量成本、API、版权、隐私、Ads/AdSense 风险作实际约束核查。没有变现证据不能编造 RPM 或收入。
9. **明确结论。** 只能 `GO` / `PENDING_NEW_ENTRANT_VALIDATION` / `PENDING_OTHER_EVIDENCE` / `NO_GO`。每个结论必须列证据、反证、未知和具体下一动作。不能用刚上线的新站 0 流量就绝对判死；也不能把成熟老站流量作为 GO 充分依据。
10. **域名购买门槛。** 默认 `GO` 且后来者成功案例可信、可执行入场路径存在后才建议买域名；`PENDING` 项目可继续零成本原型，但必须显著告知风险，不能催促买域名。

## 后来者成功案例判定（必须具体回答）

- `同类性`：它的核心免费工具、目标用户和搜索意图是否与原始竞品及本项目相同？仅一个页面包含相关词不够。
- `时间线`：WHOIS/RDAP 注册 ≠ 第一次上线；对照历史快照、索引时间、产品更新和排名增长。缺证据写未知，勿称“2026 新站”。
- `流量质量`：Semrush 估算自然流量看目标国，重点分离品牌与非品牌；查看 **Organic Research → Pages** 上核心工具页的实际排名流量，不用整域流量冒充单个工具页流量。
- `增长可信度`：至少看过去 12 个月趋势；标记短期波动、重定向旧域、过期域名、子目录、付费流量/社媒引流、首页品牌流量及大量无关博客。
- `后来者对照组`：同时整理 1–3 个成功/增长案例与数个无明显增长案例；若只有失败者则说明尚无成功证据，不因功能类似而推荐。
- `可复制性`：明确其流量靠哪些非品牌词和页面，是否有我们可实现的功能、SEO、多语言、性能或内容优势。**成功样本只是提高信心，不保证我们的新站也成功。**

## 验证与事实表述底线

- Semrush/Similarweb 流量是**第三方估算**，不等于真实访问日志；时间、国家、报告必须标明。来源级别明确区分 `ORIGINAL_AVAILABLE`、`DERIVED_DOCUMENT`、`CHAT_SUMMARY_ONLY`；无页级非品牌与上线证据时不能由高域名流量推断后来者成功。
- 关键词搜索量不是本站流量；KD 低不等于入场容易；已写代码/部署关键词 ≠ Google 已收录/有排名。
- GitHub CI 通过 ≠ Cloudflare 已部署；本地体积估算 ≠ Lighthouse 分数；预览版 `noindex` ≠ 正式站已 SEO 上线。
- 用户明确要求开发并已有已授权仓库：能修改、测试、推送、核验时直接做；不能完成就具体说明缺口，不虚构 SHA、验收数据和成功结果。
- 任何需要用户手动 Semrush 的工作，**必须提供**完整域名、国家数据库、报告名称、要截图/导出的字段与行数、用途、优先级。若前一批候选数据证伪，停止继续让用户付出无价值查询成本。

## 默认输出结构（不堆砌空洞评分）

1. **结论与证据等级**：需求验证 / 后来者验证 / SERP 验证 / 可实施性，分别写已证实、未证实。
2. **竞品表**：原始老站与后来者分开，包含 `域名｜国家｜首次上线证据｜自然流量｜非品牌比例｜主力工具页｜增长时间线｜引荐域名｜证据时间`。
3. **后来者失败/成功机制**：什么帮助后发站突破，什么在失败站上不起作用。
4. **关键词 → 搜索意图 → 功能 → URL**：只显示通过验证的页面。单词搜索量不累加为总需求。
5. **购域名建议**：明确 `GO/PENDING/NO GO` 与证据、缺口、下一动作；不要自动推进购买。
6. **开发请求**：报告改动文件、测试结果、远端提交和线上状态，各自真实可核。

请按需读取本 Skill 附属资料（不能省略必要证据检查）：
- `references/feasibility-gates.md`：完整购域名前评估流程及门禁。
- `references/semrush-evidence.md`：用户协助查询清单和防重复要求。
- `references/build-and-release.md`：代码、关键词和 SEO 上线验收。
- `references/research-register.md`：历史去重及 Tap BPM 失败后来者示例（静态快照，不作实时数据）。
- `templates/candidate-report.md`：单个候选完整评价模板。

- `templates/release-checklist.json`：五层上线状态验收项。
- `../../../data/SCHEMA.md`：结构化候选、证据、决策及来源 CSV 字段。
- `../../../scripts/import_semrush.py`：离线 Semrush 原始导出标准化工具，自动生成待复核结果，不自动写入证据主库。

## 原始 Semrush 导出复核（v1.3）

已找回 Tap BPM、Piano Chord、Convert Units 三项研究的 6 份真实无表头 TSV，共 2,800 行。研究前先执行 `python scripts/traffic_site.py lookup <domain>` 和 `python scripts/audit_rank_exports.py --verify-metadata`。需要复算原件时在**私有目录**运行 `python scripts/audit_rank_exports.py --source-dir <private-folder> --project <tap-bpm|piano-chord|convert-units>`；不能把原始文件复制到 GitHub。

必须区分：原始排名**记录行数**、按 `domain+keyword+URL` 去重的排名行数、不同关键词**文本**数、不同搜索意图数和实际**功能页面数**。去重样本估算流量不是整站访问量、不是工具页访问量，尤其不是后来者成功证据。核对 `data/original-exports.csv`、`data/audits/` 与 `data/SCHEMA.md` 后再引用旧指标；来源日期来自原研究方案，不能称为今天新鲜流量。
