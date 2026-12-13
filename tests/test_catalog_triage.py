import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
import catalog_triage as c

def row(name, domain, desc):
    cat, signal = c.classify(name, desc, [])
    return {"domain": domain, "name": name, "url": "https://"+domain+"/", "category": cat, "signal": signal}

class CatalogTriageTest(unittest.TestCase):
    def test_classification(self):
        self.assertEqual(c.classify("Gamepad tester", "", [])[0], "hardware_realtime")
        self.assertEqual(c.classify("PDF compressor", "", [])[0], "local_file_workflow")
        self.assertEqual(c.classify("Flowchart maker", "", [])[0], "visual_editor")
        self.assertEqual(c.classify("Regex tester", "", [])[0], "professional_diagnostic")
        self.assertEqual(c.classify("UUID generator", "", [])[0], "simple_transform")
    def test_reference_and_platform_noise(self):
        self.assertEqual(c.classify("CSS Grid Cheat Sheet", "Layout CSS editor examples", ["CSS"])[0], "reference_content")
        self.assertEqual(c.classify("SEO Cheat Sheet", "Check website", ["File converter"])[0], "reference_content")
        self.assertEqual(c.classify("Unclear brand", "", ["SVG"])[0], "unclassified")
        result=c.triage([row("PDF compressor","adobe.com","")],{},[],[])[0]
        self.assertEqual(result["state"],"PLATFORM_REFERENCE_REVIEW")
        self.assertIsNone(result["decision"])

    def test_history_and_no_auto_decision(self):
        rows=[row("Gamepad tester","old.example",""),row("PDF compressor","new.example",""),
              row("UUID generator","simple.example",""),row("Reference guide","info.example",""),
              row("Flowchart maker","other.example","")]
        candidates=[dict(project_id="us-flowchart-maker",domain="older.example",notes="Flowchart maker",status="NO_GO")]
        results=c.triage(rows,{"old.example":[{"project_id":"old"}]},candidates,[])
        state={r["domain"]:r["state"] for r in results}
        self.assertEqual(state["old.example"],"HISTORY_DOMAIN_REUSE")
        self.assertEqual(state["new.example"],"PRIORITY_TASK_REVIEW")
        self.assertEqual(state["other.example"],"POSSIBLE_TASK_OVERLAP")
        self.assertEqual(state["simple.example"],"LOW_PRIORITY_TASK_REVIEW")
        self.assertTrue(all(r["ai_preflight"]=="NOT_ASSESSED" and r["decision"] is None and r["traffic"] is None for r in results))
        self.assertEqual(c.summarize(results)["verified_go"],0)
    def test_multiple_tasks_per_domain(self):
        rows=[row("Flowchart maker","multi.example",""),row("PDF compressor","multi.example","")]
        candidates=[dict(project_id="us-flowchart-maker",domain="older.example",notes="Flowchart maker",status="NO_GO")]
        result=c.triage(rows,{},candidates,[])[0]
        self.assertEqual(len(result["tools"]),2)
        self.assertEqual(result["state"],"PRIORITY_TASK_REVIEW")
        self.assertEqual(result["primary"]["name"],"PDF compressor")

if __name__=="__main__":
    unittest.main()
