# TallyCount 真实美国 SEO 工具页验证：2026-11-21

**项目** `tally-counter-us` · **新结论** `PENDING_NEW_ENTRANT_VALIDATION` · **购域名** NO
**执行顺序** GitHub Playbook v1.7 → 原始 Semrush US 成熟站验证 → 关键词与 SERP 质量 → 仅同任务网站候选 → 成败与严格相同词的证据缺口。

## 1. 本轮新增可核实的 Semrush 原始证据
用户提供 3 张原始 Semrush 屏幕截图及 1 份未带表头的 **100 行 × 11 列** US Organic Research Positions TSV。四份 SHA256 及逐行审计见 [data/audits/tallycount-us-pages-positions-20261119.json](../data/audits/tallycount-us-pages-positions-20261119.json)。**原始截图、TSV 用户私有，不上传公开 GitHub**。当前观察基于截图所选报告日期：Global Domain Overview 2026-11-20；US Pages/Positions 2026-11-19，上传日期 2026-11-21。

- **全球 Google Organic Semrush Domain Overview**：整域估算约 112K/月，2.5K 排名关键词；US 45.1K、印度约 32.7K，FR 1.6K。**仅美国 45.1K 用于目标市场**；全球不算美国。
- **US Organic Research / Positions 主页概览**：整域自然流量 45.1K/月，913 排名关键词；仅首页 URL 895 关键词；美国 12个月域名自然趋势见原截图，不能由截图直观趋势精准推导同比。
- **US Organic Research / Pages（官方真实报告，3 URLs）**：
  - `https://tallycount.app/`：估算 **45.1K/月**、**99.92%** 美国整域自然流量、**895 排名关键词**；
  - `/login`：**35/月**，0.07%；
  - `/pro`：**0/月**。
  - 因而「美国自然流量主要由免费浏览器计数器首页获得」**已证明**。但页面 45.1K 是否 **全部非品牌**，需要完整同 URL 排名表才能证明；US 关键词样本有明确品牌导航和部分意图模糊词。不能把 45.1K 录成 `nonbrand_tool_traffic_est`。
- 位置报告中的 USD66.6K **Traffic Cost 是购买等价 Google Ads 的 Semrush 估算成本，绝非 AdSense 收入**。旧公开 `Website Traffic` 世界自然搜索渠道 103.64K 与本次 US Google Organic 45.1K 不同报告/口径，必须以本次用户原始 US 证据优先。

## 2. 原始 US Positions100 按 URL+关键词去重
100 原行、全部排名 URL = `https://tallycount.app/`，采用 `normalized lowercase keyword+URL`，同词 AIO/普通排名等重复保留较高估算 rank traffic；结果 94 去重行、去重样本 33,319/月。不同于官方 Pages 45.1K/月，**不以样本总数补全或推断页面总量**。其中带数字的普通排名 91 词、去重样本 29,518；仅 AIO 的 3 词样本 3,801；普通数值排名内 **Semrush KD≤29 19词 / 样本1,445，占普通数值排名估算流量4.895%**。占全94行样本为4.337%，两种分母不可混写。

主要高难度宽泛/变体词：
| 关键词 | 排名 | KD | US 单词估算流量（样本） | 备注 |
|---|---:|---:|---:|---|
| counter | 2 | 62 | 7421 | 极宽泛，可能不完全是 click-counter 意图 |
| tally counter | 1（sitelink） | 54 | 4488 | 明确同工具核心词 |
| tele counter | 1（sitelink） | 40 | 4488 | 拼写/意图需复查，不能当独立额外 US 搜索人群 |
| locounter | 3 | 67 | 2632 | 字面不一定是通用工具词，也可能是其他产品/拼写，需谨慎 |
上述四条 19,029 / 29,518 = 64.46% 数值排名样本。**这不是整个 US 45.1K 页面流量的占比。**
同词 `counter` 存数值排名 7421、AIO 5498、AIO 94，按最大值保留 7421；`locounter` 数值 2632、AIO 2460，只保留 2632；不要让原始 100 行总量 41,483 误导。

KD≤29 样本前列：`simple counter` KD24 traffic237，`online counter` KD29 traffic158，`counter online` KD29 traffic156，`digital clicker counter` KD18 traffic96，`count clicker` KD29 traffic83，`online counter clicker` KD25 traffic82，`attendance counter` KD23 traffic79。**部分词搜索意图/实质操作不同且体量薄弱**；所有低KD贡献不能等同于「我们新站可争夺份额」。多数普通数值排名在 SERP 页面被标 `站点子链`（sitelinks），不等同于普遍可复制的独立蓝链可排名。

