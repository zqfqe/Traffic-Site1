# Pitch Detector 完整建站方案 V1.1
2026-12-11 · us-pitch-detection-vocal-workbench

本版本是 V1.0 的强制修订与执行补充，未修改的技术、隐私、商业、质量门禁继续适用：[V1.0 完整基线](2026-12-11-pitch-detector-complete-build-plan-v1.md)，基线 blob 7e0c61c83e2e081f725e924dc71b425ae0152965。用户同意完善规划，不构成正式 GO、购域名或全站开发例外。仍 P1+ / PENDING_OTHER_EVIDENCE；不修改决策台账。

## 1. 关键词矩阵与原件
实际 Python 读取6份无表头 TSV，共1400行，11列；用小写/空白清洗后精确关键词文本去重，865独立文本，其中817至少一个数字排名，48仅非数字特征。保留有来源的词量/KD/CPC/代表排名/估流/原URL/更新时间，不跨站累加；优先12月研究批次，历史频率报告仅在当前样本无数字排名时作为补充，批次内选较高估流及更好排名的记录（不是全市场真值）。国别依据研究要求及US截图，TSV自身无国别表头；历史数据更新日期不是导出时间。规则归类并抽查主要簇与误配，不宣称逐词SERP通过。
原始报告登记（不上传原件）：
- follower-dec 400：36539efde036c48a720bb78fdd008e5eacd8d8b0bff23b86d95d1756516cb9d2
- mature-dec 300：4d99dd70fa79cd6aa48c3b3b35e1f9f48cd41317b90798a84fabcea48d027b45
- mixbutton-dec 200：3786360469ff6528f4c90eee46cf25de59c8fa8c238d8f2a3ded27bf379819b5
- singingcarrots-dec 200：ff1a1f1c035dd8cd304d0dc707f18ff0903c18875ac6526bfdb66cf46ba4b62b
- vocalrangetest-dec 100：7afe92179a5d282188ea6c7c3e4eb61374a6dc977385b7e6c9c9543478f79fe6
- frequency-historical 200：c1995c448e8d41dbfe3664a63024b3a161cfa1d41fb10eba6b15a76f24876d6e
衍生文件 Pitch_Detector_Keyword_Matrix_V1.1.csv（在用户会话交付，含源数据字段，不上传 GitHub），SHA256 e16ab9b010084b690e36d25b3e9b329dcbede68b972a547e48bbdef056be0f2f。865行均有唯一处理状态；468 MAP / 228 REVIEW / 169 EXCLUDE。MAP仅建议部署，不代表每个词必须出现在正文；REVIEW无目标URL，待意图证据，EXCLUDE无目标URL。品牌/竞品导航、明星、非英语、主观评分、其他现有站任务排除；硬件购买、歌曲/复音、native app、含糊查询、生成器、非数字特征等不自动认定目标。实际执行断言唯一keyword及只有MAP有目标URL。对词簇抽查后修订明显误配，但不保证完全人工审查。工程接收用户CSV时核验SHA、来源、冲突及REVIEW列表；不为凑数扩页、不再次索取已有报告。

## 2. 收敛路由（替代 V1.0 拟定9路由）
| canonical | MAP词数 | KD<=29 | KD<=29且CPC>=1 | 发布原则 |
|---|---:|---:|---:|---|
| / | 144 | 98 | 28 | 核心 |
| /vocal-range-test/ | 115 | 78 | 54 | 核心 |
| /note-frequency-chart/ | 161 | 102 | 1 | 核心辅助 |
| /voice-hz-test/ | 30 | 25 | 3 | 核心 |
| /voice-pitch-analyzer/ | 14 | 8 | 2 | 核心 |
| /singing-pitch-test/ | 4 | 4 | 3 | 候选，验证独立任务再索引 |
| 总计 | 468 | 315 | 91 | 不等于访问量 |
不独立生成 /pitch-matching-test/、/singing-accuracy-test/；合并训练工作流。Voice Type Test、六类声部参考、音域计算归 /vocal-range-test/。Interval Test 作为训练模块（独立搜索意图未验证）；如果训练URL不成立，完整模块放在核心工具的清晰训练区，不能凭空承诺独立SEO流量。尚未建立网站，旧方案中的路径不是已经上线的旧URL，不需要虚假重定向。原批准范围15项功能均保留；本轮补充 vocal tuner 目标音反馈、人声低沉度统计、哼唱模式和六类声部参考。不得把人声音准反馈做成音频自动修音或复音分析。

