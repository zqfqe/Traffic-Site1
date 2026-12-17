# Evidence registry schema (v1.2)

**Four CSV tables are the audit log, not a live Semrush connector.** All observations need an evidence source and date; do not turn historical screenshots into up-to-date SEO data. The files are UTF-8. Python 3.10+ standard-library CLI validates them.

- `candidates.csv`: one `(project_id, normalized domain)` pair per investigated domain. Empty `domain` is allowed for a project whose domain is not purchased. `role` = `PROJECT / HEAD / FOLLOWER_CANDIDATE / HISTORICAL`. `status` = `RESEARCHED / HEAD_COMPETITOR / PENDING_NEW_ENTRANT_VALIDATION / PENDING_OTHER_EVIDENCE / NO_GO / BUILT / GO`; these are registry tags, **not necessarily a full project gate decision**. `first_seen` is first research snapshot date, **not the domain registration or site launch date**.
- `evidence.csv`: one dated record with `evidence_id`, project, domain, report and source reference; country code (`US`, `BR`, `ES`, `GB`, etc.). Metrics are third-party estimates. **Blank = unknown; `0` = measured estimated zero**. `tool_page_traffic_est` and `nonbrand_tool_traffic_est` are distinct metrics; don't infer from total domain traffic. `first_launch_date` and `launch_source` concern actual site/tool launch, not copyright year. `cohort_verified=yes` means credible launch-time evidence exists. `success_grade=A` is permitted only for a dated verified later entrant with positive nonbrand tool-page traffic and a specific growth timeline. These validations confirm data *presence/consistency*, not empirical truth.
- `decisions.csv`: dated, traceable project decisions. `GO` requires a same-project `follower_evidence_id` to an A-grade verified later entrant **and** affirmative demand, SERP, differentiated product, technical and cost gates. `PENDING_NEW_ENTRANT_VALIDATION` is the default if old incumbents have traffic but a successful entrant is not verified. Keep historic decisions as appended rows rather than silently overwriting; `decision_id` must be unique.

**Provenance**: `source_report` describes the Semrush report (Domain Overview, Organic Research Pages, etc.); `source_reference` can be a private file identifier or `user Semrush screenshot (date)` if public links do not exist. Never synthesize source URLs. If only a Domain Overview screenshot is known, don't populate brand/nonbrand page traffic or old domain launch claims. Preserve exact dates from screenshot annotations.

`lookup` normalizes scheme, `www.` prefix and path, but **does not collapse unrelated subdomains or cross-domain brand names**. It does not automatically fetch new Semrush data. Deduping the full history requires importing additional verified sources; current seed is intentionally partial.

## Add a new later-entrant A case

1. Append `candidates.csv` with role `FOLLOWER_CANDIDATE` and the same project ID.
2. Append `evidence.csv` with dated Semrush **non-brand tool-page** metrics plus corroborated launch date, source and trajectory; grade A only after independent verification.
3. Append a dated `decisions.csv` decision with five yes/no gates and linked evidence ID.
4. Run `python scripts/traffic_site.py validate`; follow with human re-review and attach evidence in your workspace. A schema pass must never be cited as proof of SEO success.


## 来源台账 `sources.csv`（V1.2）

`source_id | source_type | source_date | country | title | source_location | sha256 | verification_level | notes`

- `source_location` 使用 `library:<libfile_id>`、`conversation:<name>`、`chat:<description>` 或 `repo:<relative_path>`；本仓库中仅保存来源定位与哈希，**不包含用户截图二次上传**。
- `source_type`：`USER_SCREENSHOT`、`USER_SCREENSHOT_BUNDLE`、`USER_RESEARCH_DOCUMENT`、`USER_SEMRUSH_EXPORT`、`HISTORICAL_CHAT`、`REPO_RECORD`。
- `verification_level`：`ORIGINAL_AVAILABLE`（原件已定位且 SHA-256 有值）、`DERIVED_DOCUMENT`（研究整理文档）、`CHAT_SUMMARY_ONLY`（摘要，未经原始资料复核）、`BUNDLE_NOT_PER_ROW`（合集，尚未逐项对应）。
- `evidence.csv.source_reference` 对新证据应使用 `src:<source_id>`。校验程序确保 ID 存在；当 source 类型为摘要或未拆分合集，不允许其单独支撑 A 级后来者成功证据。
- `sha256` 可用于后续恢复原件并确认字节一致，但 CI 不会访问你的私有 ChatGPT 文件库；**不能因校验通过就声称原 Semrush 数据完全被复核**。
- `staging/` 为原始导出标准化后的临时工作区，已 `.gitignore`，避免误将未经审查数据推送或把潜在敏感信息放入仓库。
- 旧历史原始证据缺失时，保持指标空白，不得把全站自然流量推断为工具页非品牌流量，也不能用研究讨论日期冒充域名注册/上线日期。

## Historical original exports (v1.3, 2026-11-20)

`original-exports.csv` inventories **six actual Semrush Organic Research Positions raw text exports**, linked to `sources.csv` via `source_id` and cryptographic SHA-256. The **2,800 raw rows** cover Tap BPM (600), Piano Chord (1,600) and Convert Units (600). Raw originals are in the user's private ChatGPT Library and are **not committed to GitHub**. Each `source_location` starts with `library:libfile_...`. Source dates reflect the associated research plan's report snapshot; exact file-export timestamps are unknown.

The files are headerless tab-delimited exports, not the headered CSV accepted by `import_semrush.py`; they have 10, 11 or 12 columns. `traffic_column_index` is **zero based**; URL is the penultimate column. Run the dedicated audited parser instead of assigning guessed column names:

