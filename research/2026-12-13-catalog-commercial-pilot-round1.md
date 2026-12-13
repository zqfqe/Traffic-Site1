# 2026-12-13 公开目录商业研究试点第1轮（US）

本轮为实际人工研究，不是代码或 CI 验收。候选来自已完成的 Tiny Helpers 分类结果：[分类日志](https://github.com/chenmu2024/Traffic-Site-Playbook/actions/runs/49089603890)。读取 main 候选、决定、证据、类别覆盖记录，并核对 Portfolio 40 站。抽查目录原始条目，未重新运行全量 Portfolio 匹配。用时未知，不倒填。

## 历史复用与纠偏

- us-font-file-inspection：2026-12-06 font-inspection-positions-review-20261206 已 NO_GO，核心 KD56、低量且 CPC0，不能将 FontDrop 当新方向；撤回先前补查建议，不索取。
- svg-browser-tools：2026-11-20 已研究，最新决定 svg-browser-tools-semrush-2026-11-20 为 PENDING_NEW_ENTRANT_VALIDATION；既有 svgflow.net 美国估流弱，不能重复请求。新增目录来源 SVG Crop（svgcrop.com）为功能线索；不能以查看器需求代替裁剪任务需求。
- favicon-generator-us、us-halftone-dither-tools、us-local-target-size-video-compression、us-seamless-pattern-design、us-sprite-atlas-pack-workbench：历史记录命中，遵守已暂停或否决的结论，不重开。

## 第0A步任务推演与市场研究边界

SVG 实际文件查看、可视编辑与裁剪：典型输入 SVG 文件或标记，实时观察渲染并调整 viewBox；复杂场景包含描边、变换、文本和外部引用；输出 SVG 必须保留矢量几何并校验显示。AI 可直接改标记、执行文件脚本、生成即时界面；独立工具的可信优势是同一窗口即时预览、重复微调和本地操作（产品公开说明支持）。仅对于可视编辑工作流，前置 PASS 为研究者推演，未实测准确率、耗时或未来搜索替代，不等于最终 PASS；单次查看或简单转换不自动通过。安全需避免 SVG 外部资源、脚本与事件执行。实际功能资料：https://crushsvg.com/svg-viewer 、https://viewsvg.com/ 、https://svgshift.com/svg-viewer 、https://svgforge.dev/svg-tools 、https://norde.io/crop-svg/ 。成熟站 https://www.svgviewer.dev/ 已在历史台账，非全新项目。公开报告 https://www.semrush.com/website/svgviewer.dev/overview/ 可打开（2026-11 数据，12-11 更新），显示成熟站继续有非品牌查看器需求；仅供研究者本轮复核，不保存第三方提供商原始数据或构建新 SEO 数据集。新候选 viewsvg.com / svgshift.com / crushsvg.com / svgforge.dev 的公开报告不可访问，年龄、独立性、同词增长、KD、广告盈利及准确 URL SEO 未证实；维持原项目决定，不重复索取旧报告，不购域名。

CRX 本地文件查看：真实工具 https://robwu.nl/crxviewer/ 与 https://tool.gd/tools/crx-viewer ，支持本地扩展包文件查看；https://crxviewer.com/ 还提供下载，任务不可混同。典型任务检查本地包文件与 manifest；复杂任务浏览多个文件和权限；复用检查输出。AI 可解包分析，独立操作界面有潜在优势但实际效率和用户复访未证实；PENDING，先补任务证据，不查询 SEO 或请求用户报告。公开报告可达性不当作市场证据。仅保留观察，不创建正式项目。仅限用户有权检查的文件；不执行扩展代码，不提取凭据或绕过授权。

批量色彩对比矩阵：真实工具 https://contrast-grid.eightshapes.com/ ，用户批量检查前景/背景组合的 WCAG 对比。普通单对颜色可由 AI/公式直接完成；多色矩阵的连续操作优势和复用需求未实测，PENDING，暂不查市场、不请求报告。

## 结果

本轮复用 7 个历史项目；新候选为功能线索，未获得可验证的新商业机会；无已闭合检查，无正式推进项目，无用户报告请求，无 GO。继续转向其他未充分研究领域。首次五轮统计样本，不将采集量作为提速证据。
