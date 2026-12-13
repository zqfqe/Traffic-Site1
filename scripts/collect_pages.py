#!/usr/bin/env python3
"""Bounded, explicit public-page collection using Backlink Engine's trusted local transport.
Default is dry-run; no automatic link following or registry mutations."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import http.client
import importlib.util
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
from urllib.parse import urlsplit

from page_evidence import SCHEMA, PARSER_REVISION, parse_page, web_url

MAX_PAGES = 10
MAX_REPORT = 4 * 1024 * 1024
CACHE_HOURS = 24
DENIED = ("semrush.com", "ahrefs.com", "kwstrends.com", "google.com", "bing.com",
          "explodingtopics.com", "similarweb.com")

def source_url(raw, allowed):
    p = urlsplit(raw)
    url = web_url(raw)
    if (not url or p.scheme != "https" or p.hostname not in allowed or
            p.query or p.fragment or p.username is not None or p.password is not None):
        raise ValueError("Explicit allowed HTTPS source without query, fragment or credentials required")
    host = p.hostname
    if any(host == x or host.endswith("." + x) for x in DENIED):
        raise ValueError("SEO provider/search engine is not a collection source")
    return url

def load_transport(root):
    path = (root / "scripts" / "public_http.py").resolve()
    if not path.is_file():
        raise ValueError("Trusted local Website-Backlink-Engine checkout with scripts/public_http.py required")
    spec = importlib.util.spec_from_file_location("shared_public_http", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def cache_path(root, url, parser):
    key = hashlib.sha256((SCHEMA + "\n" + str(PARSER_REVISION) + "\n" + parser + "\n" + url).encode()).hexdigest()
    return root / (key + ".json")

def now():
    return dt.datetime.now(dt.timezone.utc)

def read_cache(path, url, parser, hours, current):
    if hours <= 0:
        return None
    try:
        with path.open("rb") as f:
            raw = f.read(MAX_REPORT + 1)
        if len(raw) > MAX_REPORT:
            return None
        obj = json.loads(raw)
        observed = dt.datetime.fromisoformat(obj["observed_at"])
        age = (current - observed).total_seconds()
        if (obj["schema"] != SCHEMA or obj.get("parser_revision") != PARSER_REVISION or obj["source_url"] != url or obj["parser"] != parser
                or obj["fetch_status"] != "observed" or obj["http_status"] != 200
                or obj["observed_date"] != observed.date().isoformat()
                or not 0 <= age <= hours * 3600
                or not re.fullmatch("[a-f0-9]{64}", obj["html_sha256"])
                or not isinstance(obj["candidate_urls"], list)
                or not isinstance(obj["links"], list)):
            return None
        return dict(obj, cache_hit=True, cache_age_seconds=int(age))
    except (OSError, ValueError, KeyError, TypeError, OverflowError):
        return None

def atomic_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp = tempfile.mkstemp(dir=path.parent, prefix=".page-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, indent=2)
            f.write("\n")
        os.replace(temp, path)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)

def collect(urls, allowed, *, execute=False, transport=None, parser="stdlib",
            cache_dir=None, cache_hours=CACHE_HOURS, clock=now,
            monotonic=time.monotonic, sleep=time.sleep):
    if not 1 <= len(urls) <= MAX_PAGES or not 0 <= cache_hours <= 168:
        raise ValueError("1-10 source pages; cache lifetime 0-168 hours")
    sources = list(dict.fromkeys(source_url(url, allowed) for url in urls))
    if not execute:
        return [{"source_url": url, "fetch_status": "dry_run"} for url in sources]
    if transport is None:
        raise ValueError("Shared public transport required for execute")
    deadline = monotonic() + 120
    results = []
    last_request = None
    for url in sources:
        path = cache_path(cache_dir, url, parser) if cache_dir else None
        cached = read_cache(path, url, parser, cache_hours, clock()) if path else None
        if cached:
            results.append(cached)
            continue
        row = {"source_url": url, "parser": parser, "cache_hit": False}
        try:
            if monotonic() >= deadline:
                raise transport.Stop("budget_exhausted")
            if last_request is not None:
                delay = max(2, previous_delay) - (monotonic() - last_request)
                if delay > 0:
                    if monotonic() + delay >= deadline:
                        raise transport.Stop("budget_exhausted")
                    sleep(delay)
            # Existing transport checks DNS/IP, robots, TLS, size, redirects and time limits.
            last_request = monotonic()
            previous_delay = 2
            delay = transport.robot_delay(url, allowed, transport.fetch, deadline)
            previous_delay = delay
            if monotonic() + delay >= deadline:
                raise transport.Stop("budget_exhausted")
            sleep(delay)
            last_request = monotonic()
            status, headers, body = transport.fetch(url, allowed, deadline)
            row["http_status"] = status
            if status != 200:
                raise transport.Stop("http_" + str(status))
            if headers.get_content_type() not in ("text/html", "application/xhtml+xml"):
                raise transport.Stop("non_html")
            charset = headers.get_content_charset() or "utf-8"
            if charset.lower() not in ("utf-8", "utf8", "us-ascii", "ascii"):
                raise transport.Stop("unsupported_charset")
            result = parse_page(body, url, parser)
            stamp = clock()
            result.update(row, fetch_status="observed", observed_at=stamp.isoformat(),
                          observed_date=stamp.date().isoformat(), fetch_mode="http",
                          final_url=url, cache_hit=False)
            # Only derived evidence is cached; no raw HTML, response headers or cookies.
            if path and cache_hours:
                atomic_json(path, result)
            results.append(result)
        except transport.Stop as exc:
            results.append(dict(row, fetch_status="blocked_or_unknown", reason=str(exc)))
        except (OSError, ValueError, http.client.HTTPException, UnicodeError) as exc:
            results.append(dict(row, fetch_status="blocked_or_unknown", reason=type(exc).__name__))
    return results

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--url", action="append", required=True)
    p.add_argument("--allow-host", action="append", required=True)
    p.add_argument("--execute", action="store_true")
    p.add_argument("--transport-root", type=Path, help="Trusted local Website-Backlink-Engine checkout")
    p.add_argument("--parser", choices=("stdlib", "scrapling"), default="stdlib")
    p.add_argument("--cache-dir", type=Path)
    p.add_argument("--cache-hours", type=int, default=CACHE_HOURS)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args(argv)
    try:
        if args.execute and not args.transport_root:
            raise ValueError("--execute requires --transport-root")
        if args.cache_dir and args.output.resolve().is_relative_to(args.cache_dir.resolve()):
            raise ValueError("Output must be outside cache directory")
        t = load_transport(args.transport_root) if args.execute else None
        rows = collect(args.url, set(args.allow_host), execute=args.execute, transport=t,
                       parser=args.parser, cache_dir=args.cache_dir, cache_hours=args.cache_hours)
        atomic_json(args.output, {"scope": "DISCOVERY_ONLY", "results": rows})
        print(json.dumps({"observed": sum(r["fetch_status"] == "observed" for r in rows),
                          "cache_hits": sum(bool(r.get("cache_hit")) for r in rows),
                          "total": len(rows), "output": str(args.output)}))
        return 0
    except (ValueError, OSError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
