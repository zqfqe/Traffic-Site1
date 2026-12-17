#!/usr/bin/env python3
"""Offline discovery queue. Imported domain estimates are leads, never GO evidence."""
from __future__ import annotations
import argparse
import csv
import datetime as dt
import hashlib
import io
import json
import re
import sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
from decimal import Decimal, InvalidOperation
from traffic_site import normalize_domain, read_table, RegistryError
from policy import DISCOVERY, threshold

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "data" / "discovery" / "observations.json"
ALIASES = {
    "domain": ("domain", "competitor", "competitor domain", "website", "url", "域名", "竞争对手", "竞争对手域名", "网站"),
    "traffic": ("organic traffic", "se traffic", "traffic", "organic traffic estimate", "自然流量", "自然搜索流量", "流量"),
    "common": ("common keywords", "common kw", "common keywords count", "共同关键词", "共同关键词数", "共用关键词"),
}
def norm(s):
    return re.sub(r"[\s_]+", " ", s.strip().casefold())

def metric(s):
    s = s.strip().replace(",", "")
    if not s:
        return None
    m = re.fullmatch(r"(\d+(?:\.\d+)?)([kKmM]?)", s)
    if not m:
        raise ValueError("Invalid metric: " + s)
    return str(Decimal(m[1]) * {"": 1, "k": 1000, "m": 1000000}[m[2].lower()])

def day(s):
    if dt.date.fromisoformat(s).isoformat() != s:
        raise ValueError("Expected YYYY-MM-DD")
    return s

def country(s):
    if not re.fullmatch("[A-Z]{2}", s):
        raise ValueError("Expected two-letter country, e.g. US")
    return s

def host(s):
    h = normalize_domain(s)
    if not h or re.fullmatch(r"[\d.]+", h):
        raise ValueError("Expected website domain")
    return h

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href") or ""
            if href.startswith(("https://", "http://")):
                self.urls.append(href)

def parse(raw, kind):
    body = raw.decode("utf-8-sig")
    if "\x00" in body:
        raise ValueError("Text reports only")
    if kind == "directory":
        parser = Links()
        parser.feed(body)
        return [(x, None, None) for x in parser.urls]
    if kind == "domains":
        return [(x.strip(), None, None) for x in body.splitlines()
                if x.strip() and not x.lstrip().startswith("#")]
    try:
        dialect = csv.Sniffer().sniff(body[:16000], delimiters=",;\t")
    except csv.Error:
        dialect = csv.excel_tab if "\t" in body.splitlines()[0] else csv.excel
    reader = csv.DictReader(io.StringIO(body), dialect=dialect)
    headers = {norm(h): h for h in reader.fieldnames or [] if h}
    mapping = {k: next((headers[norm(v)] for v in names if norm(v) in headers), None)
               for k, names in ALIASES.items()}
    if not mapping["domain"] or not mapping["traffic"]:
        raise ValueError("Competitors export must have domain and organic traffic headers; do not guess columns")
    out = []
    for row in reader:
        if None in row or any(v is None for v in row.values()):
            raise ValueError("Malformed report row")
        d = row[mapping["domain"]].strip()
        if not d:
            continue
        out.append((d, metric(row[mapping["traffic"]]),
                    metric(row[mapping["common"]]) if mapping["common"] else None))
    return out

def load(path):
    if not path.exists():
        return []
    rows = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(rows, list):
        raise ValueError("Invalid observation store")
    return rows

def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)

def ingest(path, source, kind, seed, market, observed):
    raw = source.read_bytes()
    if not raw or len(raw) > 30_000_000:
        raise ValueError("Input must be 1 byte to 30 MB")
    sha = hashlib.sha256(raw).hexdigest()
    rows = load(path)
    seed = host(seed)
    country(market)
    day(observed)
    seen = {(r["source_sha256"], r["kind"], r["seed"], r["country"], r["date"], r["domain"],
             r["organic_est"], r["common_keywords"]) for r in rows}
    added = rejected = 0
    for value, traffic, common in parse(raw, kind):
        try:
            d = host(value)
        except (RegistryError, ValueError):
            rejected += 1
            continue
        if d == seed:
            continue
        key = (sha, kind, seed, market, observed, d, traffic, common)
        if key in seen:
            continue
        seen.add(key)
        rows.append(dict(domain=d, country=market, date=observed, kind=kind, seed=seed,
                         organic_est=traffic, common_keywords=common, source_sha256=sha,
                         source_name=source.name))
        added += 1
    save(path, rows)
    return {"added": added, "invalid_domains": rejected, "stored": len(rows),
            "source_sha256": sha, "warning": "LEADS ONLY; imported whole-domain estimates are not tool-page evidence"}