**成熟站验证结果：Stage 2 PASS（US 实际工具 URL 自然流量），Stage 3 不通过直接 GO（大多数流量依赖 KD40+ / 泛语义 / sitelinks）。** 这条市场是真需求，不是被博客虚高。但普通全新站的可进入性未证实。

## 3. 真正同任务竞争者 / 相同主词后来者
- 成熟 https://tallycount.app/ 在 AlternativeTo 于 **2021-02-03** 已有独立归档，官方直接免费加减计数与付费同步；是可独立证明的较早产品存在，不用 2023 年数据库公司成立年份替代首发。https://alternativeto.net/software/tally-count-app/about/
- **新增同任务线索 https://tallycountertool.com/**：真实官网首页免费手动加减计数器，静态浏览器自动保存及独立小工具页和博客（https://tallycountertool.com/）。SideProjectors **2026-07-31** 卖家挂牌公开存在，卖家自述 `tally counter` Google #6、月 8–9K organic search clicks、过去3月 17K clicks、美国流量份额居首、AdSense 每月 USD35。公开卖家页面 https://www.sideprojectors.com/project/87217/free-online-tally-counter-tool-website 。**所有流量、排名、收入、增长均是卖家单方声明，未取得原始 GSC、Semrush US 目标页、独立第三方验证；不得升级 A 或宣称已经成功。** 首次上线日期和旧域/搬迁历史待核实。当前官网有博客/多个具体工具，故不能将自述整个域流量冒充首页工具流量。
- 其他同任务网站 `simpletallycounter.com`、`tallycounter.io`、`tallycounterapp.org` 已在历史台账登记；功能虽然相同，成立时点和 US 非品牌自然流量未知，**不能认定成功或长期失败**。
- **同核心词线索**：卖家声称该 URL 排名 `tally counter` #6，而成熟站 US 当前原始同词 #1，可能真有同词竞争；**不等于**严格的“后来者 Top20 70%共同非品牌精确词串与重合排名样本70%流量”已经通过。当前判定 `UNVERIFIED`。新站若实际排名、域名历史及其流量被实证，则再匹配 cohort。
- 声称 `$35/mo from 8–9K clicks` 的粗比值只是卖家未证实的展示广告数据，不可反推通用 RPM；一旦被证实，该级别依然未必支撑月300–800美元期望。不要以此声称广告行业整体低效。

## 4. 低维护、广告和购域名
纯加减计数、本地存储/多计数器、离线 PWA、导出都可在免费静态站做，无外部 API，广告放置避免遮盖可点击计数区域。**已有后来者功能足够完善**，没有可证实的“更漂亮 UI/再做一页 clicker”超越路径。大量同义计数页面可能被视为低价值重复内容。真人同步必须后端，不能作为零后端易复制优势。

**正式决策：`PENDING_NEW_ENTRANT_VALIDATION`（并附带 SERP 可超越路径证据不足），绝不建议购买域名。**

## 5. 下一项唯一真正高信息增益验证（用户 Semrush 报告）
过去的 `tallycount.app` **US Domain Overview、US Pages 3 URL、US Positions100 已提交并完成复核，禁止再次要求**。

**新的第一优先：`tallycountertool.com`、国家库 `US`，Semrush `Domain Overview → Google Organic`，请求过去12个月自然月流量/关键词数/趋势截图；只要自然量有意义才继续 `Organic Research → Pages` 前20（各 URL 月自然流量），并查看**首页或主工具精确 URL** `Positions` 前50（Keyword, Position, Volume, KD, Traffic, SERP features, URL）。**用途**：检验卖家月 8–9K clicks是否与第三方估算一致（不要求数值必须相等）；若首页主力非品牌词和US自然曲线不支持，立即停止，不继续索要其它后来者。在证据显著增长时再核实上线历史与同任务弱增长对照，再进行原始头部与后进者同词双70%计算。报告不能把用户的旧词表重新导出。没有该报告则不宣称成功或建议购域名。

本轮分析数值及来源哈希详见 `data/audits/tallycount-us-pages-positions-20261119.json`，本报告仅公开衍生结果，不泄露用户私有原始报告/截图。
