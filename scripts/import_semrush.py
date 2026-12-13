#!/usr/bin/env python3
"""Stage Semrush CSV/TSV exports for review without modifying trusted evidence.

No external API/dependency. Never treats rankings, keywords, or whole-domain traffic
as proof of nonbrand tool-page success or a verified young domain.
"""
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

KEYS = {
    'keyword': ['keyword', 'keyword phrase','关键词', 'search query'],
    'url': ['url','landing page','page url','页面 url', '排名网址','排名页面'],
    'position': ['position','pos.','pos','ranking','排名','当前排名'],
    'traffic': ['traffic','traffic (desc)','traffic estimate','traffic est.','估算流量','流量'],
    'volume': ['volume','search volume','search vol.','搜索量','美国搜索量'],
    'kd': ['kd','keyword difficulty','keyword difficulty %','kd %','kd%','难度','关键词难度'],
    'cpc': ['cpc','cpc (usd)','cpc usd','每次点击费用','每次点击成本'],
    'page_keywords': ['keywords', 'keywords count', 'number of keywords', '关键词数', '自然搜索关键词'],
}
OUTPUT_FIELDS = ['keyword','url','position','traffic_est','volume','kd','cpc','page_keywords','source_row','review_flags']


def key_name(v: str) -> str:
    return re.sub(r'\s+', ' ', re.sub(r'[\uFEFF\s_]+',' ',v.lower().strip())).strip()


def numeric(v: str) -> str:
    v=(v or '').strip().replace(',','').replace(' ','').replace('%','')
    return v if re.fullmatch(r'(?:\d+(?:\.\d+)?|\.\d+)',v) else ''


def parse_export(source: Path, report: str, domain: str) -> tuple[list[dict],dict]:
    import traffic_site as t
    if source.suffix.lower() not in {'.csv','.tsv','.txt'}:
        raise ValueError('Use a Semrush CSV/TSV/TXT text export (not a screenshot or Excel file).')
    data=source.read_bytes()
    if not data or len(data)>30_000_000:
        raise ValueError('Input must be nonempty and at most 30MB')
    body=data.decode('utf-8-sig')
    if '\x00' in body: raise ValueError('Binary content is not a text export')
    first=body[:15000]
    try: dialect=csv.Sniffer().sniff(first,delimiters=',;\t')
    except csv.Error: dialect=csv.excel_tab if '\t' in first.split('\n')[0] else csv.excel
    reader=csv.DictReader(io.StringIO(body,newline=''),dialect=dialect)
    header=reader.fieldnames or []
    normalized={key_name(v):v for v in header if v}
    mapping={}
    for key,aliases in KEYS.items():
        for alias in aliases:
            col=normalized.get(key_name(alias))
            if col is not None:
                mapping[key]=col
                break
    required=('keyword','url') if report=='positions' else ('url',)
    missing=[name for name in required if name not in mapping]
    if missing: raise ValueError(f'Missing required {report} columns: {missing}. Found {header}')
    host=t.normalize_domain(domain)
    rows=[]
    bad_urls=0
    for n,row in enumerate(reader,start=2):
        if not any((v or '').strip() for v in row.values() if isinstance(v,str)): continue
        values={k:(row.get(col) or '').strip() for k,col in mapping.items()}
        url=values.get('url','')
        if not url: continue
        try:
            page_host=t.normalize_domain(url)
            mismatch=page_host!=host and not page_host.endswith('.'+host)
        except t.RegistryError: mismatch=True
        keyword=values.get('keyword','') if report=='positions' else ''
        flags=[]
        if mismatch: flags.append('URL_HOST_MISMATCH');bad_urls+=1
        for metric in ('position','traffic','volume','kd','cpc','page_keywords'):
            val=values.get(metric,'')
            if val and not numeric(val): flags.append('UNPARSED_'+metric.upper())
        rows.append({'keyword':keyword,'url':url,'position':numeric(values.get('position','')),'traffic_est':numeric(values.get('traffic','')),
            'volume':numeric(values.get('volume','')),'kd':numeric(values.get('kd','')),'cpc':numeric(values.get('cpc','')),'page_keywords':numeric(values.get('page_keywords','')),
            'source_row':str(n),'review_flags':';'.join(flags)})
    if not rows: raise ValueError('No rows with usable URLs')
    # Duplicate export rows may arise from keyword/page repeated across SERP features.
    # Keep an auditable representative and NEVER add duplicate traffic together.
    seen={}
    for row in rows:
        # Preserve case-sensitive paths, query strings and trailing slash in report URLs.
        k=(' '.join(row['keyword'].casefold().split()), row['url'].strip()) if report=='positions' else (row['url'].strip(),)
        best=seen.get(k)
        if best is None:
            seen[k]=row
        else:
            def score(x):
                try: rank=float(x['position'])
                except ValueError: rank=10000.0
                return (-rank,float(x['traffic_est'] or 0))
            if score(row)>score(best): seen[k]=row
    result=list(seen.values())
    summary={
        'report':report,'domain':host,'raw_rows':len(rows),'unique_rows':len(result),'duplicate_rows':len(rows)-len(result),
        'url_host_mismatches_raw':bad_urls,'input_columns':header,'mapped_columns':mapping,
        'source_sha256':hashlib.sha256(data).hexdigest(),
        'warning':'REVIEW ONLY: not imported to evidence.csv, not proof of site age, nonbrand search or GO. Do not add ranking-row traffic to infer domain totals.'}
    return result,summary