def history(data):
    result = {}
    for row in read_table("candidates", data):
        if row["domain"]:
            result.setdefault(host(row["domain"]), []).append(row)
    return result

def queue(rows, known, market, as_of, min_traffic=None, max_age=DISCOVERY["max_evidence_age_days"], profile=None):
    min_traffic = threshold(market, profile) if min_traffic is None else min_traffic
    country(market)
    now = dt.date.fromisoformat(day(as_of))
    groups = {}
    for row in rows:
        if row["country"] == market:
            groups.setdefault(row["domain"], []).append(row)
    out = []
    for d, obs in groups.items():
        past = [r for r in known.get(d, []) if r.get("target_country", market) == market]
        estimates = [r for r in obs if r["kind"] == "competitors" and r["organic_est"] is not None
                     and 0 <= (now - dt.date.fromisoformat(r["date"])).days <= max_age]
        # Latest snapshot only; never sum across seeds or duplicate exports.
        dates = [r["date"] for r in estimates]
        latest = max(dates) if dates else None
        latest_rows = [r for r in estimates if r["date"] == latest]
        values = {Decimal(r["organic_est"]) for r in latest_rows}
        est = min(values) if values else None
        flags = sorted({r["status"] for r in past})
        if len(values) > 1:
            state = "CONFLICT_REVIEW"
        elif est is None:
            state = "TRAFFIC_UNKNOWN"
        elif est < Decimal(str(min_traffic)):
            state = "LOW_ESTIMATE_REVIEW"
        else:
            state = "MATURE_LEAD_REVIEW"
        # Known domains do not block exploration of a new URL/task.
        if past and state == "MATURE_LEAD_REVIEW":
            state = "HISTORY_REUSE"
        out.append(dict(domain=d, country=market, state=state,
                        organic_est=str(est) if est is not None else None,
                        estimate_date=latest, conflicting_estimates=sorted(map(str, values)) if len(values)>1 else [],
                        seeds=sorted({r["seed"] for r in obs}), history_status=flags,
                        projects=sorted({r["project_id"] for r in past}),
                        observation_count=len(obs), history_is_exclusion=False,
                        threshold=min_traffic, profile_threshold=threshold(market,profile),
                        meets_profile_threshold=est is not None and len(values)==1 and est>=threshold(market,profile), scope="DOMAIN_ESTIMATE_LEAD_ONLY",
                        next_action={
                            "HISTORY_REUSE":"Reuse existing reports; evaluate new task/URL; do not reopen same task without material evidence",
                            "CONFLICT_REVIEW":"Reconcile report scope/date before asking for more data",
                            "TRAFFIC_UNKNOWN":"Find dated country organic estimate; do not assume zero",
                            "LOW_ESTIMATE_REVIEW":"Defer unless credible high-value route or stronger page evidence",
                            "MATURE_LEAD_REVIEW":"Review actual free tool URL, Pages and Positions; verify nonbrand demand",
                        }[state]))
    priority = {"MATURE_LEAD_REVIEW":0,"CONFLICT_REVIEW":1,"TRAFFIC_UNKNOWN":2,
                "LOW_ESTIMATE_REVIEW":3,"HISTORY_REUSE":0}
    return sorted(out, key=lambda r:(priority[r["state"]],-Decimal(r["organic_est"] or 0),
                                     -len(r["seeds"]),r["domain"]))

