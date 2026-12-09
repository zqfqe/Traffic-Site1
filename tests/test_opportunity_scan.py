import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from opportunity_scan import main, url_key
from import_semrush import parse_export

class OpportunityScanTest(unittest.TestCase):
    def test_page_keyword_review(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)
            pages=p/"pages.csv"
            pos=p/"positions.csv"
            out=p/"result.json"
            pages.write_text("URL,Traffic,Keywords\nhttps://example-tool.com/A,900,20\nhttps://example-tool.com/a,100,4\n",encoding="utf-8")
            pos.write_text("Keyword,Position,Volume,KD,CPC,Traffic,URL\n"
                           "tool alpha,2,1000,18,4.5,100,https://example-tool.com/A\n"
                           "tool alpha,3,1000,18,4.5,70,https://example-tool.com/A\n"
                           "tool beta,4,500,29,,20,https://example-tool.com/A\n"
                           "tool gamma,21,1000,10,7,15,https://example-tool.com/A\n"
                           "tool delta,3,200,30,8,10,https://example-tool.com/A\n"
                           "wrong host,2,200,10,9,10,https://other.example/A\n"
                           "zero cpc,2,200,10,0,5,https://example-tool.com/a\n",encoding="utf-8")
            args=["--domain","example-tool.com","--country","US","--date","2026-12-09","--pages",str(pages),"--positions",str(pos),"--output",str(out)]
            self.assertEqual(main(args+["--cpc-currency","USD"]),0)
            report=json.loads(out.read_text())
            self.assertEqual(report["count"],2)
            self.assertEqual(report["skipped_flagged_rows"],1)
            row=report["opportunities"][0]
            self.assertEqual(row["pages_traffic_est"],"900")
            self.assertEqual(row["distinct_sample_keywords"],4)
            self.assertEqual(row["low_kd_top20_count"],2)
            self.assertEqual(row["low_kd_high_cpc_top20_count"],1)
            self.assertEqual(row["missing_cpc_count"],1)
            self.assertEqual(row["page_review"],"UNVERIFIED_TOOL_AND_NONBRAND")
            self.assertEqual(row["low_kd_keywords"][0]["intent_review"],"UNREVIEWED")
            self.assertEqual(row["low_kd_keywords"][0]["rank_row_traffic_est"],"100")
            self.assertEqual(main(args),0)
            self.assertTrue(all(x["low_kd_high_cpc_top20_count"]==0 for x in json.loads(out.read_text())["opportunities"]))

    def test_urls_not_conflated(self):
        self.assertNotEqual(url_key("https://site.example/A"),url_key("https://site.example/a"))
        self.assertNotEqual(url_key("https://site.example/a"),url_key("https://site.example/a/"))
        self.assertNotEqual(url_key("https://site.example/a?x=1"),url_key("https://site.example/a?x=2"))

if __name__=="__main__":
    unittest.main()
