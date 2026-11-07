#!/usr/bin/env python3
"""Stage linked published English witnesses for review; never autoproclaim verification.

Fetches an existing curated source's already-cited English witness, records its
exact source URL, hashes, and a readable text extraction in an *unpublished*
research folder. Does not modify sources/*, site/, or public article HTML.

Usage: python scripts/capture_english_witnesses.py
       python scripts/capture_english_witnesses.py --id tertullian-ad-nationes-1-13
       python scripts/capture_english_witnesses.py --offline-fixture tests/fixtures/witness.html --id ...
"""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import hashlib
import ipaddress
import json
import os
from pathlib import Path
import re
import socket
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen, build_opener, HTTPRedirectHandler
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'research' / 'english-witness-candidates'
LIMIT = 5 * 1024 * 1024
AGENT = 'HOIHCC Historical Source Edition Indexer/1.0 (bibliographic verification; non-commercial scholarly archive)'


def eligible(url: str, check_dns: bool = True) -> str:
    parsed = urlsplit(url)
    if parsed.scheme != 'https' or not parsed.hostname or parsed.port not in (None, 443):
        raise ValueError('Source URL must use HTTPS on port 443')
    if parsed.username or parsed.password:
        raise ValueError('Credentials are not supported in source URLs')
    hostname=parsed.hostname.lower().strip('.')
    if hostname in {'localhost', 'localhost.localdomain'} or hostname.endswith(('.local','.internal','.localhost')):
        raise ValueError('Source hostname must be public')
    try:
        direct_ip=ipaddress.ip_address(hostname)
    except ValueError:
        direct_ip=None
    if direct_ip is not None and not direct_ip.is_global:
        raise ValueError('Source IP must be public')
    if check_dns:
        try: addresses=socket.getaddrinfo(hostname,443,type=socket.SOCK_STREAM)
        except socket.gaierror as exc:raise ValueError(f'Could not resolve source: {hostname}') from exc
        if not addresses:raise ValueError(f'No addresses found for {hostname}')
        for info in addresses:
            ip=ipaddress.ip_address(info[4][0])
            if not ip.is_global:raise ValueError('Source resolves to a non-public address')
    return url


