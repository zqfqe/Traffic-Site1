"""Deterministic research evidence checks; source assertions still require human review."""
from __future__ import annotations
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import urlsplit
from policy import POLICY, DISCOVERY

O = POLICY["overlap"]
EFFECTIVE = POLICY["effective_on"]

def read_records(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("records"), list):
        raise ValueError("verification.json must contain records array")
    return data["records"]

def num(v):
    if isinstance(v, bool) or v is None:
        raise ValueError("numeric evidence missing")
    d = Decimal(str(v))
    if not d.is_finite() or d < 0:
        raise ValueError("number must be finite and nonnegative")
    return d

def text(v):
    return isinstance(v, str) and bool(v.strip())

def keyword(v):
    if not text(v):
        raise ValueError("empty keyword")
    return " ".join(unicodedata.normalize("NFKC", v).casefold().split())

def url(v):
    u = urlsplit(v)
    if u.scheme not in ("http", "https") or not u.hostname or not "." in u.hostname or u.username or u.password or u.fragment:
        raise ValueError("invalid tool URL")
    # Preserve query and path, including case; only fold www and host case.
    return (u.hostname.removeprefix("www.").lower(), u.path or "/", u.query)

def rows_by_keyword(report):
    if report.get("complete") is not True or not report.get("rows"):
        raise ValueError("filtered report scope unconfirmed or incomplete")
    result = {}
    for row in report["rows"]:
        if url(row["url"]) != url(report["url"]) or row.get("nonbrand_tool") is not True:
            raise ValueError("URL or nonbrand tool intent mismatch")
        rank = row["rank"]
        if type(rank) is not int or rank < 1 or rank > 100:
            raise ValueError("invalid ordinary organic rank")
        key = keyword(row["keyword"])
        value = num(row["rank_traffic"])
        # Dedupe legitimate repeated records; max not sum.
        result[key] = max(result.get(key, Decimal(0)), value)
    return result

def overlap(head, follower):
    if head["country"] != follower["country"] or head["language"] != follower["language"]:
        raise ValueError("country/language mismatch")
    if url(head["url"])[0] == url(follower["url"])[0]:
        raise ValueError("later entrant must be independent domain")
    h, f = rows_by_keyword(head), rows_by_keyword(follower)
    top = sorted(f, key=lambda k: (-f[k], k))[:O["top_keywords"]]
    if len(top) < O["min_effective_keywords"]:
        raise ValueError("insufficient effective keywords")
    common_top = set(top) & h.keys()
    total = sum(f.values())
    if total <= 0:
        raise ValueError("no positive nonbrand ranking-row sample")
    common = f.keys() & h.keys()
    count_ratio = Decimal(len(common_top)) / len(top)
    traffic_ratio = sum(f[k] for k in common) / total
    return {"count": len(common_top), "denominator": len(top),
            "count_ratio": count_ratio, "traffic_ratio": traffic_ratio,
            "pass": count_ratio >= Decimal(str(O["min_count_ratio"])) and traffic_ratio >= Decimal(str(O["min_traffic_ratio"]))}

def profit(scenario, pressure=None):
    pv = num(scenario["human_search_pv"])
    direct = num(scenario["other_human_pv"])
    rpm = num(scenario["page_rpm_usd"])
    cost = num(scenario["monthly_cash_cost_usd"])
    if rpm <= 0:
        raise ValueError("positive Page RPM required")
    s, a = (num(v) for v in (pressure or [0,0]))
    if max(s, a) > 1:
        raise ValueError("invalid pressure fraction")
    human = pv*(1-s)*(1-a)+direct
    return {"human_pv": human, "net_usd": human*rpm/1000-cost,
            "breakeven_pv": cost*1000/rpm,
            "survival_margin_pv": human-cost*1000/rpm}

