import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import discovery as d

class DiscoveryTest(unittest.TestCase):
    def test_import_and_queue(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            src=p/"competitors.csv"
            store=p/"obs.json"
            src.write_text("Domain,Organic Traffic,Common Keywords\nwww.alpha.example,5K,22\nalpha.example,5K,22\nbeta.example,0,1\ngamma.example,,3\nseed.example,100,2\n",encoding="utf-8")
            self.assertEqual(d.ingest(store,src,"competitors","seed.example","US","2026-12-09")["added"],3)
            self.assertEqual(d.ingest(store,src,"competitors","seed.example","US","2026-12-09")["added"],0)
            rows=d.queue(d.load(store),{},"US","2026-12-09",profile="commercial")
            states={r["domain"]:r["state"] for r in rows}
            self.assertEqual(states,{"alpha.example":"MATURE_LEAD_REVIEW","beta.example":"LOW_ESTIMATE_REVIEW","gamma.example":"TRAFFIC_UNKNOWN"})
            self.assertEqual(d.queue(d.load(store),{},"GB","2026-12-09"),[])
            self.assertEqual(d.queue(d.load(store),{},"US","2027-06-09")[0]["state"],"TRAFFIC_UNKNOWN")
            known={"alpha.example":[{"status":"NO_GO","project_id":"old"}]}
            self.assertEqual(d.queue(d.load(store),known,"US","2026-12-09",profile="commercial")[0]["state"],"HISTORY_REUSE")
            self.assertEqual(next(r for r in d.queue(d.load(store),{},"US","2026-12-09") if r["domain"]=="alpha.example")["state"],"LOW_ESTIMATE_REVIEW")
            src.write_text("Domain,Organic Traffic\nalpha.example,7K\n",encoding="utf-8")
            d.ingest(store,src,"competitors","other.example","US","2026-12-09")
            self.assertEqual(d.queue(d.load(store),{},"US","2026-12-09")[0]["state"],"CONFLICT_REVIEW")

    def test_seeds_reuse_and_scope(self):
        base=dict(role="HEAD",country="US",domain="head.example",organic_traffic_est="5000",observed_date="2026-12-01",source_reference="src:example",project_id="example",source_report="Semrush Domain Overview")
        other=dict(base,domain="other.example",country="GB")
        stale=dict(base,domain="old.example",observed_date="2025-01-01")
        obs=[dict(seed="head.example",country="US",kind="competitors",date="2026-12-08")]
        page=dict(base,domain="page.example",source_report="Organic Research Pages")
        rows=d.seeds([base,other,stale,page],obs,"US","2026-12-09")
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]["last_competitor_import"],"2026-12-08")
        self.assertEqual(rows[0]["next_action"],"Reuse imported competitors")

    def test_topic_preflight(self):
        candidates=[dict(project_id="us-3d-file-viewer",domain="viewstl.com",notes="Browser STL viewer",status="RESEARCHED"),
                    dict(project_id="morse-translator-us",domain="morsecode.world",notes="Morse code translator",status="PENDING_OTHER_EVIDENCE")]
        decisions=[dict(project_id="us-3d-file-viewer",decision_date="2026-11-20",status="PENDING_OTHER_EVIDENCE",next_action="Check page",rationale="STL viewer"),
                   dict(project_id="us-3d-file-viewer",decision_date="2026-12-09",status="NO_GO",next_action="Do not repeat",rationale="STL viewer")]
        result=d.topic_preflight(candidates,decisions,["3d file viewer","Morse code","novel topic"])
        self.assertEqual(result[0]["items"][0]["latest_decision"],"NO_GO")
        self.assertEqual(result[1]["items"][0]["matched_domains"],["morsecode.world"])
        self.assertEqual(result[2]["state"],"NO_EXACT_HISTORY_MATCH")

    def test_directory_and_invalid_reports(self):
        self.assertEqual(d.parse(b'<a href="https://tool.example/x">tool</a><a href="/local">local</a>',"directory"),[("https://tool.example/x",None,None)])
        with self.assertRaises(ValueError):
            d.parse(b"Domain,unknown\nalpha.example,1\n","competitors")
        with self.assertRaises(ValueError):
            d.metric("not available")
        self.assertIsNone(d.metric(""))
        self.assertEqual(d.metric("0"),"0")
        self.assertEqual(d.metric("1.2K"),"1200.0")

if __name__ == "__main__":
    unittest.main()
