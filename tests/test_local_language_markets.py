"""Documentation regression; does not verify live keyword metrics."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents/skills/traffic-site-playbook"

class LocalLanguageMarketsTests(unittest.TestCase):
    def test_integrated_references(self):
        for path in [ROOT / "README.md", SKILL / "SKILL.md",
                     SKILL / "references/ad-monetization.md",
                     SKILL / "references/feasibility-gates.md",
                     SKILL / "references/semrush-evidence.md",
                     SKILL / "templates/candidate-report.md"]:
            with self.subTest(path=path):
                self.assertIn("local-language-markets.md", path.read_text(encoding="utf-8"))

    def test_market_evidence_and_gates(self):
        body = (SKILL / "references/local-language-markets.md").read_text(encoding="utf-8")
        for marker in ["DISCOVERY_LEAD", "UNKNOWN", "US CPC", "双70%",
                       "A 级", "CPC ≠ Page RPM", "hreflang", "CMP", "低维护"]:
            self.assertIn(marker, body)

    def test_candidate_template_requires_cross_market_comparison(self):
        body = (SKILL / "templates/candidate-report.md").read_text(encoding="utf-8")
        for marker in ["当地实际排名词", "US Volume/KD/CPC USD", "CPC比值 / KD差", "PASS / FAIL / UNKNOWN"]:
            self.assertIn(marker, body)

if __name__ == "__main__":
    unittest.main()
