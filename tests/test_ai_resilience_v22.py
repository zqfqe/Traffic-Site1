"""Documentation regression checks, not empirical AI/SEO verification."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents/skills/traffic-site-playbook"


class AIResilienceV22Tests(unittest.TestCase):
    def test_workflow_references_pressure_test(self):
        for path in (ROOT / "README.md", SKILL / "SKILL.md",
                     SKILL / "references/feasibility-gates.md",
                     SKILL / "templates/candidate-report.md",
                     SKILL / "references/ad-monetization.md"):
            with self.subTest(path=path):
                body = path.read_text(encoding="utf-8")
                self.assertIn("ai-resilience.md", body)
                self.assertIn("压力情景", body)
                self.assertIn("生存余量", body)

    def test_independent_risks_and_evidence(self):
        body = (SKILL / "references/ai-resilience.md").read_text(encoding="utf-8")
        for marker in ("任务替代", "搜索入口流失", "Agent 绕过人类页面访问",
                       "UNKNOWN", "覆盖率", "双70%", "A 级", "AI_RESILIENCE=PASS",
                       "PENDING_OTHER_EVIDENCE", "NO_GO", "B × (1 − s) × (1 − a) + D"):
            self.assertIn(marker, body)
        import re
        section = body.split("## 抗 AI 专项评分", 1)[1].split("## 第 9 步", 1)[0]
        self.assertEqual(sum(map(int, re.findall(r"\| (\d+) \|", section))), 100)

    def test_pressure_example_arithmetic(self):
        for s, a, expected in ((0, 0, 490), (.25, .10, 327.5), (.50, .30, 165)):
            self.assertAlmostEqual(100000 * (1-s) * (1-a) * 5 / 1000 - 10, expected)
        self.assertEqual((300 + 10) * 1000 / 5, 62000)


if __name__ == "__main__":
    unittest.main()
