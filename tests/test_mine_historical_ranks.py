import hashlib
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from mine_historical_ranks import mine
from audit_rank_exports import AuditError

class HistoricalMiningTest(unittest.TestCase):
    def test_hash_verified_layouts_and_deduplication(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            specs=[]
            for n,rows,unique,total,ti in [
                (10,[
                    ["tool a","I","2","SERP","100","10","900","19","https://example.com/A","date"],
                    ["tool a","I","4","SERP","70","10","900","19","https://example.com/A","date"],
                    ["feature","I","1 (image)","SERP","50","10","900","10","https://example.com/A","date"],
                ],2,150,4),
                (12,[
                    ["tool b","I","3","3","SERP","80","10","900","20","3.2","https://example.com/B","date"],
                ],1,80,5)
            ]:
                f=p/f"{n}.txt"
                f.write_text("\n".join("\t".join(r) for r in rows)+"\n",encoding="utf-8")
                specs.append(dict(source_id=str(n),source_filename=f.name,domain="example.com",
                                  sha256=hashlib.sha256(f.read_bytes()).hexdigest(),expected_columns=str(n),
                                  expected_raw_rows=str(len(rows)),expected_unique_rows=str(unique),
                                  expected_sample_traffic=str(total),traffic_column_index=str(ti),
                                  report_snapshot_date="2026-12-09",scope_country="US"))
            report=mine(specs,p)
            self.assertEqual(report["verified_raw_rows"],4)
            self.assertEqual(report["low_kd_rank_rows"],2)
            self.assertEqual(report["page_count"],2)
            self.assertEqual(report["pages"][0]["rank_row_sample_traffic_est"],"100")
            self.assertIsNone(report["pages"][0]["top_keywords"][0]["cpc_report_value"])
            self.assertEqual(report["pages"][1]["top_keywords"][0]["cpc_report_value"],"3.2")
            self.assertIsNone(report["pages"][1]["top_keywords"][0]["cpc_currency"])
            (p/"10.txt").write_text("changed",encoding="utf-8")
            with self.assertRaises(AuditError):
                mine(specs,p)

if __name__=="__main__":
    unittest.main()
