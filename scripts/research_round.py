#!/usr/bin/env python3
"""Resume a defensible evidence check and find batch discovery inputs offline."""
import argparse
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
import json
from pathlib import Path

from discovery import DEFAULT, ROOT, country, host, load, save, seeds, queue
from traffic_site import read_table
from policy import POLICY, DISCOVERY, threshold
from verification import verify_request, read_records


def current_decisions(decisions, as_of):
    latest = {}
    for row in decisions:
        project = row["project_id"]
        seen = row["decision_date"]
        if seen <= as_of and (project not in latest or seen >= latest[project]["decision_date"]):
            latest[project] = row
    return latest


def check_queue(checks, latest, market_projects, evidence, market, as_of, verifications=(), sources=()):
    ready, waiting, received, skipped = [], [], [], []
    proofs = {r["decision_id"]: r for r in verifications}
    source_map = {r["source_id"]:r for r in sources}
    keys = set()
    for check in checks:
        if check["country"] != market:
            continue
        project = check["project_id"]
        check_id = check.get("check_id")
        key = (market, check["url"], check["report"].casefold(), check.get("scope", "").casefold())
        if key in keys:
            raise ValueError(f"Duplicate report scope: {key}")
        keys.add(key)

        status = check.get("status", "ready")
        if status not in {"ready", "requested", "received", "completed"}:
            raise ValueError(f"Invalid report state: {status}")
        if status != "ready":
            state_date = date.fromisoformat(check["status_on"])
            if state_date.isoformat() > as_of:
                status = "ready"
            elif not check.get("status_source"):
                raise ValueError(f"Report state requires a source: {check_id}")
        decision = latest.get(project, {})
        detail = {"project_id": project}
        if check_id:
            detail["check_id"] = check_id

        if project not in market_projects:
            reason = "market_unconfirmed"
        elif decision.get("status") not in ("PENDING_OTHER_EVIDENCE", "PENDING_NEW_ENTRANT_VALIDATION"):
            reason = "not_pending"
        elif status == "completed":
            reason = "already_completed"
        elif check["created_on"] > as_of:
            reason = "outside_review_window"
        else:
            matched = next((row for row in reversed(evidence)
                            if row["project_id"] == project and row["country"] == market
                            and row["tool_page_url"] == check["url"]
                            and check["created_on"] <= row["observed_date"] <= as_of
                            and check["report"].casefold() in row["source_report"].casefold()
                            and "preview" not in row["source_report"].casefold()), None)
            if matched is not None:
                reason = "matching_report_in_registry_review_it_first"
                received.append({**check, "registry_source": matched.get("source_reference")})
            elif status == "received":
                reason = "received_review_first"
                received.append(check)
            elif status == "requested":
                reason = "awaiting_report_no_duplicate_request"
                waiting.append(check)
            elif decision.get("decision_id") != check["decision_id"]:
                reason = "decision_changed_or_market_unconfirmed"
            elif as_of > check["review_until"]:
                reason = "outside_review_window"
            else:
                # Legacy ready checks remain reviewable but cannot become new user requests.
                proof = proofs.get(check["decision_id"])
                try:
                    if not proof:
                        raise ValueError("missing structured request proof")
                    verify_request(proof, source_map, as_of, check)
                    ready.append(check)
                    continue
                except (ValueError, KeyError, TypeError, ArithmeticError) as exc:
                    reason = "request_evidence_incomplete: " + str(exc)
        skipped.append({**detail, "reason": reason})
    return ready, waiting, received, skipped


