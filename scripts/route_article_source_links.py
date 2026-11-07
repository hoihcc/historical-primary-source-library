#!/usr/bin/env python3
"""Enhance historical-document links in approved articles and produce exhaustive link audit.

Preserves visible text, original href and bibliographies. Unverified documents receive
honest source-record popup fallback, not manufactured full-text transcriptions.
"""
from __future__ import annotations
import hashlib, json, re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit, unquote
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parents[1]
RECORDS=ROOT/'articles'/'records'
DEST=ROOT/'data'/'article-link-audit.json'
SOURCE_DIR=ROOT/'sources'

PRIMARY_HOST_PATHS=(
 ('penelope.uchicago.edu','/thayer/'), ('www.newadvent.org','/fathers/'),
 ('newadvent.org','/fathers/'), ('www.ccel.org','/ccel/'), ('ccel.org','/ccel/'),
 ('sourcebooks.web.fordham.edu','/source/'), ('sourcebooks.web.fordham.edu','/basis/'),
 ('www.perseus.tufts.edu','/hopper/text'), ('perseus.tufts.edu','/hopper/text'),
 ('celt.ucc.ie','/published/'), ('celt.ucc.ie','/document/'),
 ('etcsl.orinst.ox.ac.uk','/cgi-bin/etcsl'), ('www.attalus.org','/translate/'),
 ('attalus.org','/translate/'), ('lexundria.com','/'),
 ('www.dcc.dickinson.edu','/caesar/'), ('dcc.dickinson.edu','/caesar/'),
 ('viapatrum.org','/works/'), ('bookofconcord.org','/'),
 ('thebookofconcord.org','/'), ('www.wts.edu','/wcf'),
 ('www.greekdoc.github.io','/early/'), ('greekdoc.github.io','/early/'),
 ('scholarly.romanletters.org','/letters/'), ('www.thelatinlibrary.com','/'),
 ('thelatinlibrary.com','/'), ('www.biblegateway.com','/passage'),
 ('www.sophiascriptura.com','/fathers/'), ('sophiascriptura.com','/fathers/'),
 ('ancienttexts.org','/library/'), ('www.ancienttexts.org','/library/'),
 ('droitromain.univ-grenoble-alpes.fr','/'), ('www.adfonteslibrary.org','/work'),
 ('adfonteslibrary.org','/work'),
 ('en.wikisource.org','/wiki/'),
 ('www.ccjr.us','/dialogika-resources/primary-texts-'),
 ('ccjr.us','/dialogika-resources/primary-texts-'),
 ('sanctumnomen.org','/magisterium/'),
 ('www.arcus-atlantis.org.uk','/horizons/irish/'),
 ('arcus-atlantis.org.uk','/horizons/irish/'),
 ('www.oca.org','/orthodoxy/the-orthodox-faith'),
 ('www.vatican.va','/archive/cod-iuris-canonici/'),
)
MODERN_HOSTS={'cambridge.org','www.cambridge.org','academic.oup.com','www.jstor.org','jstor.org','yalebooks.yale.edu','press.uchicago.edu','onlinelibrary.wiley.com','www.tandfonline.com','www.psupress.org','www.andrews.edu'}
ARTIFACT_HOSTS={'www.britishmuseum.org','art.thewalters.org','www.londonmuseum.org.uk','finds.org.uk','cdli.earth','artsandculture.google.com','www.loc.gov','www.basilicasanpietro.va','oracc.museum.upenn.edu','www.vatican.va','egymonuments.gov.eg'}
GENERIC={'primary text','source text','full text','historical text','english edition','archival edition','primary source','read full text','full primary text','english translation of the primary letter','primary-text translation','parallel transcription','printed historical translation'}

def norm(url:str)->str:
 try:
  p=urlsplit(url)
  if p.scheme not in ('http','https'):return ''
  host=p.hostname.lower().removeprefix('www.') if p.hostname else ''
  return host+unquote(p.path).lower().rstrip('/')+'?'+unquote(p.query).lower()
 except ValueError:return ''

