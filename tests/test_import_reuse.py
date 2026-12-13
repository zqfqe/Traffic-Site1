import csv
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from import_semrush import source_matches,stage_stub

class ImportReuseTests(unittest.TestCase):
    def test_exact_bytes_cross_market_not_equivalent(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'sources.csv'
            p.write_text('source_id,sha256,country,source_date,verification_level\ns1,abc,US,2026-12-13,ORIGINAL_AVAILABLE\ns2,abc,DE,2026-12-12,ORIGINAL_AVAILABLE\n',encoding='utf-8')
            result=source_matches(p,'abc','US','2026-12-13')
            self.assertEqual([x['same_country_date'] for x in result['matches']],[True,False])
            self.assertEqual(source_matches(p,'different','US','2026-12-13')['matches'],[])
    def test_distinct_input_no_staging_collision(self):
        a=dict(domain='example.org',report='positions',source_sha256='a'*64)
        b=dict(a,source_sha256='b'*64)
        self.assertNotEqual(stage_stub(a,'US','2026-12-13'),stage_stub(b,'US','2026-12-13'))
        self.assertEqual(stage_stub(a,'US','2026-12-13'),stage_stub(a,'US','2026-12-13'))
    def test_missing_registry_is_not_no_history(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(source_matches(Path(td)/'none.csv','abc','US','2026-12-13')['registry_status'],'NOT_AVAILABLE')
