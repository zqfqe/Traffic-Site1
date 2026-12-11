# Pitch Detector 完整建站方案 V1.0
日期：2026-12-11。项目 ID：us-pitch-detection-vocal-workbench。状态：PLAN_APPROVED / BUILD_HOLD（用户同意制定完整方案；不等于同意绕过立项硬门禁、购域名或正式开发）。正式商业决策仍 PENDING_OTHER_EVIDENCE，P1+ 优先。正式站工程开工需要 GO 或明确范围的 owner exception。单次完整交付全部批准功能；P0/P1 仅表示工程优先级。

## 1. 研究输入与经营
市场：US 优先，全球英语；免费工具、展示广告；无账户、无付费 API、无后台数据库、无 Workers/Cron；GitHub + Cloudflare Pages 静态部署，GitHub Actions 每月检测，域名之外固定基础设施预算 USD0。实际免费额度和条款在部署前核实。净现金利润目标 $300–800/月，非承诺。
来源：
- research/2026-12-11-pitch-detector-final-review.md
- research/2026-12-11-pitch-detector-technical-followup.md
- research/2026-12-11-pitch-detector-business-evidence.md
- research/2026-12-11-pitch-detector-historical-growth-audit.md
- research/2026-12-11-pitch-detector-us-pages-scope.md
- research/2026-12-11-note-frequency-chart-positions-audit.md
- Website-Starter-Standard/main/BUILD-INTAKE-CONTRACT.md、ui-engineering/DESIGN-LOCK.md、README.md；工程时读取最新版本并绑定 commit。
事实：12月9日 US Pages 竞品7.3K，首页5.7K/77.33%；全球约14K 不与 US 相加。严格筛选同词估流覆盖99.07%/80.85%，Top20 20/20。6/9/12月固定23词样本753/2629/3451；未证明真实访问量或因果。MixButton 5.2K US，频率表2.6K、音域1.2K、音高793；同比下降曲线不等于匹配年轻弱增长对照。频率表历史194有效词、101 KD<=29、0同时 CPC>=1，不作为独立商业项目。经营者关联站点数量未证实、外链多为评论/留言板、不得复制垃圾链接。实际广告收入/收款、严格弱增长对照、完整实机和AI对照仍未知。不得升级 GO 或假写 PASS。

