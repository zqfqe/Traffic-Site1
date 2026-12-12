#!/usr/bin/env python3
"""Offline evidence registry & decision gate for free Google-SEO traffic sites.

No network access, account tokens, pip dependencies or auto-claims about SEO traffic.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
CANDIDATES = DATA / 'candidates.csv'
EVIDENCE = DATA / 'evidence.csv'
DECISIONS = DATA / 'decisions.csv'
SOURCES = DATA / 'sources.csv'

ALLOWED_STATUSES = {'RESEARCHED', 'HEAD_COMPETITOR', 'PENDING_NEW_ENTRANT_VALIDATION', 'PENDING_OTHER_EVIDENCE', 'NO_GO', 'BUILT', 'GO'}
ALLOWED_ROLES = {'PROJECT', 'HEAD', 'HEAD_CANDIDATE', 'FOLLOWER_CANDIDATE', 'HISTORICAL'}
DECISION_STATES = {'GO', 'PENDING_NEW_ENTRANT_VALIDATION', 'PENDING_OTHER_EVIDENCE', 'NO_GO'}
COUNTRY_RE = re.compile(r'^[A-Z]{2}$')
ID_RE = re.compile(r'^[a-z][a-z0-9-]*

FIELDS = {
  'candidates': ['project_id','domain','role','target_country','language','status','first_seen','notes'],
  'evidence': ['evidence_id','project_id','domain','role','observed_date','country','source_report','source_reference','organic_traffic_est','organic_keywords','referring_domains','tool_page_url','tool_page_traffic_est','nonbrand_tool_traffic_est','first_launch_date','launch_source','growth_evidence','success_grade','cohort_verified','notes'],
  'decisions': ['decision_id','project_id','decision_date','status','demand_verified','serp_verified','differentiation_verified','technical_verified','cost_verified','follower_evidence_id','rationale','next_action'],
  'sources': ['source_id','source_type','source_date','country','title','source_location','sha256','verification_level','notes'],
}

class RegistryError(ValueError):
    pass


def normalize_domain(value: str) -> str:
    """Normalize a domain/URL for dedupe. Subdomains other than www stay distinct."""
    raw = (value or '').strip()
    if not raw:
        return ''
    try:
        parsed = urlsplit(raw if '://' in raw else 'https://' + raw)
        host = (parsed.hostname or '').lower().rstrip('.')
        if host.startswith('www.'):
            host = host[4:]
        host = host.encode('idna').decode('ascii')
    except (ValueError, UnicodeError) as e:
        raise RegistryError(f'Invalid domain {value!r}: {e}') from e
    if not host or '.' not in host or not re.fullmatch(r'[a-z0-9.-]+', host):
        raise RegistryError(f'Invalid domain: {value!r}')
    if '..' in host or any(not part or part.startswith('-') or part.endswith('-') for part in host.split('.')):
        raise RegistryError(f'Invalid domain: {value!r}')
    return host


def read_table(kind: str, data_dir: Path = DATA) -> list[dict[str,str]]:
    path = data_dir / f'{kind}.csv'
    if not path.is_file():
        raise RegistryError(f'Missing CSV: {path}')
    with path.open('r', encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        expected = FIELDS[kind]
        if reader.fieldnames != expected:
            raise RegistryError(f'{path}: header must be exactly {expected}; found {reader.fieldnames}')
        rows = []
        for number, row in enumerate(reader, start=2):
            if None in row:
                raise RegistryError(f'{path}:{number}: extra unquoted CSV fields')
            if any(v is None for v in row.values()):
                raise RegistryError(f'{path}:{number}: missing CSV column')
            rows.append({key: value.strip() for key,value in row.items()})
        return rows


def is_iso_date(value: str) -> bool:
    try:
        return dt.date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def check_number(value: str, source: str, errors: list[str]) -> None:
    if value == '':
        return  # Unknown is blank, never silently equated to zero.
    if not re.fullmatch(r'\d+(?:\.\d+)?', value):
        errors.append(f'{source}: numerical estimate must be nonnegative or blank, got {value!r}')


def is_yes(value: str) -> bool:
    return value == 'yes'


def validate_rows(candidates: list[dict[str,str]], evidence: list[dict[str,str]], decisions: list[dict[str,str]], sources: list[dict[str,str]] | None = None) -> list[str]:
    errors: list[str] = []
    project_ids: set[str] = set()
    candidate_keys: set[tuple[str,str]] = set()
    domain_project_keys: set[tuple[str,str]] = set()
    for row in candidates:
        label = f'candidate[{row["project_id"]}/{row["domain"]}]'
        if not ID_RE.fullmatch(row['project_id']): errors.append(f'{label}: invalid project_id')
        project_ids.add(row['project_id'])
        if row['role'] not in ALLOWED_ROLES: errors.append(f'{label}: invalid role')
        if row['status'] not in ALLOWED_STATUSES: errors.append(f'{label}: invalid status')
        if row['target_country'] and not COUNTRY_RE.fullmatch(row['target_country']): errors.append(f'{label}: target_country must use ISO 2-letter code or blank for unknown')
        if row['role']!='HISTORICAL' and not row['target_country']: errors.append(f'{label}: target_country required for current projects')
        if row['first_seen'] and not is_iso_date(row['first_seen']): errors.append(f'{label}: invalid first_seen')
        try: domain = normalize_domain(row['domain'])
        except RegistryError as e:
            errors.append(f'{label}: {e}')
            continue
        if row['role'] != 'PROJECT' and not domain: errors.append(f'{label}: non-project candidate requires domain')
        if row['role'] == 'PROJECT' and domain == '' and row['status']=='GO': errors.append(f'{label}: no actual domain, status GO must be a verified decision')
        key=(row['project_id'],domain)
        if key in candidate_keys: errors.append(f'{label}: duplicate project+domain')
        candidate_keys.add(key)
        if domain: domain_project_keys.add(key)

    evidence_by_id: dict[str,dict[str,str]] = {}
    for row in evidence:
        eid = row['evidence_id']
        label=f'evidence[{eid}]'
        if not eid or not RECORD_ID_RE.fullmatch(eid): errors.append(f'{label}: invalid evidence_id')
        if eid in evidence_by_id: errors.append(f'{label}: duplicate evidence_id')
        evidence_by_id[eid]=row
        if row['project_id'] not in project_ids: errors.append(f'{label}: project_id missing from candidates')
        try:
            if (row['project_id'],normalize_domain(row['domain'])) not in domain_project_keys: errors.append(f'{label}: evidence domain missing from candidates')
        except RegistryError as e: errors.append(f'{label}: {e}')
        if row['role'] not in {'HEAD','FOLLOWER_CANDIDATE','HISTORICAL'}: errors.append(f'{label}: invalid evidence role')
        if not is_iso_date(row['observed_date']): errors.append(f'{label}: observed_date required ISO format')
        if not COUNTRY_RE.fullmatch(row['country']): errors.append(f'{label}: country ISO 2-letter code required')
        if not row['source_report'] or not row['source_reference']: errors.append(f'{label}: source report/reference required (can be user-provided file ID)')
        for key in ['organic_traffic_est','organic_keywords','referring_domains','tool_page_traffic_est','nonbrand_tool_traffic_est']:
            check_number(row[key],f'{label}.{key}',errors)
        if row['first_launch_date'] and not is_iso_date(row['first_launch_date']): errors.append(f'{label}: invalid first_launch_date')
        if row['first_launch_date'] and row['observed_date'] and row['first_launch_date'] > row['observed_date']:
            errors.append(f'{label}: first_launch_date after observed_date')
        if row['success_grade'] not in {'A','B','C','D','NA'}: errors.append(f'{label}: success_grade must be A/B/C/D/NA')
        if row['cohort_verified'] not in {'yes','no'}: errors.append(f'{label}: cohort_verified must be yes/no')
        if row['cohort_verified']=='yes' and (not row['first_launch_date'] or not row['launch_source']):
            errors.append(f'{label}: verified cohort requires dated launch proof')
        if row['success_grade']=='A':
            if row['country'] == 'ZZ': errors.append(f'{label}: A requires a specific target-country database, not global/unknown scope')
            if 'Pages' not in row['source_report'] or 'Positions' not in row['source_report']:
                errors.append(f'{label}: A requires Pages + Positions nonbrand source verification')
            if row['role']!='FOLLOWER_CANDIDATE' or row['cohort_verified']!='yes':
                errors.append(f'{label}: A requires verified independent new entrant')
            for key in ['first_launch_date','launch_source','growth_evidence','tool_page_url','tool_page_traffic_est','nonbrand_tool_traffic_est','organic_traffic_est']:
                if row[key]=='': errors.append(f'{label}: A requires {key}')
            for key in ['tool_page_traffic_est','nonbrand_tool_traffic_est','organic_traffic_est']:
                if row[key] and re.fullmatch(r'\d+(?:\.\d+)?',row[key]) and float(row[key])<=0:
                    errors.append(f'{label}: A requires positive {key}')
            if row['tool_page_url']:
                try:
                    page_domain=normalize_domain(row['tool_page_url'])
                    source_domain=normalize_domain(row['domain'])
                    if page_domain != source_domain and not page_domain.endswith('.'+source_domain):
                        errors.append(f'{label}: A tool page URL must be on the same domain (review subdomain cases manually)')
                    if not row['tool_page_url'].startswith('https://'):
                        errors.append(f'{label}: A tool page URL must be an HTTPS page')
                except RegistryError as ex:
                    errors.append(f'{label}: invalid tool page URL: {ex}')
            if row['tool_page_traffic_est'] and row['nonbrand_tool_traffic_est']:
                try:
                    if float(row['nonbrand_tool_traffic_est']) > float(row['tool_page_traffic_est']):
                        errors.append(f'{label}: nonbrand_tool_traffic_est cannot exceed tool_page_traffic_est')
                except ValueError: pass
        if row['success_grade']=='C' and row['cohort_verified']=='no':
            pass  # Weak traffic is factual; age is unknown: not a proven failed new cohort.

    ids: set[str] = set()
    for row in decisions:
        label=f'decision[{row["decision_id"]}]'
        if not RECORD_ID_RE.fullmatch(row['decision_id']): errors.append(f'{label}: invalid decision_id')
        if row['decision_id'] in ids: errors.append(f'{label}: duplicate decision_id')
        ids.add(row['decision_id'])
        if row['project_id'] not in project_ids: errors.append(f'{label}: project_id not found in candidates')
        if row['status'] not in DECISION_STATES: errors.append(f'{label}: invalid decision status')
        if not is_iso_date(row['decision_date']): errors.append(f'{label}: invalid decision_date')
        if not row['rationale'] or not row['next_action']: errors.append(f'{label}: rationale and next_action required')
        for key in ['demand_verified','serp_verified','differentiation_verified','technical_verified','cost_verified']:
            if row[key] not in {'yes','no'}: errors.append(f'{label}: {key} must be yes/no')
        evid=row['follower_evidence_id']
        if evid and evid not in evidence_by_id: errors.append(f'{label}: unknown follower_evidence_id {evid}')
        if row['status']=='GO':
            if is_iso_date(row['decision_date']) and row['decision_date'] >= '2026-12-01':
                markers = [word for word in row['rationale'].split() if word.startswith('AI_RESILIENCE=')]
                if markers != ['AI_RESILIENCE=PASS']:
                    errors.append(f'{label}: GO blocked — AI_RESILIENCE=PASS required as a unique whitespace-separated marker')
            if not evid:
                errors.append(f'{label}: GO blocked — no verified follower evidence')
            elif evid in evidence_by_id:
                e=evidence_by_id[evid]
                if e['project_id']!=row['project_id'] or e['success_grade']!='A' or e['cohort_verified']!='yes':
                    errors.append(f'{label}: GO blocked — evidence is not a same-project verified A-class follower')
            for key in ['demand_verified','serp_verified','differentiation_verified','technical_verified','cost_verified']:
                if not is_yes(row[key]): errors.append(f'{label}: GO blocked — {key} not verified')
    if sources is not None:
        errors.extend(validate_sources(sources))
        source_map = {x['source_id']: x for x in sources}
        for row in evidence:
            ref = row['source_reference']
            if ref.startswith('src:'):
                sid = ref[4:]
                if sid not in source_map:
                    errors.append(f'evidence[{row["evidence_id"]}]: linked source {sid!r} missing from sources.csv')
                elif row['success_grade'] == 'A' and source_map[sid]['verification_level'] in {'CHAT_SUMMARY_ONLY', 'BUNDLE_NOT_PER_ROW', 'PUBLIC_REFERENCE'}:
                    errors.append(f'evidence[{row["evidence_id"]}]: A-grade cannot cite weak or unlinked summary as primary proof')
    return errors


def validate_sources(sources: list[dict[str,str]], root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    ids: set[str] = set()
    for row in sources:
        sid = row['source_id']
        label = f'source[{sid}]'
        if not RECORD_ID_RE.fullmatch(sid): errors.append(f'{label}: invalid source_id')
        if sid in ids: errors.append(f'{label}: duplicate source_id')
        ids.add(sid)
        if row['source_type'] not in {'USER_SCREENSHOT','USER_SCREENSHOT_BUNDLE','USER_RESEARCH_DOCUMENT','USER_SEMRUSH_EXPORT','HISTORICAL_CHAT','REPO_RECORD','PUBLIC_WEB'}:
            errors.append(f'{label}: unknown source_type')
        if row['source_date'] and not is_iso_date(row['source_date']): errors.append(f'{label}: invalid source_date')
        if row['country'] and not COUNTRY_RE.fullmatch(row['country']): errors.append(f'{label}: invalid country')
        if not row['title']: errors.append(f'{label}: missing title')
        loc = row['source_location']
        if row['source_type'] == 'PUBLIC_WEB':
            parsed = urlsplit(loc)
            if parsed.scheme not in {'http', 'https'} or not parsed.hostname or parsed.username or parsed.password:
                errors.append(f'{label}: PUBLIC_WEB requires a valid public HTTP(S) URL')
            if row['verification_level'] != 'PUBLIC_REFERENCE':
                errors.append(f'{label}: PUBLIC_WEB must remain a PUBLIC_REFERENCE, not original evidence')
        elif not loc.startswith(('library:', 'conversation:', 'chat:', 'repo:')) or len(loc.split(':',1)[1]) == 0:
            errors.append(f'{label}: source_location must be an explicit library/conversation/chat/repo locator')
        if row['verification_level'] not in {'ORIGINAL_AVAILABLE','DERIVED_DOCUMENT','CHAT_SUMMARY_ONLY','BUNDLE_NOT_PER_ROW','PUBLIC_REFERENCE'}:
            errors.append(f'{label}: invalid verification_level')
        if row['verification_level'] == 'PUBLIC_REFERENCE' and row['source_type'] != 'PUBLIC_WEB':
            errors.append(f'{label}: PUBLIC_REFERENCE requires PUBLIC_WEB source type')
        sha = row['sha256']
        if sha and not re.fullmatch(r'[a-f0-9]{64}', sha): errors.append(f'{label}: invalid SHA-256')
        if loc.startswith('repo:'):
            relative = loc[5:]
            full = (root / relative).resolve()
            if not full.is_relative_to(root.resolve()) or not full.is_file():
                errors.append(f'{label}: repo evidence location missing or outside repository')
            elif sha:
                import hashlib
                if hashlib.sha256(full.read_bytes()).hexdigest() != sha:
                    errors.append(f'{label}: repo source SHA-256 mismatch')
        if row['verification_level'] == 'ORIGINAL_AVAILABLE' and not sha:
            errors.append(f'{label}: ORIGINAL_AVAILABLE requires a content hash')
    return errors


def freshness_report(evidence: list[dict[str,str]], as_of: dt.date, max_age_days: int=90) -> dict:
    if max_age_days < 0: raise RegistryError('max_age_days must be >= 0')
    stale = []
    future = []
    current = []
    for r in evidence:
        date = dt.date.fromisoformat(r['observed_date'])
        age = (as_of-date).days
        item = {'evidence_id':r['evidence_id'], 'domain':r['domain'], 'country':r['country'], 'observed_date':r['observed_date'], 'age_days':age}
        if age < 0: future.append(item)
        elif age > max_age_days: stale.append(item)
        else: current.append(item)
    return {'as_of':as_of.isoformat(),'max_age_days':max_age_days,'stale':stale,'future_dated':future,'within_window_count':len(current),'total':len(evidence), 'note':'Evidence freshness is a warning, not proof of truth or an automatic rejection. It cannot certify Google rankings.'}


def validate_repository(root: Path = ROOT) -> list[str]:
    errors=[]
    skill=root/'.agents/skills/traffic-site-playbook/SKILL.md'
    if not skill.is_file(): return [f'Missing canonical Codex skill {skill}']
    body=skill.read_text(encoding='utf-8')
    if not body.startswith('---\n') or '\n---\n' not in body[4:]: errors.append('Invalid SKILL.md YAML frontmatter boundaries')
    if not re.search(r'^name:\s*traffic-site-playbook\s*$',body,re.M): errors.append('SKILL.md requires name: traffic-site-playbook')
    if not re.search(r'^description:\s*\S+',body,re.M): errors.append('SKILL.md requires nonblank description')
    for rel in ['references/feasibility-gates.md','references/semrush-evidence.md','references/build-and-release.md','references/research-register.md','templates/candidate-report.md','templates/release-checklist.json']:
        if not (skill.parent/rel).is_file(): errors.append(f'Missing skill supporting file: {rel}')
    checklist=skill.parent/'templates/release-checklist.json'
    if checklist.is_file():
        try:
            gates=json.loads(checklist.read_text(encoding='utf-8'))
            ids=[g['id'] for g in gates['stages']]
            if ids != ['LOCAL','GITHUB','CLOUDFLARE','SEO_LIVE','ADS']:
                errors.append('Release checklist must separate all five stages in order')
        except (json.JSONDecodeError,KeyError,TypeError): errors.append('Invalid release checklist JSON')
    if not (root/'.github/workflows/validate.yml').is_file(): errors.append('GitHub Actions validation workflow missing')
    # Audited historical original export metadata must remain consistent with
    # the source registry even though private raw exports are not stored in GitHub.
    import audit_rank_exports
    errors.extend(audit_rank_exports.verify_metadata(root))
    return errors


def check_all(root: Path=ROOT) -> tuple[dict[str,int],list[str]]:
    data=root/'data'
    try:
        tables={kind:read_table(kind,data) for kind in FIELDS}
    except RegistryError as e:
        return {},[str(e)]
    problems=validate_rows(tables['candidates'],tables['evidence'],tables['decisions'],tables['sources'])
    problems.extend(validate_repository(root))
    counts={name:len(rows) for name,rows in tables.items()}
    return counts,problems


def lookup_domain(value: str, data_dir: Path=DATA) -> dict:
    domain=normalize_domain(value)
    candidates=read_table('candidates',data_dir)
    evidence=read_table('evidence',data_dir)
    matches=[r for r in candidates if normalize_domain(r['domain'])==domain]
    records=[r for r in evidence if normalize_domain(r['domain'])==domain]
    return {'query':value,'normalized':domain,'known':bool(matches),'candidates':matches,'evidence':records}


def project_decisions(project: str, data_dir: Path=DATA) -> dict:
    decisions=[r for r in read_table('decisions',data_dir) if r['project_id']==project]
    evidence=[r for r in read_table('evidence',data_dir) if r['project_id']==project]
    decisions.sort(key=lambda r:(r['decision_date'],r['decision_id']))
    return {'project_id':project,'decisions':decisions,'verified_follower_evidence':[r for r in evidence if r['success_grade']=='A' and r['cohort_verified']=='yes']}


def main(args=None) -> int:
    parser=argparse.ArgumentParser(description='Traffic Site Playbook registry and pre-domain purchase gate')
    subs=parser.add_subparsers(dest='action',required=True)
    subs.add_parser('validate',help='Validate data, evidence gates and project Skill structure')
    p=subs.add_parser('lookup',help='Check whether domain was already researched; never auto-browse')
    p.add_argument('domain')
    p=subs.add_parser('decision',help='Inspect recorded decision and follower success evidence')
    p.add_argument('project_id')
    fresh=subs.add_parser('freshness',help='List evidence older than the given window; does not fetch new SEO data')
    fresh.add_argument('--as-of',default=dt.date.today().isoformat(),help='YYYY-MM-DD, default today')
    fresh.add_argument('--max-age-days',type=int,default=90)
    parsed=parser.parse_args(args)
    try:
        if parsed.action=='validate':
            counts,errors=check_all()
            if errors:
                print(json.dumps({'valid':False,'counts':counts,'errors':errors},ensure_ascii=False,indent=2))
                return 1
            print(json.dumps({'valid':True,'counts':counts,'note':'Schema gates passed; linked references are recorded, but source facts still require human verification.'},ensure_ascii=False,indent=2))
        elif parsed.action=='lookup':
            print(json.dumps(lookup_domain(parsed.domain),ensure_ascii=False,indent=2))
        elif parsed.action=='decision':
            print(json.dumps(project_decisions(parsed.project_id),ensure_ascii=False,indent=2))
        elif parsed.action=='freshness':
            if not is_iso_date(parsed.as_of): raise RegistryError('Invalid --as-of date; use YYYY-MM-DD')
            evidence=read_table('evidence')
            print(json.dumps(freshness_report(evidence,dt.date.fromisoformat(parsed.as_of),parsed.max_age_days),ensure_ascii=False,indent=2))
        return 0
    except RegistryError as error:
        print(f'ERROR: {error}',file=sys.stderr)
        return 2


if __name__=='__main__':
    raise SystemExit(main())
)
# Preserve opaque historical record IDs, including date prefixes and domain suffixes.
# Project slugs retain the stricter ID_RE; references and uniqueness remain mandatory.
RECORD_ID_RE = re.compile(r'^[a-z0-9][a-z0-9-]*(?:\.[a-z0-9][a-z0-9-]*)*

FIELDS = {
  'candidates': ['project_id','domain','role','target_country','language','status','first_seen','notes'],
  'evidence': ['evidence_id','project_id','domain','role','observed_date','country','source_report','source_reference','organic_traffic_est','organic_keywords','referring_domains','tool_page_url','tool_page_traffic_est','nonbrand_tool_traffic_est','first_launch_date','launch_source','growth_evidence','success_grade','cohort_verified','notes'],
  'decisions': ['decision_id','project_id','decision_date','status','demand_verified','serp_verified','differentiation_verified','technical_verified','cost_verified','follower_evidence_id','rationale','next_action'],
  'sources': ['source_id','source_type','source_date','country','title','source_location','sha256','verification_level','notes'],
}

class RegistryError(ValueError):
    pass


def normalize_domain(value: str) -> str:
    """Normalize a domain/URL for dedupe. Subdomains other than www stay distinct."""
    raw = (value or '').strip()
    if not raw:
        return ''
    try:
        parsed = urlsplit(raw if '://' in raw else 'https://' + raw)
        host = (parsed.hostname or '').lower().rstrip('.')
        if host.startswith('www.'):
            host = host[4:]
        host = host.encode('idna').decode('ascii')
    except (ValueError, UnicodeError) as e:
        raise RegistryError(f'Invalid domain {value!r}: {e}') from e
    if not host or '.' not in host or not re.fullmatch(r'[a-z0-9.-]+', host):
        raise RegistryError(f'Invalid domain: {value!r}')
    if '..' in host or any(not part or part.startswith('-') or part.endswith('-') for part in host.split('.')):
        raise RegistryError(f'Invalid domain: {value!r}')
    return host


def read_table(kind: str, data_dir: Path = DATA) -> list[dict[str,str]]:
    path = data_dir / f'{kind}.csv'
    if not path.is_file():
        raise RegistryError(f'Missing CSV: {path}')
    with path.open('r', encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        expected = FIELDS[kind]
        if reader.fieldnames != expected:
            raise RegistryError(f'{path}: header must be exactly {expected}; found {reader.fieldnames}')
        rows = []
        for number, row in enumerate(reader, start=2):
            if None in row:
                raise RegistryError(f'{path}:{number}: extra unquoted CSV fields')
            if any(v is None for v in row.values()):
                raise RegistryError(f'{path}:{number}: missing CSV column')
            rows.append({key: value.strip() for key,value in row.items()})
        return rows


def is_iso_date(value: str) -> bool:
    try:
        return dt.date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def check_number(value: str, source: str, errors: list[str]) -> None:
    if value == '':
        return  # Unknown is blank, never silently equated to zero.
    if not re.fullmatch(r'\d+(?:\.\d+)?', value):
        errors.append(f'{source}: numerical estimate must be nonnegative or blank, got {value!r}')


def is_yes(value: str) -> bool:
    return value == 'yes'


def validate_rows(candidates: list[dict[str,str]], evidence: list[dict[str,str]], decisions: list[dict[str,str]], sources: list[dict[str,str]] | None = None) -> list[str]:
    errors: list[str] = []
    project_ids: set[str] = set()
    candidate_keys: set[tuple[str,str]] = set()
    domain_project_keys: set[tuple[str,str]] = set()
    for row in candidates:
        label = f'candidate[{row["project_id"]}/{row["domain"]}]'
        if not ID_RE.fullmatch(row['project_id']): errors.append(f'{label}: invalid project_id')
        project_ids.add(row['project_id'])
        if row['role'] not in ALLOWED_ROLES: errors.append(f'{label}: invalid role')
        if row['status'] not in ALLOWED_STATUSES: errors.append(f'{label}: invalid status')
        if row['target_country'] and not COUNTRY_RE.fullmatch(row['target_country']): errors.append(f'{label}: target_country must use ISO 2-letter code or blank for unknown')
        if row['role']!='HISTORICAL' and not row['target_country']: errors.append(f'{label}: target_country required for current projects')
        if row['first_seen'] and not is_iso_date(row['first_seen']): errors.append(f'{label}: invalid first_seen')
        try: domain = normalize_domain(row['domain'])
        except RegistryError as e:
            errors.append(f'{label}: {e}')
            continue
        if row['role'] != 'PROJECT' and not domain: errors.append(f'{label}: non-project candidate requires domain')
        if row['role'] == 'PROJECT' and domain == '' and row['status']=='GO': errors.append(f'{label}: no actual domain, status GO must be a verified decision')
        key=(row['project_id'],domain)
        if key in candidate_keys: errors.append(f'{label}: duplicate project+domain')
        candidate_keys.add(key)
        if domain: domain_project_keys.add(key)

    evidence_by_id: dict[str,dict[str,str]] = {}
    for row in evidence:
        eid = row['evidence_id']
        label=f'evidence[{eid}]'
        if not eid or not ID_RE.fullmatch(eid): errors.append(f'{label}: invalid evidence_id')
        if eid in evidence_by_id: errors.append(f'{label}: duplicate evidence_id')
        evidence_by_id[eid]=row
        if row['project_id'] not in project_ids: errors.append(f'{label}: project_id missing from candidates')
        try:
            if (row['project_id'],normalize_domain(row['domain'])) not in domain_project_keys: errors.append(f'{label}: evidence domain missing from candidates')
        except RegistryError as e: errors.append(f'{label}: {e}')
        if row['role'] not in {'HEAD','FOLLOWER_CANDIDATE','HISTORICAL'}: errors.append(f'{label}: invalid evidence role')
        if not is_iso_date(row['observed_date']): errors.append(f'{label}: observed_date required ISO format')
        if not COUNTRY_RE.fullmatch(row['country']): errors.append(f'{label}: country ISO 2-letter code required')
        if not row['source_report'] or not row['source_reference']: errors.append(f'{label}: source report/reference required (can be user-provided file ID)')
        for key in ['organic_traffic_est','organic_keywords','referring_domains','tool_page_traffic_est','nonbrand_tool_traffic_est']:
            check_number(row[key],f'{label}.{key}',errors)
        if row['first_launch_date'] and not is_iso_date(row['first_launch_date']): errors.append(f'{label}: invalid first_launch_date')
        if row['first_launch_date'] and row['observed_date'] and row['first_launch_date'] > row['observed_date']:
            errors.append(f'{label}: first_launch_date after observed_date')
        if row['success_grade'] not in {'A','B','C','D','NA'}: errors.append(f'{label}: success_grade must be A/B/C/D/NA')
        if row['cohort_verified'] not in {'yes','no'}: errors.append(f'{label}: cohort_verified must be yes/no')
        if row['cohort_verified']=='yes' and (not row['first_launch_date'] or not row['launch_source']):
            errors.append(f'{label}: verified cohort requires dated launch proof')
        if row['success_grade']=='A':
            if row['country'] == 'ZZ': errors.append(f'{label}: A requires a specific target-country database, not global/unknown scope')
            if 'Pages' not in row['source_report'] or 'Positions' not in row['source_report']:
                errors.append(f'{label}: A requires Pages + Positions nonbrand source verification')
            if row['role']!='FOLLOWER_CANDIDATE' or row['cohort_verified']!='yes':
                errors.append(f'{label}: A requires verified independent new entrant')
            for key in ['first_launch_date','launch_source','growth_evidence','tool_page_url','tool_page_traffic_est','nonbrand_tool_traffic_est','organic_traffic_est']:
                if row[key]=='': errors.append(f'{label}: A requires {key}')
            for key in ['tool_page_traffic_est','nonbrand_tool_traffic_est','organic_traffic_est']:
                if row[key] and re.fullmatch(r'\d+(?:\.\d+)?',row[key]) and float(row[key])<=0:
                    errors.append(f'{label}: A requires positive {key}')
            if row['tool_page_url']:
                try:
                    page_domain=normalize_domain(row['tool_page_url'])
                    source_domain=normalize_domain(row['domain'])
                    if page_domain != source_domain and not page_domain.endswith('.'+source_domain):
                        errors.append(f'{label}: A tool page URL must be on the same domain (review subdomain cases manually)')
                    if not row['tool_page_url'].startswith('https://'):
                        errors.append(f'{label}: A tool page URL must be an HTTPS page')
                except RegistryError as ex:
                    errors.append(f'{label}: invalid tool page URL: {ex}')
            if row['tool_page_traffic_est'] and row['nonbrand_tool_traffic_est']:
                try:
                    if float(row['nonbrand_tool_traffic_est']) > float(row['tool_page_traffic_est']):
                        errors.append(f'{label}: nonbrand_tool_traffic_est cannot exceed tool_page_traffic_est')
                except ValueError: pass
        if row['success_grade']=='C' and row['cohort_verified']=='no':
            pass  # Weak traffic is factual; age is unknown: not a proven failed new cohort.

    ids: set[str] = set()
    for row in decisions:
        label=f'decision[{row["decision_id"]}]'
        if not ID_RE.fullmatch(row['decision_id']): errors.append(f'{label}: invalid decision_id')
        if row['decision_id'] in ids: errors.append(f'{label}: duplicate decision_id')
        ids.add(row['decision_id'])
        if row['project_id'] not in project_ids: errors.append(f'{label}: project_id not found in candidates')
        if row['status'] not in DECISION_STATES: errors.append(f'{label}: invalid decision status')
        if not is_iso_date(row['decision_date']): errors.append(f'{label}: invalid decision_date')
        if not row['rationale'] or not row['next_action']: errors.append(f'{label}: rationale and next_action required')
        for key in ['demand_verified','serp_verified','differentiation_verified','technical_verified','cost_verified']:
            if row[key] not in {'yes','no'}: errors.append(f'{label}: {key} must be yes/no')
        evid=row['follower_evidence_id']
        if evid and evid not in evidence_by_id: errors.append(f'{label}: unknown follower_evidence_id {evid}')
        if row['status']=='GO':
            if is_iso_date(row['decision_date']) and row['decision_date'] >= '2026-12-01':
                markers = [word for word in row['rationale'].split() if word.startswith('AI_RESILIENCE=')]
                if markers != ['AI_RESILIENCE=PASS']:
                    errors.append(f'{label}: GO blocked — AI_RESILIENCE=PASS required as a unique whitespace-separated marker')
            if not evid:
                errors.append(f'{label}: GO blocked — no verified follower evidence')
            elif evid in evidence_by_id:
                e=evidence_by_id[evid]
                if e['project_id']!=row['project_id'] or e['success_grade']!='A' or e['cohort_verified']!='yes':
                    errors.append(f'{label}: GO blocked — evidence is not a same-project verified A-class follower')
            for key in ['demand_verified','serp_verified','differentiation_verified','technical_verified','cost_verified']:
                if not is_yes(row[key]): errors.append(f'{label}: GO blocked — {key} not verified')
    if sources is not None:
        errors.extend(validate_sources(sources))
        source_map = {x['source_id']: x for x in sources}
        for row in evidence:
            ref = row['source_reference']
            if ref.startswith('src:'):
                sid = ref[4:]
                if sid not in source_map:
                    errors.append(f'evidence[{row["evidence_id"]}]: linked source {sid!r} missing from sources.csv')
                elif row['success_grade'] == 'A' and source_map[sid]['verification_level'] in {'CHAT_SUMMARY_ONLY', 'BUNDLE_NOT_PER_ROW', 'PUBLIC_REFERENCE'}:
                    errors.append(f'evidence[{row["evidence_id"]}]: A-grade cannot cite weak or unlinked summary as primary proof')
    return errors


def validate_sources(sources: list[dict[str,str]], root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    ids: set[str] = set()
    for row in sources:
        sid = row['source_id']
        label = f'source[{sid}]'
        if not ID_RE.fullmatch(sid): errors.append(f'{label}: invalid source_id')
        if sid in ids: errors.append(f'{label}: duplicate source_id')
        ids.add(sid)
        if row['source_type'] not in {'USER_SCREENSHOT','USER_SCREENSHOT_BUNDLE','USER_RESEARCH_DOCUMENT','USER_SEMRUSH_EXPORT','HISTORICAL_CHAT','REPO_RECORD','PUBLIC_WEB'}:
            errors.append(f'{label}: unknown source_type')
        if row['source_date'] and not is_iso_date(row['source_date']): errors.append(f'{label}: invalid source_date')
        if row['country'] and not COUNTRY_RE.fullmatch(row['country']): errors.append(f'{label}: invalid country')
        if not row['title']: errors.append(f'{label}: missing title')
        loc = row['source_location']
        if row['source_type'] == 'PUBLIC_WEB':
            parsed = urlsplit(loc)
            if parsed.scheme not in {'http', 'https'} or not parsed.hostname or parsed.username or parsed.password:
                errors.append(f'{label}: PUBLIC_WEB requires a valid public HTTP(S) URL')
            if row['verification_level'] != 'PUBLIC_REFERENCE':
                errors.append(f'{label}: PUBLIC_WEB must remain a PUBLIC_REFERENCE, not original evidence')
        elif not loc.startswith(('library:', 'conversation:', 'chat:', 'repo:')) or len(loc.split(':',1)[1]) == 0:
            errors.append(f'{label}: source_location must be an explicit library/conversation/chat/repo locator')
        if row['verification_level'] not in {'ORIGINAL_AVAILABLE','DERIVED_DOCUMENT','CHAT_SUMMARY_ONLY','BUNDLE_NOT_PER_ROW','PUBLIC_REFERENCE'}:
            errors.append(f'{label}: invalid verification_level')
        if row['verification_level'] == 'PUBLIC_REFERENCE' and row['source_type'] != 'PUBLIC_WEB':
            errors.append(f'{label}: PUBLIC_REFERENCE requires PUBLIC_WEB source type')
        sha = row['sha256']
        if sha and not re.fullmatch(r'[a-f0-9]{64}', sha): errors.append(f'{label}: invalid SHA-256')
        if loc.startswith('repo:'):
            relative = loc[5:]
            full = (root / relative).resolve()
            if not full.is_relative_to(root.resolve()) or not full.is_file():
                errors.append(f'{label}: repo evidence location missing or outside repository')
            elif sha:
                import hashlib
                if hashlib.sha256(full.read_bytes()).hexdigest() != sha:
                    errors.append(f'{label}: repo source SHA-256 mismatch')
        if row['verification_level'] == 'ORIGINAL_AVAILABLE' and not sha:
            errors.append(f'{label}: ORIGINAL_AVAILABLE requires a content hash')
    return errors


def freshness_report(evidence: list[dict[str,str]], as_of: dt.date, max_age_days: int=90) -> dict:
    if max_age_days < 0: raise RegistryError('max_age_days must be >= 0')
    stale = []
    future = []
    current = []
    for r in evidence:
        date = dt.date.fromisoformat(r['observed_date'])
        age = (as_of-date).days
        item = {'evidence_id':r['evidence_id'], 'domain':r['domain'], 'country':r['country'], 'observed_date':r['observed_date'], 'age_days':age}
        if age < 0: future.append(item)
        elif age > max_age_days: stale.append(item)
        else: current.append(item)
    return {'as_of':as_of.isoformat(),'max_age_days':max_age_days,'stale':stale,'future_dated':future,'within_window_count':len(current),'total':len(evidence), 'note':'Evidence freshness is a warning, not proof of truth or an automatic rejection. It cannot certify Google rankings.'}


def validate_repository(root: Path = ROOT) -> list[str]:
    errors=[]
    skill=root/'.agents/skills/traffic-site-playbook/SKILL.md'
    if not skill.is_file(): return [f'Missing canonical Codex skill {skill}']
    body=skill.read_text(encoding='utf-8')
    if not body.startswith('---\n') or '\n---\n' not in body[4:]: errors.append('Invalid SKILL.md YAML frontmatter boundaries')
    if not re.search(r'^name:\s*traffic-site-playbook\s*$',body,re.M): errors.append('SKILL.md requires name: traffic-site-playbook')
    if not re.search(r'^description:\s*\S+',body,re.M): errors.append('SKILL.md requires nonblank description')
    for rel in ['references/feasibility-gates.md','references/semrush-evidence.md','references/build-and-release.md','references/research-register.md','templates/candidate-report.md','templates/release-checklist.json']:
        if not (skill.parent/rel).is_file(): errors.append(f'Missing skill supporting file: {rel}')
    checklist=skill.parent/'templates/release-checklist.json'
    if checklist.is_file():
        try:
            gates=json.loads(checklist.read_text(encoding='utf-8'))
            ids=[g['id'] for g in gates['stages']]
            if ids != ['LOCAL','GITHUB','CLOUDFLARE','SEO_LIVE','ADS']:
                errors.append('Release checklist must separate all five stages in order')
        except (json.JSONDecodeError,KeyError,TypeError): errors.append('Invalid release checklist JSON')
    if not (root/'.github/workflows/validate.yml').is_file(): errors.append('GitHub Actions validation workflow missing')
    # Audited historical original export metadata must remain consistent with
    # the source registry even though private raw exports are not stored in GitHub.
    import audit_rank_exports
    errors.extend(audit_rank_exports.verify_metadata(root))
    return errors


def check_all(root: Path=ROOT) -> tuple[dict[str,int],list[str]]:
    data=root/'data'
    try:
        tables={kind:read_table(kind,data) for kind in FIELDS}
    except RegistryError as e:
        return {},[str(e)]
    problems=validate_rows(tables['candidates'],tables['evidence'],tables['decisions'],tables['sources'])
    problems.extend(validate_repository(root))
    counts={name:len(rows) for name,rows in tables.items()}
    return counts,problems


def lookup_domain(value: str, data_dir: Path=DATA) -> dict:
    domain=normalize_domain(value)
    candidates=read_table('candidates',data_dir)
    evidence=read_table('evidence',data_dir)
    matches=[r for r in candidates if normalize_domain(r['domain'])==domain]
    records=[r for r in evidence if normalize_domain(r['domain'])==domain]
    return {'query':value,'normalized':domain,'known':bool(matches),'candidates':matches,'evidence':records}


def project_decisions(project: str, data_dir: Path=DATA) -> dict:
    decisions=[r for r in read_table('decisions',data_dir) if r['project_id']==project]
    evidence=[r for r in read_table('evidence',data_dir) if r['project_id']==project]
    decisions.sort(key=lambda r:(r['decision_date'],r['decision_id']))
    return {'project_id':project,'decisions':decisions,'verified_follower_evidence':[r for r in evidence if r['success_grade']=='A' and r['cohort_verified']=='yes']}


def main(args=None) -> int:
    parser=argparse.ArgumentParser(description='Traffic Site Playbook registry and pre-domain purchase gate')
    subs=parser.add_subparsers(dest='action',required=True)
    subs.add_parser('validate',help='Validate data, evidence gates and project Skill structure')
    p=subs.add_parser('lookup',help='Check whether domain was already researched; never auto-browse')
    p.add_argument('domain')
    p=subs.add_parser('decision',help='Inspect recorded decision and follower success evidence')
    p.add_argument('project_id')
    fresh=subs.add_parser('freshness',help='List evidence older than the given window; does not fetch new SEO data')
    fresh.add_argument('--as-of',default=dt.date.today().isoformat(),help='YYYY-MM-DD, default today')
    fresh.add_argument('--max-age-days',type=int,default=90)
    parsed=parser.parse_args(args)
    try:
        if parsed.action=='validate':
            counts,errors=check_all()
            if errors:
                print(json.dumps({'valid':False,'counts':counts,'errors':errors},ensure_ascii=False,indent=2))
                return 1
            print(json.dumps({'valid':True,'counts':counts,'note':'Schema gates passed; linked references are recorded, but source facts still require human verification.'},ensure_ascii=False,indent=2))
        elif parsed.action=='lookup':
            print(json.dumps(lookup_domain(parsed.domain),ensure_ascii=False,indent=2))
        elif parsed.action=='decision':
            print(json.dumps(project_decisions(parsed.project_id),ensure_ascii=False,indent=2))
        elif parsed.action=='freshness':
            if not is_iso_date(parsed.as_of): raise RegistryError('Invalid --as-of date; use YYYY-MM-DD')
            evidence=read_table('evidence')
            print(json.dumps(freshness_report(evidence,dt.date.fromisoformat(parsed.as_of),parsed.max_age_days),ensure_ascii=False,indent=2))
        return 0
    except RegistryError as error:
        print(f'ERROR: {error}',file=sys.stderr)
        return 2


if __name__=='__main__':
    raise SystemExit(main())
)

FIELDS = {
  'candidates': ['project_id','domain','role','target_country','language','status','first_seen','notes'],
  'evidence': ['evidence_id','project_id','domain','role','observed_date','country','source_report','source_reference','organic_traffic_est','organic_keywords','referring_domains','tool_page_url','tool_page_traffic_est','nonbrand_tool_traffic_est','first_launch_date','launch_source','growth_evidence','success_grade','cohort_verified','notes'],
  'decisions': ['decision_id','project_id','decision_date','status','demand_verified','serp_verified','differentiation_verified','technical_verified','cost_verified','follower_evidence_id','rationale','next_action'],
  'sources': ['source_id','source_type','source_date','country','title','source_location','sha256','verification_level','notes'],
}

class RegistryError(ValueError):
    pass


def normalize_domain(value: str) -> str:
    """Normalize a domain/URL for dedupe. Subdomains other than www stay distinct."""
    raw = (value or '').strip()
    if not raw:
        return ''
    try:
        parsed = urlsplit(raw if '://' in raw else 'https://' + raw)
        host = (parsed.hostname or '').lower().rstrip('.')
        if host.startswith('www.'):
            host = host[4:]
        host = host.encode('idna').decode('ascii')
    except (ValueError, UnicodeError) as e:
        raise RegistryError(f'Invalid domain {value!r}: {e}') from e
    if not host or '.' not in host or not re.fullmatch(r'[a-z0-9.-]+', host):
        raise RegistryError(f'Invalid domain: {value!r}')
    if '..' in host or any(not part or part.startswith('-') or part.endswith('-') for part in host.split('.')):
        raise RegistryError(f'Invalid domain: {value!r}')
    return host


def read_table(kind: str, data_dir: Path = DATA) -> list[dict[str,str]]:
    path = data_dir / f'{kind}.csv'
    if not path.is_file():
        raise RegistryError(f'Missing CSV: {path}')
    with path.open('r', encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        expected = FIELDS[kind]
        if reader.fieldnames != expected:
            raise RegistryError(f'{path}: header must be exactly {expected}; found {reader.fieldnames}')
        rows = []
        for number, row in enumerate(reader, start=2):
            if None in row:
                raise RegistryError(f'{path}:{number}: extra unquoted CSV fields')
            if any(v is None for v in row.values()):
                raise RegistryError(f'{path}:{number}: missing CSV column')
            rows.append({key: value.strip() for key,value in row.items()})
        return rows


def is_iso_date(value: str) -> bool:
    try:
        return dt.date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def check_number(value: str, source: str, errors: list[str]) -> None:
    if value == '':
        return  # Unknown is blank, never silently equated to zero.
    if not re.fullmatch(r'\d+(?:\.\d+)?', value):
        errors.append(f'{source}: numerical estimate must be nonnegative or blank, got {value!r}')


def is_yes(value: str) -> bool:
    return value == 'yes'


def validate_rows(candidates: list[dict[str,str]], evidence: list[dict[str,str]], decisions: list[dict[str,str]], sources: list[dict[str,str]] | None = None) -> list[str]:
    errors: list[str] = []
    project_ids: set[str] = set()
    candidate_keys: set[tuple[str,str]] = set()
    domain_project_keys: set[tuple[str,str]] = set()
    for row in candidates:
        label = f'candidate[{row["project_id"]}/{row["domain"]}]'
        if not ID_RE.fullmatch(row['project_id']): errors.append(f'{label}: invalid project_id')
        project_ids.add(row['project_id'])
        if row['role'] not in ALLOWED_ROLES: errors.append(f'{label}: invalid role')
        if row['status'] not in ALLOWED_STATUSES: errors.append(f'{label}: invalid status')
        if row['target_country'] and not COUNTRY_RE.fullmatch(row['target_country']): errors.append(f'{label}: target_country must use ISO 2-letter code or blank for unknown')
        if row['role']!='HISTORICAL' and not row['target_country']: errors.append(f'{label}: target_country required for current projects')
        if row['first_seen'] and not is_iso_date(row['first_seen']): errors.append(f'{label}: invalid first_seen')
        try: domain = normalize_domain(row['domain'])
        except RegistryError as e:
            errors.append(f'{label}: {e}')
            continue
        if row['role'] != 'PROJECT' and not domain: errors.append(f'{label}: non-project candidate requires domain')
        if row['role'] == 'PROJECT' and domain == '' and row['status']=='GO': errors.append(f'{label}: no actual domain, status GO must be a verified decision')
        key=(row['project_id'],domain)
        if key in candidate_keys: errors.append(f'{label}: duplicate project+domain')
        candidate_keys.add(key)
        if domain: domain_project_keys.add(key)

    evidence_by_id: dict[str,dict[str,str]] = {}
    for row in evidence:
        eid = row['evidence_id']
        label=f'evidence[{eid}]'
        if not eid or not ID_RE.fullmatch(eid): errors.append(f'{label}: invalid evidence_id')
        if eid in evidence_by_id: errors.append(f'{label}: duplicate evidence_id')
        evidence_by_id[eid]=row
        if row['project_id'] not in project_ids: errors.append(f'{label}: project_id missing from candidates')
        try:
            if (row['project_id'],normalize_domain(row['domain'])) not in domain_project_keys: errors.append(f'{label}: evidence domain missing from candidates')
        except RegistryError as e: errors.append(f'{label}: {e}')
        if row['role'] not in {'HEAD','FOLLOWER_CANDIDATE','HISTORICAL'}: errors.append(f'{label}: invalid evidence role')
        if not is_iso_date(row['observed_date']): errors.append(f'{label}: observed_date required ISO format')
        if not COUNTRY_RE.fullmatch(row['country']): errors.append(f'{label}: country ISO 2-letter code required')
        if not row['source_report'] or not row['source_reference']: errors.append(f'{label}: source report/reference required (can be user-provided file ID)')
        for key in ['organic_traffic_est','organic_keywords','referring_domains','tool_page_traffic_est','nonbrand_tool_traffic_est']:
            check_number(row[key],f'{label}.{key}',errors)
        if row['first_launch_date'] and not is_iso_date(row['first_launch_date']): errors.append(f'{label}: invalid first_launch_date')
        if row['first_launch_date'] and row['observed_date'] and row['first_launch_date'] > row['observed_date']:
            errors.append(f'{label}: first_launch_date after observed_date')
        if row['success_grade'] not in {'A','B','C','D','NA'}: errors.append(f'{label}: success_grade must be A/B/C/D/NA')
        if row['cohort_verified'] not in {'yes','no'}: errors.append(f'{label}: cohort_verified must be yes/no')
        if row['cohort_verified']=='yes' and (not row['first_launch_date'] or not row['launch_source']):
            errors.append(f'{label}: verified cohort requires dated launch proof')
        if row['success_grade']=='A':
            if row['country'] == 'ZZ': errors.append(f'{label}: A requires a specific target-country database, not global/unknown scope')
            if 'Pages' not in row['source_report'] or 'Positions' not in row['source_report']:
                errors.append(f'{label}: A requires Pages + Positions nonbrand source verification')
            if row['role']!='FOLLOWER_CANDIDATE' or row['cohort_verified']!='yes':
                errors.append(f'{label}: A requires verified independent new entrant')
            for key in ['first_launch_date','launch_source','growth_evidence','tool_page_url','tool_page_traffic_est','nonbrand_tool_traffic_est','organic_traffic_est']:
                if row[key]=='': errors.append(f'{label}: A requires {key}')
            for key in ['tool_page_traffic_est','nonbrand_tool_traffic_est','organic_traffic_est']:
                if row[key] and re.fullmatch(r'\d+(?:\.\d+)?',row[key]) and float(row[key])<=0:
                    errors.append(f'{label}: A requires positive {key}')
            if row['tool_page_url']:
                try:
                    page_domain=normalize_domain(row['tool_page_url'])
                    source_domain=normalize_domain(row['domain'])
                    if page_domain != source_domain and not page_domain.endswith('.'+source_domain):
                        errors.append(f'{label}: A tool page URL must be on the same domain (review subdomain cases manually)')
                    if not row['tool_page_url'].startswith('https://'):
                        errors.append(f'{label}: A tool page URL must be an HTTPS page')
                except RegistryError as ex:
                    errors.append(f'{label}: invalid tool page URL: {ex}')
            if row['tool_page_traffic_est'] and row['nonbrand_tool_traffic_est']:
                try:
                    if float(row['nonbrand_tool_traffic_est']) > float(row['tool_page_traffic_est']):
                        errors.append(f'{label}: nonbrand_tool_traffic_est cannot exceed tool_page_traffic_est')
                except ValueError: pass
        if row['success_grade']=='C' and row['cohort_verified']=='no':
            pass  # Weak traffic is factual; age is unknown: not a proven failed new cohort.

    ids: set[str] = set()
    for row in decisions:
        label=f'decision[{row["decision_id"]}]'
        if not ID_RE.fullmatch(row['decision_id']): errors.append(f'{label}: invalid decision_id')
        if row['decision_id'] in ids: errors.append(f'{label}: duplicate decision_id')
        ids.add(row['decision_id'])
        if row['project_id'] not in project_ids: errors.append(f'{label}: project_id not found in candidates')
        if row['status'] not in DECISION_STATES: errors.append(f'{label}: invalid decision status')
        if not is_iso_date(row['decision_date']): errors.append(f'{label}: invalid decision_date')
        if not row['rationale'] or not row['next_action']: errors.append(f'{label}: rationale and next_action required')
        for key in ['demand_verified','serp_verified','differentiation_verified','technical_verified','cost_verified']:
            if row[key] not in {'yes','no'}: errors.append(f'{label}: {key} must be yes/no')
        evid=row['follower_evidence_id']
        if evid and evid not in evidence_by_id: errors.append(f'{label}: unknown follower_evidence_id {evid}')
        if row['status']=='GO':
            if is_iso_date(row['decision_date']) and row['decision_date'] >= '2026-12-01':
                markers = [word for word in row['rationale'].split() if word.startswith('AI_RESILIENCE=')]
                if markers != ['AI_RESILIENCE=PASS']:
                    errors.append(f'{label}: GO blocked — AI_RESILIENCE=PASS required as a unique whitespace-separated marker')
            if not evid:
                errors.append(f'{label}: GO blocked — no verified follower evidence')
            elif evid in evidence_by_id:
                e=evidence_by_id[evid]
                if e['project_id']!=row['project_id'] or e['success_grade']!='A' or e['cohort_verified']!='yes':
                    errors.append(f'{label}: GO blocked — evidence is not a same-project verified A-class follower')
            for key in ['demand_verified','serp_verified','differentiation_verified','technical_verified','cost_verified']:
                if not is_yes(row[key]): errors.append(f'{label}: GO blocked — {key} not verified')
    if sources is not None:
        errors.extend(validate_sources(sources))
        source_map = {x['source_id']: x for x in sources}
        for row in evidence:
            ref = row['source_reference']
            if ref.startswith('src:'):
                sid = ref[4:]
                if sid not in source_map:
                    errors.append(f'evidence[{row["evidence_id"]}]: linked source {sid!r} missing from sources.csv')
                elif row['success_grade'] == 'A' and source_map[sid]['verification_level'] in {'CHAT_SUMMARY_ONLY', 'BUNDLE_NOT_PER_ROW', 'PUBLIC_REFERENCE'}:
                    errors.append(f'evidence[{row["evidence_id"]}]: A-grade cannot cite weak or unlinked summary as primary proof')
    return errors


def validate_sources(sources: list[dict[str,str]], root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    ids: set[str] = set()
    for row in sources:
        sid = row['source_id']
        label = f'source[{sid}]'
        if not ID_RE.fullmatch(sid): errors.append(f'{label}: invalid source_id')
        if sid in ids: errors.append(f'{label}: duplicate source_id')
        ids.add(sid)
        if row['source_type'] not in {'USER_SCREENSHOT','USER_SCREENSHOT_BUNDLE','USER_RESEARCH_DOCUMENT','USER_SEMRUSH_EXPORT','HISTORICAL_CHAT','REPO_RECORD','PUBLIC_WEB'}:
            errors.append(f'{label}: unknown source_type')
        if row['source_date'] and not is_iso_date(row['source_date']): errors.append(f'{label}: invalid source_date')
        if row['country'] and not COUNTRY_RE.fullmatch(row['country']): errors.append(f'{label}: invalid country')
        if not row['title']: errors.append(f'{label}: missing title')
        loc = row['source_location']
        if row['source_type'] == 'PUBLIC_WEB':
            parsed = urlsplit(loc)
            if parsed.scheme not in {'http', 'https'} or not parsed.hostname or parsed.username or parsed.password:
                errors.append(f'{label}: PUBLIC_WEB requires a valid public HTTP(S) URL')
            if row['verification_level'] != 'PUBLIC_REFERENCE':
                errors.append(f'{label}: PUBLIC_WEB must remain a PUBLIC_REFERENCE, not original evidence')
        elif not loc.startswith(('library:', 'conversation:', 'chat:', 'repo:')) or len(loc.split(':',1)[1]) == 0:
            errors.append(f'{label}: source_location must be an explicit library/conversation/chat/repo locator')
        if row['verification_level'] not in {'ORIGINAL_AVAILABLE','DERIVED_DOCUMENT','CHAT_SUMMARY_ONLY','BUNDLE_NOT_PER_ROW','PUBLIC_REFERENCE'}:
            errors.append(f'{label}: invalid verification_level')
        if row['verification_level'] == 'PUBLIC_REFERENCE' and row['source_type'] != 'PUBLIC_WEB':
            errors.append(f'{label}: PUBLIC_REFERENCE requires PUBLIC_WEB source type')
        sha = row['sha256']
        if sha and not re.fullmatch(r'[a-f0-9]{64}', sha): errors.append(f'{label}: invalid SHA-256')
        if loc.startswith('repo:'):
            relative = loc[5:]
            full = (root / relative).resolve()
            if not full.is_relative_to(root.resolve()) or not full.is_file():
                errors.append(f'{label}: repo evidence location missing or outside repository')
            elif sha:
                import hashlib
                if hashlib.sha256(full.read_bytes()).hexdigest() != sha:
                    errors.append(f'{label}: repo source SHA-256 mismatch')
        if row['verification_level'] == 'ORIGINAL_AVAILABLE' and not sha:
            errors.append(f'{label}: ORIGINAL_AVAILABLE requires a content hash')
    return errors


def freshness_report(evidence: list[dict[str,str]], as_of: dt.date, max_age_days: int=90) -> dict:
    if max_age_days < 0: raise RegistryError('max_age_days must be >= 0')
    stale = []
    future = []
    current = []
    for r in evidence:
        date = dt.date.fromisoformat(r['observed_date'])
        age = (as_of-date).days
        item = {'evidence_id':r['evidence_id'], 'domain':r['domain'], 'country':r['country'], 'observed_date':r['observed_date'], 'age_days':age}
        if age < 0: future.append(item)
        elif age > max_age_days: stale.append(item)
        else: current.append(item)
    return {'as_of':as_of.isoformat(),'max_age_days':max_age_days,'stale':stale,'future_dated':future,'within_window_count':len(current),'total':len(evidence), 'note':'Evidence freshness is a warning, not proof of truth or an automatic rejection. It cannot certify Google rankings.'}


def validate_repository(root: Path = ROOT) -> list[str]:
    errors=[]
    skill=root/'.agents/skills/traffic-site-playbook/SKILL.md'
    if not skill.is_file(): return [f'Missing canonical Codex skill {skill}']
    body=skill.read_text(encoding='utf-8')
    if not body.startswith('---\n') or '\n---\n' not in body[4:]: errors.append('Invalid SKILL.md YAML frontmatter boundaries')
    if not re.search(r'^name:\s*traffic-site-playbook\s*$',body,re.M): errors.append('SKILL.md requires name: traffic-site-playbook')
    if not re.search(r'^description:\s*\S+',body,re.M): errors.append('SKILL.md requires nonblank description')
    for rel in ['references/feasibility-gates.md','references/semrush-evidence.md','references/build-and-release.md','references/research-register.md','templates/candidate-report.md','templates/release-checklist.json']:
        if not (skill.parent/rel).is_file(): errors.append(f'Missing skill supporting file: {rel}')
    checklist=skill.parent/'templates/release-checklist.json'
    if checklist.is_file():
        try:
            gates=json.loads(checklist.read_text(encoding='utf-8'))
            ids=[g['id'] for g in gates['stages']]
            if ids != ['LOCAL','GITHUB','CLOUDFLARE','SEO_LIVE','ADS']:
                errors.append('Release checklist must separate all five stages in order')
        except (json.JSONDecodeError,KeyError,TypeError): errors.append('Invalid release checklist JSON')
    if not (root/'.github/workflows/validate.yml').is_file(): errors.append('GitHub Actions validation workflow missing')
    # Audited historical original export metadata must remain consistent with
    # the source registry even though private raw exports are not stored in GitHub.
    import audit_rank_exports
    errors.extend(audit_rank_exports.verify_metadata(root))
    return errors


def check_all(root: Path=ROOT) -> tuple[dict[str,int],list[str]]:
    data=root/'data'
    try:
        tables={kind:read_table(kind,data) for kind in FIELDS}
    except RegistryError as e:
        return {},[str(e)]
    problems=validate_rows(tables['candidates'],tables['evidence'],tables['decisions'],tables['sources'])
    problems.extend(validate_repository(root))
    counts={name:len(rows) for name,rows in tables.items()}
    return counts,problems


def lookup_domain(value: str, data_dir: Path=DATA) -> dict:
    domain=normalize_domain(value)
    candidates=read_table('candidates',data_dir)
    evidence=read_table('evidence',data_dir)
    matches=[r for r in candidates if normalize_domain(r['domain'])==domain]
    records=[r for r in evidence if normalize_domain(r['domain'])==domain]
    return {'query':value,'normalized':domain,'known':bool(matches),'candidates':matches,'evidence':records}


def project_decisions(project: str, data_dir: Path=DATA) -> dict:
    decisions=[r for r in read_table('decisions',data_dir) if r['project_id']==project]
    evidence=[r for r in read_table('evidence',data_dir) if r['project_id']==project]
    decisions.sort(key=lambda r:(r['decision_date'],r['decision_id']))
    return {'project_id':project,'decisions':decisions,'verified_follower_evidence':[r for r in evidence if r['success_grade']=='A' and r['cohort_verified']=='yes']}


def main(args=None) -> int:
    parser=argparse.ArgumentParser(description='Traffic Site Playbook registry and pre-domain purchase gate')
    subs=parser.add_subparsers(dest='action',required=True)
    subs.add_parser('validate',help='Validate data, evidence gates and project Skill structure')
    p=subs.add_parser('lookup',help='Check whether domain was already researched; never auto-browse')
    p.add_argument('domain')
    p=subs.add_parser('decision',help='Inspect recorded decision and follower success evidence')
    p.add_argument('project_id')
    fresh=subs.add_parser('freshness',help='List evidence older than the given window; does not fetch new SEO data')
    fresh.add_argument('--as-of',default=dt.date.today().isoformat(),help='YYYY-MM-DD, default today')
    fresh.add_argument('--max-age-days',type=int,default=90)
    parsed=parser.parse_args(args)
    try:
        if parsed.action=='validate':
            counts,errors=check_all()
            if errors:
                print(json.dumps({'valid':False,'counts':counts,'errors':errors},ensure_ascii=False,indent=2))
                return 1
            print(json.dumps({'valid':True,'counts':counts,'note':'Schema gates passed; linked references are recorded, but source facts still require human verification.'},ensure_ascii=False,indent=2))
        elif parsed.action=='lookup':
            print(json.dumps(lookup_domain(parsed.domain),ensure_ascii=False,indent=2))
        elif parsed.action=='decision':
            print(json.dumps(project_decisions(parsed.project_id),ensure_ascii=False,indent=2))
        elif parsed.action=='freshness':
            if not is_iso_date(parsed.as_of): raise RegistryError('Invalid --as-of date; use YYYY-MM-DD')
            evidence=read_table('evidence')
            print(json.dumps(freshness_report(evidence,dt.date.fromisoformat(parsed.as_of),parsed.max_age_days),ensure_ascii=False,indent=2))
        return 0
    except RegistryError as error:
        print(f'ERROR: {error}',file=sys.stderr)
        return 2


if __name__=='__main__':
    raise SystemExit(main())
