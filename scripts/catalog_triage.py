#!/usr/bin/env python3
"""Advisory task triage of a trusted local Tiny Helpers catalog checkout.

No network, traffic queries, automatic AI_RESILIENCE judgments, or registry writes.
Directory descriptions are leads, not verified functionality.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import sys

from discovery import ROOT, history, host, save, topic_preflight
from traffic_site import read_table
from page_evidence import web_url

# Ordered by concrete task signals, not by market size or scores.
RULES = [
    ("hardware_realtime", r"\b(?:gamepad|joystick|microphone|webcam|midi|keyboard test|mouse test|screen test|dead pixel|audio spectrum|oscilloscope|pitch detect|metronome|tap tempo|monitor test|speaker test)\b",
     "Possible continuous measurement or device interaction; verify actual live inputs."),
    ("local_file_workflow", r"\b(?:compress(?:ion|or)?|resize|resizer|crop|cropping|trim|transcod\w*|merge|split|extract|convert\w*|remov\w* metadata|metadata remov\w*|inspect\w*|viewer|previewer|optim[iz]\w*|subset\w*|editor)\b",
     "Possible real file input/output, precision or privacy advantage; compare AI file execution."),
    ("visual_editor", r"\b(?:diagram|flowchart|wireframe|mockup|layout|canvas|draw\w*|pixel art|animation|animate|gradient|palette|svg|design tool|visuali[sz]\w*|chart|typography)\b",
     "Possible interactive editing or repeatable visual control; verify controls, export and AI alternatives."),
    ("professional_diagnostic", r"\b(?:validator|validat\w*|checker|check\w*|tester|test\w*|debug\w*|lint\w*|accessibility|contrast|benchmark|simulat\w*|profil\w*|parser|parse\w*|diff|regular expression|regex)\b",
     "Possible deterministic validation or specialist workflow; distinguish simple checks from real task advantages."),
    ("simple_transform", r"\b(?:encode\w*|decode\w*|base64|hash|escape\w*|format\w*|minif\w*|beautif\w*|case converter|uuid|random|generator|generate\w*|calculator|calculat\w*)\b",
     "Often replaceable by AI or code; inspect actual task before spending on market research."),
    ("reference_content", r"\b(?:cheat sheet|cheatsheet|reference|documentation|docs|list of|collection|directory|learn|guide|tutorial|inspiration|library|resources)\b",
     "Often reference or informational; verify a standalone user task before market research."),
]
PRIORITY = {name: i for i, (name, _, _) in enumerate(RULES)}
PRIORITY["unclassified"] = len(RULES)
REVIEW_GROUPS = {"hardware_realtime", "local_file_workflow", "visual_editor", "professional_diagnostic"}
# Observed broad platforms in this catalog, useful as references but not independent niche-site evidence.
PLATFORM_REFERENCE = {"adobe.com", "ahrefs.com"}

def norm(s):
    return " ".join(re.findall(r"[a-z0-9]+", str(s or "").casefold()))

def classify(name, description, tags):
    # Explicit reference titles outrank broad words like "layout" or "check".
    if re.search(r"\b(?:cheat\s?sheet|reference guide|documentation|tutorial|icon library|icon collection)\b", norm(name)):
        return "reference_content", "Explicit reference title; verify a standalone interactive task before market research."
    # Generic tags are not evidence of a file workflow or interactive editor.
    text = norm(" ".join([name, description]))
    for category, pattern, reason in RULES:
        if re.search(pattern, text):
            return category, reason
    return "unclassified", "No sufficiently specific task signal in source description."

def catalog_rows(root):
    license_file = root / "LICENSE"
    if "MIT License" not in license_file.read_text(encoding="utf-8"):
        raise ValueError("Expected licensed Tiny Helpers catalog; verify source permissions")
    paths = sorted((root / "helpers").glob("*.json"))
    if not 1 <= len(paths) <= 5000:
        raise ValueError("Expected 1–5000 catalog files")
    rows = []
    invalid = 0
    for p in paths:
        if p.stat().st_size > 65536:
            raise ValueError("Oversized catalog entry")
        obj = json.loads(p.read_text(encoding="utf-8"))
        url = web_url(obj.get("url"))
        name = str(obj.get("name") or "").strip()
        desc = str(obj.get("desc") or "").strip()
        tags = obj.get("tags") or []
        if not url or not name or not isinstance(tags, list) or any(not isinstance(x, str) for x in tags):
            invalid += 1
            continue
        try:
            domain = host(url)
        except ValueError:
            invalid += 1
            continue
        cat, reason = classify(name, desc, tags)
        rows.append(dict(domain=domain, url=url, name=name[:200], category=cat,
                         signal=reason, source_file=p.relative_to(root).as_posix(),
                         source_sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
    return rows, len(paths), invalid

def triage(rows, known, candidates, decisions, portfolio=()):
    # Reuse canonical preflight; only possible task matches, never automatic rejection.
    queries = sorted({r["name"] for r in rows if r["domain"] not in known
                      and len(norm(r["name"]).split()) >= 2})
    # Ignore vague one-word names; actual tool function may still overlap.
    matches = {x["query"]: x for x in topic_preflight(candidates, decisions, queries, limit=5,
                                                      portfolio=portfolio)}
    by_domain = defaultdict(list)
    for row in rows:
        r = dict(row)
        m = matches.get(r["name"], {})
        r["possible_history_projects"] = [x["project_id"] for x in m.get("items", [])]
        r["possible_portfolio_matches"] = [x["site_id"] for x in m.get("portfolio_matches", [])]
        by_domain[r["domain"]].append(r)
    results = []
    for domain, tools in sorted(by_domain.items()):
        tools.sort(key=lambda x: (PRIORITY[x["category"]], x["name"], x["url"]))
        # Any fresh distinct tool may be worth review; do not collapse all tasks into one.
        eligible = [r for r in tools if not r["possible_history_projects"] and not r["possible_portfolio_matches"]]
        primary = (eligible or tools)[0]
        if domain in known:
            state = "HISTORY_DOMAIN_REUSE"
        elif domain in PLATFORM_REFERENCE:
            state = "PLATFORM_REFERENCE_REVIEW"
        elif not eligible:
            state = "POSSIBLE_TASK_OVERLAP"
        elif primary["category"] in REVIEW_GROUPS:
            state = "PRIORITY_TASK_REVIEW"
        elif primary["category"] in ("simple_transform", "reference_content"):
            state = "LOW_PRIORITY_TASK_REVIEW"
        else:
            state = "TASK_UNCLEAR"
        results.append({"domain": domain, "state": state, "category": primary["category"],
                        "primary": primary, "tools": tools,
                        "ai_preflight": "NOT_ASSESSED", "traffic": None, "decision": None})
    results.sort(key=lambda x: (x["state"] != "PRIORITY_TASK_REVIEW", PRIORITY[x["category"]], x["domain"]))
    return results

def summarize(rows):
    states = Counter(r["state"] for r in rows)
    cats = Counter(r["category"] for r in rows if r["state"] == "PRIORITY_TASK_REVIEW")
    return dict(domains=len(rows), state_counts=dict(sorted(states.items())),
                priority_categories=dict(sorted(cats.items())), ai_pass=0, verified_go=0,
                scope="Catalog descriptions only; heuristic queue, not AI or market verification")

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--catalog", type=Path, required=True)
    p.add_argument("--source-revision", required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--data-dir", type=Path, default=ROOT/"data")
    p.add_argument("--portfolio", type=Path, help="Optional authorized local Portfolio sites.json")
    a = p.parse_args(argv)
    try:
        if not re.fullmatch(r"[0-9a-f]{40}", a.source_revision):
            raise ValueError("Provide exact catalog commit SHA")
        # Check the output does not overwrite the formal data, source or scripts.
        if a.output.resolve().is_relative_to(a.data_dir.resolve()) or a.output.resolve().is_relative_to(a.catalog.resolve()):
            raise ValueError("Output must be private staging outside catalog and formal data")
        rows, count, invalid = catalog_rows(a.catalog)
        portfolio = json.loads(a.portfolio.read_text(encoding="utf-8")) if a.portfolio else []
        if isinstance(portfolio, dict):
            portfolio = portfolio.get("sites", [])
        if not isinstance(portfolio, list):
            raise ValueError("Invalid portfolio")
        result = triage(rows, history(a.data_dir), read_table("candidates", a.data_dir),
                        read_table("decisions", a.data_dir), portfolio)
        summary = summarize(result)
        summary.update(catalog_entries=count, invalid_entries=invalid,
                       distinct_urls=len({r["url"] for r in rows}),
                       source_revision=a.source_revision, portfolio_checked=bool(a.portfolio))
        save(a.output, {"summary": summary, "items": result,
                        "source": "https://github.com/stefanjudis/tiny-helpers",
                        "source_license": "MIT; retain upstream copyright and license for substantial copies"})
        print("CATALOG_TRIAGE", json.dumps(summary, ensure_ascii=False))
        # Diverse bounded review sample, not an automatically approved shortlist.
        for cat in sorted(REVIEW_GROUPS, key=PRIORITY.get):
            sample = [r for r in result if r["state"] == "PRIORITY_TASK_REVIEW" and r["category"] == cat][:5]
            print("TASK_REVIEW_SAMPLE", json.dumps([{"domain":r["domain"],"name":r["primary"]["name"],
                    "url":r["primary"]["url"],"category":cat} for r in sample], ensure_ascii=False))
        return 0
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print("ERROR:", exc, file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