## 2. 产品与信息架构
目标用户：声乐学习者、歌手、教师、音乐学习者，临时识别单音的音乐人。非医疗诊断、非复音/歌曲分离、非身份性别或吸引力评分。首页核心任务：打开→主动启用麦克风→看到可信当前音符、Hz、cents、曲线→停止/保存/导出；无麦克风权限时可试听合成示例或显式选择本地音频。合成演示明确标注，不伪装为真实麦克风。无需账户。
15功能：1实时音高检测、2音域测试、3实时/录音音高分析、4演唱音符识别、5人声Hz、6目标音符匹配、7歌唱音准测试、8声部参考、9音域计算、10低音测量、11稳定性、12频率转音符、13音符转频率、14音程训练、15参考音播放；频率表作为12/13共同界面。完整功能不等于15个URL。
拟定9个核心URL（后四项仅为候选独立意图，若证据不足归并、不生成薄页）：
- / — Pitch Detector; pitch detector 6600/KD5/CPC1.14, pitch finder 4400/20/14.73, online pitch detector 2400/29/14.69, note finder 4400/15/0, note detector 2900/24/0, note detect 1300/12/0, what note is this 6600/35/6.51, detect pitch 720/16/1.51, pitch detector online 720/15/0, vocal pitch detector 170/23/1.50; singing note detector 90/23/2.19 优先作为同任务模块。首屏音符/Hz/cents、清晰度、实时滚动轨迹、输入电平、暂停/复位、A4基准、输入选择、故障诊断；支持音符/频率结果复制。通用非品牌词不强行限制人声输入，其他单音也可分析。
- /vocal-range-test/ — vocal range test 14800/12/1.09；引导舒适低音、舒适高音，稳定片段确认和可选手工纠正，输出最低/最高音、半音数、八度数、键盘范围图、下载报告；手工范围计算器同页；不得鼓励勉强发声。
- /voice-pitch-analyzer/ — vocal pitch monitor 2400/27/.99, voice pitch monitor 1000/20/.99；时间轴、录音选段、回放、两次本地会话对照、有效音高统计、中位数、波动区间、有效帧比例、CSV/PNG；轨迹缺失不插值伪造；明确单音。
- /voice-hz-test/ — voice hz test 1000/13/2.87, voice hertz test 590/0/2.87, voice deepness test 480/5/2.94；朗读/持续发声测量，基频统计、分位数、稳定性、有效时长；不根据音高给出性别、年龄、魅力或医学判断。
- /note-frequency-chart/ — music note frequency chart 1000/20/0, note frequency chart 1300/36/0, music note frequency table 1600/30/0, note to frequency chart 480/20/0, music note to frequency 320/28/0, frequency to note 110/23/0, hz to note converter 70/10/0；历史词表，不冒充当前排名。C0–B8可选范围（界面默认C2–C6），A4 415–466 Hz 可调，12-TET，MIDI编号，升降号等音，Hz双向转换及cents，筛选八度、试听/停止、复制/CSV/打印，静态可抓取默认表。
- /pitch-matching-test/ — 待独立意图审计；目标音选择、试听、停播、提示演唱、统计有效帧内±25 cents比例、重试；禁止播放参考音时计入麦克风评分。
- /singing-accuracy-test/ — 待独立意图审计；原创短音阶/音程序列、逐音节拍提示，按有效窗口音高误差统计，清晰区分漏唱/无效；不使用受版权保护的曲库，不评价演唱水平的全部维度。
- /voice-type-test/ — 待独立意图审计；基于用户确认的舒适音域给出多个重叠的参考声部、解释音域不是声部分型的充分条件；不做确定性人格/健康结论。
- /musical-interval-test/ — 待独立意图审计；本地合成参考音，听辨/演唱音程，答案与误差，随机题 seed 可复现；训练记录可清除。
辅助：/about/、/methodology/、/privacy/、/terms/、/contact/、/help/，以及404；真正联系信息由业主提供，未提供不造假。帮助与方法可按真实内容拆分。9为暂定上限，不因词数创建几百门页。所有关键词经过 intent→功能→canonical 映射，保留 source/date/KD/CPC/unknown 字段；待验证词不得编造指标。需复用原件形成完整 CSV，未在本方案内逐行宣称已导出全量词表。现有吉他调音、钢琴、音效、BPM站点不复制核心页。

## 3. UI与交互设计
产品视觉命题：Voice Observatory（人声音高观测台）而非通用SaaS卡片拼贴。三个同任务可运行原型方向（草案未批准）：
A Precision Studio：深墨蓝/石墨背景、冷青目标线、琥珀偏差状态，中心连续音高轨迹，左/上音符读数，底部 transport；桌面时间轴优先，手机大音符+紧凑图+固定可见停止键。
B Acoustic Paper：暖白纸面、靛蓝音符和珊瑚偏差，横向谱线/可打印分析结果，低密度教学布局，录音与报告优先；手机单列。
C Vocal Coach：中性深色与青绿目标区间，训练任务、听音→发声→结果的步骤布局，目标带、进度/反馈；非装饰性游戏化，不虚构成绩。
三个原型必须共享同一真实任务、合成示例与数据、主要输入/输出和可测操作；结构差异而非换色。遵循 UI V3 当前全球前沿参考5/3/2规则，独立从专业设计研究选取实际参考，不把流量竞品等同优质设计。参考种子：Melodyne 官方文档音高轨迹/音符坐标；另查当前专业软件与优秀非音频工具交互。未做完整参考视觉审计、未生成批准原型或真实截图，不宣称 V3 已通过。先实际研究，再3原型、1440/390真实捕获、正常/减弱动画、真实业主/独立 reviewer 对比并批准一个方向，再绑定 DESIGN.md/原型/截图/CSS/资产/批准记录哈希；先验收一个真实核心页，再全站扩展，不等于分期上线。
初始 tokens（只用于原型）：背景#111820、面板#19232D、主字#EDF3F7、次字#A8B8C5、强调#65D9D0、警示#FFC276；选择后按实测对比度修正。字号正文16、标签14、主音符48–72，等宽数字 tabular，8px节奏，控件触摸目标44px，图表提供文字状态。禁大面积无效渐变、重复卡片、假波形、自动播放音效、虚构数据。动效与真实帧同步，停止时冻结，低置信度曲线断开，不以装饰动画冒充测量。reduced-motion 下关闭非必要动效。320/360/390/768/1024/1440 全视口；键盘操作、焦点、可见标签、非颜色唯一状态、屏幕阅读器按节流后的状态而非每帧播报。广告不干扰工具首屏和音频操作。

