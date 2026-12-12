import copy
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import traffic_site as t

class PlaybookTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c=t.read_table('candidates')
        cls.e=t.read_table('evidence')
        cls.d=t.read_table('decisions')

    def test_historical_record_ids_and_unverified_head_role(self):
        self.assertIsNotNone(t.RECORD_ID_RE.fullmatch('2026-12-10-domain.example.com'))
        self.assertIsNone(t.ID_RE.fullmatch('2026-12-10-domain.example.com'))
        for bad in ('../source', 'a/b', 'a..b', '', 'a b'):
            self.assertIsNone(t.RECORD_ID_RE.fullmatch(bad))
        self.assertIn('HEAD_CANDIDATE', t.ALLOWED_ROLES)

    def test_domain_normalization(self):
        self.assertEqual(t.normalize_domain('https://www.TapBPMNow.com/some-page?src=foo'),'tapbpmnow.com')
        self.assertEqual(t.normalize_domain('www.taptempo.io/'),'taptempo.io')
        self.assertEqual(t.normalize_domain('sub.taptempo.io'),'sub.taptempo.io')

    def test_invalid_domain_rejected(self):
        with self.assertRaises(t.RegistryError): t.normalize_domain('notadomain')
        with self.assertRaises(t.RegistryError): t.normalize_domain('http://-bad.com')

    def test_current_registry_valid(self):
        self.assertEqual(t.validate_rows(self.c,self.e,self.d),[])
        self.assertEqual(t.validate_repository(),[])

    def test_eight_weak_candidates_are_not_success(self):
        follower=[row for row in self.e if row['project_id']=='tap-bpm' and row['role']=='FOLLOWER_CANDIDATE']
        self.assertEqual(len(follower),8)
        self.assertTrue(all(r['success_grade']=='C' and r['cohort_verified']=='no' for r in follower))
        self.assertTrue(all(float(r['organic_traffic_est'])<=9 for r in follower))

    def test_tap_bpm_remains_pending(self):
        state=t.project_decisions('tap-bpm')
        self.assertEqual(state['decisions'][-1]['status'],'PENDING_NEW_ENTRANT_VALIDATION')
        self.assertEqual(state['verified_follower_evidence'],[])

    def test_lookup_existing_and_new(self):
        self.assertTrue(t.lookup_domain('https://www.taptempo.io/tool')['known'])
        self.assertTrue(t.lookup_domain('tapbpmnow.com')['known'])
        self.assertFalse(t.lookup_domain('new-unseen-tool.net')['known'])

    def test_duplicate_domain_rejected(self):
        duplicate=copy.deepcopy(self.c[1]);duplicate['domain']='https://www.taptempo.io/hello'
        problems=t.validate_rows(self.c+[duplicate],self.e,self.d)
        self.assertTrue(any('duplicate' in message for message in problems))

    def test_grade_a_must_have_documented_source_and_nonbrand(self):
        modified=copy.deepcopy(self.e)
        modified[3]['success_grade']='A'
        problems=t.validate_rows(self.c,modified,self.d)
        self.assertTrue(any('A requires' in message for message in problems))

    def test_go_blocked_without_follower(self):
        decisions=copy.deepcopy(self.d)
        decisions[0].update(status='GO',demand_verified='yes',serp_verified='yes',differentiation_verified='yes',technical_verified='yes',cost_verified='yes')
        errors=t.validate_rows(self.c,self.e,decisions)
        self.assertTrue(any('no verified follower evidence' in x for x in errors))

    def test_go_blocked_when_linked_to_weak_follower(self):
        decisions=copy.deepcopy(self.d)
        decisions[0].update(status='GO',demand_verified='yes',serp_verified='yes',differentiation_verified='yes',technical_verified='yes',cost_verified='yes',follower_evidence_id=self.e[3]['evidence_id'])
        self.assertTrue(any('not a same-project verified A-class follower' in x for x in t.validate_rows(self.c,self.e,decisions)))

    def test_a_class_and_all_gates_are_structurally_eligible(self):
        records=copy.deepcopy(self.e)
        record=next(row for row in records if row['domain']=='tappingbpm.com')
        record['source_report']='Semrush Organic Research Pages + Positions (SYNTHETIC TEST)'
        record.update(first_launch_date='2026-04-01',launch_source='EXAMPLE_ONLY archived launch record',growth_evidence='EXAMPLE_ONLY Apr 0 -> Nov 1500',tool_page_url='https://tappingbpm.com/',tool_page_traffic_est='1200',nonbrand_tool_traffic_est='900',organic_traffic_est='1500',success_grade='A',cohort_verified='yes')
        dec=copy.deepcopy(self.d)
        dec[0].update(status='GO',demand_verified='yes',serp_verified='yes',differentiation_verified='yes',technical_verified='yes',cost_verified='yes',follower_evidence_id=record['evidence_id'])
        self.assertEqual(t.validate_rows(self.c,records,dec),[])
        # New GO must pass the AI gate; historical decisions stay unchanged.
        dec[0]['decision_date']='2026-12-01'
        dec[0]['rationale']='Synthetic evidence only'
        self.assertTrue(any('AI_RESILIENCE=PASS required' in x for x in t.validate_rows(self.c,records,dec)))
        for marker in ['AI_RESILIENCE=PENDING', 'AI_RESILIENCE=FAIL', 'AI_RESILIENCE=PASS AI_RESILIENCE=FAIL']:
            dec[0]['rationale']=marker
            self.assertTrue(any('AI_RESILIENCE=PASS required' in x for x in t.validate_rows(self.c,records,dec)))
        dec[0]['rationale']='AI_RESILIENCE=PASS synthetic task evidence'
        self.assertEqual(t.validate_rows(self.c,records,dec),[])
        # Synthetic record is confined to tests; never appended to actual evidence files.

    def test_a_class_wrong_domain_and_overstated_nonbrand_fails(self):
        records=copy.deepcopy(self.e)
        rec=next(r for r in records if r['domain']=='tappingbpm.com')
        rec.update(success_grade='A',cohort_verified='yes',first_launch_date='2026-04-01',launch_source='TEST only',growth_evidence='TEST only',tool_page_url='https://tappingbpm.com.evil.test/',tool_page_traffic_est='900',nonbrand_tool_traffic_est='1200',organic_traffic_est='1500',source_report='Semrush Pages + Positions')
        issues=t.validate_rows(self.c,records,self.d)
        self.assertTrue(any('same domain' in x for x in issues))
        self.assertTrue(any('cannot exceed' in x for x in issues))

    def test_invalid_dates_and_negative_metrics(self):
        rec=copy.deepcopy(self.e)
        rec[0]['organic_traffic_est']='-5'
        rec[0]['observed_date']='yesterday'
        issues=t.validate_rows(self.c,rec,self.d)
        self.assertTrue(any('numerical estimate' in x for x in issues))
        self.assertTrue(any('observed_date' in x for x in issues))

    def test_release_stages_are_separate(self):
        path=ROOT/'.agents/skills/traffic-site-playbook/templates/release-checklist.json'
        stages=json.loads(path.read_text(encoding='utf-8'))['stages']
        self.assertEqual([stage['id'] for stage in stages],['LOCAL','GITHUB','CLOUDFLARE','SEO_LIVE','ADS'])

    def test_sample_evaluations_exist(self):
        cases=json.loads((ROOT/'tests/skill-cases.json').read_text(encoding='utf-8'))
        self.assertGreaterEqual(len(cases),4)
        self.assertTrue(all('expected' in case and 'reason' in case for case in cases))

if __name__=='__main__':unittest.main()
