# v3.0 结构化验证合同

`data/verification.json` 为 {"records": []}；只追加真实核查，目录历史/未知不填写假记录。旧 CSV 保持原有字段与决定，现行新 A / GO 必须有相关证明。CLI 校验数字、引用和范围，外部来源真实性、意图、独立性等仍需人审。

一个 record 关联 decision_id/project_id/country/language（与 PROJECT 行一致）。字段：

- stages: 按 policy.workflow 顺序的 {id, at, status, reason, source_ids}，at 为带时区的 ISO 时间，记录实际审核时间，不能倒填；旧原件可作为明确复用证据。阶段状态 PASS 且来源注册。
- ai_precheck、same_task、independence、cohort_comparable、ai_final、serp_entry、technical、maintenance、ad_compliance、differentiation：{status:"PASS",reason,source_ids}，只记录真实审查；ai_final 另填 task_risk/search_risk/agent_risk（LOW/MEDIUM/HIGH）及 independent_value。
- head/follower/weak：{evidence_id,country,language,url,date,complete,source_ids,rows}。complete 表示已审查同 URL 的完整有效样本、非品牌过滤和头部覆盖足够。rows: [{keyword,url,rank,rank_traffic,nonbrand_tool:true}]。只普通自然排名；排除品牌、无关意图和重复特征行。原件登记 ORIGINAL_AVAILABLE；不上传私有原始报告，仅必要核查样本。
- HEAD、成功、弱增长各自 evidence_id 均须连接同项目、国别、实际工具 URL 的 Pages+Positions 合并审计证据；原始 Pages、Positions 来源独立登记，合并审计可交叉引用，不将样本冒充页级估算。成功/弱候选必须为独立域名；HEAD 与候选实际首发日期及来源写入台账（不是注册时间）。
- follower/weak 另填 launch_source_ids 与 growth: [{date,country,url,nonbrand_tool_traffic,source_ids}]；当前值与 evidence 非品牌页流量一致。按 policy 的观察窗口核对可用历史，不虚构上市前月份。弱增长对照须同词且在可比较周期，cohort_comparable 理由记录观察期、站龄及差异。若结果不可信保持 PENDING。
- serp: {country,language,date,keyword,url,rank,source_ids}，真实共同词及后来者自然排名，源须为实际目标国报告。
- economics: {country,assumptions,source_ids,one_time_cost_usd,monthly_maintenance_hours,target_net_usd,scenarios}；scenarios 下 conservative/base/optimistic 各包含 human_search_pv、other_human_pv、page_rpm_usd、monthly_cash_cost_usd。用同口径可达人类 PV 预测，依据写清；低目标例外填 owner_exception 引用用户授权。非英语高价值专项 representative_keywords 填实际词、currency:"USD"、cpc、kd；例外 owner_nonenglish_exception 必须真实批准。压力由政策参数计算，不手填结果。
- 拟向用户请求后来者报告的 request: {url,report,scope,keyword,rank,serp_date,organic_signal,positive_signal,launch_clue,independence_reason,reuse_checked,information_gain,reason,source_ids}，先完成至 serp_follower 的阶段及 head 实际原件；rank 来自真实前十，organic_signal 为正面同国自然流量信号（不是猜测），scope 必须与 active-checks 一致。程序只给资格，不自动发送请求。

source_ids 是 sources.csv 中真实 source_id（不加 src:）；强证据需对应目标国的 ORIGINAL_AVAILABLE，launch/判断证据可用可核实其他来源。未知、冲突、截断不足时不填 PASS。
同词算法按配置对后来者精确 URL 有效非品牌词去重（重复保留最大估算），Top 样本词数比例 + 全部排名样本共同词估流比例均须达标；弱对照也同口径。
运行 `python scripts/traffic_site.py validate`；新 A 必须过匹配和增长证明，新 GO 还须同一结构化证明及商业最终步骤。历史标记规则继续生效；不得为绕过校验倒填旧日期。