## 4. 技术架构、算法与隐私
Astro SSG + TypeScript 严格模式；工具 islands 按路由加载；静态 HTML 内容；Web Audio API、AudioWorklet/Worker（浏览器线程而非 Cloudflare Workers）、Canvas/SVG、IndexedDB（显式保存）、MediaRecorder 或可支持的本地 PCM 记录方案；Web Audio decodeAudioData 支持明确列出的浏览器格式，失败可恢复。Pitchy MPM 候选 0BSD：https://github.com/ianprime0509/pitchy；固定版本、lockfile、第三方许可证/SBOM、核查依赖完整授权。不直接使用 GPL 实现或复制竞品专有代码。无付费API和网络音频上传。
采集状态机 idle→requesting→listening→paused/stopped/error；必须用户手势；HTTPS、权限拒绝/忽略/设备丢失、后台恢复、iOS AudioContext 恢复、蓝牙延迟、设备切换、route change 停止 track/节点/计时；不默认启用AGC/噪声抑制/回声消除，尝试关闭并查询实际 settings，提供兼容性回退。权限只给需要的源；页面无权限时有演示、明确本地文件入口。采样率用实际值。
核心算法建议 4096 samples、hop 512–1024，可按低音/设备性能调整；20–30fps UI；以有效幅度、MPM clarity、跨帧连续性、谐波候选识别八度错误；低置信不显示假结果，避免过度平滑造成延迟；多音/噪声/参考音泄漏提示，无法可靠识别多音时不宣传绝对拒识。有效检测范围目标70–1200Hz（需实测确认）；边界显示未验证，不强行裁剪。转换公式 midi=69+12log2(f/A4)，最近整数音符，cent=100*(midi-round(midi))；note Hz=A4*2^((n-69)/12)。无效零、负数、NaN、无穷输入拒绝；四舍五入只用于显示。声部参考仅以舒适音域、持续性提供解释。
统计：有效帧过滤、音域极值需连续稳定约300ms（阈值待校准）；有效时长、IQR/中位数，明确评分分母及丢失帧；训练目标窗口与实际时间基准对齐，空输入无成绩。参考音用户主动启动、默认低音量、有停止键、短淡入淡出避免click；参考音和录音评分互斥。
隐私/广告隔离：麦克风音频不上传、默认内存、保存需确认，录音删除/全部清除/配额提示、本地分享仅不含音频的参数或用户主动下载。音频工作台用独立无广告脚本的 HTTPS 子域或受严格 CSP/Permissions-Policy 的隔离架构；优先无跨源麦克风 iframe 权限复杂性；若采用同源广告页承载独立 audio origin，需严格校验 postMessage origin/schema、不可传输原始音频、确定用户手势与权限策略。工程原型验证后锁定架构；不声称未实现的绝对隐私。广告页和音频源分别列网络白名单；记录数据流、第三方脚本与实际同意/分析。隐私政策如实披露广告/分析，不宣传全站无网络请求。音频设备测试参考 MDN https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia；AudioWorklet https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/audioWorklet。

