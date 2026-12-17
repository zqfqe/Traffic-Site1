"""Offline first-party operating feedback; never fetch or publish account data."""
from __future__ import annotations
import argparse
import csv
from collections import defaultdict
from datetime import date
from decimal import Decimal
import json
from pathlib import Path
from verification import num

FIELDS = ("site_id","tool_family","country","month","launch_month","human_pageviews",
          "ad_revenue_usd","cash_cost_usd","maintenance_hours","organic_clicks","source")
METRICS = FIELDS[5:10]

def month(v):
    d = date.fromisoformat(v+"-01")
    if d.isoformat()[:7] != v:
        raise ValueError("expected YYYY-MM")
    return d

def load(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if tuple(reader.fieldnames or []) != FIELDS:
            raise ValueError("incorrect header")
        rows, seen = [], set()
        for row in reader:
            if None in row or any(v is None for v in row.values()):
                raise ValueError("malformed row")
            if not all(row[k].strip() for k in ("site_id","tool_family","country","month","launch_month","source")):
                raise ValueError("missing scope/source")
            if len(row["country"]) != 2 or not row["country"].isupper() or row["country"] == "ZZ":
                raise ValueError("specific country required; no global overlap")
            if month(row["month"]) < month(row["launch_month"]):
                raise ValueError("report before launch")
            key = (row["site_id"],row["tool_family"],row["country"],row["month"])
            if key in seen:
                raise ValueError("duplicate monthly slice")
            seen.add(key)
            for k in METRICS:
                row[k] = num(row[k]) if row[k].strip() else None
            if row["human_pageviews"] == 0 and row["ad_revenue_usd"] not in (0,None):
                raise ValueError("positive ad revenue with zero denominator")
            rows.append(row)
        return rows

def summary(rows):
    groups = defaultdict(list)
    for r in rows:
        groups[r["country"],r["tool_family"],r["month"]].append(r)
    out=[]
    def rounded(n): return float(round(n,2))
    for (country,family,period), rs in sorted(groups.items()):
        pairs=[r for r in rs if r["human_pageviews"] is not None and r["ad_revenue_usd"] is not None]
        pv=sum(r["human_pageviews"] for r in pairs)
        revenue=sum(r["ad_revenue_usd"] for r in pairs)
        comparable=[r for r in rs if r["ad_revenue_usd"] is not None and r["cash_cost_usd"] is not None]
        net=sum(r["ad_revenue_usd"]-r["cash_cost_usd"] for r in comparable)
        out.append({"country":country,"tool_family":family,"month":period,
                    "site_count":len({r["site_id"] for r in rs}),"rows":len(rs),
                    "rpm_paired_rows":len(pairs),"page_rpm_usd":rounded(revenue*1000/pv) if pv else None,
                    "net_paired_rows":len(comparable),"cash_net_usd":rounded(net) if comparable else None,
                    "coverage":{k:sum(r[k] is not None for r in rs) for k in METRICS},
                    "maintenance_hours":rounded(sum(r["maintenance_hours"] for r in rs if r["maintenance_hours"] is not None)) if any(r["maintenance_hours"] is not None for r in rs) else None})
    # Compare cohort age months rather than unequal reporting windows.
    cohorts=defaultdict(list)
    for r in rows:
        current, launch = month(r["month"]), month(r["launch_month"])
        age=(current.year-launch.year)*12+current.month-launch.month
        if age in (3,6):
            cohorts[r["country"],r["tool_family"],age].append(r)
    age_out=[]
    for (country,family,age),rs in sorted(cohorts.items()):
        measured=[r for r in rs if r["organic_clicks"] is not None]
        age_out.append({"country":country,"tool_family":family,"age_months":age,
                        "slices":len(rs),"measured_click_slices":len(measured),
                        "mean_monthly_organic_clicks":rounded(sum(r["organic_clicks"] for r in measured)/len(measured)) if measured else None})
    return {"status":"MEASURED_INPUT" if rows else "UNKNOWN_NO_ACTUAL_DATA","groups":out,"cohorts":age_out,
            "warning":"Partial coverage is not a whole portfolio total. Monthly cohorts approximate 90/180-day age. No causal claim or forecast; private output only."}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path)
    a=p.parse_args()
    print(json.dumps(summary(load(a.input)),ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
