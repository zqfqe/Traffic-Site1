import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from discovery import topic_preflight
from research_round import round_plan


class ResearchRoundTest(unittest.TestCase):
    def setUp(self):
        self.project = "us-stick-drift-tests"
        self.site = "https://checker.example/"
        self.decision = {
            "decision_id": "current", "project_id": self.project, "decision_date": "2026-12-10",
            "status": "PENDING_OTHER_EVIDENCE", "demand_verified": "yes", "serp_verified": "yes",
        }
        self.project_row = {
            "project_id": self.project, "target_country": "US", "status": "RESEARCHED",
            "domain": "checker.example",
        }
        self.page = {
            "project_id": self.project, "role": "HEAD", "country": "US", "domain": "checker.example",
            "tool_page_url": self.site, "tool_page_traffic_est": "1200", "organic_traffic_est": "",
            "observed_date": "2026-12-10", "source_report": "Organic Research Pages",
            "source_reference": "src:page",
        }
        self.check = {
            "project_id": self.project, "decision_id": "current", "country": "US", "url": self.site,
            "report": "Positions", "created_on": "2026-12-10", "review_until": "2026-12-17",
        }

    def plan(self, evidence, decisions=None):
        return round_plan(decisions or [self.decision], [self.project_row], evidence,
                          [], [self.check], "US", "2026-12-10")

    def test_scope_and_reports(self):
        preview = dict(self.page, source_report="Organic Positions public preview")
        global_page = dict(self.page, country="ZZ", tool_page_url="https://other.example/")
        serp = dict(self.page, source_report="Keyword Overview SERP Analysis", tool_page_url="https://serp.example/")
        result = self.plan([self.page, preview, global_page, serp])
        self.assertEqual(result["recent_projects"]["demand_and_serp_checked"], 1)
        self.assertEqual([p["tool_page_url"] for p in result["page_seeds"]], [self.site])
        self.assertEqual(result["next_checks"], [self.check])
        received = self.plan([dict(self.page, source_report="US Organic Research Positions")])
        self.assertEqual(received["next_checks"], [])
        self.assertEqual(received["skipped_checks"][0]["reason"], "matching_report_in_registry_review_it_first")

    def test_reroute_after_decision_change(self):
        result = self.plan([], [self.decision, dict(self.decision, decision_id="closed", status="NO_GO")])
        self.assertEqual(result["recent_projects"]["distinct"], 1)
        self.assertEqual(result["recent_projects"]["decision_counts"], {"NO_GO": 1})
        self.assertEqual(result["next_checks"], [])

    def test_variant_and_existing_site_detection(self):
        portfolio = [{"id": "w001", "name": "Gamepad Stick Drift Test", "url": self.site}]
        result, = topic_preflight([self.project_row], [self.decision],
                                  ["tests for drift stick"], portfolio=portfolio)
        self.assertEqual(result["items"][0]["project_id"], self.project)
        self.assertEqual(result["portfolio_matches"][0]["site_id"], "w001")
