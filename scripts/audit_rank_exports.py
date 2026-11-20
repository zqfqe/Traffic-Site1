#!/usr/bin/env python3
"""Audit six real historical Semrush TSV exports; originals stay outside GitHub.

- Recompute keyword counts, duplicate keyword+URL rows, and rank-row estimates.
- Refuse mismatched SHA-256, URL hosts, row shapes, or expected report counts.
- Verify committed audit metadata in CI without requiring private originals.
- NEVER equate ranking-row traffic with site traffic, page traffic, or success
  by a later-entrant tool website.
"""
from __future__ import annotations

import argparse
import csv
from decimal import Decimal, InvalidOperation
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit, urlunsplit

import traffic_site as t

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / 'data/original-exports.csv'
AUDITS = ROOT / 'data/audits'
COLUMNS = ['project_id','domain','source_id','source_filename','sha256','expected_raw_rows',
           'expected_unique_rows','expected_sample_traffic','expected_columns',
           'traffic_column_index','scope_country','report_snapshot_date']
PROJECTS = {'tap-bpm':'20261118','piano-chord':'20261109','convert-units':'20261031'}
PROJECT_EXPECTATIONS = {
    'tap-bpm':(600,570,462,103,Decimal('42078')),
    'piano-chord':(1600,1186,1142,0,Decimal('69606')),
    'convert-units':(600,595,546,0,Decimal('12949')),
}

class AuditError(ValueError):
    pass


