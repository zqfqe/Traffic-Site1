# 2026-11-21 Tally Counter 核查复盘：可核实项与阻断项

> 此文替代此前把 Website Traffic public number当作“已经验证美国工具自然流量”的宽泛说法。当前研究状态 **PENDING_OTHER_EVIDENCE，暂停域名购买及新一轮泛关键词线索扩充**。没有经核实 A 级同词后来者成功，不能给 GO。

## 1. 实地核查：成熟站的真实免费工具与收费模式
- https://tallycount.app/ 于 2026-11-21 网页可读取，网站首页提供可立即点击的 +/− tally counter，键盘 Space、+/−、方向键，数据自动保存在浏览器；注册帐号可云同步。官方价格和功能区显示 Solo 一次 $15，Pro 每年 $79；Solo/Pro 均可移除广告。**是混合免费广告 + 付费服务**，不是已证明的纯广告利润模型。明确：当前页面仍然有大量产品付费功能，但我们的静态工具模式不依赖这部分。
- 网页来源 https://tallycount.app/ ，检索源 web turn258071view1 (仅本会话引用)

## 2. 真正能复查的 Semrush 数字和正确口径
官方公开 Website Traffic 页 https://www.semrush.com/website/tallycount.app/overview/ （报告 2026-10，Last updated 2026-11-11）
- all-channel WORLD visits 375,340/mo；all-channel **US visits 245,920/mo**；WORLD/website organic search-channel model **103,640/mo**；这些数字**不能合并推导** US Google Organic nor US homepage organic.
- 本页仅 desktop journey 显示 Direct 48.78% of traffic, google.com 11.85% referrer entry；这是电脑桌面访问路径样本，不是站点全渠道 Google SEO 份额，不能用其求 US natural.
- 可见的 US Top Organic Keywords 第5词：
  - counter: position 2, US search volume90,500, public keyword traffic%22.25
  - tally counter: position1, US volume18,100, share13.45
  - tele counter: position1, US volume18,100, share13.45（近似/错拼可能与 tally 需求混同；不重复加总）
  - locounter: position4, US volume40,500, share3.64（实际用户意图不明）
  - tallycount app: position1 US volume1,000 share2.39 **品牌导航排除**。
- 网站 Authority Score33, referring domains544, backlinks971；强有机流量不可自动按无外链新站复制。该页面不同于 US Organic Research Domain Overview/Pages/Positions/Keyword Overview; 搜索量不是站点访问；公开词表不带明确具体排名URL，也没给关键词 KD。
- 2, 1 等是 2026-10 Semrush **公开估算位置**，并非现场 2026-11-21 Google US SERP 当前排名。

## 3. 对照站：确认“同功能”，不能冒充“同词成功后来者”
- https://simpletallycounter.com/ 实际免费网站首页运行按键计数、多计数器、Undo/Redo、离线 PWA、历史记录、目标提醒、共享，西语/葡语等多语言；与成熟站加减、保存输入输出**同任务**。https://simpletallycounter.com/about/
- https://tallycounter.io/online-tally-counter/ 页面运行浏览器 tally，并支持导出 CSV、改步进、自动保存、快捷键、全屏、震动、声音。https://tallycounter.io/online-tally-counter/
- https://tallycounterapp.org/ 首页同样免费单机计数 + 计数历史/模式，官网写明免费版由展示广告支持，另有 embeddable widget https://tallycounterapp.org/embed；是与用户目标模式非常接近的**公开同产品模型**。然而官网“used by thousands”是营销自述、**不能代替实际 GSC / Semrush 自然流量**。
- 以上各自 **真实 first-launch date**、是否独立于成熟站、3/6/12月 SEO、US 工具 URL Semrush Organic Research和前20有效非品牌词均**未核实**，不能凭站点页脚“2026”认定新站成功或同词 >70%。所有双70%判定 **UNVERIFIED**，A grade none.
- 对 `https://www.semrush.com/website/simpletallycounter.com/overview/`, `.../tallycounter.io/overview/`, `.../tallycounterapp.org/overview/` 的公开网页 **web open 失败**，另用 TinyFish fetch_content 验证返回 HTTP 404/不可访问，故本次没有该3站的 US自然估算，**也不能将无报告记成0或新站失败**。
- TinyFish browser profiles checked 2026-11-21: no saved `semrush.com` signed-in session. Missing Semrush account-level report cannot be bypassed by visitor-model website traffic.

## 4. 竞争难点：暂不推荐
- 已有同类免费站覆盖几乎全部低成本功能，多语言、PWA、导出 CSV、多人同步（需后端）、嵌入等；产品差异化 **未证实**。多列用途 SEO 页面易内容重复、AdSense 价值问题。纯本地计数固然成本低，却不能凭代码易写判断网站可排名。
- 正确结果：**成熟站主要任务/美国部分非品牌词排名已验证，但“其 US 免费工具 URL 真实 Google 自然流量份额”仍未知；关键词 KD/SERP 与同词新进入者流量门禁未完成。**
- 该项目保持 **PENDING_OTHER_EVIDENCE**；不购新域名、不复用别的已验证过的报告充数、不假称任何后来者已成功。
- 如果用户决定投入一次性 Semrush 验证，最小正确信息增益批次：
  1. P1 `tallycount.app`，US数据库，Domain Overview Google Organic 搜索流量与过去12mo趋势截图；下一张 **Organic Research > Pages top20**（按流量排序，要求每个具体URL与估算月自然量），检查是否主要为免费首页；若品牌/登录或子页不可分离，应降级。
  2. P1b 仅当 P1页面证实自然流量，`tallycount.app`，US Organic Research > Positions **exact tool landing URL** 前50，字段 Keyword, URL, Position, Volume, KD, Traffic/Traffic%, SERP features，按流量降序，明确品牌/无关词分组。
  3. P2 只有通过成熟站工具页竞争门槛，再对 `simpletallycounter.com` 或 `tallycounter.io` 的 **US Domain Overview 12mo** 逐个核实：若几乎无自然量，记录具体日和估算，**停止**。若确有非品牌流量，才精确页面 US Pages/URL Positions top50，开展同两 URL Top20 共同关键词 >=70% 和加权排名样本流量>=70% + 实际独立新站最早上线与3/6/12m增长 + 同任务弱增长对照。不能再次泛泛索取多批未证实站。
  4. Semrush account connection absent, can invite the user to explicitly enable authenticated Semrush browser session if they prefer hands-free, without requesting passwords in chat. No Semrush source = no A grade.
- 报告记录日期以分析来源为准，所有金额/流量是模型或当前官网标价，可能变化。

## 5. 结论
本轮 **核实成熟站的可用功能与混合变现、公开美国关键词单项位置、竞争站确实同功能、以及当前 Semrush 验证能力限制**。但并未完成美国非品牌**工具 URL** 自然流量、真实 KD/SERP、严格同词新进入者成长核验。决策没有因为这个报告而变成 GO。不再用“发现很多有流量候选”替代购域名可行性验证。
