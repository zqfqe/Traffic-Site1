# Traffic Site Playbook · v3.0

面向免费 Google SEO 工具站的商业机会发现、同任务后来者验证和低维护建站交接体系。
研究 GO 不是购域名许可；工程验收须另行通过。

## 快速开始

- **唯一现行流程**：[SKILL.md](.agents/skills/traffic-site-playbook/SKILL.md)
- **唯一结构化参数**：[policy.json](.agents/skills/traffic-site-playbook/policy.json)
- [变更记录](CHANGELOG.md)；旧规则可在历史提交查阅，仅供研究追溯，不再执行。
- [数据字段](data/SCHEMA.md)；[结构化门禁](.agents/skills/traffic-site-playbook/references/verification-spec.md)。

Python 3.10+，仅标准库。无需付费 API、后端或数据库。

```bash
python scripts/research_round.py --country US --profile mature-first
python scripts/discovery.py seeds --country US --profile mature-first
python scripts/discovery.py queue --country US --profile mature-first
python scripts/discovery.py preflight "pitch detector" --country US
python scripts/traffic_site.py validate
python -m unittest discover -s tests -v
```

默认队列从已有可信日期/国家的成熟站证据及获授权的竞品报告形成；仅是发现线索。商业优先专项使用 `--profile commercial`，不混入高流量专项。没有新报告不伪造流量或扩大用户查询。
详情见 [发现方法](.agents/skills/traffic-site-playbook/references/discovery-engine.md)、[每轮执行](.agents/skills/traffic-site-playbook/references/research-round.md)。

## 四个模块

| 模块 | 入口 |
|---|---|
| 成熟站发现 | discovery.py、research_round.py |
| 机会与商业分析 | opportunity_scan.py、[广告收益](.agents/skills/traffic-site-playbook/references/ad-monetization.md) |
| 后来者与研究决策 | verification.py、traffic_site.py、[证据模板](.agents/skills/traffic-site-playbook/templates/candidate-report.md) |
| 经营反馈 | operating_feedback.py、[使用说明](.agents/skills/traffic-site-playbook/references/operating-feedback.md) |

## 维护

四张研究 CSV 全量保留；新结构化核验与观察队列独立存储。历史决策不是当前流量或实时可访问性证明。
用户原始报告保留私有原件位置和 SHA-256；可用 import_semrush.py、audit_rank_exports.py 离线复算。
经营数据通过私有本地文件导入，只输出有覆盖率和维度的汇总；未知不造数。
正常研究数据更新不触发 CI，规则/代码/测试变更及每月校验保持原有低消耗策略。
