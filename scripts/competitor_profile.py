#!/usr/bin/env python3
"""Advisory competitor tool-route and interaction-signal inventory; no network or decisions."""
from __future__ import annotations
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

from collect_pages import atomic_json
from page_evidence import SCHEMA, web_url, domain_key

ADMIN = r"\b(?:privacy|terms|cookie|contact|about|login|log in|sign in|signup|register|account|pricing|donate|support)\b"
DOCS = r"\b(?:blog|docs|documentation|guide|tutorial|cheat sheet|changelog|faq|article|learn|help|reference)\b"
DIRECTORY = {"tools", "all tools", "calculators", "all calculators", "resources", "categories", "tool directory", "toolbox"}
TOOL = r"\b(?:calculator|calculat\w*|converter|convert\w*|generator|generat\w*|editor|viewer|inspector|tester|checker|planner|simulator|compress\w*|resize\w*|detector|analy[sz]\w*|validator|formatter|splitter|merger|subsetter|tuner|maker)\b"

def words(s):
    return " ".join(re.findall(r"[a-z0-9]+", str(s or "").casefold()))

def route_hint(url, anchor):
    p = urlsplit(url)
    segments = [words(x) for x in p.path.split("/") if x]
    title = words(anchor)
    tail = segments[-1] if segments else ""
    # Explicit document sections beat keywords embedded in a title/slug.
    if re.search(ADMIN, " ".join(segments) + " " + title):
        return "account_or_information"
    if re.search(DOCS, " ".join(segments) + " " + title):
        return "documentation_or_content"
    if tail in DIRECTORY or title in DIRECTORY:
        return "directory_or_category"
    if re.search(TOOL, tail + " " + title):
        return "possible_tool_route"
    return "unclear_navigation"

def profile(row):
    if not isinstance(row, dict) or row.get("schema") != SCHEMA:
        return {"observation":"unknown","reason":"unsupported_evidence"}
    if row.get("fetch_status") != "observed" or row.get("http_status") != 200:
        return {"source_url":row.get("source_url"),"observation":"unknown","reason":"no_successful_http_observation"}
    source = row.get("source_url")
    if not source or web_url(source)!=source or row.get("final_url")!=source:
        return {"observation":"unknown","reason":"invalid_source"}
    groups={}
    for link in row.get("links", []):
        if not isinstance(link,dict):
            continue
        url=link.get("url")
        if not isinstance(url,str) or web_url(url)!=url or domain_key(url)!=domain_key(source) or url==source:
            continue
        anchor=str(link.get("anchor") or "")[:300]
        item=groups.setdefault(url,{"url":url,"anchors":[]})
        if anchor and anchor not in item["anchors"] and len(item["anchors"])<5:
            item["anchors"].append(anchor)
    order={"account_or_information":0,"documentation_or_content":1,"directory_or_category":2,"possible_tool_route":3,"unclear_navigation":4}
    routes=[]
    for url,item in groups.items():
        hints=[route_hint(url,a) for a in (item["anchors"] or [""])]
        # Conflicting navigation labels are retained, not treated as verified features.
        item["route_hint"]=min(hints,key=order.get)
        item["conflicting_hints"]=len(set(hints))>1
        routes.append(item)
    routes.sort(key=lambda r:(r["route_hint"]!="possible_tool_route",r["url"]))
    counts=Counter(r["route_hint"] for r in routes)
    signals=row.get("control_signals")
    if not isinstance(signals,dict):
        signals=None
    return {"source_url":source,"observation":"static_inventory","observed_at":row.get("observed_at"),
            "html_sha256":row.get("html_sha256"),"parser":row.get("parser"),
            "title":row.get("title"),"headings":row.get("headings",[]),
            "cache_hit":bool(row.get("cache_hit")),"link_cap_reached":bool(row.get("link_cap_reached")),
            "control_signals":signals,"route_counts":dict(sorted(counts.items())),
            "routes":routes,"ai_preflight":"NOT_ASSESSED","traffic":None,
            "limitations":["route hints from URL and anchor only; actual features and page status unverified",
                           "controls are raw markup, not visible, functional or client-side-only proof",
                           "no auto navigation, no ranking/traffic claims, no automatic AI or business decision",
                           "missing markup may be client-rendered; do not infer absence"]}

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--evidence",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args(argv)
    try:
        if a.evidence.resolve()==a.output.resolve():
            raise ValueError("Separate input and output required")
        with a.evidence.open("rb") as f:
            raw=f.read(20*1024*1024+1)
        if len(raw)>20*1024*1024:
            raise ValueError("Input exceeds 20 MiB")
        obj=json.loads(raw)
        rows=obj.get("results",[obj])
        if not isinstance(rows,list) or not 1<=len(rows)<=10:
            raise ValueError("Expected 1-10 observations")
        results=[profile(r) for r in rows]
        atomic_json(a.output,{"scope":"ADVISORY_COMPETITOR_INVENTORY","results":results})
        print(json.dumps({"pages":len(results),"possible_tool_routes":sum(r.get("route_counts",{}).get("possible_tool_route",0) for r in results)}))
        return 0
    except (OSError,ValueError,TypeError,AttributeError) as exc:
        print("ERROR:",exc,file=sys.stderr)
        return 2

if __name__=="__main__":
    raise SystemExit(main())
