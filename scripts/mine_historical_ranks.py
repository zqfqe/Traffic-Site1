#!/usr/bin/env python3
"""Mine hash-verified historical headerless Semrush exports without re-requesting them.

Use the existing audit's verified keyword/URL/sample estimates; only the
inspected 10/11-column format is eligible for KD and numeric rank review.
The 12-column format is deliberately excluded from KD/CPC classification.
Raw reports and keyword output remain private.
"""
from __future__ import annotations
import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path
from audit_rank_exports import read_catalog, parse_original, AuditError

def number(s):
    if not re.fullmatch(r"\d+(?:\.\d+)?",s.strip()):
        return None
    return Decimal(s.strip())

def mine(specs, source_dir):
    sources, missing = [], []
    winners = {}
    for spec in specs:
        path=source_dir/spec["source_filename"]
        if not path.is_file():
            missing.append(spec["source_id"])
            continue
        audit,_=parse_original(path,spec)  # SHA, URL host, shape, counts, audited sample totals.
        sources.append(audit)
        if int(spec["expected_columns"]) not in (10,11) or int(spec["traffic_column_index"])!=4:
            audit["review_status"]="UNSUPPORTED_RANK_KD_LAYOUT"
            continue
        audit["review_status"]="NUMERIC_RANK_KD_LAYOUT"
        for row in csv.reader(path.read_text(encoding="utf-8-sig").splitlines(),delimiter="\t"):
            rank,kd=number(row[2]),number(row[7])
            if rank is None or rank != int(rank) or not 1<=rank<=20 or kd is None or not 0<=kd<=29:
                continue
            keyword=" ".join(row[0].casefold().split())
            if not keyword:
                continue
            # Do not conflate distinct report snapshots, domains, countries or URLs.
            key=(spec["domain"],spec["scope_country"],spec["report_snapshot_date"],row[-2].strip(),keyword)
            traffic=Decimal(row[4].replace(",","").strip())
            cpc=number(row[8]) if len(row)==11 else None
            item=dict(keyword=row[0],rank=int(rank),kd=str(kd),cpc_report_value=str(cpc) if cpc is not None else None,
                      cpc_currency=None,traffic=traffic,source_id=spec["source_id"])
            old=winners.get(key)
            if old is None or (traffic,-int(rank))>(old["traffic"],-old["rank"]):
                winners[key]=item
    groups=defaultdict(list)
    for key,row in winners.items():
        groups[key[:4]].append(row)
    pages=[]
    for (domain,country,date,url),rows in groups.items():
        total=sum((r["traffic"] for r in rows),Decimal(0))
        top=sorted(rows,key=lambda r:(-r["traffic"],r["rank"],r["keyword"]))[:10]
        pages.append(dict(domain=domain,country=country,date=date,url=url,unique_low_kd_numeric_rank_rows=len(rows),
                          rank_row_sample_traffic_est=str(total),
                          top_keywords=[dict(r,traffic=str(r["traffic"])) for r in top],
                          review_status="UNREVIEWED_INTENT_EXISTING_SITE_OVERLAP_AND_PAGE_TRAFFIC"))
    pages.sort(key=lambda r:(-Decimal(r["rank_row_sample_traffic_est"]),r["domain"],r["url"]))
    return dict(sources=sources,missing_source_ids=missing,verified_raw_rows=sum(r["raw_rows"] for r in sources),
                low_kd_rank_rows=len(winners),page_count=len(pages),pages=pages,
                warning="Historical discovery leads only. Ranking-row sample sums are not page/domain traffic. CPC currency unverified; no high-CPC claims. SERP feature positions excluded. Check existing sites and historic decisions before reopening. No GO or automatic evidence update.")

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-dir",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args(argv)
    try:
        specs=read_catalog()
        if any(a.output.resolve()==(a.source_dir/s["source_filename"]).resolve() for s in specs):
            raise AuditError("Output cannot overwrite an original")
        result=mine(specs,a.source_dir)
        if not result["sources"]:
            raise AuditError("No catalog originals available")
        a.output.parent.mkdir(parents=True,exist_ok=True)
        a.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print(json.dumps({k:result[k] for k in ("verified_raw_rows","low_kd_rank_rows","page_count","missing_source_ids")},ensure_ascii=False))
        return 0
    except (AuditError,ValueError,OSError,InvalidOperation,csv.Error) as exc:
        print("ERROR:",exc,file=sys.stderr)
        return 2

if __name__=="__main__":
    raise SystemExit(main())