def round_summary(records, market, as_of):
    # Comparable windows use explicit finish times and the same target country.
    seen = set()
    selected = []
    for row in records:
        round_id = row["round_id"]
        if round_id in seen:
            raise ValueError(f"Duplicate round ID: {round_id}")
        seen.add(round_id)
        finished = datetime.fromisoformat(row["finished_at"])
        if finished.utcoffset() != timedelta(hours=8):
            raise ValueError("Round finish time must specify UTC+08:00")
        for key in ("elapsed_seconds", "manual_report_requests"):
            value = row[key]
            if value is not None and (type(value) is not int or value < 0):
                raise ValueError(f"{key} must be a nonnegative integer or null")
        for key in ("reused_projects", "closed_checks", "progressed_projects"):
            ids = row[key]
            if not isinstance(ids, list) or any(not isinstance(value, str) or not value for value in ids):
                raise ValueError(f"{key} must be a list of identifiers")
        if not row["source"]:
            raise ValueError("Round needs a research record or source")
        if row["country"] == market and finished.date().isoformat() <= as_of:
            selected.append(row)

    recent = sorted(selected, key=lambda row: row["finished_at"], reverse=True)[:POLICY["research_metrics"]["comparison_rounds"]]
    reused = {project for row in recent for project in row["reused_projects"]}
    closed = {check for row in recent for check in row["closed_checks"]}
    progressed = {project for row in recent for project in row["progressed_projects"]}
    measured = [row for row in recent if row["elapsed_seconds"] is not None]
    time_total = sum(row["elapsed_seconds"] for row in measured)
    timed_progress = {project for row in measured for project in row["progressed_projects"]}
    request_counts = [row["manual_report_requests"] for row in recent if row["manual_report_requests"] is not None]
    metrics = {}
    for field in ("verified_mature_domains", "verified_keyword_clusters", "qualified_followers", "effective_request_checks", "go_projects", "screened_follower_domains"):
        known = [r for r in recent if field in r]
        for r in known:
            if not isinstance(r[field], list) or any(not isinstance(x,str) or not x for x in r[field]):
                raise ValueError(f"invalid round metric: {field}")
        values = {x for r in known for x in r[field]}
        timed = [r for r in known if r["elapsed_seconds"] is not None]
        seconds = sum(r["elapsed_seconds"] for r in timed)
        timed_values = {x for r in timed for x in r[field]}
        metrics[field] = {"distinct": len(values) if known else None, "recorded_rounds":len(known),
                          "per_hour": round(len(timed_values)*3600/seconds,2) if seconds else None}
    paired = [r for r in recent if r.get("manual_report_requests") is not None and "effective_request_checks" in r]
    paired_requests = sum(r["manual_report_requests"] for r in paired)
    effective = {x for r in paired for x in r["effective_request_checks"]}
    screened = {x for r in recent if "screened_follower_domains" in r and "qualified_followers" in r for x in r["screened_follower_domains"]}
    qualified = {x for r in recent if "screened_follower_domains" in r and "qualified_followers" in r for x in r["qualified_followers"]} & screened
    return {
        "user_request_effective_ratio": round(len(effective)/paired_requests,4) if paired_requests and len(effective)<=paired_requests else None,
        "follower_screen_qualified_ratio": round(len(qualified)/len(screened),4) if screened else None,
        "outcomes": metrics, "recorded_rounds": len(recent), "comparison_target": POLICY["research_metrics"]["comparison_rounds"],
        "round_ids": [row["round_id"] for row in recent],
        "reused_projects": len(reused), "closed_checks": len(closed), "progressed_projects": len(progressed),
        "timed_rounds": len(measured),
        "seconds_per_progressed_project": round(time_total / len(timed_progress), 1) if timed_progress else None,
        "manual_report_requests": sum(request_counts) if request_counts else None,
        "rounds_with_request_counts": len(request_counts),
    }


