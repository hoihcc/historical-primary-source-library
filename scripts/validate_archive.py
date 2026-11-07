#!/usr/bin/env python3
"""Fail if original article bytes, portable reading editions, or safe source records are missing."""
import hashlib
import json
import re
from pathlib import Path
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def doc(p):return BeautifulSoup(p.read_text(encoding='utf8'),'html.parser')

records=json.loads((ROOT/'data'/'archived-articles.json').read_text(encoding='utf8'))
assert records, 'No preserved articles'
for item in records:
    slug=item['id']
    root=ROOT/'articles'/'records'/slug
    cfg=json.loads((root/'publication.json').read_text(encoding='utf8'))
    assert cfg.get('archive_policy')=='approved_finals_only',slug
    assert cfg.get('editorial_text_sha256'), slug
    approved={r['filename']:r for r in cfg.get('approved_editions',[]) if r.get('approved') is True}
    assert set(approved)=={x['filename'] for x in item['revisions']},f'Nonfinal manuscript included: {slug}'
    assert len(item['revisions'])==1, f'Archive exposes older editions: {slug}'
    for r in item['revisions']:
        assert r['is_current'] is True and r['classification'] in ('final_pass','technical_improvement')
    selected=root/'revisions'/item['current_revision']
    assert selected.exists() and sha(selected)==item['sha256'],slug
    assert not (ROOT/'independent-site'/'articles'/slug/'revisions.html').exists(),slug
    assert not (ROOT/'independent-site'/'articles'/slug/'revisions').exists(),slug
    published=ROOT/'independent-site'/'articles'/slug/'index.html'
    portable=root/'standalone.html'
    for f in (published,portable):
        assert f.exists(),f
        soup=doc(f)
        assert soup.find('html') and soup.find('article'),f
        assert soup.find('meta',attrs={'name':'viewport'}),f
    original=doc(selected).find('article').get_text(' ',strip=True)
    assert original==doc(published).find('article').get_text(' ',strip=True),f'Text changed: {slug}'
    assert original==doc(portable).find('article').get_text(' ',strip=True),f'Portable text changed: {slug}'
    for revision in item['revisions']:
        f=root/'revisions'/revision['filename']
        assert f.exists() and sha(f)==revision['sha256'],f
    assert (ROOT/'independent-site'/'library'/'index.html').exists()
    assert (ROOT/'independent-site'/'library'/'assets'/'source-popup.js').exists()

urls=json.loads((ROOT/'data'/'discovered-sources.json').read_text(encoding='utf8'))
assert len({x['url'] for x in urls})==len(urls), 'Duplicate candidate URLs'
all_docs=json.loads((ROOT/'site'/'data'/'catalog.json').read_text(encoding='utf8'))
for item in all_docs:
    if item['full_text_status']=='complete':
        edition=item.get('english_edition') or {}
        assert edition.get('verified_against_source') is True
        assert item['review_status']=='verified_english_edition'
    else:
        assert not item.get('sections'),item['id']
site_files=[p for p in (ROOT/'site').rglob('*') if p.is_file()]
assert len(site_files)<=20000, f'Cloudflare Free file count exceeded: {len(site_files)}'
assert max(p.stat().st_size for p in site_files)<=25*1024*1024,'Cloudflare 25 MiB asset limit exceeded'
assert max(p.stat().st_size for p in (ROOT/'articles').rglob('*') if p.is_file())<=100*1024*1024,'GitHub file size exceeded'
print(f'PASS: {len(records)} articles, {sum(len(r["revisions"]) for r in records)} immutable revisions; {len(urls)} candidate URLs; {len(site_files)} public Cloudflare files.')