## 5. SEO/GEO/增长
英语首发，US优先；暂无其他语种真实关键词证据，不批量翻译；首期英文 canonical，后续扩展需获批并检查 hreflang/self/return links。每个真实独立工具一个 canonical、title/H1/meta description、可抓取解释/方法/示例/异常处理/FAQ（真实内容、不要承诺FAQ富结果）、上下游工具内链；不把全部词堆到标题。Homepage title draft: Free Online Pitch Detector – Find Notes & Vocal Pitch；H1 Pitch Detector。音域页: Vocal Range Test – Find Your Singing Range。频率页: Music Note Frequency Chart & Hz to Note Converter。其余按最终意图表撰写独特标题。SSG 真实HTML；JS禁用仍显示说明与默认频率表；音频功能需要JS。WebSite/WebPage/BreadcrumbList，适用真实 WebApplication/SoftwareApplication（不可捏造评分、价格、组织或资质）；sitemap/robots、404、https主域、www/pages.dev 301 或等效永久跳转，预览 noindex 且可读取。搜索工具主域保留 canonical，音频独立 origin 如无独立搜索内容 noindex。Google AI 搜索遵循现有搜索政策，无特别 schema 要求：https://developers.google.com/search/docs/fundamentals/ai-optimization-guide 。GEO 原创可验证资产：可打印频率表、音准误差公式/测试数据、原创单音训练、可引用稳定URL、准确方法和适用范围。不虚构测量、发布日期、AI引用。开放正常搜索抓取；不将AI爬虫当变现PV。
统计：默认 Cloudflare Web Analytics + Search Console；GA4 默认不启用。实际启用和数据接收分别核验；不记录音频/声部信息到分析。记录每月每URL曝光/点击/CTR/排名、国家设备、可用流量与广告收入/RPM，任务完成如无需新侵入追踪则用合规最小聚合指标；未知就未知。外链：已有 mature+follower 报告部分；遵守 Backlink Engine intake，正式 GO 后登记3–5个已验证竞品、只交接真实合适渠道和原创引用资产；目前不自动提交、不复刻无关留言/购买/交换链接。已有两PDF损坏仅恢复100对各，不能充当全部外链清单；用户截图支持部分属性/时间。缺完整外链不额外阻塞规划。

## 6. 广告和财务
AdSense 展示广告，核心操作期间无侵扰、无自动弹窗、无广告伪装按钮。建议桌面工具区外右侧或内容段落之间，手机工具完成后的独立内容区域；预留尺寸，拒绝遮挡、误触和录音时额外刷新；广告阻断时工具仍可用。广告脚本不进入音频隔离执行源。审核前不假装投放；真实 publisher ID/ads.txt 由业主授权配置，CMP 在适用 EEA/UK/CH 等区域按 Google 与法律要求执行：https://support.google.com/adsense/answer/13554116 。测试不点击真实广告。
假设每访问1.5PV、月域名摊销$1、不计人工，RPM $5/12/20。假设14K全球人类访问→21K PV→净$104/251/419；25K→37.5K PV→$186.50/449/749；40K→60K PV→$299/719/1199。不是竞品收款，不将 CPC 乘流量。US 7.3K假设访问、RPM12净$130.40。基准$300/800净利需16,723/44,500访问（RPM12、1.5PV）；中等压力搜索损失25%且剩余Agent损失10%→0.675，需24,774/65,926；严重压力50%且30%→0.35。14K基准净251、中等169.10、严重87.20。每次访问页数不可强制分页。现金费用和机会成本分开。项目风险：自然流量低于目标、CPC非RPM、AI入口、设备准确度、广告审批；不设虚假收益保底。

