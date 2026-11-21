# 2026-11-21 新成熟免费工具站研究：Tally / Tabletop Dice / Tone / Favicon

## 0. 证据口径和去重
2026-11-21 已经从连接的 GitHub 读取最新 `.agents/skills/traffic-site-playbook/SKILL.md` (v1.7)、`data/candidates.csv`、`data/evidence.csv`、`data/decisions.csv`、`data/sources.csv`。在查询开始前，这四个新增方向没有作为独立项目出现在台账，历史已有 Random Wheel、Tap BPM、Piano Chord、Audio browser tests、Keyboard tester、image pixelation 等，须区分任务而不是套用已有流量。

以下 Semrush 源均为 **公开 Website Traffic** 页面，不是用户已导出的 Semrush **US Domain Overview → Organic Research Pages → Positions** 原始报告。页面显示的 “Organic Search Traffic” 为**整域自然搜索渠道模型**，既不是 US 国别 Google 自然流量，更不是指定工具 URL 非品牌流量；2026-10 或 2026-09 不是 2026-11-21 当天实时排名。Semrush 公共页美国 keyword 表虽显示 rank/volume/traffic%，却不直接给每词对应的落地 URL 或完整 12 个月同页增长。KWS Trends 关键词难度 **不是 Semrush KD**。域名注册日期/站点自称 first release 不能单独证明实际首次上线。

## 1. Tally Counter（优先级 P1，目标 US；阶段 PENDING_OTHER_EVIDENCE）
- 成熟站：https://tallycount.app/ 。**确证首页就是可直接使用的免费加减计数器**，浏览器本地自动保存；官方网站明确免费工具有广告、Solo/Pro 可以去广告，此外 Pro 有云端协作/统计等付费功能。**这是广告支持的免费浏览器工具，但不能将其整体业务当纯广告站。** 官网 https://tallycount.app/ 。
- Semrush 公共 Website Traffic October 2026，2026-11-11 更新：整域 organic search channel estimated **103.64K/月**（非 US 数）。美国有 `counter` position2 search volume 90,500 贡献 US public preview traffic%22.25、`tally counter` position1 18,100 13.45%、`tele counter` position1 18,100 13.45%；`tallycount app` 是品牌导航，不能算非品牌。不同拼写/重复词不能把流量百分比与关键词搜索量直接相加。AS33 referring domains544。来源 https://www.semrush.com/website/tallycount.app/overview/ 。
- 相同功能的可能更早参照：https://www.digitaltallycounter.com/ （官网自称 since 2019，**独立首次上线尚未核实**），它是免费浏览器计数器 + 付费同步，不是纯静态；https://www.simpletallycounter.com/ 和 https://tallycounter.io/ 也是相同加减计数任务，但**没有可信首次上线与 US 同词工具页自然流量增长**。其它同行业 click speed test/CPS 与手工累加计数**不是相同任务，不能当后来者或失败组**。来源 https://www.digitaltallycounter.com/ 、https://simpletallycounter.com/ 、https://tallycounter.io/ 。
- 基础可行性：纯前端 localStorage、可安装 PWA、离线、多个命名计数器、计数单位、撤销、导出 CSV、目标提醒均可静态实现；**实时多人同步需后端**，应不做。广告在实际计数区域旁应避免误触；低内容价值/近重复计数变体页面有 AdSense 风险。用户的 existing Random Wheel 与手动 tally 不是同关键词、不能直接用作占位流量验证。
- 未完成/不能宣称：US Semrush Organic Research **真实** Domain Overview 12mo、Pages 免费首页估流、URL Positions first50及 Semrush KD；是否 `counter` 泛词的自然流量具有可争夺的“计数器”意图；符合 70/70 双阈值的后发独立站、3/6/12month 非品牌增量与年龄匹配未增长对照。即使本次发现高总流量，也**暂未通过成熟站页级门槛**，所以同功能网站仅记作线索，不做严格 follower 成功判断。
- 决策 **PENDING_OTHER_EVIDENCE**，优先级 P1（**是优先验证，不是建议建站/购域名**）。

