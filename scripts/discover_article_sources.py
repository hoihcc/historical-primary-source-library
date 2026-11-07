#!/usr/bin/env python3
"""Inventory every linked source in preserved articles; no limits, no translations.

This creates candidate metadata only. An external link never becomes a certified
primary-source transcription without edition/rights/completeness review.
"""
import hashlib
import json
from collections import defaultdict
from bs4 import BeautifulSoup
import re
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / 'data' / 'archive-source-references.json'
OUTPUT = ROOT / 'data' / 'discovered-sources.json'
WEB = ROOT / 'site' / 'data' / 'discovered-sources.json'
MEDIA = ROOT / 'data' / 'media-dependencies.json'


def dump(path, contents):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(contents, ensure_ascii=False, indent=2) + '\n', encoding='utf8')


def normalized(url):
    p = urlsplit(url)
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path, p.query, ''))


def main():
    refs = json.loads(INPUT.read_text(encoding='utf8'))
    curated = set()
    for path in (ROOT / 'sources').glob('*/metadata.json'):
        doc = json.loads(path.read_text(encoding='utf8'))
        curated.update(normalized(x) for x in doc.get('original_urls', []))
        ed = (doc.get('english_edition') or {}).get('source_url')
        if ed: curated.add(normalized(ed))
    candidates = defaultdict(lambda: {'labels':set(), 'articles':set(), 'versions':set(), 'sections':set(), 'count':0})
    media = defaultdict(lambda: {'articles':set(),'count':0})
    for r in refs:
        url = r.get('href','')
        p = urlsplit(url)
        if p.scheme.lower() not in ('http','https'):continue
        ext = p.path.lower().rsplit('.',1)[-1] if '.' in p.path else ''
        if ext in ('jpeg','jpg','png','gif','svg','webp','pdf','tif','tiff'):
            m=media[url];m['articles'].add(r.get('article_id',''));m['count']+=1
        key=normalized(url)
        rec=candidates[key]
        rec['labels'].add(r.get('label',''))
        rec['articles'].add(r.get('article_id',''))
        rec['versions'].add(r.get('version',''))
        rec['sections'].add(r.get('section',''))
        rec['count']+=1
    output=[]
    for url, data in sorted(candidates.items()):
        output.append({'id':'candidate-'+hashlib.sha256(url.encode()).hexdigest()[:16],
                       'url':url, 'status': 'already_curated_url' if url in curated else 'linked_reference_unverified',
                       'labels':sorted(x for x in data['labels'] if x),
                       'articles':sorted(x for x in data['articles'] if x),
                       'versions':sorted(x for x in data['versions'] if x),
                       'sections':sorted(x for x in data['sections'] if x),
                       'citation_occurrences':data['count'],
                       'text_status':'not_extracted',
                       'research_policy':'Citation is permitted independent of library ingestion; complete transcription requires edition and rights verification.'})
    dump(OUTPUT,output)
    dump(WEB,output)
    # Source links are not the only remote dependency. Inventory images in every
    # preserved edition so a lawful, high-resolution local image mirror can be
    # created without assuming that image rights permit republication.
    embedded = defaultdict(lambda: {'articles':set(), 'occurrences':0})
    original_image_locations = defaultdict(lambda: {'articles':set(), 'revisions':set(), 'occurrences':0})
    rec_root=ROOT/'articles'/'records'
    for revision in sorted(rec_root.glob('*/revisions/*.html')):
        article=revision.parent.parent.name
        markup=revision.read_text(encoding='utf8',errors='replace')
        tree=BeautifulSoup(markup,'html.parser')
        candidates=[]
        for tag in tree.find_all(['img','source']):
            for attr in ('src','data-src','srcset'):
                raw=tag.get(attr,'').strip()
                if raw:
                    if attr=='srcset':
                        candidates.extend(part.strip().split(' ')[0] for part in raw.split(',') if part.strip())
                    else:candidates.append(raw)
        for raw in re.findall(r'url\(\s*[\"\']?(https?://[^)\"\']+)',markup,flags=re.I):
            candidates.append(raw.strip())
        for url in candidates:
            if url.startswith('data:image/'):
                record=embedded[article];record['articles'].add(article);record['occurrences']+=1
                continue
            parsed=urlsplit(url)
            if parsed.scheme not in ('http','https'):continue
            ext=parsed.path.lower().rsplit('.',1)[-1] if '.' in parsed.path else ''
            if ext not in ('jpeg','jpg','png','gif','svg','webp','tif','tiff','avif') and 'image' not in parsed.path.lower():
                continue
            record=original_image_locations[url]
            record['articles'].add(article);record['revisions'].add(revision.name);record['occurrences']+=1
    for url,rec in original_image_locations.items():
        m=media[url];m['articles'].update(rec['articles']);m['count']+=rec['occurrences']
    manifest=[]
    for url, rec in sorted(media.items()):
        extra=original_image_locations.get(url)
        manifest.append({'url':url,'articles':sorted(rec['articles']),
                         'revisions':sorted(extra['revisions']) if extra else [],
                         'mentions':rec['count'],
                         'preservation_status':'remote_asset_not_mirrored',
                         'rights_status':'not_assessed',
                         'instruction':'Local mirror only after rights verification; never assume remote media is freely reusable.'})
    for article,record in sorted(embedded.items()):
        manifest.append({'url':None,'articles':[article], 'revisions':[],
                         'mentions':record['occurrences'],
                         'preservation_status':'embedded_inline_image_data',
                         'rights_status':'preserve_original_provenance'})
    dump(MEDIA,manifest)
    print(f'Discovered {len(output)} distinct reference URLs; no source-count cap or automatic retranslation.')

if __name__=='__main__':main()