## 3. 页面内容、标题与验收合同
### / — Free Online Pitch Detector – Find Notes & Vocal Pitch
H1: Pitch Detector. Description: Detect musical notes, frequency and pitch accuracy in real time with your microphone. Analyze singing, humming or a single instrument tone locally.
主任务：用户启用麦克风，读取实时音符、频率、cents、信号质量。音高曲线、目标音选择、音准偏差指示、哼唱/歌唱/单音输入说明、暂停停止、权限诊断、合成演示、A4基准。vocal tuner 与 voice tuner 做反馈，不声称修音。支持低置信度状态。内链音域、持续分析、训练、频率表。关键词主组 pitch detector, pitch finder, online pitch detector, note finder, note detector；副组 singing note detector, vocal tuner, humming note detection。不得对无法识别多音的输入伪造单一音符。
### /vocal-range-test/ — Vocal Range Test – Find Your Singing Range
H1: Vocal Range Test. Description: Find your comfortable low and high singing notes, compare your range on a keyboard and explore vocal range references.
流程：说明舒适发声→低音/高音稳定片段→用户确认和修正→范围/跨度/八度及钢琴可视化→导出；手动计算模式；六类 soprano/mezzo-soprano/contralto/tenor/baritone/bass 的可试听参考范围、重叠解释；音域不是声部充分条件，不强行判定。内链实时检测、频率表和训练。主词 vocal range test 14800/KD12/CPC1.09, voice range test 12100/17/1.09；当前样本 how to know your vocal type 2400/22/1.26 与 voice type test 720/11/1.05 支持加强参考模块，未验证必须另开URL。不得建明星资料或薄声部页。
### /voice-hz-test/ — Voice Hz Test – Measure Your Voice Frequency
H1: Voice Hz Test. Description: Measure the fundamental frequency of your speaking voice, its median pitch and variation using local audio analysis.
任务：自然朗读/持续发声、有效帧判定、Hz与统计分位数、中位数、稳定低频、直方分布、可选历史对比。解释基频与谐波、噪声影响，不用Hz推断性别、身份、魅力、医学结论。内链分析及音域。voice hz test, voice hertz test, voice frequency test, voice deepness test, deep voice test。
### /voice-pitch-analyzer/ — Voice Pitch Analyzer – Live Pitch Monitor
H1: Voice Pitch Analyzer. Description: Monitor vocal pitch over time, inspect valid notes and compare locally saved recording sessions.
任务：连续时间轴、局部放大、选择片段、回放、两次会话对照、统计/有效率、CSV/PNG导出、清除；与首页即时识别区分，首页词不复制抢占；vocal pitch monitor, voice pitch monitor, voice pitch analyzer。主词 voice pitch analyzer 样本KD89，不能宣称所有词低难度。
### /note-frequency-chart/ — Music Note Frequency Chart & Hz to Note Converter
H1: Music Note Frequency Chart. Description: Browse musical note frequencies, convert notes to Hz and Hz to notes, and adjust reference tuning.
任务：默认静态十二平均律表可抓取，A4校准、双向转换、等音、八度筛选、音分偏差、音符试听、CSV/print。内链检测及音域。当前 MixButton 整域样本 note frequency chart 1300/KD11/CPC0 与历史专项同词KD36存在日期差异，保留来源，不假设固定KD；music note frequency chart 历史1000/KD20/CPC0。仅辅助流量入口，AI直接答案风险高。
### /singing-pitch-test/ — Singing Pitch Test – Practice Matching Notes
条件路由；H1: Singing Pitch Test. Description: Practice matching reference notes and track pitch accuracy with guided, local singing exercises.
任务：选音或原创短序列→试听→停播→演唱→评分（有效音准窗口、漏唱率、音分误差）→重试；包括音程听辨。真实当前样本 singing test 720/KD7/CPC1.65，match the pitch 260/1/1.65，pitch match 140/3/1.65，note matching 90/14/0；仅4词不能证明独立SERP优势，未验证时归并核心工具中的训练模块。不可用版权歌曲，不虚构评分或绝对音感。
辅助 about、methodology、privacy、terms、contact、help、404 继承V1.0；真实联系与方法、合法隐私说明、无虚假结构化数据。每页使用准确独立Title/Description/H1，保留真实可抓取解释与合理内链；不要机械复述全部长尾或创建拼写错误页。

## 4. UI V3.0 改进与设计锁
候选设计不是已批准设计。三个同任务原型必须实现相同实时检测/可控合成示例、目标音匹配、暂停停止、错误恢复；A Precision Studio以连续曲线为中心、B Acoustic Paper以分析报告为中心、C Vocal Coach以任务序列为中心。每套实际同任务手机/桌面截图与正常/减弱动效对比。先学习真实全球优秀设计参考并记录来源、当前状态、可借鉴交互和不可复制元素；竞品用于流程缺陷，不等同视觉质量。沿用 Website-Starter-Standard UI V3 DESIGN-LOCK 规则。建议 A 工具优先、C 训练体验，最终由用户/独立审核批准。
产品级细化：首屏唯一显著麦克风操作；音符与Hz大字号、状态标签可读、时间轴单位及音符坐标清楚；实时曲线只画有效数据，低置信度断线、无输入不显示虚假波形，历史与当前明确分色和文本标识；手机停止按钮随时可达，图表缩放不吞掉滚动；权限拒绝、无设备、重新连接、低信号、噪声、暂停、导出失败各有状态及可执行修复；参考音播放与评分互斥；本地记录默认不保存，导出预览和清除确认。桌面至少1440、手机390及320；目标触控44px、正文16px、状态不限颜色、键盘可达、减弱动画；广告永远不遮挡或混同核心控件。真实截图和评审尚未完成，不宣称已经完成三个可运行原型或Design Lock。后续设计制作后先审一个真实核心工具再扩展全部功能；正式完整交付不分期。

## 5. 技术、广告、上线、风险
全部继承 V1.0：Astro + TypeScript，Pitchy/MPM 候选，浏览器本地采样及处理、无付费API、无后台数据库、免费 Pages、每月GitHub Actions；广告/CMP/麦克风隔离真实验证，禁止未经用户授权上传原始音频；具体架构待实机验证。新增音准目标不做声音变换，评分计算说明分母、缺失值、目标窗口及实际测量误差。所有页面功能测试、精度合成+实机、移动端浏览器、无障碍、性能、SEO/GEO、部署与广告独立验收。Google自然搜索流量/RPM/实际竞品收入仍未知，不把关键词表当收益证明。项目正式立项仍待弱增长对照、完整实机/AI比较及商业风险决策；不需重复现有Semrush。正式代码、域名、部署、外链投稿、独立设计审批均未执行。未运行完整仓库CLI验证。