## 2. Tabletop RPG / DnD Dice Roller（P2，目标 US；阶段 PENDING_OTHER_EVIDENCE）
- 成熟站：https://www.dnddiceroller.com/ ，实时网页投 d4,d6,d8,d10,d12,d20,d100、骰子公式。官网 https://www.dnddiceroller.com/ 和 https://www.dnddiceroller.com/dice ；首页也发布博客/指南，**整体域名流量不得全部归因于投骰子工具页**。
- Semrush 公共 Website Traffic October 2026, updated November 11: **整域自然搜索渠道模型115.09K/月**, October MoM+26.59%（**仅单月不是 3/6/12月可持续新站增长**）。US `dice roller` #2 volume301,000 US preview traffic%50.1, `dnd dice roller` #1 volume18,100 share5.66%, `google dice roller` #4 volume110,000 share4.85%, `roll dice` #3 volume60,500 share3.35%, `dice roller dnd` #1 volume6,600 share2.06%。AS33，referring domains **2,920(+101.59%)**；涨幅未解释，可能有站外推广/异常链接等干扰，**不能当作能轻松复制的 SEO 能力**。https://www.semrush.com/website/dnddiceroller.com/overview/
- KWS Trends 2026-11-20 US: `dice roller` vol370,000 thirdparty SEO difficulty77/100，`dnd dice roller` 22,000 difficulty23，`d and d dice roller` 7,200 difficulty27，`dnd dice roll` 6,600 difficulty19。**同义变体不能相加当独立需求**；Semrush KD 未取得，Google 本身有骰子组件，可能削弱点击率。来源 https://www.kwstrends.com/keywords/us/dice-roller
- 独立同任务对照线索：https://www.dice-roll.online/ （作者关于页自述 2026 上线，但不等于独立注册/首次发布证明）、https://rollfate.com/ 等，是否主攻同一 US `dnd dice roller` Top20 关键词及与头部 overlap 未核实。历史已有 NumberSpinner 轮盘站与投骰子为**不同主词工具**，不能充当后来者。
- 工程随机数采用 crypto.getRandomValues() + 无偏整数抽样，客户端表现、结果历史、公式解析都可静态。不要未经核实拷贝 D&D 品牌专属资料/图像或魔法规则；避免未经授权使用受版权保护的 SRD 扩展。只借鉴通用骰子数学。
- 核心流量主要来自竞争高的泛 `dice roller`，长尾占比较小且 RD 很高。缺 US 对应**免费工具 URL** Organic Pages 与 Semrush KD、真实 12mo 非品牌增长、A 级同词后来者。**PENDING_OTHER_EVIDENCE**，P2；不购域名。

## 3. Online Tone / Hz Generator（P3，US+UK；阶段 PENDING_OTHER_EVIDENCE）
- 成熟免费精准工具 https://www.szynalski.com/tone-generator/ 与其他较成熟 https://onlinetonegenerator.com/ 。Semrush public Sep2026 for **szynalski.com WHOLE SITE** world organic search channel 60.85K, publicly listed UK rankings: `tone generator` #1 volume2,900，`online tone generator` #1 volume1,000（**英国库，不是美国**）。Authority Score43, 2.21K RD; US all-channel visits82.27K不是 US organic。https://www.semrush.com/website/szynalski.com/overview/
- KWS Trends 2026-11-11 US `tone generator` 20K/mo thirdparty difficulty51, `online tone generator`15K difficulty39, `sound tone generator`2,400 difficulty22, `pure tone generator`590 difficulty18。电缆线探针 tone generator 是实体硬件需求，应排除；`szynalski tone generator` 属品牌导航。其 US Google SERP 静态快照 szynalski #1, onlinetonegenerator #2, hzgenerator.com #4 (provider authority26), soundtonegenerator.com #8 (authority14)。**低权重站进入第八只能佐证入口，并不等于新站有流量/持续增长**。https://www.kwstrends.com/keywords/us/tone-generator
- 同功能页面 https://hzgenerator.com/ 和 https://soundtonegenerator.com/ 都经 live webpage 验证为即时可用 WebAudio 频率/波形发生器，提供 1Hz–20kHz、左右声道、不同波形；实际较晚独立上线时间、US 页面自然排名样本及同词70/70不明。hzgenerator 还含健康/耳鸣用途文案，**我们的纯工具不应主张医疗效果或准确听力诊断**，默认低音量并警告音量/硬件损伤。
- 工程本地 WebAudio 低维护、静态托管无 API；但主词竞争有两大老站，而且另一新站功能已齐全，差异化和广告可复制性不明。**PENDING_OTHER_EVIDENCE P3；不购域名**。

