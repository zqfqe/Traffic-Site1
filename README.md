# Traffic Site Playbook

一套面向**免费 Google SEO 流量站**（主要通过展示广告变现）的研究、可行性验证、开发与上线操作 Skill。

> **购域名前强制验证后来者：** 头部老站流量高只能证明需求；还需要找出功能与搜索意图相似、上线更晚的独立站，核验它们的非品牌自然流量、真实工具页表现、增长时间线和可复制的竞争路径。没有可信成功证据，默认维持 `PENDING_NEW_ENTRANT_VALIDATION`，不建议直接购买域名。

## 仓库内容

| 文件 | 说明 |
| --- | --- |
| [SKILL.md](SKILL.md) | Skill 主指令、工作流程、证据标准和状态管理 |
| [references/feasibility-gates.md](references/feasibility-gates.md) | 购域名前的完整评估和后发者成功验证 |
| [references/semrush-evidence.md](references/semrush-evidence.md) | Semrush 国家库、报告、截图/导出字段与去重规范 |
| [references/build-and-release.md](references/build-and-release.md) | 功能、关键词、SEO、GitHub、Cloudflare 与上线验收 |
| [references/research-register.md](references/research-register.md) | 历史项目去重和案例台账规则 |
| [templates/candidate-report.md](templates/candidate-report.md) | 单个候选的证据式结论模板 |

## 使用

1. 在支持自定义 Skills 的环境中，将此仓库作为 `traffic-site-playbook` Skill 来源，或者将这些文件复制到相应的 Skill 目录；保持 `SKILL.md`、`references/` 和 `templates/` 的相对路径。
2. 开展“找流量站”“核查某个竞品”“购域名前可行性”“继续完善网站”“核对关键词部署”等任务时，首先遵守 [SKILL.md](SKILL.md) 的分阶段流程。
3. 研究完成后，用 [候选评估模板](templates/candidate-report.md) 留下可复核的证据，再决定 `GO`、`PENDING_NEW_ENTRANT_VALIDATION`、`PENDING_OTHER_EVIDENCE` 或 `NO_GO`。

仓库保存的是**方法与静态历史案例**，不是实时 Semrush 数据源。任何自然流量、排名、站龄和收录判断都需要注明国家、日期与来源，并重新核对新数据。

**注意：仅提交到 GitHub 并不意味着此 Skill 自动安装到所有 ChatGPT、Codex 或其他代理环境。**

## 范围与边界

优先：零固定成本、纯浏览器、本地计算、免费静态托管、低维护；研究目标市场以美国、欧洲、西语和葡语为主，不主动选择印度市场。不得仅根据头部老站流量或低 KD 就批准购域名；不得伪造新站 SEO 表现、GitHub 提交、Cloudflare 上线状态或 Google 收录。借鉴产品功能不等于复制对方的版权代码、文案或品牌设计。

版本：**v1.0 · 2026-11-20**
