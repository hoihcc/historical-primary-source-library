#!/usr/bin/env python3
"""Generate a portable static documentary library from JSON + imported HTML references.
No network, accounts, hosted database, build framework, or API needed.
"""
from __future__ import annotations
import csv, hashlib, html, json, re, shutil
from pathlib import Path
from urllib.parse import urlparse, urlunparse
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/'site'; DATA=ROOT/'data'; SRC=ROOT/'sources'; IMPORTS=ROOT/'articles'/'records'

def jread(p):return json.loads(p.read_text(encoding='utf8'))
def write_json(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
def normal(url):
 try:
  p=urlparse(url)
  if p.scheme not in ('https','http'):return ''
  return urlunparse((p.scheme,p.netloc.lower(),p.path.rstrip('/') or '/',p.params,p.query,''))
 except Exception:return ''
def key_for(url):return 'ref-'+hashlib.sha1(url.encode()).hexdigest()[:12]
def clean_text(s):return re.sub(r'\s+',' ',s).strip()
def escape(s):return html.escape(str(s),quote=True)

def inventory():
 urls={}; mentions=[]; articles=[]
 for p in sorted(IMPORTS.glob('*/revisions/*.html')):
  cfg=jread(p.parent.parent/'publication.json')
  if p.name not in {x['filename'] for x in cfg.get('approved_editions',[]) if x.get('approved') is True}:
   raise ValueError(f'Unapproved article appeared in document inventory: {p}')
  txt=p.read_text(encoding='utf8');soup=BeautifulSoup(txt,'html.parser'); title=clean_text((soup.select_one('article h1') or soup.find('h1') or soup).get_text(' ',strip=True))[:180]
  aid=p.parent.parent.name
  articles.append({'id':aid,'title':title,'source_file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'file_bytes':p.stat().st_size})
  for a in soup.select('a[href]'):
   url=normal(a.get('href',''))
   if not url:continue
   sec=a.find_parent(['section','article'])
   if sec and sec.name=='section':
    heading=sec.find(['h2','h3']); chapter=clean_text(heading.get_text(' ',strip=True))[:160] if heading else ''
    chapter_id=sec.get('id') or ''
   else:chapter='';chapter_id=''
   name=clean_text(a.get_text(' ',strip=True))[:150] or 'Source reference'
   info=urls.setdefault(url,{'id':key_for(url),'url':url,'labels':set(),'articles':set(),'host':urlparse(url).netloc.lower()})
   info['labels'].add(name);info['articles'].add(aid)
   mentions.append({'record_id':info['id'],'url':url,'article_id':aid,'article_title':title,'chapter':chapter,'chapter_id':chapter_id,'link_text':name})
 for d in urls.values():d['labels']=sorted(d['labels'])[:10];d['articles']=sorted(d['articles'])
 write_json(DATA/'reference-links.json',sorted(urls.values(),key=lambda d:(d['host'],d['url'])))
 write_json(DATA/'article-manifest.json',articles)
 write_json(DATA/'article-references.json',mentions)
 with (ROOT/'research'/'reference-audit.csv').open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(mentions[0]) if mentions else ['record_id','url','article_id','article_title','chapter','chapter_id','link_text']);w.writeheader();w.writerows(mentions)
 return urls,mentions,articles

page_template='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>{title}</title><link rel="stylesheet" href="{base}assets/style.css"></head><body><div class="shell">{body}</div><script src="{base}assets/app.js" defer></script></body></html>'''

def gen_source_page(doc):
 id=doc['id'];ttl=escape(doc['title']); aut=escape(doc['author']); citation=escape(doc['citation']); right=escape(doc.get('rights',''))
 full=doc.get('full_text_status')=='complete'
 content=''
 if full:
  for part in doc.get('sections',[]):
   if part.get('label'):content+=f'<h2 class="source-subhead">{escape(part["label"])}</h2>'
   if part.get('language'):content+=f'<p class="eyebrow">{escape(part["language"])}</p>'
   for para in part.get('paragraphs',[]):content+=f'<p class="document-paragraph">{escape(para)}</p>'
 else:
  content='<div class="availability"><strong>Full text not yet deposited</strong><p>The identified passage is linked to its source edition. A complete reproducible transcription or translation must be verified before it can be displayed in this library.</p></div>'
  for note in doc.get('context_notes',[]): content+=f'<p class="editorial-note">{escape(note)}</p>'
 notes=''.join(f'<p class="editorial-note">{escape(note)}</p>' for note in doc.get('context_notes',[])) if full else ''
 sources=''.join(f'<a class="outline-link" href="{escape(url)}" target="_blank" rel="noopener noreferrer">Edition witness {i}: {escape(__import__("urllib.parse",fromlist=["urlparse"]).urlparse(url).netloc)} ↗</a>' for i,url in enumerate(doc.get('original_urls',[])[:3],1))
 labels=' · '.join(escape(x) for x in doc.get('subjects',[]))
 body=f'''<header class="topline"><a class="brand" href="../../index.html">HISTORICAL SOURCES &amp; TEXTS</a><a class="quiet-link" href="../../index.html">← Browse archive</a></header><main id="document" class="document-reader"><p class="eyebrow">{escape(doc.get('period',''))} · {escape(doc.get('document_type','Primary source'))}</p><h1>{ttl}</h1><p class="deck">{aut} · {escape(doc.get('date',''))}</p><div class="document-meta"><p><strong>Reference</strong> {escape(doc.get('passage',''))}</p><p><strong>Edition</strong> {citation}</p><p><strong>Text status</strong> {('Complete designated passage' if full else 'Linked record · awaiting full transcription')}</p><p><strong>Rights</strong> {right}</p></div><div class="document-text">{content}{notes}</div><div class="document-footer"><p class="eyebrow">Source and provenance</p>{sources}<p class="document-note">{escape(doc.get('provenance_note',''))}</p></div></main><footer class="site-footer"><a href="../../index.html">Return to archive ↑</a></footer>'''
 pg=SITE/'source'/id/'index.html';pg.parent.mkdir(parents=True,exist_ok=True)
 pg.write_text(page_template.format(title=f'{ttl} | Historical Sources',base='../../',body=body),encoding='utf8')

def gen_index(catalog,refs,articles):
 stats=f'{len(catalog)} curated records · {len(refs)} distinct article-linked URLs · {len(articles)} approved article editions inventoried'
 body='''<header class="topline"><span class="brand">HISTORICAL SOURCES &amp; TEXTS</span><span class="issue">DOCUMENTARY RESEARCH LIBRARY · FIRST EDITION</span></header><main><section class="hero"><p class="eyebrow">An independent documentary archive</p><h1>Historical Sources<br><em>&amp; Texts</em></h1><p class="lead">Original records, historical editions, bibliographic witnesses, and the texts behind our research essays. Each document identifies its provenance, translation, and availability.</p><div class="rule"></div><p class="statline">'''+escape(stats)+'''</p></section><section aria-labelledby="catalog-heading" class="catalog"><h2 id="catalog-heading">Explore the collection</h2><div class="controls"><label class="field"><span>Search works, authors, subjects, and records</span><input id="query" type="search" placeholder="Origen, Laodicea, eastern prayer…" autocomplete="off"></label><label class="field"><span>Document availability</span><select id="status"><option value="all">All curated records</option><option value="complete">Complete text available</option><option value="pending">Linked records</option></select></label><label class="field"><span>Topic</span><select id="subject"><option value="all">All topics</option></select></label></div><div class="catalog-count" id="count" aria-live="polite"></div><div id="records" class="records" aria-live="polite"><p>Loading archival records…</p></div></section><section class="scope"><h2>Source viewer demonstration</h2><p><a href="popup-demo.html">Open the interactive reading-window demonstration</a> to see how our articles can display an entire designated passage without leaving the current page.</p></section><section class="scope"><h2>Research inventory</h2><p>The historical editions above are individually curated. The separate <a href="references.html">article reference inventory</a> preserves links found in approved final article editions, including historical documents, academic studies, museums, and images. Inventory entries are not automatically treated as verified primary sources.</p><p>Complete-text status applies to the specifically designated passage, canon, or section, not to an entire multivolume work. Verified published English editions are the required reader-facing text; ancient-language witnesses and later commentaries are distinct optional records. Editorial working translations are not published as full texts.</p></section></main><footer class="site-footer">A portable, plain-HTML-and-JSON edition · No proprietary reader required</footer>'''
 (SITE/'index.html').write_text(page_template.format(title='Historical Sources & Texts',base='',body=body),encoding='utf8')

 refs_body='''<header class="topline"><a class="brand" href="index.html">HISTORICAL SOURCES &amp; TEXTS</a><a class="quiet-link" href="index.html">← Curated records</a></header><main><section class="hero"><p class="eyebrow">Research ledger</p><h1>Reference Inventory</h1><p class="lead">A discoverable ledger of external sources cited in approved final article editions. These links are candidates for further classification and full-text acquisition, not certified complete-text editions.</p></section><section class="catalog"><label class="field"><span>Filter link inventory</span><input type="search" id="ref-query" placeholder="Search URL or citation label"></label><div id="ref-count" class="catalog-count"></div><div id="references" class="records"></div></section></main><footer class="site-footer"><a href="index.html">Browse curated works ↑</a></footer>'''
 (SITE/'references.html').write_text(page_template.format(title='Source Link Inventory',base='',body=refs_body),encoding='utf8')

def main():
 urls,mentions,articles=inventory()
 # Remove stale public source pages and JSON when a record is withdrawn or
 # its rights/edition verification changes. Do not leave historic paraphrases
 # reachable at an old URL after the catalog has been rebuilt.
 for stale in (SITE/'source',SITE/'data'/'sources'):
  if stale.exists():shutil.rmtree(stale)
 docs=[jread(p) for p in sorted(SRC.glob('*/metadata.json'))]
 assert all(re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*',d['id']) for d in docs)
 assert len({d['id'] for d in docs})==len(docs)
 for d in docs:
  assert d['original_urls']
  if d['full_text_status']=='complete':
   assert d.get('review_status')=='verified_english_edition', f"Unverified complete text: {d['id']}"
   edition=d.get('english_edition') or {}
   assert edition.get('text_type') in ('published_english_translation','english_original'), f"Missing published English edition: {d['id']}"
   assert edition.get('verified_against_source') is True, f"Edition not verified: {d['id']}"
   assert edition.get('title') and edition.get('source_url') and edition.get('transcribed_unit'), f"Edition metadata incomplete: {d['id']}"
   assert sum(len(sec['paragraphs']) for sec in d.get('sections',[]))>=1, f"Missing text: {d['id']}"
  else:
   assert not d.get('sections'), f"Unverified English text must not be exposed: {d['id']}"
  gen_source_page(d)
 for doc in docs:
  write_json(SITE/'data'/'sources'/f"{doc['id']}.json",doc)
 write_json(SITE/'data'/'catalog.json',docs)
 write_json(SITE/'data'/'reference-links.json',list(urls.values()))
 write_json(SITE/'data'/'article-references.json',mentions)
 write_json(SITE/'data'/'article-manifest.json',articles)
 gen_index(docs,urls,articles)
 print(f'Built {len(docs)} curated document pages, {len(urls)} distinct reference URLs, {len(mentions)} mentions across {len(articles)} versions.')
if __name__=='__main__':main()
