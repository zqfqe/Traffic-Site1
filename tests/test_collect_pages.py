import datetime as dt
from email.message import Message
from pathlib import Path
import sys
import tempfile
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import collect_pages as c

URL = "https://directory.example/tools"
ALLOWED = {"directory.example"}
STAMP = dt.datetime(2026, 12, 13, tzinfo=dt.timezone.utc)
class Fake:
    class Stop(Exception): pass
    def __init__(self, status=200):
        self.calls = []
        self.status = status
    def robot_delay(self, url, allowed, request, deadline):
        self.calls.append("robots")
        return 2
    def fetch(self, url, allowed, deadline):
        self.calls.append(url)
        h = Message()
        h["Content-Type"] = "text/html; charset=utf-8"
        return self.status, h, b'<h1>Tools</h1><a href="https://tool.example/">Tool</a>'

class CollectorTest(unittest.TestCase):
    def run_collect(self, fake, **kwargs):
        return c.collect([URL], ALLOWED, execute=True, transport=fake,
                         clock=lambda: STAMP, sleep=lambda _: None, **kwargs)
    def test_dry_run(self):
        self.assertEqual(c.collect([URL], ALLOWED)[0]["fetch_status"], "dry_run")
    def test_scope(self):
        for u in ("http://directory.example/", URL+"?token=x", URL+"#a",
                  "https://other.example/", "https://semrush.com/"):
            with self.assertRaises(ValueError):
                c.source_url(u, ALLOWED | {"semrush.com"})
    def test_live_shape_and_cache(self):
        with tempfile.TemporaryDirectory() as tmp:
            cache = Path(tmp)
            fake = Fake()
            first = self.run_collect(fake, cache_dir=cache)[0]
            self.assertEqual(first["candidate_urls"], ["https://tool.example/"])
            self.assertEqual(first["observed_at"], STAMP.isoformat())
            self.assertFalse(first["cache_hit"])
            second = self.run_collect(fake, cache_dir=cache)[0]
            self.assertTrue(second["cache_hit"])
            self.assertEqual(first["observed_at"], second["observed_at"])
            self.assertEqual(fake.calls, ["robots", URL])
            third = c.collect([URL], ALLOWED, execute=True, transport=fake, cache_dir=cache,
                              clock=lambda: STAMP+dt.timedelta(hours=25), sleep=lambda _:None)[0]
            self.assertFalse(third["cache_hit"])
            self.assertEqual(len(fake.calls), 4)
    def test_failed_response_never_cached(self):
        with tempfile.TemporaryDirectory() as tmp:
            fake = Fake(429)
            row = self.run_collect(fake, cache_dir=Path(tmp))[0]
            self.assertEqual(row["fetch_status"], "blocked_or_unknown")
            self.assertEqual(row["reason"], "http_429")
            self.assertEqual(list(Path(tmp).iterdir()), [])
    def test_robots_stop(self):
        fake = Fake()
        def forbidden(*args):
            raise fake.Stop("robots_disallowed")
        fake.robot_delay = forbidden
        row = self.run_collect(fake)[0]
        self.assertEqual(row["reason"], "robots_disallowed")
        self.assertEqual(fake.calls, [])
    def test_no_auto_follow(self):
        fake = Fake()
        rows = c.collect([URL, URL], ALLOWED, execute=True, transport=fake,
                         clock=lambda: STAMP, sleep=lambda _:None)
        self.assertEqual(len(rows), 1)
        self.assertEqual(fake.calls, ["robots", URL])

if __name__ == "__main__":
    unittest.main()
