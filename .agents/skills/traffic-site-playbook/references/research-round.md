# 研究轮次与报告状态

阶段及轮次预算依 SKILL.md / policy.json。执行 `python scripts/research_round.py --country US --profile mature-first`，用户指定市场优先。先复用已有报告；review_only 是待人工判读清单，不是请求资格。

## 跨会话报告状态

在 `data/discovery/active-checks.json` 用 `check_id` 追踪同一个市场、精确 URL、报告类型和范围。实际向用户发出请求后记为 `requested`，收到附件或可访问的授权报告后记为 `received`，完成审计并归档后记为 `completed`。待自主取得或尚未请求的报告用 `ready`。后三种状态填实际北京时间日期 `status_on` 和可核对的 `status_source`，保留原范围。续写时先读 main，使用当前文件版本增量保存。

`awaiting_reports` 中的请求即使过了原复核期也继续等待；新结论或过期不会让它自动回到索取队列。同项目相同范围的请求应更新原条目。若确有不同范围或更晚报告周期的决定性需要，新增条目前先记录新增信息价值。台账中出现同国、同 URL、同报告类型的记录时先送 `reports_to_review`，人工核对完整范围。审计前不重复索取。研究仍可沿其他种子推进。

## 用五轮实际研究度量提速

每次完成实际研究后，给 `data/discovery/round-history.json` 增量写入一条记录。可用 `python scripts/research_round.py --country US --record-round /private/round.json` 本地追加，随后保存到仓库。相同 ID 和内容可安全重复导入。给每条记录填写以下字段：

| 字段 | 记录口径 |
|---|---|
| `round_id`、`country`、`finished_at`、`source` | 唯一轮次、目标国、带 +08:00 的结束时间、可核对的研究记录 |
| `elapsed_seconds` | 从开始去重到归档判断的实际用时。无法测量填 null |
| `reused_projects` | 真正复用旧证据或避免重查的项目 ID 列表 |
| `closed_checks` | 已补证且完成审计的检查 ID 列表 |
| `progressed_projects` | 经实证进入下一关的项目 ID 列表 |
| `manual_report_requests` | 本轮实际向用户提出的报告请求数，确实没有填 0，无记录填 null |

`research_performance` 按同一市场最近最多 5 个实际轮次聚合，跨轮同一项目或检查只计一次。平均推进用时使用已计时轮次的总耗时除以这些轮次中推进的独立项目数。展示样本与覆盖情况，五轮前不下提速结论。运行脚本、改规则或做回归测试都不计为研究轮次。


新版轮次必须有正数实测耗时；历史 null 保留。新增可选明细：verified_mature_domains、verified_keyword_clusters、qualified_followers、effective_request_checks、go_projects、screened_follower_domains，均为唯一实体ID列表、具备可复核研究记录；不得把脚本运行算作研究。
待办分为有需求和 SERP 的证据缺口、基础证据不足、明确暂缓或已关闭；先审收到的真实报告；不自动重新请求。
