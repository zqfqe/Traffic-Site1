# Traffic Site Playbook · v1.2

专为**免费 Google SEO 流量工具站**设计的证据驱动型选题、后来者验证、建站与发布工作流程，以展示广告变现和极低固定成本为目标。

> **购域名前硬性门禁：** 头部老站有流量 ≠ 新站能竞争。必须寻找较晚进入的**同类工具网站**，核验上线时间、非品牌工具页自然流量、增长曲线与可复制的入场路径；若没有可信成功样本，默认 `PENDING_NEW_ENTRANT_VALIDATION`，**不建议买域名**。

## 结构

| 位置 | 用途 |
| --- | --- |
| [Skill 入口](.agents/skills/traffic-site-playbook/SKILL.md) | 可由 Codex 项目级技能发现的主文件 |
| [.agents/skills/traffic-site-playbook/references/](.agents/skills/traffic-site-playbook/references/) | 可行性门禁、Semrush 证据、建站验收、历史经验 |
| [.agents/skills/traffic-site-playbook/templates/](.agents/skills/traffic-site-playbook/templates/) | 竞品报告与上线验收模板 |
| [data/](data/) | 候选、证据、决策和来源台账（4 张 CSV）；可追溯但不是实时数据 |
| [scripts/traffic_site.py](scripts/traffic_site.py) | CLI：去重、证据校验、购域名 GO 门禁、数据过期提醒 |
| [scripts/import_semrush.py](scripts/import_semrush.py) | 将 Semrush CSV/TSV 转为**待审查**数据，不自动写入可信证据 |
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
python scripts/traffic_site.py freshness --as-of 2026-11-20 --max-age-days 90
python scripts/import_semrush.py exports/semrush-us.csv --report positions --domain example.com --country US --date 2026-11-20
python -m unittest discover -s tests -v
```

新增候选时先 `lookup` 去重，并在来源台账 `data/sources.csv` 记录原件定位；再追加 `data/candidates.csv`、`data/evidence.csv`、`data/decisions.csv`。旧数据保留原始日期和 `source_reference`，**不默认为当前流量**。详见 [字段规范](data/SCHEMA.md)。

## 数据与决策约束

- `0` 只用于有来源支持的 Semrush **估算零**，未知用空单元格；绝不虚构实时 Google 访问量。
- `success_grade=A` 必须附带独立后发者上线证据、目标国真实工具 URL、估算非品牌工具流量、工具页流量及增长证据；脚本只能检查这些**证据字段是否完整一致**，不能自动证明数据真实性。
- `GO` 要关联同一项目的 A 级后发者证据，并经过需求、SERP、实施、成本、差异化等门禁；无数据用 `PENDING`。
- 不将新出现的同类站与**成功的新站**混为一谈；记录零流量样本，但不凭不明站龄的失败候选推断所有新站必然失败。
- **代码完成 / GitHub CI / Cloudflare 部署 / Google 收录 / AdSense 实际展示** 分别验收；成功一项不表示全部完成。

## V1.2 历史研究和来源追溯

- 2026-11-20 基础导入：**67 条候选记录、26 条证据记录、15 条来源记录**；不是把所有过去聊天自动变成真实可核的数据。旧记录与相邻 SaaS 方向不能作为广告工具站 SEO 成功证据。
- Tap BPM 8 张 Semrush 原始截图已逐个对应域名；`data/sources.csv` 记录其 **Library 文件标识、SHA-256、观察日期和证据级别**。截图原件仍保存在私有文件库，**未将图片二次上传到 GitHub**，减少版权与隐私风险。
- 其他来源分层：`DERIVED_DOCUMENT` 是历史分析文档，`CHAT_SUMMARY_ONLY` 是聊天摘要。此两类不应被当作独立 A 级新站成功证据。`src:<source_id>` 关联 `data/evidence.csv` 与来源台账；保留旧来源备注以避免虚构文件路径。
- 新导出文件使用 `import_semrush.py`：仅在 `staging/semrush/` 生成标准化 CSV、来源哈希、重复记录统计及异常标记。**导入不修改证据台账、不会自动升为 GO**，必须人工复核 Semrush 国家库、来源、页级非品牌流量、上线时间后才转入主库。
- `freshness` 用于识别超过指定时效的证据，属于复核提醒；不会偷偷覆盖旧数据。来源文件 SHA 只能确认内容一致，**不能证明 Semrush 估算准确**。

数据是**历史案例样本**，不是完整的用户历史数据自动同步库。新增 Semrush 截图、CSV 或过去案例需逐条补录，验证结论不能超出证据。


版本：2026-11-20 · v1.2 · 私有项目仓库。
