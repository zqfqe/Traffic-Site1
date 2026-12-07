"""Prevent workflow docs from drifting back to newcomer-first discovery.

This checks documentation order only; it cannot verify market evidence or SEO claims.
"""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ResearchOrderV17Tests(unittest.TestCase):
    def assert_order(self, path, *markers):
        text = (ROOT / path).read_text(encoding="utf-8")
        previous = -1
        for marker in markers:
            position = text.find(marker)
            self.assertGreaterEqual(position, 0, f"{path}: missing {marker!r}")
            self.assertGreater(position, previous, f"{path}: order regressed at {marker!r}")
            previous = position

    def test_skill_head_first(self):
        self.assert_order(
            ".agents/skills/traffic-site-playbook/SKILL.md",
            "1. **寻找成熟流量站",
            "2. **验证成熟站的需求",
            "3. **成熟站方向的基础 SEO",
            "4. **技术、维护、广告",
            "5. **短名单门禁",
            "6. **寻找严格同方向后来者",
            "7. **先核实同关键词",
            "8. **验证后来者成功与失败",
            "9. **最终可超越路径",
            "10. **输出决策和购域名门槛",
        )

    def test_feasibility_gates_head_first(self):
        self.assert_order(
            ".agents/skills/traffic-site-playbook/references/feasibility-gates.md",
            "## 1. 先发现有实际自然流量的成熟工具站",
            "## 2. 验证成熟站的流量需求",
            "## 3. 成熟站方向的关键词/SERP 初筛",
            "## 4. 技术、低维护、广告和成本初筛",
            "## 5. 形成少量方向短名单",
            "## 6. 现在才寻找同任务后来者",
            "## 7. 严格同词匹配",
            "## 8. 验证后来者成功及弱增长对照",
            "## 9. 最终差异化",
            "## 10. GO / PENDING / NO_GO",
        )

    def test_semrush_head_first(self):
        self.assert_order(
            ".agents/skills/traffic-site-playbook/references/semrush-evidence.md",
            "### 阶段 A：成熟站的需求与基础可行性",
            "### 阶段 B：成熟站方向通过后，才研究较新同类站",
        )

    def test_candidate_report_head_first(self):
        self.assert_order(
            ".agents/skills/traffic-site-playbook/templates/candidate-report.md",
            "## 1. 成熟免费工具站",
            "## 2. 成熟站方向基础可行性",
            "## 3. 仅对初筛通过的方向",
            "## 4. 后来者严格同词匹配",
            "## 5. 后来者成功与弱增长对照",
            "## 6. 最终可超越路径",
            "## 7. 决策、域名建议",
        )

    def test_readme_head_first(self):
        self.assert_order(
            "README.md",
            "| 1 | 找成熟免费工具流量站",
            "| 2 | 需求与关键词 / URL",
            "| 3 | 基础可行性",
            "| 4 | 工程/广告/成本排雷",
            "| 5 | 形成短名单",
            "| 6 | 查同方向较新独立域名",
            "| 7 | 严格同关键词配对",
            "| 8 | 成功 / 失败对照",
            "| 9 | 差异化与最后的 SERP/成本复核",
            "| 10 | 决策与购域名",
        )

    def test_keyword_overlap_only_after_prefilter(self):
        self.assert_order(
            ".agents/skills/traffic-site-playbook/references/matched-follower-keyword-overlap.md",
            "## 调用时机：v1.7 后发者阶段",
            "## 定义与防误判",
            "## 强制门禁",
        )

    def test_follower_user_query_prefilter_v21(self):
        base = ".agents/skills/traffic-site-playbook/"
        for path in ("README.md", base + "SKILL.md",
                     base + "references/feasibility-gates.md",
                     base + "references/semrush-evidence.md",
                     base + "references/matched-follower-keyword-overlap.md",
                     base + "templates/candidate-report.md"):
            body = (ROOT / path).read_text(encoding="utf-8")
            self.assertIn("v2.1 用户 Semrush 请求门禁", body, path)
            self.assertIn("1–2个", body, path)
        skill = (ROOT / base / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("SERP-first", skill)
        self.assertIn("不得提前查后来者", skill)
        self.assertIn("无合格后来者", skill)
        self.assertNotIn("集中查看约4–6家的目标国家域名", skill)
        self.assert_order(base + "SKILL.md",
                          "## v2.1 后来者查询前置门禁",
                          "1. **寻找成熟流量站",
                          "6. **寻找严格同方向后来者")


if __name__ == "__main__":
    unittest.main()
