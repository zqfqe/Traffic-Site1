#!/usr/bin/env python3
"""Reuse public-page-evidence-v1 for advisory SEO and exact backlink observations.

Never fetches a URL, changes a ledger, asserts a missing backlink, or replaces owner-site audits.
Input must be a trusted local evidence file.
"""
from __future__ import annotations
import argparse
import datetime as dt
import json
from pathlib import Path
import re
import sys

from page_evidence import SCHEMA, web_url
from collect_pages import atomic_json

def observed(row):
    if not isinstance(row, dict) or row.get("schema") != SCHEMA:
        return False
    if row.get("fetch_status") != "observed" or row.get("http_status") != 200:
        return False
    try:
        stamp = dt.datetime.fromisoformat(row["observed_at"])
        return (stamp.tzinfo is not None and stamp <= dt.datetime.now(dt.timezone.utc)
                and row["observed_date"] == stamp.date().isoformat()
                and bool(re.fullmatch("[a-f0-9]{64}", row["html_sha256"]))
                and web_url(row["source_url"]) == row["source_url"]
                and row["source_url"] == row["final_url"]
                and row["parser"] in ("stdlib", "scrapling")
                and all(isinstance(row.get(k), list) for k in ("links", "headings", "canonical", "hreflang")))
    except (KeyError, TypeError, ValueError):
        return False

def evidence_view(row, targets=()):
    if not observed(row):
        return {"source_url": row.get("source_url") if isinstance(row, dict) else None,
                "observation": "blocked_or_unknown", "reason": "not_successful_online_observation"}
    base = {k: row[k] for k in ("source_url", "final_url", "observed_at", "observed_date", "html_sha256", "parser", "http_status")}
    links = [x for x in row["links"] if isinstance(x, dict) and isinstance(x.get("url"), str)
             and isinstance(x.get("anchor"), str) and isinstance(x.get("rel"), list)]
    base.update(observation="observed_static", cache_hit=bool(row.get("cache_hit")),
                link_cap_reached=bool(row.get("link_cap_reached")),
                seo_reference={"title":row.get("title"), "description":row.get("description"),
                               "headings":row["headings"], "canonical":row["canonical"],
                               "hreflang":row["hreflang"],
                               "internal_links":[x for x in links if x.get("scope")=="same_host"]},
                backlink_reference=[{"target_url": target, "observation": "href_present_static" if matches else "unknown",
                                     "matches": matches}
                                    for target in targets
                                    for matches in [[x for x in links if x["url"] == target]]],
                limitations=["derived static evidence, not a live recheck, indexation or crawler permission",
                             "no schema, sitemap, reciprocal hreflang, render or visibility validation",
                             "missing match is unknown; never mark backlink lost or verified automatically",
                             "historical observation retains original timestamp; www and scheme are not interchangeable"])
    return base

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--evidence",type=Path,required=True)
    p.add_argument("--target",action="append",default=[])
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args(argv)
    try:
        if a.evidence.resolve()==a.output.resolve():
            raise ValueError("Output must be separate from input")
        targets=list(dict.fromkeys(web_url(x) for x in a.target))
        if None in targets or len(targets)>20:
            raise ValueError("1-20 valid target URLs when supplied")
        with a.evidence.open("rb") as f:
            raw=f.read(20*1024*1024+1)
        if len(raw)>20*1024*1024:
            raise ValueError("Evidence exceeds 20 MiB")
        obj=json.loads(raw)
        rows=obj.get("results",[obj])
        if not isinstance(rows,list) or len(rows)>10:
            raise ValueError("Expected 1-10 page observations")
        result=[evidence_view(row,targets) for row in rows]
        atomic_json(a.output,{"scope":"ADVISORY_REUSE_ONLY","results":result})
        print(json.dumps({"observed":sum(x["observation"]=="observed_static" for x in result),
                          "rows":len(result),"output":str(a.output)}))
        return 0
    except (OSError,ValueError,KeyError,TypeError,AttributeError) as exc:
        print("ERROR:",exc,file=sys.stderr)
        return 2

if __name__=="__main__":
    raise SystemExit(main())
