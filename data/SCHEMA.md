# Evidence registry schema (v1.1)

**Three CSV tables are the audit log, not a live Semrush connector.** All observations need an evidence source and date; do not turn historical screenshots into up-to-date SEO data. The files are UTF-8. Python 3.10+ standard-library CLI validates them.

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
