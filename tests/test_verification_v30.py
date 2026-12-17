"""Synthetic scenarios only: no test case may become a registry record."""
import copy
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from policy import POLICY, threshold
from verification import overlap, profit, validate_records, verify_request
from research_round import round_plan
from discovery import queue, topic_preflight
from operating_feedback import summary

class VerificationTests(unittest.TestCase):
    def setUp(self):
        self.sources = [{"source_id":"s", "country":"US", "source_date":"2026-12-17", "verification_level":"ORIGINAL_AVAILABLE"}]
        self.source_map = {s["source_id"]:s for s in self.sources}
        self.candidates=[{"project_id":"example","role":"PROJECT","target_country":"US","language":"en"}]
        self.decision={"project_id":"example","decision_id":"decision","decision_date":"2026-12-17","status":"GO","follower_evidence_id":"f"}
        self.ev=[]
        reports=[]
        for ident,role,grade,traffic,launch in (
                ("h","HEAD","NA",10000,"2020-01-01"),("f","FOLLOWER_CANDIDATE","A",1500,"2026-01-01"),("w","FOLLOWER_CANDIDATE","C",21,"2026-01-01")):
            u=f"https://{ident}.example/tool"
            ev={"evidence_id":ident,"project_id":"example","country":"US","role":role,"observed_date":"2026-12-17","source_report":"Pages + Positions","source_reference":"src:s","tool_page_url":u,"first_launch_date":launch,"launch_source":"s","tool_page_traffic_est":str(traffic),"nonbrand_tool_traffic_est":str(traffic),"success_grade":grade,"cohort_verified":"yes"}
            self.ev.append(ev)
            report={"evidence_id":ident,"country":"US","language":"en","url":u,"date":"2026-12-17","complete":True,"source_ids":["s"],
                    "rows":[{"keyword":f"test keyword {i}","url":u,"rank":5,"rank_traffic":10,"nonbrand_tool":True} for i in range(20)]}
            if ident!="h":
                report["launch_source_ids"]=["s"]
                report["growth"]=[{"date":d,"country":"US","url":u,"nonbrand_tool_traffic":v,"source_ids":["s"]} for d,v in [("2026-06-17",10),("2026-09-17",20),("2026-12-17",traffic)]]
            reports.append(report)
        self.rec={"project_id":"example","decision_id":"decision","country":"US","language":"en","head":reports[0],"follower":reports[1],"weak":reports[2],
                  "stages":[{"id":s,"at":f"2026-12-17T10:{i:02}:00+08:00","status":"PASS","reason":"synthetic test","source_ids":["s"]} for i,s in enumerate(POLICY["workflow"])],
                  "serp":{"country":"US","language":"en","date":"2026-12-17","keyword":"test keyword 0","url":reports[1]["url"],"rank":5,"source_ids":["s"]}}
        for k in ("ai_precheck","same_task","independence","cohort_comparable","ai_final","serp_entry","technical","maintenance","ad_compliance","differentiation"):
            self.rec[k]={"status":"PASS","reason":"test","source_ids":["s"]}
        self.rec["ai_final"].update(task_risk="LOW",search_risk="MEDIUM",agent_risk="MEDIUM",independent_value="test task")
        self.rec["economics"]={"country":"US","source_ids":["s"],"assumptions":"synthetic","one_time_cost_usd":0,"monthly_maintenance_hours":1,"target_net_usd":300,
             "scenarios":{n:{"human_search_pv":pv,"other_human_pv":0,"page_rpm_usd":5,"monthly_cash_cost_usd":10} for n,pv in (("conservative",50000),("base",100000),("optimistic",200000))}}
    def validate(self, rec=None):
        return validate_records([self.rec if rec is None else rec],self.candidates,self.ev,[self.decision],self.sources)
    def test_valid_complete_proof(self):
        self.assertEqual(self.validate(),[])
    def test_no_proof_no_go_or_a_even_if_backdated(self):
        self.decision["decision_date"]="2026-11-20"
        self.ev[1]["observed_date"]="2026-11-20"
        issues=validate_records([],self.candidates,self.ev,[self.decision],self.sources)
        self.assertTrue(any("GO requires" in x for x in issues))
        self.assertTrue(any("A requires" in x for x in issues))
    def test_overlap_recomputes_both_ratios(self):
        f=copy.deepcopy(self.rec["follower"])
        # 15/20 common by count but unmatched terms dominate estimated traffic.
        for i,r in enumerate(f["rows"]):
            if i>=15: r.update(keyword=f"unmatched {i}",rank_traffic=1000)
        result=overlap(self.rec["head"],f)
        self.assertGreaterEqual(result["count_ratio"],.7)
        self.assertFalse(result["pass"])
        f["rows"].append(dict(f["rows"][0]))
        self.assertEqual(overlap(self.rec["head"],f),result)
    def test_wrong_url_wrong_country_insufficient_sample(self):
        for field,value in (("country","GB"),("language","de"),("complete",False),("rows",self.rec["follower"]["rows"][:2])):
            with self.subTest(field=field):
                bad=copy.deepcopy(self.rec);bad["follower"][field]=value
                self.assertTrue(self.validate(bad))
        bad=copy.deepcopy(self.rec);bad["follower"]["rows"][0]["url"]="https://f.example/other"
        self.assertTrue(self.validate(bad))
    def test_reject_out_of_order_duplicate_missing_growth_weak_or_bad_serp(self):
        for change in (
            lambda r:r["stages"].reverse(),
            lambda r:r["stages"].pop(1),
            lambda r:r["follower"]["growth"].pop(0),
            lambda r:r["weak"].update(url=r["follower"]["url"]),
            lambda r:r["serp"].update(rank=11),
            lambda r:r["serp"].update(keyword="not shared"),
            lambda r:r["follower"]["growth"][-1].update(nonbrand_tool_traffic=0),
        ):
            r=copy.deepcopy(self.rec);change(r)
            self.assertTrue(self.validate(r))
    def test_bad_sources_and_economics(self):
        bad=copy.deepcopy(self.rec);bad["head"]["source_ids"]=["missing"]
        self.assertTrue(self.validate(bad))
        bad=copy.deepcopy(self.rec);bad["economics"]["scenarios"]["base"]["human_search_pv"]=1
        self.assertTrue(self.validate(bad))
        bad=copy.deepcopy(self.rec);bad["ai_final"]["agent_risk"]="UNKNOWN"
        self.assertTrue(self.validate(bad))
        self.assertEqual(profit(self.rec["economics"]["scenarios"]["base"],[.25,.1])["net_usd"],327.5)
    def test_request_requires_actual_rank_and_positive_signal(self):
        self.rec["request"]={"url":self.rec["follower"]["url"],"report":"Pages","scope":"exact URL top20","keyword":"test keyword 0","rank":5,"serp_date":"2026-12-17","organic_signal":10,"source_ids":["s"],**{k:"test" for k in ("reason","reuse_checked","information_gain","positive_signal","launch_clue","independence_reason")}}
        check={"url":self.rec["request"]["url"],"country":"US","report":"Pages","scope":"exact URL top20"}
        verify_request(self.rec,self.source_map,"2026-12-17",check)
        for k,v in (("organic_signal",0),("keyword","guessed"),("rank",20),("scope","different")):
            bad=copy.deepcopy(self.rec);bad["request"][k]=v
            with self.assertRaises(ValueError): verify_request(bad,self.source_map,"2026-12-17",check)
    def test_profile_and_country_history(self):
        self.assertEqual(threshold("US"),50000)
        rows=[{"domain":"tool.example","kind":"competitors","country":"US","date":"2026-12-17","organic_est":"5000","seed":"head.example"}]
        self.assertEqual(queue(rows,{},"US","2026-12-17")[0]["state"],"LOW_ESTIMATE_REVIEW")
        self.assertEqual(queue(rows,{},"US","2026-12-17",profile="commercial")[0]["state"],"MATURE_LEAD_REVIEW")
        c=[{"project_id":"old","target_country":"GB","domain":"tool.example","status":"NO_GO","notes":"pitch detector"}]
        self.assertEqual(topic_preflight(c,[],["pitch detector"],market="US")[0]["matched_projects"],0)
    def test_private_operating_feedback_partial_coverage(self):
        from decimal import Decimal as D
        common={"country":"US","tool_family":"audio","month":"2026-12","launch_month":"2026-09","organic_clicks":D(1),"maintenance_hours":None}
        r=summary([dict(common,site_id="a",human_pageviews=D(1000),ad_revenue_usd=D(5),cash_cost_usd=D(1)),
                   dict(common,site_id="b",human_pageviews=D(1000),ad_revenue_usd=None,cash_cost_usd=None)])
        row=r["groups"][0]
        self.assertEqual(row["page_rpm_usd"],5)
        self.assertEqual(row["rpm_paired_rows"],1)
        self.assertEqual(row["cash_net_usd"],4)
        self.assertEqual(row["net_paired_rows"],1)
        self.assertEqual(summary([])["status"],"UNKNOWN_NO_ACTUAL_DATA")
