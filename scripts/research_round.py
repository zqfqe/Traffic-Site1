#!/usr/bin/env python3
"""Resume a defensible evidence check and find batch discovery inputs offline."""
import argparse
from collections import Counter
from datetime import date, timedelta
from decimal import Decimal
import json
from pathlib import Path

from discovery import DEFAULT, ROOT, country, host, load, seeds
from traffic_site import read_table


def current_decisions(decisions, as_of):
    latest = {}
    for row in decisions:
        project = row["project_id"]
        seen = row["decision_date"]
        if seen <= as_of and (project not in latest or seen >= latest[project]["decision_date"]):
            latest[project] = row
    return latest


def round_plan(decisions, candidates, evidence, observations, checks, market, as_of,
               lookback=3, evidence_age=90, limit=5):
    country(market)
    today = date.fromisoformat(as_of)
    recent_start = (today - timedelta(days=lookback - 1)).isoformat()
    earliest_evidence = (today - timedelta(days=evidence_age)).isoformat()
    latest = current_decisions(decisions, as_of)
    market_projects = {row["project_id"] for row in candidates if row["target_country"] == market}
    recent = [row for row in latest.values()
              if recent_start <= row["decision_date"] and row["project_id"] in market_projects]
    selected = []
    skipped = []
    for check in checks:
        if check["country"] != market:
            continue
        project = check["project_id"]
        decision = latest.get(project, {})
        if project not in market_projects or decision.get("decision_id") != check["decision_id"]:
            skipped.append({"project_id": project, "reason": "decision_changed_or_market_unconfirmed"})
        elif decision["status"] not in ("PENDING_OTHER_EVIDENCE", "PENDING_NEW_ENTRANT_VALIDATION"):
            skipped.append({"project_id": project, "reason": "not_pending"})
        elif not check["created_on"] <= as_of <= check["review_until"]:
            skipped.append({"project_id": project, "reason": "outside_review_window"})
        elif any(row["project_id"] == project and row["country"] == market
                 and row["tool_page_url"] == check["url"]
                 and check["created_on"] <= row["observed_date"] <= as_of
                 and check["report"].casefold() in row["source_report"].casefold()
                 and "preview" not in row["source_report"].casefold()
                 for row in evidence):
            skipped.append({"project_id": project, "reason": "matching_report_in_registry_review_it_first"})
        else:
            selected.append(check)

    pages = {}
    for row in evidence:
        if (row["country"] != market or row["role"] != "HEAD" or not row["tool_page_url"]
                or not row["source_reference"] or "organic research pages" not in row["source_report"].casefold()
                or "preview" in row["source_report"].casefold()
                or not earliest_evidence <= row["observed_date"] <= as_of
                or not row["tool_page_traffic_est"] or Decimal(row["tool_page_traffic_est"]) <= 0):
            continue
        url = row["tool_page_url"]
        existing = pages.get(url)
        if existing is None or row["observed_date"] >= existing["observed_date"]:
            pages[url] = row
    page_rows = sorted(pages.values(), key=lambda r: -Decimal(r["tool_page_traffic_est"]))
    seed_domains = set()
    page_seeds = []
    for row in page_rows:
        domain = host(row["tool_page_url"])
        if domain in seed_domains:
            continue
        seed_domains.add(domain)
        page_seeds.append({key: row[key] for key in ("tool_page_url", "tool_page_traffic_est",
                           "project_id", "observed_date", "source_report", "source_reference")})

    return {
        "country": market, "as_of": as_of,
        "recent_projects": {
            "from": recent_start, "distinct": len(recent),
            "decision_counts": dict(Counter(row["status"] for row in recent)),
            "demand_checked": sum(row["demand_verified"] == "yes" for row in recent),
            "demand_and_serp_checked": sum(row["demand_verified"] == row["serp_verified"] == "yes" for row in recent),
        },
        "next_checks": selected[:2],
        "other_pending_checks": len(selected[2:]),
        "skipped_checks": skipped,
        "page_seeds": page_seeds[:limit],
        "domain_seeds": seeds(evidence, observations, market, as_of, evidence_age)[:limit],
        "scope": "Existing projects and discovery inputs only. Verify intent and source scope; "
                 "page seeds do not prove non-brand demand. No purchase decision or automatic report request.",
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--country", default="US")
    parser.add_argument("--as-of", default=date.today().isoformat())
    parser.add_argument("--lookback", type=int, default=3)
    parser.add_argument("--max-age", type=int, default=90)
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data")
    parser.add_argument("--store", type=Path)
    args = parser.parse_args(argv)
    if min(args.lookback, args.limit) < 1 or args.max_age < 0:
        parser.error("lookback and limit must be positive, max-age nonnegative")
    folder = args.data_dir / "discovery"
    manifest = folder / "active-checks.json"
    checks = json.loads(manifest.read_text(encoding="utf-8"))["checks"] if manifest.exists() else []
    result = round_plan(
        read_table("decisions", args.data_dir), read_table("candidates", args.data_dir),
        read_table("evidence", args.data_dir), load(args.store or folder / DEFAULT.name), checks,
        args.country, args.as_of, args.lookback, args.max_age, args.limit,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