def growth(series, launch, observed):
    launch, observed = date.fromisoformat(launch), date.fromisoformat(observed)
    if launch >= observed:
        raise ValueError("growth observation precedes launch")
    points = {}
    if not isinstance(series,list):
        raise ValueError("growth series required")
    for p in series:
        d = date.fromisoformat(p["date"])
        if not launch <= d <= observed or d in points:
            raise ValueError("duplicate/out-of-window growth point")
        points[d] = num(p["nonbrand_tool_traffic"])
    if len(points) < 2 or observed not in points:
        raise ValueError("dated growth points and current observation required")
    age = (observed-launch).days
    windows = POLICY["growth"]["review_months"]
    if age < windows[0]*30:
        raise ValueError("site too young to establish growth")
    # Months unavailable due to actual launch age cannot be manufactured.
    for months in windows:
        if age >= months*30 and not any(abs((observed-d).days-months*30) <= 31 for d in points if d != observed):
            raise ValueError(f"missing {months}-month growth observation")
    start = points[min(points)]
    end = points[observed]
    return start, end

def refs(ids, source_map, country=None, as_of=None, strong=False):
    if not isinstance(ids, list) or not ids or len(set(ids)) != len(ids):
        raise ValueError("unique registered source identifiers required")
    for i in ids:
        if i not in source_map:
            raise ValueError(f"unregistered source {i}")
        s = source_map[i]
        if country and s.get("country") != country:
            raise ValueError(f"source country mismatch {i}")
        if as_of and (not s.get("source_date") or s["source_date"] > as_of):
            raise ValueError(f"undated/future source {i}")
        if strong and s.get("verification_level") != "ORIGINAL_AVAILABLE":
            raise ValueError(f"original report required {i}")

def attest(record, key, sources, as_of, country=None):
    item = record[key]
    if item.get("status") != "PASS" or not text(item.get("reason")):
        raise ValueError(f"{key} not evidenced PASS")
    refs(item["source_ids"], sources, country, as_of)

def ordered_stages(record, sources, as_of, through):
    expected = POLICY["workflow"][:POLICY["workflow"].index(through)+1]
    stages = record["stages"]
    prior = None
    actual = []
    for stage in stages:
        actual.append(stage["id"])
        stamp = datetime.fromisoformat(stage["at"])
        if stamp.utcoffset() is None or stamp.date().isoformat() > as_of or (prior and stamp <= prior):
            raise ValueError("stage dates must be strictly increasing, timezone-aware, not future")
        prior = stamp
        if stage.get("status") != "PASS" or not text(stage.get("reason")):
            raise ValueError(f"stage {stage['id']} not evidenced PASS")
        refs(stage["source_ids"], sources, as_of=as_of)
    if actual[:len(expected)] != expected or actual != POLICY["workflow"][:len(actual)]:
        raise ValueError("stage workflow incomplete/out of order")
    # No retrospective market validation treated as precheck: review timestamps
    # can follow older, explicitly reused sources; do not assert collection time.
    attest(record, "ai_precheck", sources, as_of)

def verify_request(record, source_map, as_of, actual_check=None):
    """Only evidence completeness; no report or external action sent here."""
    ordered_stages(record, source_map, as_of, "serp_follower")
    market = record["country"]
    request = record["request"]
    for field in ("report","scope","reason","reuse_checked","information_gain","positive_signal","launch_clue","independence_reason"):
        if not text(request.get(field)):
            raise ValueError(f"request missing {field}")
    if actual_check:
        if (url(request["url"]) != url(actual_check["url"]) or
            request["report"].casefold() != actual_check["report"].casefold() or
            request["scope"] != actual_check.get("scope","") or market != actual_check["country"]):
            raise ValueError("request does not match exact check scope")
    refs(request["source_ids"], source_map, market, as_of)
    head = record["head"]
    refs(head["source_ids"], source_map, market, as_of, strong=True)
    if head["country"] != market or head["language"] != record["language"]:
        raise ValueError("head market mismatch")
    common = keyword(request["keyword"])
    if common not in rows_by_keyword(head):
        raise ValueError("request keyword absent from actual head URL ranks")
    if not (type(request["rank"]) is int and 1 <= request["rank"] <= DISCOVERY["serp_top"]):
        raise ValueError("request not from natural SERP top results")
    if url(request["url"])[0] == url(head["url"])[0]:
        raise ValueError("not independent entrant")
    if date.fromisoformat(request["serp_date"]) > date.fromisoformat(as_of):
        raise ValueError("future SERP snapshot")
    if num(request["organic_signal"]) <= 0:
        raise ValueError("positive organic evidence required for user query")

