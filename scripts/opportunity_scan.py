#!/usr/bin/env python3
"""Extract review-ready opportunities from real Semrush Pages/Positions exports.

No network calls or inferred traffic. All keyword rows remain unverified intent
unless an explicit analyst-approved keyword list is provided.
"""
from __future__ import annotations
import argparse
import datetime as dt
import json
import re
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit
from import_semrush import parse_export
from traffic_site import normalize_domain

def url_key(url):
    u = urlsplit(url)
    if u.scheme.lower() not in {"http", "https"} or not u.hostname:
        raise ValueError("Absolute HTTP(S) page URL required")
    # Preserve path case, query string and trailing slash; never merge distinct pages.
    return urlunsplit((u.scheme.lower(), u.netloc.lower(), u.path or "/", u.query, ""))

def num(value):
    return Decimal(value) if value not in ("", None) else None

def keyword_key(s):
    return " ".join(s.casefold().split())

def money(x):
    return str(x) if x is not None else None

from policy import DISCOVERY

def scan(pages, positions, max_kd=DISCOVERY["kd_priority"], min_cpc=Decimal(str(DISCOVERY["commercial_cpc_usd"])), approved=None):
    grouped = defaultdict(dict)
    page_rows = {}
    skipped = 0
    for r in pages:
        if r["review_flags"]:
            skipped += 1
            continue
        try:
            key = url_key(r["url"])
        except ValueError:
            skipped += 1
            continue
        old = page_rows.get(key)
        if old is None or (num(r["traffic_est"]) or Decimal(0)) > (num(old["traffic_est"]) or Decimal(0)):
            page_rows[key] = r
    for r in positions:
        if r["review_flags"] or not r["keyword"].strip():
            skipped += 1
            continue
        try:
            key = url_key(r["url"])
        except ValueError:
            skipped += 1
            continue
        k = keyword_key(r["keyword"])
        prior = grouped[key].get(k)
        def score(x):
            rank = num(x["position"])
            return (-(rank if rank is not None else Decimal("10000")), num(x["traffic_est"]) or Decimal(0))
        if prior is None or score(r) > score(prior):
            grouped[key][k] = r
    result = []
    for key in sorted(set(page_rows) | set(grouped)):
        p = page_rows.get(key, {})
        rows = list(grouped[key].values())
        low = [r for r in rows if num(r["kd"]) is not None and 0 <= num(r["kd"]) <= max_kd
               and num(r["position"]) is not None and 1 <= num(r["position"]) <= 20]
        high = [r for r in low if num(r.get("cpc")) is not None and num(r["cpc"]) >= min_cpc]
        def summarize(r):
            k = keyword_key(r["keyword"])
            return dict(keyword=r["keyword"], position=r["position"], kd=r["kd"], cpc=r.get("cpc") or None,
                        volume=r["volume"] or None, rank_row_traffic_est=r["traffic_est"] or None,
                        intent_review="ANALYST_APPROVED" if approved is not None and (key,k) in approved else "UNREVIEWED",
                        source_row=r["source_row"])
        def rank(r):
            return (-(num(r.get("cpc")) or Decimal(0)), -(num(r["traffic_est"]) or Decimal(0)), keyword_key(r["keyword"]))
        result.append(dict(url=key, pages_traffic_est=p.get("traffic_est") or None,
                           pages_keyword_count=p.get("page_keywords") or None,
                           distinct_sample_keywords=len(rows), low_kd_top20_count=len(low),
                           low_kd_high_cpc_top20_count=len(high), missing_cpc_count=sum(num(r.get("cpc")) is None for r in rows),
                           low_kd_keywords=[summarize(r) for r in sorted(low,key=rank)],
                           page_review="UNVERIFIED_TOOL_AND_NONBRAND",
                           priority="HIGH_CPC_REVIEW" if high else "LOW_KD_REVIEW" if low else "PAGES_REVIEW"))
    result.sort(key=lambda r:(-r["low_kd_high_cpc_top20_count"],-(num(r["pages_traffic_est"]) or Decimal(0)),
                              -r["low_kd_top20_count"],r["url"]))
    return result, skipped

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--domain",required=True)
    p.add_argument("--country",required=True)
    p.add_argument("--date",required=True)
    p.add_argument("--pages",type=Path)
    p.add_argument("--positions",type=Path)
    p.add_argument("--max-kd",type=int,default=DISCOVERY["kd_priority"])
    p.add_argument("--min-cpc",type=Decimal,default=Decimal(str(DISCOVERY["commercial_cpc_usd"])))
    p.add_argument("--cpc-currency",choices=["USD"],help="Required for high-CPC classification; verify source currency before declaring USD")
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args(argv)
    try:
        if not (a.pages or a.positions):
            raise ValueError("At least one actual Pages or Positions export is required")
        if not re.fullmatch("[A-Z]{2}",a.country) or dt.date.fromisoformat(a.date).isoformat()!=a.date:
            raise ValueError("Explicit country and ISO report date required")
        if not 0<=a.max_kd<=100 or not a.min_cpc.is_finite() or a.min_cpc<0:
            raise ValueError("Invalid thresholds")
        pages,pm=parse_export(a.pages,"pages",a.domain) if a.pages else ([],None)
        pos,km=parse_export(a.positions,"positions",a.domain) if a.positions else ([],None)
        if a.cpc_currency!="USD":
            # Preserve raw import provenance but do not compare unknown-currency CPC against USD.
            pos=[dict(r,cpc="") for r in pos]
        rows,skipped=scan(pages,pos,a.max_kd,a.min_cpc)
        report=dict(domain=normalize_domain(a.domain),country=a.country,date=a.date,
                    thresholds=dict(max_kd=a.max_kd,min_cpc_usd=str(a.min_cpc),cpc_currency=a.cpc_currency),
                    sources=dict(pages=pm,positions=km),skipped_flagged_rows=skipped,
                    count=len(rows),opportunities=rows,
                    warning="Discovery review only. Page estimates are separate from rank-row samples. No inferred nonbrand/tool traffic, summed volume, RPM, maturity, or GO. Review actual page intent, brand terms, country/date/currency, SERP and existing registry before promotion.")
        if any(a.output.resolve()==x.resolve() for x in (a.pages,a.positions) if x):
            raise ValueError("Output cannot overwrite source")
        a.output.parent.mkdir(parents=True,exist_ok=True)
        a.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print(json.dumps({"count":len(rows),"skipped_flagged_rows":skipped,"output":str(a.output)},ensure_ascii=False))
        return 0
    except (ValueError,OSError,ArithmeticError) as exc:
        print("ERROR:",exc,file=sys.stderr)
        return 2

if __name__=="__main__":
    raise SystemExit(main())
