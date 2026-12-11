# Pitch Detector 完整建站方案 V1.3 — 关键词与页面内容部署契约
2026-12-11 | us-pitch-detection-vocal-workbench | P1+ / PENDING_OTHER_EVIDENCE
用户批准本轮关键词规划完善。非正式GO、非购域名、非正式开发授权。继承 V1.0、V1.1、V1.2，冲突以本增量契约为准。V1.2 blob 21421ea4b99a0fe7b351f680b7fade20564b9bd3；[V1.2](2026-12-11-pitch-detector-complete-build-plan-v1.2.md)；[V1.1](2026-12-11-pitch-detector-complete-build-plan-v1.1.md)；[V1.0](2026-12-11-pitch-detector-complete-build-plan-v1.md)。

## 1. 关键词审计
实际从会话原865行 V1.1 CSV 使用 Python csv 逐项处理228 REVIEW，并抽查旧MAP词簇。保留全部原始代表指标与来源字段，不重新估计Volume/KD/CPC。新CSV Pitch_Detector_Keyword_Matrix_V1.3.csv 已交付用户会话；SHA256 edaee6aab46edf2ac9da148480fe91bbaa34f29b70fbf751fbe2f339c400ed3f；不上传私人完整指标或原件。字段新增 prior_status,prior_canonical,decision_v13,review_method,keyword_role。验证865唯一关键词；仅 MAP/CONDITIONAL 有目标URL；6个规划URL各有唯一PRIMARY。
228原REVIEW →62 MAP、3 CONDITIONAL、112 DEFER、51 EXCLUDE；33原MAP调整DEFER；4原训练MAP改CONDITIONAL。最终493 MAP +7 CONDITIONAL +145 DEFER +220 EXCLUDE=865。零REVIEW仅表示全部有规划处置，不是全部搜索意图实证通过；DEFER不主动索引或部署，保留未来证据入口。旧MAP大部分继承，未逐词查实时US Google SERP。
| URL | 词数 | 代表搜索量简单合计 | KD<=29 | 同时CPC>=1 |
|---|---:|---:|---:|---:|
| / |130|59260|87|19|
| /vocal-range-test/ |136|116600|91|65|
| /note-frequency-chart/ |176|34380|108|1|
| /voice-hz-test/ |32|6940|27|3|
| /voice-pitch-analyzer/ |19|7620|11|5|
| /pitch-matching-test/ (conditional) |7|1600|7|5|
| Total |500|226400|331|98|
非独立需求、非预测流量、非盈利保证。原TSV历史及当前混合、缺表头国别、关键词重叠；保留时间及来源。非数字排名条目即使MAP也只作主题参考而非自然排名证明。CPC不是RPM。无需追加Semrush采集。

## 2. 独立页面决策
本轮公开网页搜索（非固定美国Google Top10定位SERP，未测重叠率/真实排名）：
- 声部：VoiceFinch https://voicefinch.com/en/voice-type-test 独立页；https://vocalrange.org/ 声部参考；Perfect Piano https://perfectpiano.net/vocal-range-test/ 合并；https://speechgeneration.net/vocal-range-test 亦合并。结论：保留 /vocal-range-test/ 内的 #voice-type-reference 模块，声部分类仅参考，音域不能单独判定；暂不批准独立 /voice-type-test/ 索引。未来只有US意图证据与真正独立任务均成立才拆分，不能复制声部范围结果。
- 音准匹配：Ronter https://rontersound.com/audio-tools-for-musicians/sing-the-note/ 与 Voice Science https://www.voicescience.org/help/tools/practice/pitch-matching/ 展示先听后唱的独立训练工作流；https://labs.llc/sing/ear/ 可按音域练习。结论：/pitch-matching-test/ 取代之前候选 /singing-pitch-test/，完整功能实施但索引条件未通过；独立索引前检查美国具体关键词Top10与首页/音域页重叠、实际任务是否独立、是否薄内容；未通过即合并首页训练模块，不发布重复索引页。7个条件词不视为正式SEO词；singing test等混合词不得宣称综合声乐能力测评。
- Voice Tuner：Vocal Tools https://vocaltools.app/en/tools/tuner 与 urTuner https://urtuner.com/voice-tuner 提供实时检测；https://soundtools.io/vocal-tuner/ 与 https://audio-lab.net/vocal-tuner/ 是实际修音。混合意图相关词暂不主动投SEO，首页仍提供真实目标音反馈；明确不是Auto-Tune、不修改声音。现有站点的乐器调音、生成器、歌曲复音/调性、明星资料等不拓展。本轮没有改用户既有站点，不发明旧路径301；正式站尚不存在。