## 4. Favicon Generator（generic English standalone new domain NO_GO）
- 成熟免费多工具 https://favicon.io/ ，提供 image/text/emoji/svg to favicon、ICO/PNG/mobile icon/manifest、checker 等真实页面。官网 https://favicon.io/ 。
- Semrush public October2026 website organic search channel **167.34K WHOLE SITE GLOBAL**, US public `favicon maker` #1 vol2,400 share4.89%，`favicon` #1 vol22,200 share4.63%，`what is a favicon` #5 vol110,000 share6.72%（**内容解释词不是直接用工具**），品牌 `favicon.io` #1 vol1,000应排除；AS48 **5.04K RD**。US all-channel 222.58K is NOT US Google organic. 其他成熟站 https://realfavicongenerator.net/ Oct2026 world organic-channel54.03K，US `favicon creator` #1 vol2,900。另 https://favicon-generator.org/ Sep2026 world organic channel16K but **前列国家是孟加拉**；不得拿其 worldwide channel 为 US 对照。来源 https://www.semrush.com/website/favicon.io/overview/ https://www.semrush.com/website/realfavicongenerator.net/overview/ https://www.semrush.com/website/favicon-generator.org/overview/
- 同任务 2026 较新公开参照 https://favicon.tools/ （条款注明 2026-08-10 使用 AdSense，**不等于 2026-08 首次上线**）以及 https://easyfavicongenerator.com/ 2026-10-05 changelog（**变更日期不是首发**）。它们都做 favicon 生成 / 转换 / 检测，浏览器本地可实现，但**没有 US Semrush 自然流量/Top20 双70%/上线+增长门禁**。 https://favicon.tools/terms https://easyfavicongenerator.com/change-log
- 从成熟站 US 公共 top keywords 和官网可见多年外链、多个成熟功能占位，新的泛英文独立站没有已证实超越路径，**NO_GO（仅指新买域名做通用 favicon generator）**。不排除未来已有站点下做一页独特 favicon checker，但需要完全不同的 SEO 可行性报告；不以 Favicon 实例作为新后进入者成功。
- 技术注意：图像 → PNG/ICO/ZIP 本地免费可做，**任意网站 favicon checker 要跨域读取第三方网站 HTML，前端受 CORS 限制，可能需要 Worker 代理**；不能虚报“所有功能都无需服务器和零成本”。此外需遵守 Google 2026-10 favicon 搜索结果可访问的尺寸、爬取和格式要求（https://developers.google.com/search/docs/appearance/favicon-in-search）。

## 5. 明确决策与停止条件
| project | stage conclusion | can buy new domain? | immediate source blocker |
|---|---|---|---|
| tally-counter | PENDING_OTHER_EVIDENCE | No | US genuine landing URL 12month Google organic & same-word later entrants |
| tabletop-dice | PENDING_OTHER_EVIDENCE | No | US tool page vs generic queries, KD, 2.92K RD influence, later entrant matched growth |
| tone-generator | PENDING_OTHER_EVIDENCE | No | UK Semrush snippet != US; head US URL organic and reproducible late entrant |
| favicon-generator | NO_GO (generic new English domain) | No | mature high RD and no demonstrated beatable 2026 late entrant; low growth confidence |

**最值得集中验证：Tally Counter。** 但不是 GO。若未来用户主动同意一次性 Semrush 核查，先 **`tallycount.app` US Domain Overview Google Organic (过去12个月) → Organic Research Pages 前20 → 免费计数首页 URL Positions 前50**；先剔除品牌及泛 `counter` 歧义，再检查是否值得投入后继站。`dnddiceroller.com` 可排 P2 同顺序。不得重复要求上一轮 Venn/wordcloud/pixelator/fence 的已导出报告。任何 A 或 GO 必须新站 URL Top20 精确共同非品牌词数≥70%、同词流量占比≥70%、独立较晚上线、3/6/12月具体 URL 自然增量、同词弱增长对照及实际可实现差异化。

本报告依据上述公开 Semrush/WKS/官网而非原始 URL Semrush 账户报告，不填造 `nonbrand_tool_traffic_est`、`first_launch_date`或 `success_grade=A`。