def source_matches(path: Path, digest: str, country: str, observed_date: str) -> dict:
    """Exact byte identity is a reuse clue, not proof of country or report scope."""
    if not path.is_file():
        return {'registry_status':'NOT_AVAILABLE','matches':[]}
    with path.open(encoding='utf-8-sig',newline='') as f:
        rows=csv.DictReader(f)
        required={'source_id','sha256','country','source_date','verification_level'}
        if not required.issubset(rows.fieldnames or []):
            raise ValueError('Source registry missing required columns')
        found=[]
        for row in rows:
            if (row.get('sha256') or '').strip().lower()!=digest.lower():continue
            found.append({'source_id':row['source_id'],'country':row['country'],
                          'source_date':row['source_date'],'verification_level':row['verification_level'],
                          'same_country_date':row['country']==country and row['source_date']==observed_date})
    return {'registry_status':'CHECKED','matches':found,
            'instruction':'Review original report type, exact URL and scope before reuse; do not assume GO or current metrics.'}


def stage_stub(info: dict, country: str, observed_date: str) -> str:
    # Distinct bytes in the same market/date/report must not overwrite prior staged evidence.
    return re.sub(r'[^a-zA-Z0-9._-]+','-',f'{info["domain"]}-{country}-{observed_date}-{info["report"]}-{info["source_sha256"]}')


def main(argv=None)->int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('--report',required=True,choices=['positions','pages'])
    parser.add_argument('--domain',required=True)
    parser.add_argument('--country',required=True)
    parser.add_argument('--date',required=True,dest='observed_date')
    parser.add_argument('--output',type=Path,help='Directory for review-ready normalized CSV and provenance JSON; default staging/semrush')
    parser.add_argument('--sources',type=Path,default=Path(__file__).resolve().parents[1]/'data'/'sources.csv',help='Existing source registry; read only')
    args=parser.parse_args(argv)
    if not re.fullmatch(r'[A-Z]{2}',args.country): parser.error('--country must be a two-letter uppercase country code')
    try:
        if dt.date.fromisoformat(args.observed_date).isoformat()!=args.observed_date: raise ValueError('invalid date')
        rows,info=parse_export(args.source,args.report,args.domain)
        info['source_reuse']=source_matches(args.sources,info['source_sha256'],args.country,args.observed_date)
    except (ValueError,UnicodeError,OSError,csv.Error) as exc:
        print(f'ERROR: {exc}',file=sys.stderr);return 2
    output=args.output or Path('staging/semrush')
    output.mkdir(parents=True,exist_ok=True)
    stub=stage_stub(info,args.country,args.observed_date)
    csv_path=output/(stub+'.csv')
    with csv_path.open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=OUTPUT_FIELDS);writer.writeheader();writer.writerows(rows)
    info.update({'observed_date':args.observed_date,'country':args.country,'staged_csv':str(csv_path)})
    (output/(stub+'.json')).write_text(json.dumps(info,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(info,ensure_ascii=False,indent=2));return 0

if __name__=='__main__':raise SystemExit(main())