## 3. 页面SEO部署合同（英文页面，以下为编辑规范而非已上线内容）
每页唯一自引用canonical；静态可读HTML，唯一Title/Description/H1；正文语言自然，不要求将所有长尾词逐字塞进文案；PRIMARY是页面主词，其余为支持词，不代表逐字展示。H2与实际功能对应，FAQ只在真实可答时发布，无FAQ富结果保证。未完成工具不允许索引。所有V1.2功能F01–F18及测试A01–A12继承，无分期交付。

### / — Pitch Detector
Primary pitch detector; Title: Free Online Pitch Detector – Find Notes & Vocal Pitch
H1: Online Pitch Detector
Description: Detect musical notes, frequency and pitch accuracy in real time with your microphone. Analyze singing, humming or one instrument note locally.
H2 / task:
- Real-Time Pitch Detector: pitch detector, pitch finder, online pitch detector, detect pitch → 一键麦克风、频率、音符、cents、状态及滚动曲线。
- Find a Musical Note by Sound: note finder, note detector, note identifier → 单音识别、复制结果，说明多音限制。
- What Note Am I Singing?: what note am i singing, singing note detector, what note am i humming → 歌唱与哼唱示例、钢琴参考音。
- Check Your Pitch Against a Target: voice pitch test, pitch tester → 目标音及偏差；明确不修改音频，mixed tuner词不主动营销。
- Accuracy and Microphone Troubleshooting: pitch measurement, pitch recognition online → 噪声/八度/低信号、算法与权限。
FAQ: Can I identify a note by humming? Does it recognize chords? Why does the octave jump? Why is the microphone not working? Is audio uploaded? 按真实测量和隐私行为作答。
内链：Find your vocal range → range; Monitor pitch over time → analyzer; Measure speaking voice frequency → hz; Look up note frequencies → chart; Practice matching notes → 条件训练或本页锚点。

