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