def seeds(evidence, observations, market, as_of, max_age=DISCOVERY["max_evidence_age_days"], profile=None):
    """Use existing dated HEAD estimates to prioritize competitor report imports."""
    country(market)
    now = dt.date.fromisoformat(day(as_of))
    known = {}
    for r in evidence:
        if r["role"] != "HEAD" or r["country"] != market or not r["domain"] or not r["organic_traffic_est"]:
            continue
        # Some legacy organic_traffic_est fields describe Pages estimates. Admit
        # only explicitly domain-level reports; ambiguous scopes need review.
        report = r.get("source_report", "").casefold()
        if not ("domain overview" in report or "domain organic overview" in report):
            continue
        if any(token in report for token in ("positions", "organic research pages", "traffic analytics")):
            continue
        try:
            age = (now - dt.date.fromisoformat(r["observed_date"])).days
            value = Decimal(r["organic_traffic_est"])
            domain = host(r["domain"])
        except (ValueError, InvalidOperation):
            continue
        if not 0 <= age <= max_age or value <= 0:
            continue
        prev = known.get(domain)
        if prev is None or (r["observed_date"], value) > (prev["date"], Decimal(prev["organic_est"])):
            known[domain] = dict(domain=domain, date=r["observed_date"], organic_est=str(value),
                                 source_reference=r["source_reference"], project_id=r["project_id"],
                                 scope="DOMAIN_ESTIMATE_LEAD_ONLY", mature_verified=False,
                                 traffic_threshold=threshold(market, profile),
                                 priority="TRAFFIC_THRESHOLD_MET" if value >= threshold(market, profile) else "BELOW_PROFILE_THRESHOLD")
    for domain, r in known.items():
        imports = [x["date"] for x in observations if x["seed"] == domain and x["country"] == market
                   and x["kind"] == "competitors" and x["date"] <= as_of]
        r["last_competitor_import"] = max(imports) if imports else None
        r["next_action"] = "Reuse imported competitors" if imports and (now-dt.date.fromisoformat(max(imports))).days <= max_age else "Consider country Competitors export; domain estimate only"
    return sorted(known.values(), key=lambda r:(r["priority"] != "TRAFFIC_THRESHOLD_MET", -Decimal(r["organic_est"]), r["domain"]))

