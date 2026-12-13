import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import page_evidence as p
import discovery as d

HTML = b"""<html><head><title>Tool directory</title><meta name="description" content="Directory">
<link rel="canonical" href="/tools"><link rel="alternate" hreflang="de" href="/de/tools">
</head><body><h1>Free tools</h1><a href="/tools/one">Internal</a>
<a href="https://alpha.example/calc?unit=mm#result" rel="nofollow">Calculator</a>
<a href="//beta.example/">Beta</a><a href="https://www.directory.example/faq">FAQ</a>
<a href="javascript:alert(1)">Bad</a><a href="https://127.0.0.1/">IP</a>
<a href="https://user:pass@evil.example/">Credentials</a>
<template><a href="https://hidden.example/">Hidden template</a></template>
</body></html>"""
SOURCE = "https://directory.example/tools"

class PageEvidenceTest(unittest.TestCase):
    def check_parser(self, parser):
        r = p.parse_page(HTML, SOURCE, parser)
        self.assertEqual(r["title"], "Tool directory")
        self.assertEqual(r["description"], "Directory")
        self.assertEqual(r["headings"][0]["text"], "Free tools")
        self.assertEqual(r["canonical"], [SOURCE])
        self.assertEqual(r["hreflang"], [{"language":"de", "url":"https://directory.example/de/tools"}])
        self.assertEqual(r["candidate_urls"], ["https://alpha.example/calc?unit=mm", "https://beta.example/"])
        self.assertEqual(next(x for x in r["links"] if x["url"].startswith("https://alpha"))["rel"], ["nofollow"])
        self.assertEqual(len(r["html_sha256"]), 64)
        self.assertNotIn("organic_est", r)

    def test_stdlib(self):
        self.check_parser("stdlib")

    @unittest.skipUnless(importlib.util.find_spec("scrapling"), "optional Scrapling parser not installed")
    def test_scrapling(self):
        self.check_parser("scrapling")

    def test_reject_invalid_urls(self):
        for value in ("file:///tmp/x", "http://127.0.0.1/", "https://[::1]/",
                      "https://foo.local/", "https://u:p@example.com/", "https://example.com:8080/"):
            self.assertIsNone(p.web_url(value))
        with self.assertRaises(ValueError):
            p.parse_page(b"", SOURCE)
        with self.assertRaises(ValueError):
            p.parse_page(b"x" * (p.MAX_BYTES+1), SOURCE)

    def test_bound(self):
        body = b"<a href='https://alpha.example/'>alpha</a>" * (p.MAX_LINKS+1)
        self.assertTrue(p.parse_page(body, SOURCE)["link_cap_reached"])

    def test_existing_import_contract(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            html, report, urls, store = [root / name for name in ("directory.html","evidence.json","urls.txt","obs.json")]
            html.write_bytes(HTML)
            self.assertEqual(p.main([str(html),"--source-url",SOURCE,"--date","2026-01-01",
                                     "--output",str(report),"--domains-output",str(urls)]),0)
            self.assertEqual(json.loads(report.read_text())["observed_date"], "2026-01-01")
            self.assertEqual(d.ingest(store,urls,"domains","directory.example","US","2026-01-01")["added"],2)
            self.assertEqual(d.ingest(store,urls,"domains","directory.example","US","2026-01-01")["added"],0)
            rows=d.queue(d.load(store),{},"US","2026-01-01")
            self.assertEqual({x["state"] for x in rows},{"TRAFFIC_UNKNOWN"})
            self.assertTrue(all(x["organic_est"] is None for x in rows))

if __name__ == "__main__":
    unittest.main()
