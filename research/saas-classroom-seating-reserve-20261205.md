# 智能教室排座 Micro-SaaS 储备（2026-12-05）
状态：P1 SaaS 储备，PENDING_OTHER_EVIDENCE；用户明确要求保存，暂停推进，不购买域名。与免费展示广告流量站分离。
## 已有证据
对应原项目 us-seating-chart-maker；见 data/evidence.csv 和 data/sources.csv。2026-12-03 全球自然流量估算 ShuffleBuddy 11.4K、SeatPlan 23.7K；不是实际收入。ClickSchool 2018 年已运营；ShuffleBuddy 2025 年已有报道，曾获 TikTok 曝光。US 库推定的 192 条 Positions 样本排除品牌及特殊 SERP 后首页非品牌样本3147，与 ClickSchool /seatplan/ 精确同词 Top20 17/20，样本流量2914/3147=92.60%。当前快照不是历史增长；没有可信真实付款/续费或广告收入证据。
核心词（此前用户 Semrush 数据，搜索量/KD/CPC USD）：classroom seating chart 1300/27/1.47；classroom seating chart maker 720/10/2.36（AI 概览，样本流量0）；seating chart maker classroom 480/21/4.28；seating chart creator classroom 320/12/4.28；classroom seating chart generator 480/14/2.46（AI 概览）；random seating chart generator 590/12/2.68（AI 概览）；seating chart maker for teachers 90/11/3.87。
## 产品方向
美国/英国个人教师，免费工具 SEO 获客，付费高级排座约束、历史轮换、无限班级、专业导出。初拟 Teacher Pro $24.99/年；婚礼/活动可另做一次性 $9.99/项目，非已验证定价。不做学校管理系统、实时协作、学生账号或云端学生档案。
## 架构与交付
GitHub + Cloudflare Pages；TypeScript 浏览器本地约束求解、IndexedDB 班级及学生信息、CSV/Excel导入、PDF/PNG/CSV及打印；不依赖付费AI/API。账号、订单、权限最小化服务端存储；备选 Cloudflare Functions+D1 或 Supabase，需复核免费额度与停机风险；支付平台候选 Waffo Pancake，未确认个人生产账户准入。签名Webhook、幂等、退款/续费/到期权限、自助恢复，不能只靠前端开关。编辑器隔离广告和第三方追踪，支持本地备份恢复。美国学生隐私、学校审批及跨境支付税务另核实。
## 难点/恢复门槛
约束无解和超时、多约束正确性、拖拽/打印、数据丢失、跨设备恢复、服务端鉴权及支付故障；本地处理不等于自动合规。先验证真实付费/续费、个人跨境收款准入、教师接受本地保存。初期目标除域名无固定费，交易费/超额/税务/客服不可忽略。当前不开发、不购域名、不再要求重复历史 SEO 导出。恢复需用户明确要求。纯广告模式 PENDING_OTHER_EVIDENCE：现有成功竞品为 freemium SaaS，不可把订阅转化价值当展示广告盈利证据。
