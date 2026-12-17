# 同任务双重关键词匹配与取证

仅在 SKILL.md 对应阶段调用；[policy.json](../policy.json) 定义样本规模、最低有效词和两个比例；本页解释如何计算。

## 定义与防误判

**真正的同方向较新竞争者，必须在同国家、同语言、同一核心免费工具任务上，与头部工具 URL 竞争大量**相同的非品牌关键词；该较新站本身的自然流量应主要来自这些**重合关键词**。网站属于同一工具行业、拥有类似博客主题、仅标题包含一个共同关键词、整域自然流量很高、或提供另一种输入/输出工具，均不能算合格后来者。

不声称存在真实「抄袭」证据：只有独立证明创作顺序/复制事实时才讨论复制关系。本规则用于验证 **SEO 市场中同需求新进入者**。

## 两 URL 一国一组词

每对必须记录：
- `head_domain, head_tool_url`
- `new_domain, new_tool_url, launch_evidence, launch_date_or_unknown`
- `country, language, Semrush_report_dates, report_types, source_ids`
- `shared_primary_keyword_exact, shared_kw_count, follower_nonbrand_tool_keywords_considered, shared_nonbrand_keyword_count, shared_keyword_ratio, shared_rank_traffic, follower_tool_rank_traffic, shared_rank_traffic_ratio, top20_shared_count, 0_traffic_share, unmatched_primary_keywords`

**不能将整域所有关键词拿来计算**：只比较双方对应实际工具 URL 的非品牌词，分别去除 SERP feature 重复记录（normalize keyword+URL，同词 URL 重复保留最高 Rank Traffic），严格区分首页提供该工具 vs 门户首页展示多个无关工具。排除其他工具、博客、指南、元素资料、品牌词、导航意图的误归因。同一国家库/语言，原件尽量相近日期，时间不一致须标明。

## 强制门禁（先匹配，后谈成功）

1. **任务一致**：用户输入、操作、期望结果能够实质互换。纯 SVG 转 PDF 与 SVG 优化不是一回事；WAV 压缩与 WAV→MP3 也不是。
2. **核心词一致**：至少一个相同的核心高价值非品牌关键词（精确匹配词串，大小写、Unicode、空格归一化），并且其排名 URL 在两站均执行上述任务。仅音译/同义词/复数可作为额外语义近似说明，但不得替代精确重合比例。
3. **大部分排名关键词一致，默认量化阈值**：以**后来者该工具 URL 经过归一化去重且带有效非品牌搜索意图的policy 规定的前若干关键词**（按工具 URL 流量估算排序）为分母，**至少达到 policy 的词数比例，必须与头部相同功能工具 URL 的关键词精确重合**。同时至少达到 policy 流量比例的后来者该工具 URL 排名行估算自然流量**来自这些重合关键词。记录 `count_ratio` 和 `traffic_ratio` **两个指标，都达标才算 KEYWORD_MATCH_VERIFIED**。配置比例是项目内的保守筛选阈值，不是 Semrush/Google 官方门槛。若头部关键词数据截断/缺失或后来者 Top20 非品牌有效词不足而无法判断，不得凑成已通过；标 UNVERIFIED；如有效词不及 policy 下限，通常应保持未充分验证而不是凭 1 个词 100% 就宣称大量匹配。
4. **相同工具页拿到流量**：Organic Research → Pages 的工具 URL、Organic Research → Positions 的重合词 URL 对应，验证不是整域首页品牌、无关博客、图像 SERP/AI Overview 特殊位置误记为普通蓝链排名。流量样本 `sum(rank traffic)` 与官方 Pages、Domain Overview 必须分开表述，不能互换。
5. **较晚而且增长可核实**：独立发布记录/RDAP/历史快照排除旧域迁移和同一所有者站群；目标国 3/6/12 个月自然流量增长有实际来源。需与同样完成前述匹配的较新弱增长/失败站比较；**不能拿不同功能的站作为失败对照**。

**Status**（独立于项目 GO/PENDING/NO_GO）：
- `EXACT_KEYWORD_MATCH_VERIFIED`：第1–4项通过；尚不能称成功，须验证第5项。
- `MATCHED_GROWING_FOLLOWER`：第1–5项完成且较新站的重合非品牌工具 URL 流量持续正向，可申请 A 级成功证据，再完成 SERP/KD/成本门禁。
- `PARTIAL_OVERLAP`：有同方向词，但精确重合数量或流量占比不达配置值。可用于竞品产品参考，**不得算成功/失败后来者队列**。
- `CATEGORY_ONLY`：仅同一行业（文件转换、在线计算器、图表集合等），与头部具体工具需求不一致。直接排除后来者证据。
- `UNVERIFIED`：已有部分信息，但缺少可复核双方工具 URL 关键词明细、有效词数或流量归属。保持 PENDING；不能根据现有部分数字擅自判定重合失败或成功。

## Semrush 最小交叉验证法

先确定成熟站 `head_tool_url` 和新人 `new_tool_url`，且各自真的能运行同功能。只对通过基本任务匹配且通过 SKILL 请求资格的候选请求用户补充目标国 Semrush `Organic Research → Positions`（按相应 URL 精确筛选），按 rank-row traffic 排序及去重，取 Top20 有效非品牌词；必要时补充 Top50 以核对重合率与流量。关键词漏样不能凭网站全域排名 Top100 判断另一 URL 从未排名。对 SERP feature 同词重复只能保留最高 traffic，不得在两边都加总。同一意图但不同词（译词、别字）可另列 `intent_cluster_overlap`，但**不进入严格精确重合率的分子**。

即使 关键词比例达标，也不是购买域名的充分条件：还需新站有真正的 **同工具页非品牌增长**、成功与失败同群对照、目标市场实际 Google SERP 可进入、KD、差异化、广告政策和零固定成本证据。

## 历史回顾与受限结论

- `onlinetools.com/image/pixelate-image` ↔ `pixelateimage.co/`、`pixelateimage.io/`：两者均是同类图像 pixelate 任务；此前已有新站美国排名截图，但**没有成熟站对应工具 URL 完整排名词导出，因此从未证实严格的配置的关键词重合率**。不得把早前的“近方向”直接提升为匹配成功。同时间按当时 US 623/500、KD53/49、低KD薄弱，**独立购域名建议维持 NO_GO**；这不是已证明两个完全匹配新站长期失败。
- `abacktools.com`（数千个混合工具）↔ `runconvert.com`（混合格式转换）：不可凭全站分类相近认定 WAV 压缩后来者。RunConvert `/wav-compressor` 在已提供的 US 前200 Positions 中没有任何该URL排名；`/wav-to-wav` 是另一任务。**同工具关键词成功未证实**。
- `moldraw.com` 的 AP 化学成绩估算工具与化学结构绘图首页是**不同搜索意图**；不能把 AP 成绩工具的流量算作化学绘图新进入者成功。
- `makechart.co` ↔ `chartload.com`：都提供图表创建，但若主要流量分别来自不同图表类型和词簇，仍不满足高度重合；未有关键词 URL 交叉审计前仅是潜在同方向候选。

## 输出合同

每个后来者至少展示：
`头部具体工具URL | 后来者具体工具URL | 共同核心关键词 | 后来者前20非品牌词重合数/分母 | 共同词流量占比 | 目标国 | 是否有后发时间证据 | 相同页面增长 | 严格同方向匹配状态`。

**没有两组对应实际工具 URL 及其排名词，严禁在用户报告中称为“已验证同方向成功后来者”。**
