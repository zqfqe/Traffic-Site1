"""Current canonical procedure: no repeated historical instructions needed."""
from pathlib import Path
import json, re, unittest
ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/'.agents/skills/traffic-site-playbook'
class ResearchOrderV17Tests(unittest.TestCase):
    def test_skill_head_first(self):
        expected=json.loads((SKILL/'policy.json').read_text())['workflow']
        stages=re.findall(r'^\d+A?\. \*\*.*?\((\w+)\)',(SKILL/'SKILL.md').read_text(),re.M)
        self.assertEqual(stages,expected)
        self.assertLess(stages.index('ai_precheck'),stages.index('mature_discovery'))
        self.assertLess(stages.index('shortlist'),stages.index('serp_follower'))
    def test_feasibility_gates_head_first(self):
        self.assertIn('../SKILL.md',(SKILL/'references/feasibility-gates.md').read_text())
    def test_semrush_head_first(self):
        b=(SKILL/'references/semrush-evidence.md').read_text()
        self.assertLess(b.index('阶段 A：成熟站'),b.index('阶段 B：成熟站方向通过后'))
    def test_candidate_report_head_first(self):
        b=(SKILL/'templates/candidate-report.md').read_text()
        self.assertLess(b.index('## 0A.'),b.index('## 1.'))
        self.assertLess(b.index('## 2.'),b.index('## 3.'))
        self.assertLess(b.index('## 4.'),b.index('## 5.'))
    def test_readme_points_to_unique_policy(self):
        b=(ROOT/'README.md').read_text()
        self.assertIn('唯一现行流程',b)
        self.assertIn('唯一结构化参数',b)
        self.assertNotIn('v2.1 用户 Semrush 请求门禁',b)
    def test_keyword_overlap_only_after_prefilter(self):
        b=(SKILL/'references/matched-follower-keyword-overlap.md').read_text()
        self.assertIn('../policy.json',b)
        self.assertIn('精确',b)
    def test_follower_user_query_prefilter_v21(self):
        b=(SKILL/'SKILL.md').read_text()
        self.assertIn('SERP-first',b)
        self.assertIn('无证据不请求',b)
        self.assertIn('阶段1–6',b)
        self.assertLess(len(b.splitlines()),120)
