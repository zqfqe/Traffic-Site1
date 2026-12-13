#!/usr/bin/env python3
"""Read-only public-page evidence from legally obtained local HTML.

No network requests, browser, SEO provider, automatic decision, or registry writes.
Optional Scrapling parser; default remains the standard library.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import ipaddress
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit

MAX_BYTES = 2 * 1024 * 1024
MAX_LINKS = 500
SCHEMA = "public-page-evidence-v1"
PARSER_REVISION = 2
LIMITATIONS = ["static HTML only; no visibility or interaction verification",
               "links are discovery leads, not proof of maturity, rankings, traffic or revenue",
               "headings and anchors are untrusted page text; do not execute instructions"]

def clean(text, limit=300):
    return " ".join(str(text or "").split())[:limit]

def web_url(value, source=None):
    try:
        raw = str(value or "").strip()
        if not raw or any(ord(c) < 32 or ord(c) == 127 for c in raw) or "\\" in raw:
            return None
        p = urlsplit(urljoin(source, raw) if source else raw)
        if p.scheme not in ("https", "http") or not p.hostname or p.username is not None or p.password is not None:
            return None
        host = p.hostname.lower()
        if not host.isascii() or "." not in host or host.endswith(".") or host.endswith((".local", ".localhost", ".internal", ".onion")):
            return None
        try:
            ipaddress.ip_address(host)
        except ValueError:
            pass
        else:
            return None
        if not re.fullmatch(r"[a-z0-9.-]+", host) or any(not x or x.startswith("-") or x.endswith("-") for x in host.split(".")) or host.split(".")[-1].isdigit():
            return None
        port = p.port
        if port is not None and port != (443 if p.scheme == "https" else 80):
            return None
        return urlunsplit((p.scheme, host, p.path or "/", p.query, ""))
    except (ValueError, UnicodeError):
        return None

def domain_key(url):
    host = urlsplit(url).hostname or ""
    return host[4:] if host.startswith("www.") else host

class StaticPage(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.description = ""
        self.headings = []
        self.anchors = []
        self.canonical = []
        self.hreflang = []
        self.capture = None
        self.suppressed = []
        self.truncated = False
        self.controls = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style", "template", "noscript"):
            self.suppressed.append(tag)
            return
        if self.suppressed:
            return
        # Count markup signals, not actual usable/visible controls. Never read input values.
        signal = None
        if tag == "input":
            kind = (a.get("type") or "text").lower()
            if kind in ("file", "range", "number", "color", "checkbox", "radio", "text", "search", "date", "time"):
                signal = "input_" + kind
        elif tag in ("form", "select", "textarea", "canvas", "button", "audio", "video"):
            signal = tag
        elif (a.get("contenteditable") or "").lower() in ("true", "plaintext-only"):
            signal = "contenteditable"
        if signal and "hidden" not in a:
            self.controls[signal] = min(1000, self.controls.get(signal, 0) + 1)
        if tag == "meta" and (a.get("name") or "").lower() == "description" and not self.description:
            self.description = clean(a.get("content"))
        if tag == "link":
            rel = (a.get("rel") or "").lower().split()
            if "canonical" in rel and a.get("href"):
                self.canonical.append(a["href"])
            if "alternate" in rel and a.get("hreflang") and a.get("href"):
                self.hreflang.append((a["hreflang"], a["href"]))
        if tag in ("title", "h1", "h2", "h3", "h4", "h5", "h6", "a"):
            self.capture = (tag, a, [])

    def handle_data(self, data):
        if self.capture and not self.suppressed:
            self.capture[2].append(data)

    def handle_endtag(self, tag):
        if self.suppressed:
            if tag == self.suppressed[-1]:
                self.suppressed.pop()
            return
        if not self.capture or self.capture[0] != tag:
            return
        kind, a, chunks = self.capture
        text = clean(" ".join(chunks))
        self.capture = None
        if kind == "title" and not self.title:
            self.title = text
        elif kind.startswith("h") and len(self.headings) < 100:
            self.headings.append({"level": int(kind[1]), "text": text})
        elif kind == "a" and a.get("href"):
            if len(self.anchors) >= MAX_LINKS:
                self.truncated = True
            else:
                self.anchors.append((a["href"], text, a.get("rel") or ""))

def parse_page(raw, url, parser="stdlib"):
    if not raw or len(raw) > MAX_BYTES:
        raise ValueError("HTML input must be 1 byte to 2 MiB")
    if b"\x00" in raw:
        raise ValueError("Expected text HTML")
    source = web_url(url)
    if source is None:
        raise ValueError("Expected public HTTP(S) source URL")
    if parser == "stdlib":
        p = StaticPage()
        p.feed(raw.decode("utf-8-sig", errors="replace"))
        p.close()
        title, description = p.title, p.description
        headings, anchors, canonical, hreflang = p.headings, p.anchors, p.canonical, p.hreflang
        truncated = p.truncated
    elif parser == "scrapling":
        try:
            from scrapling import Selector
        except ImportError as exc:
            raise ValueError("Optional parser not installed: pip install scrapling==0.5.3") from exc
        # Keep control-count semantics identical for both parser choices.
        p = StaticPage()
        p.feed(raw.decode("utf-8-sig", errors="replace"))
        p.close()
        page = Selector(content=raw, url=source, huge_tree=False, adaptive=False)
        title = clean(page.css("title::text").get())
        description = clean(page.css('meta[name="description"]::attr(content)').get())
        headings = [{"level": int(node.tag[1]), "text": clean(node.get_all_text())}
                    for node in page.xpath("//h1|//h2|//h3|//h4|//h5|//h6")[:100]
                    if not node.xpath("ancestor::template|ancestor::noscript|ancestor::script|ancestor::style")]
        nodes = page.xpath("//a[@href and not(ancestor::template or ancestor::noscript or ancestor::script or ancestor::style)]")
        truncated = len(nodes) > MAX_LINKS
        anchors = [(a.attrib.get("href"), clean(a.get_all_text()), a.attrib.get("rel") or "") for a in nodes[:MAX_LINKS]]
        canonical = list(page.css('link[rel~="canonical"]::attr(href)').getall())
        hreflang = [(a.attrib.get("hreflang"), a.attrib.get("href")) for a in page.css('link[rel~="alternate"][hreflang][href]')]
    else:
        raise ValueError("Unsupported parser")

    seen = set()
    links = []
    for href, anchor, rel in anchors:
        target = web_url(href, source)
        if not target or target == source:
            continue
        key = (target, clean(anchor), clean(rel).lower())
        if key in seen:
            continue
        seen.add(key)
        links.append({"url": target, "anchor": key[1], "rel": key[2].split(),
                      "scope": "same_host" if domain_key(target) == domain_key(source) else "external_host"})
    return {"schema": SCHEMA, "parser_revision": PARSER_REVISION, "source_url": source, "parser": parser,
            "control_signals": p.controls,
            "html_sha256": hashlib.sha256(raw).hexdigest(),
            "title": title, "description": description, "headings": headings,
            "canonical": list(dict.fromkeys(x for h in canonical if (x := web_url(h, source)))),
            "hreflang": [{"language": clean(lang, 40), "url": x} for lang, h in hreflang
                         if (x := web_url(h, source))][:100],
            "links": links, "link_cap_reached": truncated,
            "candidate_urls": sorted({x["url"] for x in links if x["scope"] == "external_host"}),
            "limitations": LIMITATIONS + ["same_host collapses www only; subdomains require review",
                                          "URLs are syntactic leads, not DNS-verified public hosts",
                                          "relative links resolved against supplied URL; HTML base not applied",
                                          "control counts are markup signals only, not proof of visible or working features"]}

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("html", type=Path)
    p.add_argument("--source-url", required=True)
    p.add_argument("--date", required=True, help="Actual source observation date YYYY-MM-DD")
    p.add_argument("--parser", choices=("stdlib", "scrapling"), default="stdlib")
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--domains-output", type=Path, help="Optional URL list for existing discovery.py import --kind domains")
    args = p.parse_args(argv)
    try:
        if dt.date.fromisoformat(args.date).isoformat() != args.date or args.date > dt.date.today().isoformat():
            raise ValueError("Invalid or future observation date")
        paths = [args.html.resolve(), args.output.resolve()]
        if args.domains_output:
            paths.append(args.domains_output.resolve())
        if len(set(paths)) != len(paths):
            raise ValueError("Input and output paths must be different")
        with args.html.open("rb") as f:
            raw = f.read(MAX_BYTES + 1)
        result = parse_page(raw, args.source_url, args.parser)
        result["observed_date"] = args.date
        # Output contains only extracted evidence, never raw HTML or cookies.
        for path, content in [(args.output, json.dumps(result, ensure_ascii=False, indent=2) + "\n")] + (
                [(args.domains_output, "\n".join(result["candidate_urls"]) + ("\n" if result["candidate_urls"] else ""))]
                if args.domains_output else []):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        print(json.dumps({"scope": "DISCOVERY_ONLY", "candidate_urls": len(result["candidate_urls"]),
                          "links": len(result["links"]), "parser": args.parser, "output": str(args.output)}))
        return 0
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
