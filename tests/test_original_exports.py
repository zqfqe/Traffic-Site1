import copy
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import audit_rank_exports as audit
import traffic_site as reg


class RawOriginalAuditTests(unittest.TestCase):
    def test_six_historical_originals_are_traceable(self):
        specs=audit.read_catalog()
        self.assertEqual(len(specs),6)
        self.assertEqual({r['project_id'] for r in specs},set(audit.PROJECTS))
        self.assertEqual(sum(int(r['expected_raw_rows']) for r in specs),2800)
        self.assertEqual(audit.verify_metadata(),[])
        sources={r['source_id']:r for r in reg.read_table('sources')}
        for row in specs:
            self.assertEqual(row['sha256'],sources[row['source_id']]['sha256'])
            self.assertIn('library:libfile_',sources[row['source_id']]['source_location'])

    def test_audit_samples_never_count_as_young_entrant_success(self):
        evid=reg.read_table('evidence')
        original_ids={r['source_id'] for r in audit.read_catalog()}
        raw=[r for r in evid if r['source_reference'].startswith('src:') and r['source_reference'][4:] in original_ids]
        self.assertEqual(len(raw),6)
        self.assertTrue(all(r['cohort_verified']=='no' and r['success_grade']=='NA' for r in raw))
        self.assertTrue(all(not r['nonbrand_tool_traffic_est'] and not r['organic_traffic_est'] for r in raw))
        self.assertEqual(reg.project_decisions('tap-bpm')['verified_follower_evidence'],[])

    def test_synthetic_original_deduplicates_keyword_url_without_adding_traffic(self):
        contents=(
            'tap tempo\t信息\t1\tfeatures\t120\t1\t1000\t10\thttps://x.example.test/\t11月03日\n'
            'tap tempo\t信息\t2\tfeatures\t200\t1\t1000\t10\thttps://x.example.test/\t11月04日\n'
            'bpm tapper\t信息\t1\tfeatures\t80\t1\t1000\t10\thttps://x.example.test/\t11月05日\n'
        ).encode('utf-8')
        spec={'project_id':'tap-bpm','domain':'x.example.test','source_id':'synthetic','source_filename':'test.txt',
              'sha256':hashlib.sha256(contents).hexdigest(),'expected_raw_rows':'3',
              'expected_unique_rows':'2','expected_sample_traffic':'280','expected_columns':'10',
              'traffic_column_index':'4','scope_country':'US','report_snapshot_date':'2026-11-18'}
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'test.txt';path.write_bytes(contents)
            result,rows=audit.parse_original(path,spec)
            self.assertEqual(result['unique_keyword_url_rows'],2)
            self.assertEqual(result['source_sample_traffic_est'],'280')
            self.assertEqual(len(rows),2)
            corrupted=copy.deepcopy(spec);corrupted['sha256']='0'*64
            with self.assertRaisesRegex(audit.AuditError,'hash'):
                audit.parse_original(path,corrupted)
            wrong=contents.replace(b'x.example.test',b'y.example.test')
            path.write_bytes(wrong)
            wrong_host=copy.deepcopy(spec);wrong_host['sha256']=hashlib.sha256(wrong).hexdigest()
            with self.assertRaisesRegex(audit.AuditError,'host'):
                audit.parse_original(path,wrong_host)

    def test_committed_project_audits_have_reproduced_baselines(self):
        for project,vals in audit.PROJECT_EXPECTATIONS.items():
            file=audit.audit_filename(project)
            report=json.loads(file.read_text(encoding='utf-8'))
            self.assertEqual(report['raw_rank_rows'],vals[0]);self.assertEqual(report['deduplicated_rank_rows'],vals[1])
            self.assertEqual(report['unique_keyword_texts'],vals[2]);self.assertEqual(report['keywords_in_multiple_domains'],vals[3])
            self.assertEqual(report['rank_row_estimated_traffic_sample_total'],str(vals[4]))
            self.assertIn('NOT domain traffic',report['interpretation'])

    def test_original_metadata_cannot_be_silent_substituted(self):
        # No byte access required in CI; linkage and numeric consistency must still hold.
        with tempfile.TemporaryDirectory() as tmp:
            from shutil import copytree
            testroot=Path(tmp)/'repo'
            (testroot/'data/audits').mkdir(parents=True)
            for f in (ROOT/'data').glob('*.csv'):
                (testroot/'data'/f.name).write_bytes(f.read_bytes())
            for f in (ROOT/'data/audits').glob('*.json'):
                (testroot/'data/audits'/f.name).write_bytes(f.read_bytes())
            self.assertEqual(audit.verify_metadata(testroot),[])
            target=testroot/'data/audits/tap-bpm-20261118-rank-sample.json'
            item=json.loads(target.read_text(encoding='utf-8'))
            item['originals'][0]['sha256']='a'*64
            target.write_text(json.dumps(item),encoding='utf-8')
            self.assertTrue(any('hash mismatch' in r for r in audit.verify_metadata(testroot)))

if __name__=='__main__':unittest.main()
