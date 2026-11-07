#!/usr/bin/env python3
"""Reject incomplete/verbalized translations at canonical and generated site layers."""
import json
import hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
canonical=[]
for p in sorted((ROOT/'sources').glob('*/metadata.json')):
 d=json.loads(p.read_text(encoding='utf-8'))
 mirror=ROOT/'site'/'data'/'sources'/f"{d['id']}.json"
 assert mirror.is_file(),f'Generated JSON missing: {d["id"]}'
 assert d==json.loads(mirror.read_text(encoding='utf-8')),f'Generated record outdated: {d["id"]}'
 if d.get('full_text_status')=='complete':
  e=d.get('english_edition') or {}
  assert d.get('review_status')=='verified_english_edition',d['id']
  assert e.get('text_type') in ('published_english_translation','english_original'),d['id']
  assert e.get('verified_against_source') is True,d['id']
  assert e.get('title') and e.get('source_url') and e.get('transcribed_unit'),d['id']
  assert all(x.get('language','').lower().startswith('english') for x in d.get('sections',[])),d['id']
  assert sum(map(lambda x:len(x.get('paragraphs',[])),d.get('sections',[])))>0,d['id']
  # Detect silent changes *after* the edition record was prepared. This is
  # an integrity hash, not independent proof the initial transcript is exact.
  serialized=json.dumps(d.get('sections',[]),ensure_ascii=False,sort_keys=True,separators=(',',':'))
  digest=hashlib.sha256(serialized.encode('utf8')).hexdigest()
  assert d.get('transcription_integrity_sha256')==digest,f'Transcription changed: {d["id"]}'
 else:
  assert not d.get('sections'),f'Unverified English text exposed in JSON: {d["id"]}'
 canonical.append(d)
published=json.loads((ROOT/'site/data/catalog.json').read_text(encoding='utf-8'))
assert len(published)==len(canonical)
assert {x['id'] for x in published}=={x['id'] for x in canonical}
assert {x['id']:x for x in published}=={x['id']:x for x in canonical}
print('PASS:',len(canonical),'source records; no unverified full-text English renderings.')
