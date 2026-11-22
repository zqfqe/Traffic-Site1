# 巴西在线骰子 dado online：成熟站优先初筛（2026-11-22）

## 范围和去重
- 新项目 ID：`pt-br-dado-online`，国家 BR，语言 pt-BR；免费即时浏览器骰子工具，以展示广告变现，除域名外尽量零固定成本。
- 已查四份 CSV。与 `tabletop-dice-us`（US 英语 D&D 骰子）相关但**不同国家、语言和核心意图**；与 `pt-br-syllable-separator` 的 `gerarapido.com.br` 为**同一网站的另一工具 URL**，不能复用其音节工具 NO_GO 作为骰子方向结论。
- 旧 Semrush 数据 2026-11-20，公开网页检查 2026-11-22；均不是当前 GSC 访问日志或实时 Google BR SERP。

## 第一阶段：成熟免费工具 URL 与需求
- 已存在的成熟页面线索：https://www.invertexto.com/dado-online ，可见选择 1–14 颗骰子和 JOGAR；公开抓取历史早于本次检查，但**具体上线时间、BR Google 自然搜索、非品牌工具 URL 流量均未取得**。来源：https://www.invertexto.com/dado-online 。
- 已有较新同任务页面：https://gerarapido.com.br/dado-online ，公开页标示更新于 **2026-06-20**，支持 d4/d6/d8/d10/d12/d20、1–6 骰子、求和、历史记录、客户端执行；**更新日期不等于首次上线**。来源：https://gerarapido.com.br/dado-online 。
- **强于普通公开线索的原始 Semrush 历史证据**：用户 2026-11-20 BR Organic Research Positions `gerarapido.com.br` 前100排名导出，`dado online` 排名 #2、BR 月搜索量 27,100、Semrush KD 15、该排名行估算自然流量 3,577；`/dado-online` 在前100去重排名行估算流量样本约 3,726（17.85% 的该前100行样本），**不是 Organic Research Pages 官方 URL 流量，也不是真实访问**。来源 `src:orig-ptsyll-br-gerarapido-positions100-20261120`，原始文件在用户历史聊天，仓库已有 SHA-256 与来源记录。
- `gerarapido.com.br` BR 整域 Semrush 估算自然流量 23,000/月（2026-11-20），但主要由多个不同工具贡献；**不可把整域 23K 当骰子工具流量**。
- 另有公开可用同任务页：https://www.geravalida.com.br/dado-online （页面标示更新 2026-09-18）、https://tools123.app/dado-online/ 、https://www.choalabs.com/pt/fun/dice-roll 。这些只证明功能存在，不证明 BR SEO 成功或失败；不应提前升级为后进入者队列。

## 第二阶段：基础可行性与关键证据缺口
- 关键词意图初步可分为 `dado online`（通用虚拟骰子）、`rolar dados`（多骰子/桌游）、`dado virtual`（视觉骰子）、`d20 / RPG`（角色扮演）。这些是**待核验意图簇**，没有各自 Semrush BR 量/KD，不可累加或推断流量。
- 已有一个低 KD 的具体历史排名行，但**没有 2026-11-22 巴西 Google 前十 SERP 的可靠地理定位核验**，也没有成熟头部 `invertexto.com/dado-online` 的 BR Organic Research Pages/URL Positions 或 KD 词簇。因此**成熟站目标国 URL 自然流量门禁尚未完成**。
- 纯前端静态工具技术可行：`crypto.getRandomValues()` + 无偏整数采样（拒绝取模偏差）、1–N 骰子、d4–d100、总和、历史记录；Cloudflare Pages 免费部署可作为实现路径，但**未做实际额度/上线/广告审核**。
- 广告风险：单页功能高度同质化、内容薄弱、广告遮挡操作和低价值页面；不假定 AdSense 获批或任何 RPM。纯 UI/动画差异不是 SEO 可超越证据。

## 第三阶段：后进入者门禁（尚未进入正式验证）
- `gerarapido.com.br/dado-online` 在历史 BR Semrush 排名里已有明确非品牌关键词，但**页面实际首发时间、独立性、3/6/12 月同 URL 非品牌增长、与成熟头部同工具 URL 的按流量排序 Top20 双70%、同任务弱增长对照均未核实**。
- 不将 `geravalida.com.br` 或 `tools123.app` 列为已验证成功/失败者；公开页面存在、更新日期或新域年龄不能证明其 SEO 增长。

## 决策和执行顺序
- **PENDING_OTHER_EVIDENCE**（优先级 P1 小批量复核，暂不购买域名）：较新工具 URL 已有真实 Semrush BR 非品牌排名证据，功能成本很低，但成熟站头部 URL 的自然搜索门禁及实际 Google BR SERP 未证实。
- 若后续需要 Semrush，最小未提供批次（**当前不向用户索取**）：`invertexto.com`，数据库 **Brazil (BR)**，`Organic Research → Pages`，按自然流量排序前20并显示 `https://www.invertexto.com/dado-online` 的 Traffic/Traffic%/Keywords，目的核实成熟站该工具 URL 是否有实质非品牌自然需求；若该 URL 有显著流量，再核对其 `Organic Research → Positions` 精确 URL 前50（Keyword/Position/Volume/KD/Traffic/SERP/URL），然后比较既有 `gerarapido` 历史导出，必要时才补后者 URL 关键词和12个月趋势。**不要再次请求已有的 gerarapido BR 前100原始 Positions 或 Domain Overview**。
- 未达到同词双70% + 可信后来者独立增长 + SERP/KD + 广告成本门禁，不能升级 GO。

