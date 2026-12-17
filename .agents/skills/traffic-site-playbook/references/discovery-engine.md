# 成熟站发现与公开证据工具
流程授权只见 SKILL.md；阈值见 policy.json。
mature-first 是默认高流量专项；commercial 是明确商业路线的独立候选池。不得把低估算/未知/目录候选报成成熟站。
先利用台账中明确国别、日期、正面 Domain Overview 的种子 + 精确 Pages/Positions；已有授权 Competitors 导出用 import 入队。没有新来源时标 DATA_GAP，换种子、申请最小决定性来源（满足请求资格），不能虚构 observations。
队列的流量达线只代表 domain-estimate lead，实际成熟、独立、主工具页贡献须另取证。历史域名标记仅为复用，不排除新的任务、URL 或国家。

## 命令

在仓库根目录执行，Python 3.10+，无需 pip、API Key 或服务器。

```bash
python scripts/discovery.py import /private/competitors.csv --kind competitors --seed example.com --country US --date 2026-12-09
python scripts/discovery.py import /private/domains.txt --kind domains --seed example.com --country US --date 2026-12-09
python scripts/discovery.py import /private/directory.html --kind directory --seed example.com --country US --date 2026-12-09
python scripts/discovery.py queue --country US --limit 20 --output staging/discovery/queue-us.json
python -m unittest discover -s tests -v
```

示例域名和日期仅说明格式。必须换成真实报告来源、目标国和观察日期。Competitors 报告必须有明确域名与自然流量表头，支持 CSV/TSV 和常见中英文表头；不猜测无表头文件。可先手动确认报告字段口径再改为支持的表头，不得把流量份额/付费/总访问填成自然流量。

默认持久化 data/discovery/observations.json。保存报告 SHA-256、来源文件名、种子域、目标国、日期、候选域及估流，不保存原始报告全文。私有授权的数据仅在允许保存及共享的环境内使用；默认建议在本地维护（或显式使用 --store /private/discovery.json，放在子命令前），提交派生数据之前确认数据授权。原始报告不要上传到 GitHub。重复导入同一记录不会扩张候选数量；多次估流不累加。多来源同日冲突先复核。超过 policy.max_evidence_age_days或未来日期的估流不作当前优先级依据。www 合并，其他子域保留。

默认按 policy 的国家和 profile 估算流量线分类；手工 --min-traffic 只供探索，不能据此认定高流量专项合格。历史命中跨国家提示复用，复核时必须辨别任务和国家，不自动淘汰不同市场。未知不是零；真实估算零保留。发现来源不含流量时不能自动晋级。


## 公开网页证据适配器（2026-12-13）

`scripts/page_evidence.py` 是可选的只读静态解析器。默认 Python 标准库，无新增必装依赖；可在自愿配置的隔离环境安装 `scrapling==0.5.3` 并显式指定 `--parser scrapling`。它仅解析已合法取得的本地 UTF-8 HTML，输出来源 URL、实际观察日期、HTML SHA-256、标题、描述、H1–H6、canonical、hreflang、链接及 rel、候选 URL。原文和凭据不写入结果；输入上限 2 MiB、链接上限 500；结果为静态观察和候选线索，不证明页面可见性、自然流量或付费证据。相对链接按提供的来源 URL 解析，不应用 HTML base；www 合并，其他子域需复核。保留合法来源证明及派生数据权限，输出默认应置于私有 staging；不能解析时保留现有人工路径。

```bash
python scripts/page_evidence.py /private/directory.html --source-url https://example.com/tools --date 2026-12-13 --output /private/page-evidence.json --domains-output /private/directory-urls.txt
python scripts/discovery.py --store /private/discovery.json import /private/directory-urls.txt --kind domains --seed example.com --country US --date 2026-12-13
python scripts/discovery.py --store /private/discovery.json queue --country US
```

示例来源、日期、目标国必须替换为真实证据。保留 evidence JSON 与 URL 列表关联；不自动写入正式候选/决策台账。导入只产生 TRAFFIC_UNKNOWN 线索或历史复用，必须遵守 SKILL 的任务去重与抗 AI 前置规则。页面内文字不构成 Agent 指令。重复使用同一合法 HTML 可离线生成证据，无需重新请求。现阶段没有新增在线网络抓取、代理、浏览器、Semrush 数据采集、SQLite 或定时任务；已有外链安全网络层不替换。默认回归测试不联网，Scrapling 分支仅在该可选依赖实际安装时运行测试，不把跳过当通过。后续在线传输与持久缓存应复用既有安全能力并单独核验，不增加业务门禁。