## 7. 开发及测试契约
工程目录建议 src/pages/, src/components/, src/audio/{capture,pitch,worklet,history,stats,training}, src/music/{notes,frequency,intervals}, src/styles/, src/content/, public/, tests/{unit,fixtures,e2e,visual,contracts}, tools/, docs/。严格TS、npm ci、固定依赖、构建产物静态，CI 必跑类型、lint、单测、SEO/GEO、计算golden cases、browser suite、导出验证、UI/design lock/evidence validator、发布报告；无后端secret进入客户端。
独立 golden cases A4=440, A3=220, C4≈261.625565, A5=880；442Hz以440基准约+7.851 cents；100–1000随机转换往返，误差<=1e-8相对值（浮点边界），非正/非有限拒绝。合成测试基频/谐波/缺失基频/白噪/静音/双音/滑音/vibrato/瞬态；44.1/48k、不同振幅及SNR，至少360合成音复测（先前Python原型非生产算法）。建议工程验收目标：干净单音95%帧误差<=5 cents、>=99%<=10 cents、测试集合无未处理八度跳变；噪音按SNR分层公布数据而非承诺同精度；静音和白噪音不报告稳定音高。浏览器合成音测试通过不等于麦克风测试。真实设备至少 Windows Chrome/Edge、macOS Safari、iOS Safari、Android Chrome，真实安静/噪音、低/中/高声区、内置/外接/蓝牙、权限拒绝、切换设备、后台、连续10分钟和重复启动停止；记录浏览器/设备、输入真值或独立参考、误差、有效率、延迟、失败、资源清理。实测延迟目标典型设备 p95 <200ms（待测），不可用合成代码耗时代替。实际独立人声无准确真值时明确对照限制；不强求超高音或低音。
Playwright Chromium/Firefox/WebKit 320/360/390/768/1024/1440；麦克风 mock 测状态、同源权限、录音导出/恢复、停止、移动端、离线刷新（若声明支持）、无权限 fallback、长时内存、下载CSV/PNG/print；真实硬件另验。布局 CLS<=0.1，LCP<=2.5s、INP<=200ms 为生产p75目标，实验室仅代理；JS核心入口预算gzip<=150KB（原型后锁定）、延迟加载音频库/帮助/广告；不要把预算当已达标。WCAG 2.2 AA 目标、axe critical/serious=0、键盘和真实人工复核。404及所有 canonical 状态码；预览 noindex；广告与隐私/CMP真实验证。审批后通过 Design Lock/真实截图对照/独立 visual review 才上线；失败保留证据并修复。
部署：Cloudflare Pages build npm ci && npm run build、dist；生产主域未定，预览与正式分离，HTTPS、CSP、Permissions-Policy、Referrer-Policy、X-Content-Type-Options；audio origin 独立策略，实际验证麦克风权限。每月GitHub Actions 只做测试、依赖/许可证/安全及SEO漂移、静态URL核验；报告异常，禁止无人审批重大依赖升级、自动重设计或频繁数据抓取。无外部定时器。备份源码和静态配置；音频历史仅用户设备。
发布状态：LOCAL / GITHUB / CLOUDFLARE / SEO_LIVE / ADS 分离；未执行皆 UNKNOWN；搜索索引和真实广告审核/流量需事后核验，不能用CI替代。整体功能一次性交付，不因P1标记推迟；不可控外部审核如实标 pending。

## 8. 设计、工程及立项未完成事项
本文件是完整规划稿，不是已经批准的设计稿、完整机器可读关键词矩阵、已实现代码、通过的验收、正式 GO。三套可运行原型、当前全球参考实际审查、独立审阅与 owner design lock、全量原始关键词映射（复用既有报告）、真实麦克风 QA、三类AI风险及同任务实际对照、匹配弱增长证据、真实收入/收款均待解决或明确业主例外。没有必要重复索取已提交 Semrush 报告。候选域名 pitchdetectortools.com / vocalpitchlab.com / voicepitchtools.com 仅命名建议，未查注册可用性或商标。无购买、无项目仓库创建、无正式开发、无部署。此报告不修改 data/decisions.csv，不声称执行完整 CLI 校验。