def read_catalog(path: Path=CATALOG) -> list[dict[str,str]]:
    with path.open('r',encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        if reader.fieldnames!=COLUMNS:
            raise AuditError('Catalog header differs from expected original-export schema')
        rows=list(reader)
    if len(rows)!=6 or len({r['source_id'] for r in rows})!=len(rows):
        raise AuditError('Original export catalog must contain exactly six uniquely identified files')
    for r in rows:
        if r['project_id'] not in PROJECTS:
            raise AuditError('Unknown research project in catalog')
        if not re.fullmatch(r'[0-9a-f]{64}',r['sha256']):
            raise AuditError('Bad SHA-256 in catalog')
    return rows


def normalized_key(keyword: str, url_string: str, domain: str) -> tuple[str,str]:
    keyword=re.sub(r'\s+',' ',keyword).strip().casefold()
    if not keyword:
        raise AuditError('Missing keyword')
    url=urlsplit(url_string.strip())
    if url.scheme not in {'http','https'} or not url.hostname:
        raise AuditError('Ranked URL must be absolute HTTP(S)')
    host=t.normalize_domain(url_string)
    if host != domain:
        raise AuditError(f'Ranked URL host {host} is not report host {domain}')
    path=(url.path or '/').rstrip('/') or '/'
    norm=urlunsplit((url.scheme.lower(),host,path,url.query,''))
    return keyword,norm


def parse_original(path: Path, spec: dict[str,str]) -> tuple[dict,dict]:
    if not path.is_file():
        raise AuditError(f'Original file not available: {path}')
    data=path.read_bytes()
    if hashlib.sha256(data).hexdigest()!=spec['sha256']:
        raise AuditError(f'{path.name}: source hash differs from historical original')
    try:
        rows=list(csv.reader(data.decode('utf-8-sig').splitlines(),delimiter='\t'))
    except UnicodeError as exc:
        raise AuditError(f'{path.name}: original not valid UTF-8') from exc
    count=int(spec['expected_columns'])
    traffic_index=int(spec['traffic_column_index'])
    winners={}
    for n,fields in enumerate(rows,start=1):
        if len(fields)!=count:
            raise AuditError(f'{path.name}:{n} expected {count} columns, got {len(fields)}')
        try:
            key=normalized_key(fields[0],fields[-2],spec['domain'])
            traffic=Decimal(fields[traffic_index].replace(',','').strip())
        except (ValueError,InvalidOperation) as exc:
            raise AuditError(f'{path.name}:{n} malformed keyword, URL or traffic: {exc}') from exc
        if traffic<0 or not traffic.is_finite():
            raise AuditError(f'{path.name}:{n} invalid traffic estimate')
        if key not in winners or winners[key]<traffic:
            winners[key]=traffic
    sample=sum(winners.values(),Decimal('0'))
    comparisons=[('expected_raw_rows',len(rows)),('expected_unique_rows',len(winners)),('expected_sample_traffic',sample)]
    for field,actual in comparisons:
        if Decimal(spec[field])!=Decimal(actual):
            raise AuditError(f'{path.name}: {field} expected {spec[field]} but recomputed {actual}')
    entry={
        'source_id':spec['source_id'],'domain':spec['domain'], 'filename':spec['source_filename'],
        'sha256':spec['sha256'],'raw_rows':len(rows),'unique_keyword_url_rows':len(winners),
        'source_sample_traffic_est':str(sample), 'unique_keyword_texts':len({key[0] for key in winners}),
    }
    return entry,winners


def audit_project(project: str, source_dir: Path, catalog: list[dict]|None=None) -> dict:
    if project not in PROJECTS: raise AuditError(f'Unknown project {project}')
    catalog=catalog if catalog is not None else read_catalog()
    group=[s for s in catalog if s['project_id']==project]
    if not group: raise AuditError(f'No original files registered for {project}')
    entries=[]
    all_rows={}
    by_domain={}
    raw_total=0
    for spec in group:
        entry,rows=parse_original(source_dir/spec['source_filename'],spec)
        entries.append(entry)
        raw_total+=entry['raw_rows']
        for key,traffic in rows.items():
            full_key=(spec['domain'],*key)
            if full_key not in all_rows or all_rows[full_key]<traffic:
                all_rows[full_key]=traffic
            by_domain.setdefault(key[0],set()).add(spec['domain'])
    keywords=len(by_domain)
    shared=sum(1 for domains in by_domain.values() if len(domains)>=2)
    sample=sum(all_rows.values(),Decimal('0'))
    expected=PROJECT_EXPECTATIONS[project]
    if (raw_total,len(all_rows),keywords,shared,sample)!=expected:
        raise AuditError(f'{project}: whole-project aggregate disagrees with independently recorded source research')
    return {
        'audit_version':'original-rank-exports-v1', 'project':project,'country':'US',
        'date_from_research_plan':group[0]['report_snapshot_date'],
        'source_count':len(group), 'raw_rank_rows':raw_total,
        'deduplicated_rank_rows':len(all_rows),'duplicate_rank_rows':raw_total-len(all_rows),
        'unique_keyword_texts':keywords,'keywords_in_multiple_domains':shared,
        'rank_row_estimated_traffic_sample_total':str(sample), 'originals':entries,
        'interpretation':'Semrush historical ranking-row traffic SAMPLE. NOT domain traffic; NOT page traffic; NOT verified nonbrand traffic; NOT a new entrant success signal.',
        'limitations': 'Source hashes and computations are reproducible; Semrush accuracy, age of competitors, and exact export timestamps have not been independently validated.',
    }


def audit_filename(project: str) -> Path:
    return AUDITS/f'{project}-{PROJECTS[project]}-rank-sample.json'


def verify_metadata(root:Path=ROOT) -> list[str]:
    """CI audit of source IDs, original hashes and persisted results; no raw files needed."""
    errors=[]
    catalog=read_catalog(root/'data/original-exports.csv')
    sources={r['source_id']:r for r in t.read_table('sources',root/'data')}
    evidence=t.read_table('evidence',root/'data')
    for spec in catalog:
        source=sources.get(spec['source_id'])
        if not source:
            errors.append(f'Missing source {spec["source_id"]}')
            continue
        if source['sha256']!=spec['sha256'] or source['verification_level']!='ORIGINAL_AVAILABLE' or source['source_type']!='USER_SEMRUSH_EXPORT':
            errors.append(f'Original source metadata mismatch: {spec["source_id"]}')
        if not source['source_location'].startswith('library:libfile_'):
            errors.append(f'Original source is missing a durable private Library pointer: {spec["source_id"]}')
        if not any(r['source_reference']=='src:'+spec['source_id'] for r in evidence):
            errors.append(f'Original source not linked to evidence registry: {spec["source_id"]}')
    for project in PROJECTS:
        file=root/'data/audits'/f'{project}-{PROJECTS[project]}-rank-sample.json'
        try:
            report=json.loads(file.read_text(encoding='utf-8'))
        except (OSError,json.JSONDecodeError):
            errors.append(f'Invalid or missing committed audit for {project}')
            continue
        group=[r for r in catalog if r['project_id']==project]
        expect=PROJECT_EXPECTATIONS[project]
        if (report.get('raw_rank_rows'),report.get('deduplicated_rank_rows'),report.get('unique_keyword_texts'),report.get('keywords_in_multiple_domains'),str(report.get('rank_row_estimated_traffic_sample_total')))!=(expect[0],expect[1],expect[2],expect[3],str(expect[4])):
            errors.append(f'{project} committed totals differ from independently recorded audit expectations')
        originals=report.get('originals',[])
        if len(originals)!=len(group) or len({x.get('source_id') for x in originals})!=len(group):
            errors.append(f'{project} committed original list incomplete or duplicated')
        for spec in group:
            row=next((x for x in originals if x.get('source_id')==spec['source_id']),None)
            if not row or row.get('sha256')!=spec['sha256'] or row.get('raw_rows')!=int(spec['expected_raw_rows']) or row.get('unique_keyword_url_rows')!=int(spec['expected_unique_rows']) or str(row.get('source_sample_traffic_est'))!=str(spec['expected_sample_traffic']):
                errors.append(f'{project} original export counts/hash mismatch for {spec["source_id"]}')
    return errors


def main(argv=None)->int:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source-dir',type=Path,help='Private local folder containing exact original filenames; never commit these files')
    p.add_argument('--project',choices=sorted(PROJECTS),help='Project to reproduce from private originals')
    p.add_argument('--output',type=Path,help='Output JSON path (default data/audits/<project>-...)')
    p.add_argument('--verify-metadata',action='store_true',help='Check committed audit metadata against source registry (does NOT read original files)')
    args=p.parse_args(argv)
    try:
        if args.verify_metadata:
            issues=verify_metadata()
            print(json.dumps({'verified_metadata':not bool(issues),'errors':issues},indent=2))
            return 1 if issues else 0
        if not args.source_dir or not args.project:
            p.error('To reproduce original exports, provide both --source-dir and --project')
        report=audit_project(args.project,args.source_dir)
        target=args.output or audit_filename(args.project)
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(f'{args.project}: {report["raw_rank_rows"]} raw rows, {report["deduplicated_rank_rows"]} deduplicated, {report["unique_keyword_texts"]} keyword texts; metadata saved to {target}')
        return 0
    except (AuditError,OSError,ValueError,csv.Error) as exc:
        print(f'ERROR: {exc}')
        return 2

if __name__=='__main__':
    raise SystemExit(main())
