# Traffic Site Playbook · v1.1

专为**免费 Google SEO 流量工具站**设计的证据驱动型选题、后来者验证、建站与发布工作流程，以展示广告变现和极低固定成本为目标。

> **购域名前硬性门禁：** 头部老站有流量 ≠ 新站能竞争。必须寻找较晚进入的**同类工具网站**，核验上线时间、非品牌工具页自然流量、增长曲线与可复制的入场路径；若没有可信成功样本，默认 `PENDING_NEW_ENTRANT_VALIDATION`，**不建议买域名**。

## 结构

| 位置 | 用途 |
| --- | --- |
| [Skill 入口](.agents/skills/traffic-site-playbook/SKILL.md) | 可由 Codex 项目级技能发现的主文件 |
| [.agents/skills/traffic-site-playbook/references/](.agents/skills/traffic-site-playbook/references/) | 可行性门禁、Semrush 证据、建站验收、历史经验 |
| [.agents/skills/traffic-site-playbook/templates/](.agents/skills/traffic-site-playbook/templates/) | 竞品报告与上线验收模板 |
| [data/](data/) | 追加式候选、证据和决策台账（CSV） |
| [scripts/traffic_site.py](scripts/traffic_site.py) | CLI：去重、证据校验、购域名 GO 门禁 |
| [tests/](tests/) | 真实和合成案例回归测试 |
| [.github/workflows/validate.yml](.github/workflows/validate.yml) | GitHub Actions 自动校验 |

`SKILL.md` 根目录文件保留兼容旧路径；真正维护的只有 `.agents/skills/traffic-site-playbook/`，避免双版本漂移。

## 使用和命令

将本仓库检出到希望使用 Skill 的 Codex 项目根目录；Codex 可以从 `.agents/skills/traffic-site-playbook/` 发现此技能。它**不会因为 GitHub 私有仓库已建立就自动安装到所有聊天或其他项目**。在不同项目使用时，需复制或安装 Skill 文件夹，或配置对应工具的技能路径。

无需安装 pip 依赖，Python 3.10+ 即可。

```bash
python scripts/traffic_site.py validate
python scripts/traffic_site.py lookup taptempo.io
python scripts/traffic_site.py lookup https://www.tapbpmnow.com/some-page
python scripts/traffic_site.py decision tap-bpm
python -m unittest discover -s tests -v
```

新增候选时先 `lookup` 去重，然后追加 `data/candidates.csv`、`data/evidence.csv`、`data/decisions.csv`。旧数据保留原始日期和 `source_reference`，**不默认为当前流量**。详见 [字段规范](data/SCHEMA.md)。

## 数据与决策约束

- `0` 只用于有来源支持的 Semrush **估算零**，未知用空单元格；绝不虚构实时 Google 访问量。
- `success_grade=A` 必须附带独立后发者上线证据、目标国真实工具 URL、估算非品牌工具流量、工具页流量及增长证据；脚本只能检查这些**证据字段是否完整一致**，不能自动证明数据真实性。
- `GO` 要关联同一项目的 A 级后发者证据，并经过需求、SERP、实施、成本、差异化等门禁；无数据用 `PENDING`。
- 不将新出现的同类站与**成功的新站**混为一谈；记录零流量样本，但不凭不明站龄的失败候选推断所有新站必然失败。
- **代码完成 / GitHub CI / Cloudflare 部署 / Google 收录 / AdSense 实际展示** 分别验收；成功一项不表示全部完成。

数据是**历史案例样本**，不是完整的用户历史数据自动同步库。新增 Semrush 截图、CSV 或过去案例需逐条补录，验证结论不能超出证据。

版本：2026-11-20 · v1.1 · 私有项目仓库。