def topic_preflight(candidates, decisions, queries, limit=20, portfolio=(), market=None, tool_url=None, evidence=()):
    """Match known task/keyword phrases before searching a new niche. No fuzzy rejection."""
    def tokens(value):
        return " ".join(re.findall(r"[^\W_]+", value.casefold(), flags=re.UNICODE))
    def match(query, value):
        q, v = tokens(query), tokens(value)
        return bool(q) and (" "+q+" ") in (" "+v+" ")
    def task_words(value):
        words = set()
        for word in tokens(value).split():
            if word in {"a", "an", "the", "for", "with", "and", "free", "online"}:
                continue
            if len(word) > 4 and word.endswith("ies"):
                word = word[:-3] + "y"
            elif len(word) > 3 and word.endswith("s") and not word.endswith(("ss", "us", "is")):
                word = word[:-1]
            words.add(word)
        return words

    def variant(query, title):
        wanted = task_words(query)
        return len(wanted) >= 2 and wanted <= task_words(title)

    if market:
        country(market)
        candidates = [r for r in candidates if r.get("target_country") == market]
        relevant = {r["project_id"] for r in candidates}
        decisions = [r for r in decisions if r["project_id"] in relevant]
    latest = {}
    for r in decisions:
        pid = r["project_id"]
        if pid not in latest or r["decision_date"] >= latest[pid]["decision_date"]:
            latest[pid] = r
    def url_identity(value):
        p = urlsplit(value)
        return host(value), p.path or "/", p.query
    actual_url_matches = []
    if tool_url:
        wanted = url_identity(tool_url)
        for row in evidence:
            if row.get("tool_page_url") and (not market or row.get("country")==market) and url_identity(row["tool_page_url"]) == wanted:
                actual_url_matches.append({k:row.get(k) for k in ("project_id","country","tool_page_url","observed_date","source_reference")})
    output = []
    for query in queries:
        projects = {}
        for r in candidates:
            if not (any(match(query, r.get(k,"")) for k in ("project_id","domain","notes"))
                    or variant(query, r["project_id"])):
                continue
            item = projects.setdefault(r["project_id"], {"project_id":r["project_id"],"domains":set(),"statuses":set()})
            if r["domain"]:
                item["domains"].add(r["domain"])
            item["statuses"].add(r["status"])
        for pid,r in latest.items():
            if any(match(query,r.get(k,"")) for k in ("project_id","rationale","next_action")):
                projects.setdefault(pid,{"project_id":pid,"domains":set(),"statuses":set()})
        items=[]
        for pid,r in projects.items():
            decision=latest.get(pid,{})
            items.append(dict(project_id=pid,matched_domains=sorted(r["domains"]),
                              registry_statuses=sorted(r["statuses"]),
                              latest_decision=decision.get("status"),decision_date=decision.get("decision_date"),
                              next_action=decision.get("next_action")))
        items.sort(key=lambda x:(not match(query,x["project_id"]), not variant(query,x["project_id"]),x["project_id"]))
        owned = [
            {"site_id": site["id"], "name": site.get("name"), "url": site.get("url")}
            for site in portfolio
            if any(match(query, value) or variant(query, value)
                   for value in (site.get("name") or "", site.get("url") or "", *(site.get("aliases") or [])))
        ]
        output.append(dict(query=query,country=market,tool_url=tool_url,matched_projects=len(items),items=items[:limit],
                           decision_scope="task-review-only; new URL or distinct intent may be investigated",
                           exact_url_evidence=actual_url_matches[:limit],
                           portfolio_matches=owned[:limit],
                           state="HISTORY_REVIEW" if items or owned or actual_url_matches else "NO_EXACT_HISTORY_MATCH"))
    return output

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--store", type=Path, default=DEFAULT)
    p.add_argument("--data-dir", type=Path, default=ROOT/"data")
    sub = p.add_subparsers(dest="cmd", required=True)
    imp = sub.add_parser("import")
    imp.add_argument("file",type=Path)
    imp.add_argument("--kind",required=True,choices=["competitors","directory","domains"])
    imp.add_argument("--seed",required=True)
    imp.add_argument("--country",required=True)
    imp.add_argument("--date",required=True)
    seed = sub.add_parser("seeds")
    seed.add_argument("--country",required=True)
    seed.add_argument("--as-of",default=dt.date.today().isoformat())
    seed.add_argument("--max-age",type=int,default=DISCOVERY["max_evidence_age_days"])
    seed.add_argument("--profile",choices=DISCOVERY["profiles"],default=DISCOVERY["default_profile"])
    seed.add_argument("--limit",type=int,default=20)
    pre = sub.add_parser("preflight")
    pre.add_argument("topics",nargs="+")
    pre.add_argument("--limit",type=int,default=20)
    pre.add_argument("--country")
    pre.add_argument("--tool-url")
    pre.add_argument("--portfolio",type=Path,help="Optional private Portfolio config/sites.json")
    q = sub.add_parser("queue")
    q.add_argument("--country",required=True)
    q.add_argument("--as-of",default=dt.date.today().isoformat())
    q.add_argument("--min-traffic",type=int,default=None,help="Explicit exploratory override; not a qualification")
    q.add_argument("--profile",choices=DISCOVERY["profiles"],default=DISCOVERY["default_profile"])
    q.add_argument("--max-age",type=int,default=DISCOVERY["max_evidence_age_days"])
    q.add_argument("--limit",type=int,default=50)
    q.add_argument("--output",type=Path)
    args=p.parse_args(argv)
    try:
        if args.cmd == "import":
            result=ingest(args.store,args.file,args.kind,args.seed,args.country,args.date)
        elif args.cmd == "preflight":
            if args.limit < 1:
                raise ValueError("Positive limit required")
            result={"topics":topic_preflight(read_table("candidates",args.data_dir),
                                             read_table("decisions",args.data_dir),args.topics,args.limit,
                                             json.loads(args.portfolio.read_text(encoding="utf-8-sig")) if args.portfolio else (), args.country, args.tool_url, read_table("evidence",args.data_dir)),
                    "portfolio_checked":bool(args.portfolio),
                    "warning":"Phrase and task-title token matches are review leads. Check synonyms, market and scope before treating a task as duplicate."}
        elif args.cmd == "seeds":
            if min(args.max_age,args.limit)<0:
                raise ValueError("Nonnegative parameters required")
            items=seeds(read_table("evidence",args.data_dir),load(args.store),args.country,args.as_of,args.max_age,args.profile)
            result={"profile":args.profile,"threshold":threshold(args.country,args.profile),"total":len(items),"threshold_met":sum(r["priority"]=="TRAFFIC_THRESHOLD_MET" for r in items),"items":items[:args.limit],"warning":"Existing dated HEAD domain estimates; tool demand not proven by this list."}
        else:
            if min(args.min_traffic if args.min_traffic is not None else 0,args.max_age,args.limit)<0:
                raise ValueError("Nonnegative queue parameters required")
            items=queue(load(args.store),history(args.data_dir),args.country,args.as_of,args.min_traffic,args.max_age,args.profile)
            counts={}
            for row in items:
                counts[row["state"]]=counts.get(row["state"],0)+1
            result={"profile":args.profile,"data_status":"OBSERVATIONS_AVAILABLE" if items else "DATA_GAP_NO_IMPORTED_OBSERVATIONS","counts":counts,"items":items[:args.limit],"total":len(items),
                    "warning":"Discovery only. No automatic GO, NO_GO, page traffic, maturity or profitability claims."}
            if args.output:
                if args.output.resolve() == args.store.resolve():
                    raise ValueError("Queue output must not overwrite observations")
                save(args.output,result)
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 0
    except (ValueError, OSError, KeyError, TypeError, csv.Error, InvalidOperation) as exc:
        print(f"ERROR: {exc}",file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