## 来源
- GitHub 原始证据：`src:orig-ptsyll-br-gerarapido-positions100-20261120`，历史导出 SHA-256 由原 `data/sources.csv` 保存。
- 本轮公开页：https://www.invertexto.com/dado-online ; https://gerarapido.com.br/dado-online ; https://www.geravalida.com.br/dado-online ; https://tools123.app/dado-online/ ; https://www.choalabs.com/pt/fun/dice-roll 。

## 2026-11-22 原始 Semrush BR Pages 截图补证（覆盖先前“缺 Pages”缺口）

用户上传两张 **Semrush → Organic Research → Pages，国家 Brazil，报告日期 2026-11-20** 截图：
- `conversation:2026-11-22/屏幕截图 2026-11-22 081811.png`，来源 `src:orig-invertexto-br-pages-header-20261120`；
- `conversation:2026-11-22/屏幕截图 2026-11-22 081818.png`，来源 `src:orig-invertexto-br-pages-dice-20261120`。
这是 **ORIGINAL_AVAILABLE 用户原始截图**，不是公开估算或助手生成报告。截图未提供原始 CSV，原件 SHA-256 暂空，不要冒充完成原始文件哈希核验。

### 原始截图直接读到的数值
| 对象 / BR URL | Semrush 估算自然流量/月 | 站点占比 | 排名关键词 | 页面主要关键词 |
| --- | ---: | ---: | ---: | --- |
| `invertexto.com` 全域 | 约 1,300,000 | 100% | 截图未列整站总词数 | — |
| `/dado-online` | **约 1,300** | **0.10%** | **170** | `dado virtual` |
| `/letras-diferentes` | 约 653,800 | 51.10% | 4,000 | `letras diferentes` |
| `/calculadora-de-horas` | 约 70,100 | 5.47% | 约 1,200 | `calculadora de horas` |
| `/contador-caracteres` | 约 67,300 | 5.26% | 421 | `contador de caracteres` |
| `/numeros-por-extenso` | 约 42,300 | 3.30% | 约 1,300 | `por extenso` |
| `/converter-maiusculas-minusculas` | 约 35,200 | 2.74% | 559 | `maiuscula minuscula` |

截图显示全站 Pages 476、自然搜索页面 459。该站整体体量**不能**用来证明骰子工具页有 1.3M 流量。骰子页面 Traffic Change 显示 **+1K**，但截图无法确认对比时间基准；不得当作 3/6/12 月持续增长。

### 对骰子方向的更新
1. **成熟站精确工具 URL 的 BR 自然流量已被官方 Pages 截图确认**，之前“缺 Pages”不再成立；不过该页面在大站只占 0.10%，属于较小工具 URL。
2. 页面主要词为 `dado virtual`，而已存 `gerarapido.com.br/dado-online` 的 BR Positions 主词是 `dado online`。**同任务 ≠ 严格同词**，需要双方同国同 URL Positions 精确词表才可算双70%。
3. `gerarapido` 2026-11-20 原始 Positions 前100 样本该 URL 估算排名行流量合计 3,726，与 `invertexto` 官方 Pages 的 1,300 **统计口径不同，不能直接算流量优势倍数或后来者成功**。
4. 状态仍 **PENDING_OTHER_EVIDENCE**：BR 实际 SERP/KD 完整簇、头部同 URL Positions、较晚上线和独立性、同词双70%、3/6/12 月增长及弱增长对照未完成；**不购域名**。不要再次索取已提供的 Invertexto BR Pages 或 Gerarapido BR Positions。

### 从同一截图复用的成熟站新线索（不是新站 GO）
- P1 `pt-br-hours-calculator`：`https://www.invertexto.com/calculadora-de-horas` BR URL 约70.1K/月，约1.2K关键词；与此前 US `time-card-hours-us` NO_GO 国家与搜索任务不同，不能直接复用否决。
- P1 `pt-br-number-to-words`：`https://www.invertexto.com/numeros-por-extenso` BR URL 约42.3K/月，约1.3K关键词；浏览器本地数字拼写/货币变体可实现，但巴葡语法正确性需测试。
- 其他不重复购域名线索：`/letras-diferentes` 约653.8K/月，但用户已有西语花字站，避免重复独立站；`/contador-caracteres` 约67.3K/月，已有 ES 通用字符计数 NO_GO（BR 未证伪）；`/converter-maiusculas-minusculas` 约35.2K/月，US 大小写转换已有 PENDING。**这些只做待审查市场线索，不能由高 Pages 流量跳过 KD/SERP/后来者门禁。**

## 当前下一步
在正常聊天内优先利用已提交的 BR Pages 截图筛选成熟方向；只对通过基础 SERP/KD/技术广告门槛的少数方向才研究同任务后来者。除非数据会改变决策且用户同意，不追加重复 Semrush 导出。
