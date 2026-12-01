"""Regression checks for dual-route documentation; not SEO or revenue verification."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents/skills/traffic-site-playbook"

class AdMonetizationTests(unittest.TestCase):
    def test_dual_route_is_referenced_in_workflow(self):
        for path in [ROOT / "README.md", SKILL / "SKILL.md",
                     SKILL / "references/feasibility-gates.md",
                     SKILL / "references/semrush-evidence.md",
                     SKILL / "templates/candidate-report.md",
                     SKILL / "references/ai-resilience.md"]:
            with self.subTest(path=path):
                self.assertIn("ad-monetization.md", path.read_text(encoding="utf-8"))

    def test_reference_preserves_evidence_and_income_distinction(self):
        body = (SKILL / "references/ad-monetization.md").read_text(encoding="utf-8")
        for marker in ["A：高流量型", "B：高商业价值型", "不是硬门槛",
                       "Page RPM", "Traffic Cost", "月净利润", "双70%", "A 级", "抗 AI PASS"]:
            self.assertIn(marker, body)

    def test_report_collects_cpc_rpm_and_profit(self):
        body = (SKILL / "templates/candidate-report.md").read_text(encoding="utf-8")
        for marker in ["筛选路线", "CPC USD", "Page RPM USD", "月净利润 USD"]:
            self.assertIn(marker, body)

if __name__ == "__main__":
    unittest.main()
