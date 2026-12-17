# 真实经营反馈（私有输入）

从有权访问的 AdSense、GA4/Cloudflare Analytics、Search Console 的同月实际报告取数；没有授权或缺报告时标 UNKNOWN，不假造收益。
手工导出或复用现有 Portfolio 月报，不新增 API、付费服务、定时任务，也不回写私有原始数据到本仓库。

创建私有 CSV（建议放在仓库外或 ignored private-originals/）：
```csv
site_id,tool_family,country,month,launch_month,human_pageviews,ad_revenue_usd,cash_cost_usd,maintenance_hours,organic_clicks,source
```
每行唯一 site × tool_family × country × month，国家与工具族互斥，禁止同时填全球汇总行；按实际人类 PV 与相同范围广告收入，成本只填一次并注明分配方法。
month 和 launch_month 使用 YYYY-MM，source 指向实际报表，未知数值留空、0 只写真正观测零。

运行 `python scripts/operating_feedback.py /private/monthly.csv`。
输出按国家/工具族/月合并相同分母的加权 Page RPM、可配对现金净利、维护工时及覆盖率，以及第3/6个完整月的同国工具族自然点击样本。
不能将不同范围的数据拼成 RPM，不能将缺成本当0；单个样本不代表行业。用这些实际分组优先校准商业预测，观察站龄、季节性、广告审批、索引及真实增长差异；无数据保持情景假设。
结合 [ad-monetization](ad-monetization.md) 做下一批研究排序；绝不以自站数据替代新市场同词后来者和需求证据。