class PublicHTTPSRedirectHandler(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        eligible(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url: str) -> tuple[bytes,str,str]:
    eligible(url)
    opener=build_opener(PublicHTTPSRedirectHandler())
    request=Request(url,headers={'User-Agent':AGENT, 'Accept':'text/html, text/plain;q=0.9'})
    with opener.open(request,timeout=18) as response:
        final=response.geturl()
        eligible(final)
        content_type=response.headers.get('Content-Type','')
        if 'text/html' not in content_type and 'text/plain' not in content_type:
            raise ValueError(f'Not an English text/HTML witness: {content_type}')
        body=response.read(LIMIT+1)
        if len(body)>LIMIT:raise ValueError('Witness response exceeds capture limit')
    return body,final,content_type


def extract_readable_text(body: bytes, content_type: str) -> tuple[str, str]:
    if 'text/plain' in content_type:
        text=body.decode('utf-8','replace')
        return '', '\n'.join(line.rstrip() for line in text.splitlines()).strip()
    soup=BeautifulSoup(body,'html.parser')
    title=soup.title.get_text(' ',strip=True) if soup.title else ''
    for tag in soup(['script','style','svg','nav','footer','header','form','noscript','iframe']):tag.decompose()
    # This is a *candidate*, not a certified section transcription. The site
    # may put notes, menus, page numbers or other material in its main region.
    target=(soup.select_one('main article') or soup.select_one('article') or
            soup.select_one('main') or soup.select_one('[role="main"]') or
            soup.select_one('#content') or soup.select_one('.content') or soup.body or soup)
    blocks=[]
    for child in target.find_all(['h1','h2','h3','h4','p','li','blockquote'],recursive=True):
        if child.find_parent(['nav','aside','footer','header']):continue
        value=child.get_text(' ',strip=True)
        if value and not (child.name=='li' and len(value)<3):blocks.append(value)
    if not blocks:
        value=target.get_text('\n',strip=True)
        blocks=[line for line in value.splitlines() if line.strip()]
    return title, '\n\n'.join(blocks)


def capture_one(record: dict, fetcher=fetch, output: Path=OUTPUT):
    edition=record.get('english_edition') or {}
    url=edition.get('source_url') or next((u for u in record.get('original_urls',[]) if u.startswith('https://')),None)
    if not url:return {'id':record['id'],'status':'no_english_source_url'}
    source=output/record['id'];source.mkdir(parents=True,exist_ok=True)
    manifest=source/'capture.json'
    try:
        body,final,kind=fetcher(url)
        title,text=extract_readable_text(body,kind)
        digest=hashlib.sha256(body).hexdigest()
        text_digest=hashlib.sha256(text.encode('utf8')).hexdigest()
        old=json.loads(manifest.read_text(encoding='utf8')) if manifest.exists() else {}
        # Avoid changes to Git history when the remote witness is unchanged.
        if old.get('response_sha256')==digest and old.get('text_sha256')==text_digest:
            return {'id':record['id'],'status':'unchanged','character_count':len(text)}
        # Do not write text for translations whose republication status is
        # uncertain; metadata alone can guide an editorial rights review.
        allow_text=record.get('intake',{}).get('allow_private_text_snapshot',False)
        if allow_text:
            (source/'candidate-reading.txt').write_text(text+'\n',encoding='utf8')
        else:
            (source/'candidate-reading.txt').unlink(missing_ok=True)
        outcome={
            'id':record['id'],
            'status':'downloaded_for_edition_review',
            'publication_status':'not_approved_for_public_full_text',
            'verified_english_edition':False,
            'full_designated_passage_checked':False,
            'copyright_review_complete':False,
            'source_url':url,
            'resolved_source_url':final,
            'source_page_title':title,
            'edition_claim':edition,
            'content_type':kind,
            'response_sha256':digest,
            'text_sha256':text_digest,
            'bytes_received':len(body),
            'text_characters':len(text),
            'private_text_snapshot_saved':allow_text,
            'capture_limitations':'Candidate extraction may contain surrounding site navigation or omit section boundaries; do not publish verbatim without checking the indicated passage against the edition.',
            'first_captured_utc':old.get('first_captured_utc') or datetime.now(timezone.utc).isoformat(),
        }
        manifest.write_text(json.dumps(outcome,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
        return {'id':record['id'],'status':'captured','character_count':len(text)}
    except (ValueError,HTTPError,URLError,TimeoutError,OSError) as exc:
        # Capture a reproducible error without corrupting the library or
        # replacing previously verified/captured source data.
        return {'id':record['id'],'status':'fetch_failed','reason':str(exc)[:300]}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--id',action='append',default=[],help='Curated source ID(s) to ingest')
    parser.add_argument('--all-curated',action='store_true',help='Also recheck already verified sources')
    parser.add_argument('--max-targets',type=int,default=8,help='Maximum remote websites per run (default 8; never limits research or catalog size)')
    parser.add_argument('--offline-fixture',help='Local HTML fixture for test runs, never a real verification')
    args=parser.parse_args()
    curated=[]
    for path in sorted((ROOT/'sources').glob('*/metadata.json')):
        record=json.loads(path.read_text(encoding='utf8'))
        if args.id and record['id'] not in args.id:continue
        if not args.id and not args.all_curated and record.get('full_text_status')=='complete':continue
        curated.append(record)
    # Bound network time and Free Actions usage per job; linked records remain
    # in the catalog even if their witness has not been fetched yet.
    if not args.id:
        curated.sort(key=lambda x:(x['id'].startswith('linked-'),
                                   (OUTPUT/x['id']/'capture.json').exists(),x['id']))
        curated=curated[:max(0,args.max_targets)]
    if args.offline_fixture:
        body=Path(args.offline_fixture).read_bytes()
        fake=lambda url:(body,url,'text/html')
    else:fake=fetch
    outcomes=[capture_one(record,fetcher=fake) for record in curated]
    print(json.dumps(outcomes,indent=2,ensure_ascii=False))
    print(f'Found {len(curated)} curated witness target(s). These are review candidates, not automatically verified full texts.')
    return 0

if __name__=='__main__':sys.exit(main())