### /vocal-range-test/ — Vocal Range Test
Primary vocal range test; Title: Vocal Range Test – Find Your Singing Range
H1: Vocal Range Test
Description: Find your comfortable low and high singing notes, calculate your range and compare it with common voice-type references.
H2:
- Test Your Vocal Range Online: vocal range test, voice range test, singing range test → 舒适高/低音引导、分段重测及确认。
- Vocal Range Calculator: vocal range calculator, calculate vocal range → 手工输入两个端点、音程及八度计算。
- Vocal Range Chart: vocal range chart, voice range chart → 交互键盘及范围标记。
- Compare Common Voice Types (#voice-type-reference): voice type test, how to know your vocal type, soprano range, baritone vocal range, bass vocal range → 六声部重叠参考、听辨、舒适音区解释，不确定性说明。
- How to Find Your Singing Range: how to find your vocal range, what is my singing range → 逐步说明、不勉强发声、复测。
FAQ: How do I find my lowest/highest comfortable note? Can range determine voice type? How are octaves calculated? Can I enter notes manually? Why do results vary?
内链：Identify your current note → /; Convert notes to Hz → chart; Practice within your range → 条件训练或首页锚点; Track vocal pitch → analyzer。

### /note-frequency-chart/ — Note Frequency Chart
Primary note frequency chart; Title: Music Note Frequency Chart & Hz to Note Converter
H1: Music Note Frequency Chart
Description: Browse musical note frequencies, convert notes to Hz and Hz to notes, and adjust reference tuning.
H2:
- Music Note Frequency Table: music note frequency table, music note frequencies, frequency of notes → 静态可抓取标准表、八度筛选。
- Note to Frequency Calculator: note to frequency, notes to hz → 音符/八度、A4校准、Hz及参考音。
- Frequency to Note Converter: hz to note, frequency to note, hz to note converter → Hz输入、最近音符及cents、错误值校验。
- Piano Note Frequencies: piano note frequency chart, middle c frequency → 音符键盘、A4与C4等示例。
- Tuning and Equal Temperament: pitch to frequency → 公式、校准、适用范围、CSV/打印。
FAQ: What frequency is middle C? How do you convert Hz to a note? Why does A4 tuning vary? What are cents? Are enharmonic notes the same frequency in 12-TET?
内链：Detect a note from sound → /; Find your singing range → range; Practice a reference note → 训练/首页。无单独每音符页，历史低CPC及AI替代风险保留。

### /voice-hz-test/ — Voice Hz Test
Primary voice hz test; Title: Voice Hz Test – Measure Your Voice Frequency
H1: Voice Hz Test
Description: Measure the fundamental frequency and pitch variation of your speaking voice using local microphone analysis.
H2:
- Measure Your Voice Frequency: voice hz test, voice hertz test, voice frequency test → 朗读/持续发声、实时Hz及有效时长。
- Voice Frequency Distribution: voice frequency range, voice hertz range → 中位数、分位数、分布与稳定低频。
- How Deep Is My Voice?: voice deepness test, deep voice test → 客观基频统计；无性别、身份、魅力或医学推断。
- Understanding Fundamental Frequency: what frequency is human voice, what is voice frequency → 基频与谐波、不同发声条件及测量限制。
FAQ: What does Hz measure? Can frequency determine voice type? Why does speech pitch change? How can I reduce background noise? Does the test measure loudness? 
内链：Monitor pitch over time → analyzer; Find your sung range → range; Find note from frequency → chart。

### /voice-pitch-analyzer/ — Vocal Pitch Monitor
Primary vocal pitch monitor; Title: Voice Pitch Analyzer – Live Vocal Pitch Monitor
H1: Voice Pitch Analyzer
Description: Monitor vocal pitch over time, inspect valid notes and compare locally saved audio-analysis sessions.
H2:
- Live Vocal Pitch Monitor: vocal pitch monitor, voice pitch monitor → 时间轴、有效轨迹、实时分析。
- Analyze an Audio File: pitch analyzer, pitch analysis → 本地单音文件、支持格式与限制、取消。
- Track Pitch Over Time: pitch tracker, pitch tracking → 放大/选择片段、时间轴和统计。
- Compare and Export Sessions: vocal tracker, pitch recorder → 两会话比较、CSV/PNG、本地保存与清除。
FAQ: How is a pitch monitor different from an instant detector? Can I analyze an audio file? How are gaps handled? How can I compare sessions? Can I export the analysis?
内链：Instant pitch detector → /; Measure voice frequency → hz; Test vocal range → range。

### /pitch-matching-test/ — Match the Pitch (conditional SEO)
Primary match the pitch（已存在原始数据，不为未提供的pitch matching test造指标）；Title: Pitch Matching Test – Hear a Note and Sing It Back
H1: Pitch Matching Test
Description: Practice matching reference notes, see your pitch error and track your accuracy with guided local singing exercises.
H2:
- Match the Pitch: match the pitch, pitch match → 先听再唱、目标频率与八度。
- Sing the Note: sing the note, sing note → 可选容差、有效覆盖和整体命中。
- Practice Pitch Accuracy: singing test, note matching → 原创音阶及持续音练习，明确不是综合唱功评分。
- Train Within Your Vocal Range → 练习声区设置、音程听辨、薄弱音本地历史。
- Understand Your Results → V1.2 H/V、V/W、H/W 分母；错八度不算命中，参考音不计分。
FAQ: Do I need a microphone? Can I choose my comfortable range? Does an octave error count? What is the difference between accuracy and coverage? Is this a complete singing assessment?
内链：Test your vocal range → range; Identify your current note → /; Look up reference notes → chart。
若条件页不成立，所有功能/内容归并首页训练区；不单独发布空壳或预先提交sitemap。

## 4. 内容、内链及技术验收
- 所有5核心工具页面均有主任务、真实可用工具、方法、输入输出示例、限制、排障、相关工具；不设统一机械字数。示例数据明确标为演示，不称实际检测。
- Meta/标题/描述/首屏H1一致；主词各唯一，内部锚文本用自然任务词，不全站重复堆锚。结构化数据仅实际可证；适用 WebApplication/SoftwareApplication, BreadcrumbList，不能造评分/作者。
- 页面关键词矩阵以新CSV为准；保留英语首发、SSG、规范化URL、真实sitemap、正常搜索抓取、预览noindex、真实联系/隐私；V1.0/V1.2广告隔离及零付费API不变。
- 构建时校验所有 MAP 路由存在、真实功能、唯一canonical、Title/H1、链接、状态码；条件页不通过独立SERP门禁就不进入sitemap；DEFER/EXCLUDE无SEO目标；保留词表来源与SHA。不能将规划CSV验证当成站点SEO实测。
- 每页面完成可用功能后才开放索引；GSC核验收录/查询/实际落地页；监测跨URL排名只是警报，不直接诊断内耗。
- 正式工程中使用同一台设备/输入对照竞品、真实浏览器与UI V3门禁；无需为了补齐词数索取更多Semrush。
- 本轮完成分类/内容合同/公开意图抽查。美国固定地区Top10完整审计、候选训练索引条件、三套UI原型、Design Lock、实机算法、广告隔离实测、实际收入、匹配弱增长对照与完整AI风险仍未完成。未购域、未正式开发、未部署、未改变决策台账、未执行完整仓库CLI。不得标为GO。