def evidence_worklist(latest, candidates, evidence, market, as_of, limit):
    """Advisory offline worklist; never generates a user report request or a GO."""
    projects = {r["project_id"] for r in candidates if r["target_country"] == market}
    # Show latest known country evidence, not guessed keyword or traffic values.
    by_project = {}
    for r in evidence:
        if r["country"] == market and r["observed_date"] <= as_of and r.get("source_reference"):
            by_project.setdefault(r["project_id"], []).append(r)
    eligible = []
    for pid in projects:
        d = latest.get(pid, {})
        if d.get("status") not in {"PENDING_OTHER_EVIDENCE", "PENDING_NEW_ENTRANT_VALIDATION"}:
            continue
        if d.get("demand_verified") != "yes" or d.get("serp_verified") != "yes":
            continue
        refs = sorted(by_project.get(pid, []), key=lambda r: r["observed_date"], reverse=True)
        # Existing decision is authoritative, including explicit defer/no-repeat instructions.
        action = d.get("next_action", "")
        hold = any(v in action.casefold() for v in ("defer","pause","do not repeat","do not request","no repeat","hold","暂缓","暂停","不重复","不重查"))
        eligible.append({
            "priority": "FROZEN_REVIEW_ONLY" if hold else "DECISIVE_GAP_REVIEW",
            "project_id": pid, "decision_id": d["decision_id"], "decision_date": d["decision_date"],
            "status": d["status"], "existing_next_action": action,
            "existing_rationale": d.get("rationale", ""),
            "recent_evidence": [{k: r.get(k, "") for k in
                ("domain", "tool_page_url", "observed_date", "source_report", "source_reference")}
                for r in refs[:3]],
            "instruction": "Read existing decision and evidence; respect defer/no-repeat; no automatic request or reopening."
        })
    eligible.sort(key=lambda r: (r["priority"] != "FROZEN_REVIEW_ONLY", r["decision_date"], r["project_id"]), reverse=True)
    return {"total_demand_and_serp_checked_pending": len(eligible),
            "review_only": eligible[:limit],
            "remaining": max(0, len(eligible)-limit),
            "frozen_review_only":sum(x["priority"]=="FROZEN_REVIEW_ONLY" for x in eligible),
            "other_pending_without_both_checks":sum(latest.get(pid,{}).get("status","").startswith("PENDING") for pid in projects)-len(eligible),
            "warning": "Review list, not a ready queue. Existing decisions and active checks take precedence."}


def registry_baseline(latest, candidates, evidence, checks, records, as_of):
    markets = Counter(r["target_country"] for r in candidates
                      if r.get("role") == "PROJECT" and r.get("target_country"))
    pending = [r for r in latest.values() if r["status"].startswith("PENDING")]
    return {
        "as_of": as_of, "distinct_decided_projects": len(latest),
        "latest_decisions": dict(Counter(r["status"] for r in latest.values())),
        "pending_demand_and_serp_checked": sum(r["demand_verified"] == r["serp_verified"] == "yes" for r in pending),
        "project_rows_by_country": dict(markets),
        "recorded_evidence_rows": len(evidence),
        "recorded_check_states": dict(Counter(r.get("status", "ready") for r in checks)),
        "recorded_rounds": len(records),
        "warning": "Registry coverage, not validated opportunities or measured research speed."
    }


