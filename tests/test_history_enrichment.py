import copy
import datetime as dt
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import traffic_site as t
import import_semrush as imp

class HistoricalResearchEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c=t.read_table('candidates');cls.e=t.read_table('evidence')
        cls.d=t.read_table('decisions');cls.s=t.read_table('sources')

    def test_history_enriched_without_inventing_follower_success(self):
        self.assertGreaterEqual(len(self.c),60)
        self.assertGreaterEqual(len(self.e),24)
        self.assertGreaterEqual(len(self.s),15)
        self.assertEqual(t.validate_rows(self.c,self.e,self.d,self.s),[])
        self.assertFalse(any(row['success_grade']=='A' for row in self.e))

    def test_eight_screenshots_now_link_individually(self):
        followers=[x for x in self.e if x['project_id']=='tap-bpm' and x['role']=='FOLLOWER_CANDIDATE']
        self.assertEqual(len(followers),8)
        source_map={x['source_id']:x for x in self.s}
        self.assertEqual(len({x['source_reference'] for x in followers}),8)
        for x in followers:
            source=source_map[x['source_reference'][4:]]
            self.assertEqual(source['source_type'],'USER_SCREENSHOT')
            self.assertEqual(source['verification_level'],'ORIGINAL_AVAILABLE')
            self.assertEqual(len(source['sha256']),64)
            self.assertIn('library:libfile_',source['source_location'])
            self.assertEqual(x['cohort_verified'],'no')

    def test_missing_source_reference_is_blocked(self):
        rows=copy.deepcopy(self.e);rows[0]['source_reference']='src:nonexistent'
        issues=t.validate_rows(self.c,rows,self.d,self.s)
        self.assertTrue(any('linked source' in x for x in issues))

    def test_grade_a_from_chat_summary_is_blocked(self):
        rows=copy.deepcopy(self.e)
        candidate=next(x for x in rows if x['domain']=='tappingbpm.com')
        candidate.update(source_reference='src:history-20261110-profile',success_grade='A',cohort_verified='yes',first_launch_date='2026-04-01',launch_source='fake for test',growth_evidence='fake',tool_page_url='https://tappingbpm.com/',tool_page_traffic_est='1000',nonbrand_tool_traffic_est='800',organic_traffic_est='1300',source_report='Semrush Organic Research Pages + Positions')
        issues=t.validate_rows(self.c,rows,self.d,self.s)
        self.assertTrue(any('weak or unlinked summary' in x for x in issues))

    def test_public_reference_and_global_scope_cannot_support_a_grade(self):
        rows=copy.deepcopy(self.e)
        candidate=next(x for x in rows if x['domain']=='tappingbpm.com')
        public=next(x for x in self.s if x['source_type']=='PUBLIC_WEB')
        candidate.update(country='ZZ',source_reference='src:'+public['source_id'],success_grade='A',cohort_verified='yes',first_launch_date='2026-04-01',launch_source='TEST',growth_evidence='TEST',tool_page_url='https://tappingbpm.com/',tool_page_traffic_est='1000',nonbrand_tool_traffic_est='800',organic_traffic_est='1300',source_report='Semrush Organic Research Pages + Positions')
        issues=t.validate_rows(self.c,rows,self.d,self.s)
        self.assertTrue(any('specific target-country' in x for x in issues))
        self.assertTrue(any('weak or unlinked summary' in x for x in issues))
        invalid=copy.deepcopy(public)
        invalid['source_location']='conversation:not-a-public-url'
        self.assertTrue(any('valid public HTTP(S) URL' in x for x in t.validate_sources([invalid])))

    def test_provenance_hash_and_duplicate_detection(self):
        sources=copy.deepcopy(self.s)
        sources.append(copy.deepcopy(sources[0]))
        self.assertTrue(any('duplicate source_id' in x for x in t.validate_sources(sources)))
        sources=copy.deepcopy(self.s)
        sources[0]['verification_level']='ORIGINAL_AVAILABLE'
        sources[0]['sha256']=''
        self.assertTrue(any('content hash' in x for x in t.validate_sources(sources)))

    def test_freshness_warning_does_not_change_go_gate(self):
        report=t.freshness_report(self.e,dt.date(2027,6,1),90)
        self.assertGreaterEqual(len(report['stale']),20)
        self.assertEqual(report['total'],len(self.e))
        self.assertEqual(t.validate_rows(self.c,self.e,self.d,self.s),[])

    def test_semrush_csv_dedup_and_host_flags(self):
        rows,summary=imp.parse_export(ROOT/'tests/fixtures/semrush_positions.csv','positions','example-tool.com')
        self.assertEqual((summary['raw_rows'],summary['unique_rows'],summary['duplicate_rows']),(4,3,1))
        self.assertEqual(summary['url_host_mismatches_raw'],1)
        tap=next(row for row in rows if row['keyword']=='tap tempo')
        self.assertEqual(tap['position'],'4')
        self.assertEqual(tap['traffic_est'],'500')
        self.assertEqual(len(summary['source_sha256']),64)

    def test_semrush_tsv_pages_parses(self):
        rows,summary=imp.parse_export(ROOT/'tests/fixtures/semrush_pages.tsv','pages','example-tool.com')
        self.assertEqual(len(rows),2)
        self.assertEqual([x['traffic_est'] for x in rows],['1500','200'])
        self.assertEqual(summary['report'],'pages')

    def test_importer_does_not_mutate_verified_registry(self):
        prior=(ROOT/'data/evidence.csv').read_bytes()
        with tempfile.TemporaryDirectory() as tmp:
            code=imp.main(['tests/fixtures/semrush_positions.csv','--report','positions','--domain','example-tool.com','--country','US','--date','2026-11-20','--output',tmp])
            self.assertEqual(code,0)
            self.assertEqual(len(list(Path(tmp).glob('*.csv'))),1)
            self.assertEqual(len(list(Path(tmp).glob('*.json'))),1)
        self.assertEqual(hashlib.sha256(prior).hexdigest(),hashlib.sha256((ROOT/'data/evidence.csv').read_bytes()).hexdigest())

if __name__=='__main__': unittest.main()