```bash
python scripts/audit_rank_exports.py --verify-metadata
python scripts/audit_rank_exports.py --project tap-bpm --source-dir /path/to/private-originals
python scripts/audit_rank_exports.py --project piano-chord --source-dir /path/to/private-originals
python scripts/audit_rank_exports.py --project convert-units --source-dir /path/to/private-originals
```

For reproduction, place **all six original files under their exact historical filenames** in your private local directory; `audit_rank_exports.py` checks each file hash against the catalog and refuses mismatches. It recalculates `domain + normalized keyword + ranking URL` winners using **maximum, not sum, of duplicate ranking rows**, and stores derived audit metadata under `data/audits/`. To avoid exporting raw keywords, audit JSON contains no rank-row text; it retains only counts, hashes and aggregate estimate samples.

CI **does not have the private originals**. `--verify-metadata` cross-checks that the committed manifests, evidence source IDs, SHA-256 hashes and prior audited totals are mutually consistent; it cannot re-read originals. The direct `--source-dir` mode performs the full source-byte verification.

Metrics must be interpreted with care: `rank_row_estimated_traffic_sample_total` is neither sitewide Semrush Domain Overview traffic nor Organic Research Pages traffic, nor actual Analytics or GSC visits. Never insert sample sums into `organic_traffic_est`, `tool_page_traffic_est` or `nonbrand_tool_traffic_est`. Without verified new-entrant age, tool-page search traffic and nonbrand growth, the mandatory later-entrant success gate remains unfulfilled.

A specific historical difference: Convert Units original **600 row-level estimates sum to 13,013 before deduplication** in the research plan; this audit's maximum-per-key deduplication totals **12,949**. The values have different accounting methods, not conflicting site traffic figures. Piano Chord's 1,600 original rows contain 1,142 different keyword texts, while 1,186 is the number of deduplicated keyword+URL rows (different concept).

## 现行匹配、抗 AI 与决策证据

执行规则与数值配置见 [SKILL](../.agents/skills/traffic-site-playbook/SKILL.md) 和 [policy](../.agents/skills/traffic-site-playbook/policy.json)。结构化验证输入见 [verification-spec](../.agents/skills/traffic-site-playbook/references/verification-spec.md)。历史报告可复用；新 A/GO 不得仅凭有文字标记、字段完整或旧审计通过而入库，程序重新计算比例及盈利等门禁。外部证据真实性仍由研究者逐项核查。

## v2.1 历史台账规范化（2026-12-07）

- `ZZ` 是保留的非国家范围标记（全球或未知），具体原始范围必须写入 notes；不能用于目标国 SERP、同国重合率或 A 级成功。不得据此虚构国家库。
- `PUBLIC_WEB` 仅允许明确的 HTTP(S) 公共来源 URL，且 `verification_level=PUBLIC_REFERENCE`；只代表已记录可查来源，不保证其内容、排名或流量已独立核验，不能作为 A 级主要证据。用户原件仍须按原有 SHA-256 规则管理。
- 历史迁移：标准化 ID 并同步关联引用；保留原始 partial launch date 在 launch_source，不推断具体日；无哈希的原件标签降为 DERIVED_DOCUMENT；补齐证据对应候选链接不代表新研究。原始记录可从 Git 历史恢复。无流量值、成功等级或 GO 决策因迁移而提升。

## 分类及轮换辅助台账（v2.3，2026-12-09）

`categories.csv` 与 `category-progress.csv` 是调度辅助表，不是第五/第六张SEO证据表，不改变原四表字段或GO门禁。前者记录稳定 category_id、领域、名称、研究优先级、广告路线提示、任务示例、风险及领域级100站建议分布；目标数量按领域去重求和。后者每类别一行，project_ids 为分号分隔的独立 PROJECT ID，禁止跨主要类别重复；统计最新决策（同日期最后追加行）或无决策时的PROJECT状态。四个状态计数和等于 project_count；last_registry_date 为登记/决策最新日期而非流量时间。rotation_rounds 仅统计v2.3启用后实际批次，以last_round_id去重；历史轮次数未知。详见 [轮换规则](../.agents/skills/traffic-site-playbook/references/category-rotation.md)。分类及进度不得用于推断真实流量、后来者成功或GO。

## Record identifier compatibility (2026-12-12)

Project IDs retain lowercase letter-led slugs. Evidence, source and decision identifiers are opaque unique record keys; they may start with a digit and contain dot-separated domain segments, preserving historical references. `HEAD_CANDIDATE` in candidates denotes an unverified mature-site lead, not `HEAD` demand evidence or a successful entrant. Evidence roles and A-grade/GO requirements remain unchanged. `USER_SCREENSHOT` covers Semrush screenshots; a non-follower ungraded record uses `NA`.


## 原始报告复用与暂存防覆盖

吸收 OpenSEO 的研究上下文复用思路，但保留 sources.csv 唯一来源台账。import_semrush.py 默认从现有 sources.csv 按 SHA-256 查找完全相同的原始文件，输出所有匹配的 source_id、原国别、日期及核验级别；不同国别/日期仍列为匹配字节线索而非同范围证据。缺台账为 NOT_AVAILABLE。先核查报告类型、精确 URL、范围及日期再复用，不能把文件身份当作新市场验证或 GO。暂存文件名增加完整 SHA-256，防止同域同国同日同报告类型的不同导出互相覆盖。仍只暂存，不自动写入可信台账，不增加数据库、定时任务或额外门禁。

## v3.0 增量核验
四表字段保持不变。新 A / GO 的结构化记录见 [verification-spec](../.agents/skills/traffic-site-playbook/references/verification-spec.md)；
候选观察队列 data/discovery/observations.json 只接受真实授权来源导入（初始空数组，不是零流量结论）。
历史记录不回填或改写；经营反馈使用私有本地 CSV，不自动写入研究台账。