def is_external(href:str)->bool:
 return urlsplit(href).scheme.lower() in ('http','https')

def registry():
 indexed={}
 for path in sorted(SOURCE_DIR.glob('*/metadata.json')):
  d=json.loads(path.read_text('utf8'))
  urls=list(d.get('original_urls',[]))+[d.get('english_edition',{}).get('source_url','')]
  for url in urls:
   if url and norm(url):
    key=norm(url)
    if key not in indexed or (indexed[key].startswith('linked-') and not d['id'].startswith('linked-')):
     indexed[key]=d['id']
 return indexed

def placement(a,root)->str:
 # Direct comparison for the trailing Halloween bibliography; Sunday marks a
 # section.bibliography. Figure/TOC links retain normal navigation.
 if a.find_parent('figure') or a.find_parent('figcaption'):return 'image_provenance'
 if a.find_parent('nav'):return 'navigation'
 if a.find_parent(class_='bibliography') or a.find_parent('section',class_='bibliography'):
  return 'bibliography'
 if root.get('id')=='halloween-part1':
  bib=root.find('h2',id='part1-section-16')
  if bib and bib in a.find_all_previous():return 'bibliography'
 return 'body'

def classify(url, label, place):
 if not is_external(url):return 'internal'
 host=(urlsplit(url).hostname or '').lower()
 path=unquote(urlsplit(url).path).lower()
 if 'wikimedia.org' in host or 'commons.' in host or host in {'upload.wikimedia.org','cdn.loc.gov'}:return 'image_provenance'
 if place=='image_provenance':return 'image_provenance'
 if host in MODERN_HOSTS:return 'secondary_scholarship'
 if host in ARTIFACT_HOSTS:return 'historical_artifact'
 if any(host==h and path.startswith(prefix) for h,prefix in PRIMARY_HOST_PATHS):return 'primary_text'
 if 'newadvent.org' in host and '/cathen/' in path:return 'secondary_scholarship'
 if 'vatican.va' in host and ('catechism' in path or 'apost_letters' in path):return 'primary_text'
 if host in {'www.churchofengland.org','www.oca.org'} and 'worship' in path:return 'modern_institution'
 if re.search(r'(^|\b)(translation|ancient text|canon(s)?|decree|source edition|original edict|epitome|primary text|primary-source|primary document|complete letter|full document|scriptural text)\b',label.lower()):
  return 'candidate_primary_needs_review'
 return 'other'

def register_pending(url,label,section):
 seed=norm(url)
 identifier='linked-'+hashlib.sha256(seed.encode('utf8')).hexdigest()[:16]
 folder=SOURCE_DIR/identifier
 p=folder/'metadata.json'
 if p.exists():return identifier
 title=(label or '').strip()
 if not title or len(title)<8 or title.lower() in GENERIC:
  title='Linked historical text — '+(urlsplit(url).hostname or '')+unquote(urlsplit(url).path)[:45]
 obj={
  'id':identifier,'title':title[:180], 'author':'Attribution requires edition review',
  'date':'Date requires edition review','period':'Edition review pending',
  'document_type':'Linked historical text — bibliographic record',
  'passage':section or 'Section identification pending',
  'citation':f'Article-linked historical text: {title}; publication and translator metadata require verification.',
  'original_urls':[url], 'subjects':['Linked historical texts','Research intake'],
  'rights':'Public republication rights not yet assessed. Follow the cited source edition.',
  'full_text_status':'pending','review_status':'linked_edition_unverified',
  'provenance_note':'Automatically inventoried from a user-approved article citation. This record is not a verified complete transcription.',
  'english_edition':{'source_url':url,'text_type':'published_english_translation_pending_verification',
                     'verified_against_source':False},
  'context_notes':['Complete English text is not deposited or independently edition-verified. Read the original cited edition using the link below.']}
 folder.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 return identifier