def verify_follower(record, evidence_map, sources, as_of):
    ordered_stages(record, sources, as_of, "growth_cohort")
    market, lang = record["country"], record["language"]
    attest(record, "same_task", sources, as_of)
    attest(record, "independence", sources, as_of)
    attest(record, "cohort_comparable", sources, as_of)
    heads = record["head"]; follower = record["follower"]; weak = record["weak"]
    domains = set()
    for report in (heads, follower, weak):
        if report["country"] != market or report["language"] != lang:
            raise ValueError("report country or language mismatch")
        ev = evidence_map[report["evidence_id"]]
        if ev["project_id"] != record["project_id"] or ev["country"] != market or url(ev["tool_page_url"]) != url(report["url"]):
            raise ValueError("linked project/country/tool URL mismatch")
        if ev["observed_date"] > as_of or report["date"] > as_of:
            raise ValueError("future report")
        if report["date"] != ev["observed_date"]:
            raise ValueError("report date differs from linked evidence")
        if not ("Pages" in ev["source_report"] and "Positions" in ev["source_report"]):
            raise ValueError("linked evidence requires Pages and Positions")
        if not str(ev["source_reference"]).startswith("src:") or ev["source_reference"][4:] not in report["source_ids"]:
            raise ValueError("report source not linked to evidence")
        refs(report["source_ids"], sources, market, as_of, strong=True)
        domains.add(url(report["url"])[0])
    if len(domains) != 3:
        raise ValueError("distinct head, follower and weak domains required")
    if evidence_map[heads["evidence_id"]]["role"] != "HEAD":
        raise ValueError("head role not established")
    if not overlap(heads, follower)["pass"] or not overlap(heads, weak)["pass"]:
        raise ValueError("double overlap below threshold (positive or weak cohort)")
    h = evidence_map[heads["evidence_id"]]
    if num(h["nonbrand_tool_traffic_est"]) <= 0 or num(h["tool_page_traffic_est"]) < num(h["nonbrand_tool_traffic_est"]):
        raise ValueError("head nonbrand tool page demand not established")
    f = evidence_map[follower["evidence_id"]]
    w = evidence_map[weak["evidence_id"]]
    if f["role"] != "FOLLOWER_CANDIDATE" or w["role"] != "FOLLOWER_CANDIDATE":
        raise ValueError("follower roles required")
    if f["success_grade"] != "A" or f["cohort_verified"] != "yes" or w["cohort_verified"] != "yes":
        raise ValueError("unverified later-entrant cohort")
    for r, e in ((follower, f), (weak, w)):
        if not h["first_launch_date"] or not h["first_launch_date"] < e["first_launch_date"] or not text(h["launch_source"]):
            raise ValueError("actual later launch not established")
        refs(r["launch_source_ids"], sources, as_of=as_of)
        for point in r["growth"]:
            refs(point["source_ids"], sources, market, as_of, strong=True)
            if point["country"] != market or url(point["url"]) != url(r["url"]):
                raise ValueError("growth point scope mismatch")
        start,end = growth(r["growth"], e["first_launch_date"], e["observed_date"])
        if not end == num(e["nonbrand_tool_traffic_est"]):
            raise ValueError("growth current value does not match nonbrand tool estimate")
        if r is follower:
            f_start, f_end = start,end
        else:
            w_start, w_end = start,end
    if f_end <= f_start or w_end-w_start >= f_end-f_start or (w_start > 0 and f_start > 0 and w_end/w_start >= f_end/f_start):
        raise ValueError("positive growth / matched weak-growth distinction not established")
    serp = record["serp"]
    refs(serp["source_ids"], sources, market, as_of, strong=True)
    if serp["country"] != market or serp["language"] != lang or serp["date"] > as_of:
        raise ValueError("SERP market/date mismatch")
    head_rows = rows_by_keyword(heads)
    follower_rows = rows_by_keyword(follower)
    if keyword(serp["keyword"]) not in head_rows.keys() & follower_rows.keys() or url(serp["url"]) != url(follower["url"]):
        raise ValueError("later entrant does not derive from head-ranked common keyword")
    if type(serp["rank"]) is not int or not 1 <= serp["rank"] <= DISCOVERY["serp_top"]:
        raise ValueError("not identified in target-market natural top results")
    return f["evidence_id"]

