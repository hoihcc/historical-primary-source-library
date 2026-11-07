#!/usr/bin/env python3
"""Document all archived article images and safe fallback choices without inventing images.

No remote URL is called verified until a real browser/network check succeeds.
This report is a preservation to-do list, not legal advice or automatic rights clearance.
"""
from __future__ import annotations
import json, re
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data'/'article-image-audit.json'

def commons_fallback(url):
 p=urlsplit(url)
 if 'wikimedia.org' not in (p.hostname or ''):return None
 path=unquote(p.path)
 filename=None
 if '/Special:FilePath/' in path:filename=path.rsplit('/Special:FilePath/',1)[-1]
 elif '/Special:Redirect/file/' in path:filename=path.rsplit('/Special:Redirect/file/',1)[-1]
 elif '/wikipedia/commons/' in path:
  filename=path.rsplit('/',1)[-1]
  if re.match(r'^\d+px-',filename):filename=re.sub(r'^\d+px-','',filename)
 if not filename:return None
 return 'https://commons.wikimedia.org/wiki/Special:FilePath/'+quote(filename,safe=',()_-.')+'?width=960'

def main():
 rows=[]
 for path in sorted((ROOT/'articles/records').glob('*/revisions/*.html')):
  soup=BeautifulSoup(path.read_text(encoding='utf8'),'html.parser')
  for i,img in enumerate(soup.find_all('img')):
   src=img.get('src','')
   fig=img.find_parent('figure')
   caption=fig.find('figcaption').get_text(' ',strip=True) if fig and fig.find('figcaption') else ''
   fallback=commons_fallback(src)
   current=src
   if src.startswith('https://thumb.wikimedia.org/wikipedia/commons/thumb/'):
    current=src.replace('https://thumb.wikimedia.org/','https://upload.wikimedia.org/',1)
   status='embedded_inline' if src.startswith('data:image/') else 'external_unverified_in_live_browser'
   if src.startswith('https://thumb.wikimedia.org/'):
    status='suspicious_wikimedia_thumbnail_domain'
   rows.append({'article':path.parent.parent.name,'image_number':i+1,
                'alt':img.get('alt',''),'caption':caption,'src':src,
                'recommended_corrected_src':current,'commons_fallback':fallback,
                'status':status,'legal_reuse_review':'not_assessed_in_this_build',
                'live_load_confirmed':False})
 OUT.write_text(json.dumps({'status':'REQUIRES_LIVE_BROWSER_AND_RIGHTS_VERIFICATION',
                            'all_images_must_be_preserved':True,'images':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 print('Image audit:',len(rows),'original images,',sum(x['status']=='embedded_inline' for x in rows),'inline; remote media cannot be declared verified from static HTML alone.')

if __name__=='__main__':main()