def title_of_section(a,root):
 heading=a.find_previous(['h2','h3'])
 return ' '.join(heading.get_text(' ',strip=True).split())[:150] if heading and root in heading.parents else ''

def process(path,lookup):
 source=path.read_text('utf8');soup=BeautifulSoup(source,'html.parser');root=soup.find('article')
 if not root:raise ValueError(f'Missing article root: {path}')
 counts=Counter();records=[];modified=0;pending=0
 for idx,a in enumerate(root.find_all('a',href=True)):
  url=a.get('href','').strip();label=' '.join(a.get_text(' ',strip=True).split());place=placement(a,root)
  c=classify(url,label,place)
  if a.has_attr('data-hsl-source'):c='existing_source_popup'
  if ('cassius_dio/37' in url.lower() and a.get('data-hsl-source','').startswith('linked-')):
   a['data-hsl-source']='cassius-dio-roman-history-37'
   a['data-hsl-route-kind']='body-historical-text'
   modified+=1

  eligible=place=='body' and c in ('primary_text','existing_source_popup')
  section=title_of_section(a,root)
  status='not_applicable'
  if eligible:
   urlkey=norm(url)
   sid=a.get('data-hsl-source') or lookup.get(urlkey)
   if not sid and c=='primary_text':
    sid=register_pending(url,label,section);lookup[urlkey]=sid;pending+=1
   if sid:
    if a.get('data-hsl-source')!=sid:
     a['data-hsl-source']=sid
     a['data-hsl-route-kind']='body-historical-text'
     modified+=1
    status='popup_enabled'
   else:status='needs_resolution'
  elif c=='candidate_primary_needs_review' and place=='body':status='manual_classification_required'
  counts[(place,c,status)]+=1
  records.append({'occurrence':idx,'placement':place,'classification':c,'status':status,
                  'section':section,'url':url,'normalized_url':norm(url),
                  'label':label[:200], 'source_id':a.get('data-hsl-source')})
 # New approved articles may not yet contain the universal viewer script.
 # Add it only if historical body citations were identified, without altering
 # any article prose or its existing external href fallback.
 if any(x['status']=='popup_enabled' for x in records):
  has_viewer=any('source-popup.js' in tag.get('src','') for tag in soup.find_all('script'))
  if not has_viewer:
   script=soup.new_tag('script',src='https://historical-primary-source-library.pages.dev/assets/source-popup.js')
   script['defer']=''
   soup.append(script)
   modified+=1
 raw=str(soup)
 if modified:path.write_text(raw,encoding='utf8')
 return {'article':str(path.relative_to(ROOT)),'total_hyperlinks':len(records),
         'body_popup_enabled':sum(x['status']=='popup_enabled' for x in records),
         'bibliography_links':sum(x['placement']=='bibliography' for x in records),
         'needs_manual_classification':sum(x['status']=='manual_classification_required' for x in records),
         'new_popup_links':modified,'new_pending_records':pending,
         'link_occurrences':records}

def main():
 lookup=registry();results=[]
 for html in sorted(RECORDS.glob('*/revisions/*.html')):
  report=process(html,lookup);results.append(report)
  # The publication file and its Square embed MUST be identical bytes.
  companion=html.parent.parent/'square-embeds'/(html.stem+'_Square_Embed.txt')
  if companion.is_file():companion.write_bytes(html.read_bytes())
  mirror=ROOT/'article-integrations'/html.name
  if mirror.is_file():mirror.write_bytes(html.read_bytes())
  mirror_txt=ROOT/'article-integrations'/(html.stem+'_Square_Embed.txt')
  if mirror_txt.is_file():mirror_txt.write_bytes(html.read_bytes())
 DEST.write_text(json.dumps({'version':1,'records':results},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 for item in results:
  print(item['article'], 'links',item['total_hyperlinks'],'popup',item['body_popup_enabled'],'newly-routed',item['new_popup_links'],'review',item['needs_manual_classification'],'new pending records',item['new_pending_records'])

if __name__=='__main__':main()
