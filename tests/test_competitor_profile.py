import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from competitor_profile import profile, route_hint
from page_evidence import parse_page

class CompetitorProfileTest(unittest.TestCase):
    def test_route_hints(self):
        self.assertEqual(route_hint("https://example.org/blog/calculator","Calculator guide"),"documentation_or_content")
        self.assertEqual(route_hint("https://example.org/tools","Tools"),"directory_or_category")
        self.assertEqual(route_hint("https://example.org/roof-calculator","Roof Calculator"),"possible_tool_route")
        self.assertEqual(route_hint("https://example.org/privacy","Privacy"),"account_or_information")
    def test_controls_and_routes(self):
        url="https://example.org/"
        row=parse_page(b'<h1>Tools</h1><input type="file" value="secret"><input type="range"><canvas></canvas><button>Go</button><template><input type="file"></template><input type="number" hidden><a href="/roof-calculator">Roof Calculator</a><a href="/blog/calculator">Calculator guide</a><a href="https://elsewhere.org/tool">External</a>',url)
        self.assertEqual(row["control_signals"],{"input_file":1,"input_range":1,"canvas":1,"button":1})
        self.assertNotIn("secret",str(row))
        row.update(fetch_status="observed",http_status=200,final_url=url)
        r=profile(row)
        self.assertEqual(r["route_counts"],{"documentation_or_content":1,"possible_tool_route":1})
        self.assertEqual(r["ai_preflight"],"NOT_ASSESSED")
        self.assertIsNone(r["traffic"])
        self.assertEqual(profile(dict(row,http_status=429))["observation"],"unknown")

if __name__=="__main__":
    unittest.main()