def round_plan(decisions, candidates, evidence, observations, checks, market, as_of,
               lookback=3, evidence_age=DISCOVERY["max_evidence_age_days"], limit=5, records=(), profile=None, verifications=(), sources=()):
    country(market)
    today = date.fromisoformat(as_of)
    recent_start = (today - timedelta(days=lookback - 1)).isoformat()
    earliest_evidence = (today - timedelta(days=evidence_age)).isoformat()
    latest = current_decisions(decisions, as_of)
    market_projects = {row["project_id"] for row in candidates if row["target_country"] == market}
    recent = [row for row in latest.values()
              if recent_start <= row["decision_date"] and row["project_id"] in market_projects]
    ready, waiting, received, skipped = check_queue(checks, latest, market_projects, evidence, market, as_of, verifications, sources)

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
    page_seeds = []
    for row in page_rows:
        page_seeds.append({key: row[key] for key in ("tool_page_url", "tool_page_traffic_est",
                           "project_id", "observed_date", "source_report", "source_reference")})

    known = {}
    for row in candidates:
        if row.get("domain"):
            known.setdefault(host(row["domain"]), []).append(row)
    discovery_rows = queue(observations, known, market, as_of, max_age=evidence_age, profile=profile) if observations else []
    domain_seeds = seeds(evidence, observations, market, as_of, evidence_age, profile)
    preferred = [r for r in domain_seeds if r["priority"] == "TRAFFIC_THRESHOLD_MET"]
    return {
        "profile": profile or DISCOVERY["default_profile"], "profile_threshold":threshold(market,profile),
        "discovery_input_status": "OBSERVATIONS_AVAILABLE" if observations else "DATA_GAP_NO_IMPORTED_OBSERVATIONS",
        "priority_mature_domain_lead_count":len(preferred),
        "country": market, "as_of": as_of,
        "recent_projects": {
            "from": recent_start, "distinct": len(recent),
            "decision_counts": dict(Counter(row["status"] for row in recent)),
            "demand_checked": sum(row["demand_verified"] == "yes" for row in recent),
            "demand_and_serp_checked": sum(row["demand_verified"] == row["serp_verified"] == "yes" for row in recent),
        },
        "registry_baseline": registry_baseline(latest, candidates, evidence, checks, records, as_of),
        "evidence_worklist": evidence_worklist(latest, candidates, evidence, market, as_of, limit),
        "discovery_queue": discovery_rows[:limit],
        "discovery_queue_total": len(discovery_rows),
        "next_checks": ready[:DISCOVERY["active_check_limit"]],
        "other_pending_checks": max(0,len(ready)-DISCOVERY["active_check_limit"]),
        "awaiting_reports": waiting,
        "reports_to_review": received,
        "research_performance": round_summary(records, market, as_of),
        "skipped_checks": skipped,
        "page_seeds": page_seeds[:limit],
        "domain_seeds": preferred[:limit],
        "below_profile_domain_seeds": [r for r in domain_seeds if r["priority"] != "TRAFFIC_THRESHOLD_MET"][:limit],
        "scope": "Existing projects and discovery inputs only. Verify intent and source scope; "
                 "page seeds do not prove non-brand demand. No purchase decision or automatic report request.",
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--country", default="US")
    parser.add_argument("--as-of", default=datetime.now(timezone(timedelta(hours=8))).date().isoformat())
    parser.add_argument("--lookback", type=int, default=3)
    parser.add_argument("--max-age", type=int, default=DISCOVERY["max_evidence_age_days"])
    parser.add_argument("--profile", choices=DISCOVERY["profiles"], default=DISCOVERY["default_profile"])
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data")
    parser.add_argument("--store", type=Path)
    parser.add_argument("--record-round", type=Path, help="Append a completed round JSON record to the local history")
    args = parser.parse_args(argv)
    if min(args.lookback, args.limit) < 1 or args.max_age < 0:
        parser.error("lookback and limit must be positive, max-age nonnegative")
    folder = args.data_dir / "discovery"
    manifest = folder / "active-checks.json"
    checks = json.loads(manifest.read_text(encoding="utf-8"))["checks"] if manifest.exists() else []
    history = folder / "round-history.json"
    records = json.loads(history.read_text(encoding="utf-8"))["rounds"] if history.exists() else []
    if args.record_round:
        record = json.loads(args.record_round.read_text(encoding="utf-8"))
        country(record["country"])
        if POLICY["research_metrics"]["require_timing_new_rounds"] and (type(record.get("elapsed_seconds")) is not int or record["elapsed_seconds"] <= 0):
            parser.error("new rounds require positive measured elapsed_seconds; do not invent timing")
        prior = next((row for row in records if row["round_id"] == record["round_id"]), None)
        if prior is not None and prior != record:
            parser.error("round ID already exists with different data")
        if prior is None:
            records.append(record)
        round_summary(records, record["country"], args.as_of)
        if prior is None:
            save(history, {"rounds": records})
    result = round_plan(
        read_table("decisions", args.data_dir), read_table("candidates", args.data_dir),
        read_table("evidence", args.data_dir), load(args.store or folder / DEFAULT.name), checks,
        args.country, args.as_of, args.lookback, args.max_age, args.limit, records, args.profile,
        read_records(args.data_dir/"verification.json") if (args.data_dir/"verification.json").exists() else (),
        read_table("sources",args.data_dir),
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
