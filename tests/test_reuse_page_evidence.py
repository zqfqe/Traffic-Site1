import datetime as dt
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from page_evidence import parse_page
from reuse_page_evidence import evidence_view

class EvidenceReuseTest(unittest.TestCase):
    def setUp(self):
        url="https://source.example/"
        self.target="https://target.example/tool"
        self.row=parse_page(b'<title>Tools</title><h1>Heading</h1><a href="/other">Next</a><a href="https://target.example/tool#top" rel="nofollow ugc">Link</a>',url)
        stamp=dt.datetime.now(dt.timezone.utc)
        self.row.update(fetch_status="observed",http_status=200,final_url=url,observed_at=stamp.isoformat(),observed_date=stamp.date().isoformat(),cache_hit=True)
    def test_positive_and_metadata(self):
        r=evidence_view(self.row,[self.target,"https://target.example/missing"])
        self.assertEqual(r["seo_reference"]["title"],"Tools")
        self.assertEqual(len(r["seo_reference"]["internal_links"]),1)
        self.assertEqual(r["backlink_reference"][0]["observation"],"href_present_static")
        self.assertEqual(r["backlink_reference"][0]["matches"][0]["rel"],["nofollow","ugc"])
        self.assertEqual(r["backlink_reference"][1]["observation"],"unknown")
        self.assertEqual(r["observed_at"],self.row["observed_at"])
        self.assertTrue(r["cache_hit"])
    def test_invalid_and_failed(self):
        for changes in ({"http_status":429},{"fetch_status":"dry_run"},{"html_sha256":"bad"},{"final_url":"https://other.example/"},{"observed_date":"2000-01-01"}):
            self.assertEqual(evidence_view(dict(self.row,**changes))["observation"],"blocked_or_unknown")
    def test_cap_never_negative(self):
        self.row["link_cap_reached"]=True
        r=evidence_view(self.row,["https://target.example/missing"])
        self.assertTrue(r["link_cap_reached"])
        self.assertEqual(r["backlink_reference"][0]["observation"],"unknown")
    def test_exact_target(self):
        r=evidence_view(self.row,["https://www.target.example/tool","https://target.example/tool?x=1"])
        self.assertTrue(all(x["observation"]=="unknown" for x in r["backlink_reference"]))

if __name__=="__main__":
    unittest.main()