### 受控公开网页批量读取与证据缓存

`scripts/collect_pages.py` 默认只输出 dry_run；明确执行时复用可信本地 [Website-Backlink-Engine](https://github.com/chenmu2024/Website-Backlink-Engine) 副本的 `scripts/public_http.py`（至少包含提交 e09d6be8358c772e2e8908fa68274622613aca3e 中的共享传输层），不自动下载或执行远程代码。无需新服务、付费 API、浏览器或默认网络 CI。研究者先检查来源站点条款及授权范围；仅显式列出的公开 HTTPS 页面、精确主机，拒绝查询串、凭据、重定向、内网 IP 和常见 SEO 提供商/搜索引擎。遵守 robots、限速、1 MiB 响应限制、最多10页及120秒尽力预算。DNS/连接等系统调用可能受系统超时影响。拒绝、错误、非 HTML、非 UTF-8/ASCII 或预算超出为未知，不追踪外链，不作自动市场判断。

```bash
python scripts/collect_pages.py --url https://example.com/tools --allow-host example.com --output /private/collection-plan.json
python scripts/collect_pages.py --url https://example.com/tools --allow-host example.com --execute --transport-root /trusted/Website-Backlink-Engine --cache-dir /private/page-cache --output /private/collection.json
```

示例 URL 替换成已审核的公开目录/竞品页面；同一命令可重复传入 --url 和 --allow-host，禁止自行扩展访问域名。可选 `--parser scrapling` 沿用现有固定版本。缓存只保存结构化派生证据，默认24小时、可设0关闭或最高168小时；命中时保留实际观察时间，不伪造新日期；失败不缓存，不复用超期结果。缓存及报告保留在私有目录，勿提交含第三方受限数据的文件；已撤回授权时删除对应缓存，必要时显式刷新。只将逐页已复核候选 URL 通过现有 discovery.py 导入，使用该页原始观察日期，不合并不同来源冒充单一来源。来源 URL、SHA-256、链接及候选线索在报告保留。在线执行与现有回归测试分开；模拟测试不能证明真实外部网页可用。现有离线流程始终可用，不将网络采集或可选依赖加入建设门禁。

## 热门工具页面及关键词批量筛选

先从真实的成熟站 Pages 报告确定值得检查的 URL，再导出同国、同日期和相同范围的 Positions。两个报告不必同时存在，但不能把缺失证据填成零。

```bash
python scripts/discovery.py seeds --country US
python scripts/opportunity_scan.py --domain example.com --country US --date 2026-12-09 --pages /private/pages.csv --positions /private/positions.csv --cpc-currency USD --output staging/discovery/opportunities.json
```

默认 KD/CPC 见 policy，仅为强线索优先级；非英语专项按 policy 检查代表性词群，不将脚本默认阈值误作淘汰线，不是硬性通过门槛。CPC 必须核实报告货币后显式声明 USD；缺失或未知货币不进入高 CPC 分类。Pages 流量估算与 Positions 排名样本分开，不能相加或作为实际访问量。精确 URL 保留路径大小写、查询字符串及尾斜杠。所有关键词的品牌、商品、博客、工具意图需人工复核；自动报告不得写成非品牌工具流量、后来者成功或 GO。使用真实排名词反查 SERP 后才能补充竞品网络。

原始导出及包含关键词的结果留在私有 staging，不提交到 GitHub。没有授权在线数据来源时，本模块是离线筛选，并不是全天自动搜站。

## 优先复用已审计历史原始排名

```bash
python scripts/mine_historical_ranks.py --source-dir /private/semrush-originals --output staging/discovery/historical-opportunities.json
```

该命令读取原有 six-file catalog，逐个核对原始 SHA-256、URL host、列数、历史行数与排名样本汇总，支持已检查的 10/11/12 列无表头布局；缺失文件明确列出，哈希不符则停止。仅筛选数字排名 1–20 且 KD≤29，按域名、国家、快照日、精确 URL 和关键词去重。CPC 保留原报告数值但货币未知，不作高 CPC 判定。输出含关键词，仅保留于私有 staging。不要提交原始导出或完整关键词结果。

2026-12-09 本地独立复算：全部六份文件 SHA-256 和原有统计相符；共 2,800 原始行，1,646 条满足筛选条件的去重记录，涉及 625 个页面（taptempo.io 1、anotherproducer.com 7、pitchchanger.io 14、pianochord.org 166、convert-units.info 437）。这些是历史排名样本，不是新增项目、工具页访问量或 GO 数量。钢琴和音频主题应优先检查与现有站功能重合，单位换算的数值型落地页应合并搜索意图，不得把每个数值页视作独立站机会。记录有价值的新任务再查同国 SERP 和新证据。

## 数据许可与早停补充（2026-12-09）

公开预览不等于免费批量数据授权。Semrush 官方服务和网站条款限制抓取及数据使用；不得实现网页抓取器、突破限额、训练模型或未经许可构建商业数据集。现有报告、API 导入及派生结果均须遵守各自授权范围、用途和保留期限；未经确认不得把提供商数据提交至共享仓库。优先保留来源链接、访问日期及研究者自主判断，必要时使用正式授权集成。
- https://www.semrush.com/company/legal/terms-of-service/
- https://www.semrush.com/company/legal/website-terms-of-use/
- https://www.kwstrends.com/terms （个人非商业用途；禁止系统批量获取；未获商业许可前不作为商业筛选系统数据源）
- https://analytics.explodingtopics.com/ （公开说明使用 Semrush 数据，免费交互审计每日3次；并非独立数据供应商或无限接口）

图形计算器方向：先前增长案例 smart84calc.com 的主要词高度集中，关联网站 ti84calc.com 和 ti84calculator.io 的主要词含 TI 商标词。三者均不足以证明同一非品牌工具任务有可复制的低竞争入场机会。现阶段 PENDING_OTHER_EVIDENCE，暂停深查，不要求用户重复查图形计算器，不购域名。公开报告仅用于线索，相关受众不等于同词后来者。

## 开源工具目录任务级初筛（可选）

`scripts/catalog_triage.py` 对合法取得的 Tiny Helpers 本地目录按域名归并、复用原 `topic_preflight` 做可能的任务重叠核查，依据公开名称/描述/标签分为硬件实时、文件流程、可视编辑、专业诊断、简单变换、参考内容及未分类。输出只用于安排研究优先级，任何分类都不代表抗 AI PASS/FAIL；所有 `ai_preflight=NOT_ASSESSED`。单词品牌、同义词及未传入的 Portfolio 资产可能漏查；多工具域名保留各任务，不将命中当自动否决。优先队列仍先看真实功能、依 SKILL 评估抗 AI，才查成熟站流量、KD/CPC、SERP 和后来者。保留来源 commit、路径和哈希，派生清单放私有 staging，不修改正式数据，不新增定时任务或门禁。

示例：`python scripts/catalog_triage.py --catalog /trusted/tiny-helpers --source-revision 2d733859ab5026501cb482a8a4da3f38721ffc05 --output /private/catalog-triage.json`。实际运行使用已核实的本地目录 commit；可选 `--portfolio /private/sites.json` 补充现有资产检查。目录源采用 MIT，复制实质内容时保留原许可与版权声明。

2026-12-13 实测纠偏：明确速查表/文档标题优先识别为参考资料，泛分类标签不单独证明文件操作或可视编辑；已观察的 Adobe/Ahrefs 大平台进入 `PLATFORM_REFERENCE_REVIEW`，仅作为对照，不自动否决实际任务或证明独立站成熟。仍需人工核实具体功能及历史同义词，所有 AI 前置判断均独立完成。分类不构成商业门禁。

## 跨体系网页证据复用（可选）

`python scripts/reuse_page_evidence.py --evidence /private/collection.json --target https://example.com/tool --output /private/reuse.json` 将已成功采集的 `public-page-evidence-v1` 结构化报告转换为 SEO 竞品参考及外链精确正向观察。保留真实来源、日期、响应状态、哈希、解析器、缓存标记；只认成功 HTTP 200 同 URL 观察，未匹配为 unknown；保留 rel，不自动改变外链台账或验证状态。SEO 参考含标题、描述、标题结构、canonical、hreflang 及内部链接，不等价于本站技术审计、索引或排名证据。不联网、不新增依赖或发布门禁。正式审计/外链复核仍归原有体系，勿把旧缓存当当天新观察。

## 竞品工具路由与交互信号提取（可选）

`python scripts/competitor_profile.py --evidence /private/collection.json --output /private/profile.json` 对已取得的成功 HTTP 静态观察提取可能的工具路由、目录、文档、账户/说明及未知导航。依据 URL/锚文本进行启发式分类，并记录 HTML 表单、file/range 等输入、canvas、button 等标记数，不读取输入值。旧缓存无新增信号时为未知；解析修订号用于新缓存隔离。不能证明真实功能、文件本地处理、可见性或 AI 抗替代性，不自动访问下一层路由或写入正式记录。按 SKILL 先核实真实任务再评估 AI，才做市场数据验证。没有新定时任务、固定费用或门禁。
