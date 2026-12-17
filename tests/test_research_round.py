import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from discovery import topic_preflight
from research_round import round_plan, round_summary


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
        self.assertEqual(result["next_checks"], [])
        self.assertIn("missing structured request proof",result["skipped_checks"][0]["reason"])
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

    def test_pending_request_survives_new_decision_and_expiry(self):
        requested = dict(self.check, check_id="checker-us-root", status="requested",
                         status_on="2026-12-10", status_source="request in research record")
        replacement = dict(self.decision, decision_id="new-review")
        result = round_plan([replacement], [self.project_row], [], [], [requested],
                            "US", "2026-12-18")
        self.assertEqual(result["next_checks"], [])
        self.assertEqual(result["awaiting_reports"], [requested])
        received = dict(requested, status="received", status_on="2026-12-18", status_source="user export")
        result = round_plan([replacement], [self.project_row], [], [], [received], "US", "2026-12-18")
        self.assertEqual(result["awaiting_reports"], [])
        self.assertEqual(result["reports_to_review"], [received])

    def test_matching_registry_report_makes_waiting_request_reviewable(self):
        requested = dict(self.check, status="requested", status_on="2026-12-10", status_source="request")
        positions = dict(self.page, source_report="Organic Research Positions")
        result = round_plan([self.decision], [self.project_row], [positions], [],
                            [requested], "US", "2026-12-10")
        self.assertEqual(result["awaiting_reports"], [])
        self.assertEqual(result["reports_to_review"][0]["registry_source"], "src:page")

    def test_only_latest_five_market_rounds_and_known_time_count(self):
        rows = [
            {"round_id": f"r{i}", "country": "US", "finished_at": f"2026-12-0{i}T10:00:00+08:00",
             "elapsed_seconds": 120 if i % 2 == 0 else None, "manual_report_requests": 1,
             "reused_projects": ["repeat"], "closed_checks": [f"c{i}"],
             "progressed_projects": ["advance"], "source": "research log"}
            for i in range(1, 7)
        ]
        rows.append(dict(rows[-1], round_id="other-market", country="GB"))
        result = round_summary(rows, "US", "2026-12-10")
        self.assertEqual(result["round_ids"], ["r6", "r5", "r4", "r3", "r2"])
        self.assertEqual(result["reused_projects"], 1)
        self.assertEqual(result["closed_checks"], 5)
        self.assertEqual(result["progressed_projects"], 1)
        self.assertEqual(result["timed_rounds"], 3)
        self.assertEqual(result["seconds_per_progressed_project"], 360)
        self.assertEqual(result["manual_report_requests"], 5)
        self.assertIsNone(round_summary([], "US", "2026-12-10")["seconds_per_progressed_project"])

    def test_evidence_review_queue_is_not_a_report_request(self):
        d = dict(self.decision, next_action="Defer; do not request another report", rationale="Existing evidence")
        result = round_plan([d], [self.project_row], [self.page], [], [], "US", "2026-12-10")
        self.assertEqual(result["registry_baseline"]["distinct_decided_projects"], 1)
        self.assertEqual(result["evidence_worklist"]["total_demand_and_serp_checked_pending"], 1)
        item = result["evidence_worklist"]["review_only"][0]
        self.assertEqual(item["existing_next_action"], d["next_action"])
        self.assertEqual(item["recent_evidence"][0]["source_reference"], "src:page")
        self.assertEqual(result["next_checks"], [])
        self.assertEqual(result["discovery_queue"], [])
        closed = round_plan([dict(d, status="NO_GO")], [self.project_row], [self.page], [], [], "US", "2026-12-10")
        self.assertEqual(closed["evidence_worklist"]["review_only"], [])