def verify_commercial(record, sources, as_of):
    ordered_stages(record,sources,as_of,"decision")
    for k in ("ai_final", "serp_entry", "technical", "maintenance", "ad_compliance", "differentiation"):
        attest(record,k,sources,as_of)
    ai = record["ai_final"]
    if any(ai.get(k) not in ("LOW","MEDIUM","HIGH") for k in ("task_risk","search_risk","agent_risk")) or not text(ai.get("independent_value")):
        raise ValueError("AI final risk or independent value unknown")
    econ = record["economics"]
    if econ.get("country") != record["country"] or not text(econ.get("assumptions")):
        raise ValueError("economics country/assumptions missing")
    refs(econ["source_ids"], sources, record["country"], as_of)
    num(econ["one_time_cost_usd"]); num(econ["monthly_maintenance_hours"])
    scenarios = econ["scenarios"]
    results = {name:profit(scenarios[name]) for name in ("conservative","base","optimistic")}
    nets = [r["net_usd"] for r in results.values()]
    if nets != sorted(nets):
        raise ValueError("economics scenario order inconsistent")
    target = num(econ["target_net_usd"])
    floor = POLICY["economics"]["target_net_usd"][0]
    if target < floor:
        if target < POLICY["economics"]["exception_min_usd"] or not text(econ.get("owner_exception")):
            raise ValueError("low-profit exception not approved")
    if results["base"]["net_usd"] < target:
        raise ValueError("base profit below evidenced target")
    pressure = {name:profit(scenarios["base"], rates) for name,rates in POLICY["economics"]["ai_pressure"].items()}
    if pressure["moderate"]["net_usd"] < 0:
        raise ValueError("moderate AI pressure produces cash loss")
    # Non-English commercial qualification uses representative nonbrand rows,
    # not a single exceptional keyword.
    if record["language"].split("-")[0] != "en":
        m = POLICY["market"]
        cluster = econ["representative_keywords"]
        actual = rows_by_keyword(record["head"])
        if len({keyword(r["keyword"]) for r in cluster}) < 2:
            raise ValueError("representative non-English cluster insufficient")
        if any(keyword(r["keyword"]) not in actual or r.get("currency") != "USD" or
               num(r["cpc"]) < m["nonenglish_min_cpc_usd"] or num(r["kd"]) > m["nonenglish_max_kd"] for r in cluster):
            if not text(econ.get("owner_nonenglish_exception")):
                raise ValueError("non-English commercial cluster not qualified")

def validate_records(records, candidates, evidence, decisions, sources):
    errors, by_dec, verified = [], {}, set()
    source_map = {r["source_id"]:r for r in sources}
    evidence_map = {r["evidence_id"]:r for r in evidence}
    decision_map = {r["decision_id"]:r for r in decisions}
    markets = {(r["project_id"],r["target_country"],r["language"]) for r in candidates if r["role"] == "PROJECT"}
    for rec in records:
        if not isinstance(rec,dict):
            errors.append("verification: record must be an object")
            continue
        key = rec.get("decision_id")
        try:
            if not key or key in by_dec:
                raise ValueError("duplicate/missing decision_id")
            by_dec[key] = rec
            d = decision_map[key]
            if d["project_id"] != rec["project_id"] or (rec["project_id"],rec["country"],rec["language"]) not in markets:
                raise ValueError("record not linked to same project/country/language")
            as_of = d["decision_date"]
            if rec.get("request"):
                verify_request(rec, source_map, as_of)
            if rec.get("follower"):
                fid = verify_follower(rec, evidence_map, source_map, as_of)
                verified.add(fid)
            if d["status"] == "GO":
                if not rec.get("follower") or fid != d["follower_evidence_id"]:
                    raise ValueError("GO missing linked verified follower")
                verify_commercial(rec,source_map,as_of)
        except (KeyError, TypeError, ValueError, InvalidOperation, AttributeError) as exc:
            errors.append(f"verification[{key}]: {exc}")
    for ev in evidence:
        if ev["success_grade"] == "A" and ev["evidence_id"] not in verified:
            errors.append(f"evidence[{ev['evidence_id']}]: new A requires structured matching/growth proof")
    for d in decisions:
        if d["status"] == "GO" and d["decision_id"] not in by_dec:
            errors.append(f"decision[{d['decision_id']}]: GO requires structured verification record")
    return errors
