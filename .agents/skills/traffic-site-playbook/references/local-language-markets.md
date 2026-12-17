# 本土市场与国际化取证方法

国家优先及分配、CPC/KD专项条件见 [policy.json](../policy.json)；执行顺序见 [SKILL.md](../SKILL.md)。多语言新增范围由用户明确决定。

## 跨市场对照

- 仅比较真实同任务当地非品牌词；翻译、Autocomplete、普通搜索仅 DISCOVERY_LEAD。缺当地报告标 UNKNOWN，不借美国西语或全球流量达标。
- 同供应商、近似时间窗、各自国家库、USD。US CPC 对照可选；保留当地实际排名词、Volume/KD/CPC、排名 URL、语言、日期、来源。CPC 比值仅在 US CPC 大于0且双边有值时计算，KD差同理。
- 同国多语言按实际工具 URL 及语言分离；跨语词仅作任务商业对照，不计同词匹配。高 CPC 不放松法规、维护、AI 或广告门禁。
- 国家收入、全国平均 CPC、单一高价词不是市场盈利证据。CPC ≠ Page RPM；逐国计算 PV、实际/假设 RPM、现金成本，避免分流重复计数。若不符合本专项条件，不混入合格池；例外按证据和用户批准。

## 低维护建站与国际化 SEO/GEO

- 已有工具先考虑同一 .com 域名下 /de/、/nl/ 等独立语言路径，复用核心计算、测试、仓库与免费托管；新增语言须有当地真实关键词及工具价值证据，不批量生成薄翻译页。需要独立本地品牌/地域定位时评估 ccTLD 注册及续费资格、费用和运维，购买新域名仍须完整 GO。
- 每个可索引语言页面使用稳定独立 URL、本地 title/H1/description、准确 lang、同语言自引用 canonical；对应等价页配置双向 hreflang（按实际语言地区，如 de-DE、nl-NL），有合理默认入口才用 x-default。仅把完整且可访问的正式页列入 sitemap；不按 IP 强制跳转，保留用户语言选择。不能将所有语言 canonical 到英文。
- 真正本地化术语、单位、公制/英制、数值分隔符、日期、示例、帮助、错误和结果解释；当地规范差异须有可靠来源并评估维护风险，不能仅翻译美国规则。不得虚构专业资质或工程安全保证。
- 使用本地语言可抓取说明、明确公式/数据来源、边界与示例；对搜索引擎及 AI 抓取器分别验证 HTTP/robots/noindex/canonical，不能保证收录或 AI 引用。
- 欧洲广告按目标地区适用法规及 Google 当前 CMP/同意管理要求验收；广告与本地文件、存档、麦克风等隔离，不增加付费 API；共享 GitHub Actions 月度巡检，避免重复维护基础设施。真实设备与本地数字格式回归通过后才发布。
- 分别核对国家/语言 Search Console 展现点击、实际 AdSense Page RPM 及净利润；不要以全站平均 RPM 代替当地。扩展语言根据真实收益和维护成本决定，而非盲目复制。

官方实施资料（使用时复核当前版本）：
- Google 多语言站点：https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites
- Google hreflang：https://developers.google.com/search/docs/specialty/international/localized-versions
- Google AdSense 欧洲同意要求：https://support.google.com/adsense/answer/13554116

本规范只定义研究和验证方法；未写入任何假设为已验证的市场、域名、关键词、CPC、KD 或 GO 结论。历史决策保留原始记录。
