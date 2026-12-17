"""Single source of active thresholds; no network."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / ".agents/skills/traffic-site-playbook/policy.json"
POLICY = json.loads(PATH.read_text(encoding="utf-8"))
DISCOVERY = POLICY["discovery"]

def threshold(market, profile=None):
    profile = profile or DISCOVERY["default_profile"]
    values = DISCOVERY["profiles"][profile]
    return values.get(market, values["other"])

def validate_policy():
    errors = []
    if len(set(POLICY["workflow"])) != len(POLICY["workflow"]):
        errors.append("workflow has duplicate stages")
    if sum(POLICY["market"]["research_allocation_pct"].values()) != 100:
        errors.append("market weights must sum to 100")
    o = POLICY["overlap"]
    if not 0 < o["min_count_ratio"] <= 1 or not 0 < o["min_traffic_ratio"] <= 1 or not 0 < o["min_effective_keywords"] <= o["top_keywords"]:
        errors.append("invalid overlap policy")
    for profile, values in DISCOVERY["profiles"].items():
        if min(values.values()) <= 0:
            errors.append(f"invalid discovery profile: {profile}")
    return errors
