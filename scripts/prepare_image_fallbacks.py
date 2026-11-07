#!/usr/bin/env python3
"""Non-destructive media resiliency: normalize one malformed host, retain all plates.

No new image is invented; remote URLs remain external dependencies until legally
mirrored and tested. Fallbacks use the original file on Wikimedia Commons.
"""
from pathlib import Path
import re
from urllib.parse import unquote,quote,urlsplit
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]

def alternate(url):
 p=urlsplit(url)
 if not p.hostname or 'wikimedia.org' not in p.hostname.lower():return None
 path=unquote(p.path)
 name=None
 if '/Special:FilePath/' in path:name=path.split('/Special:FilePath/',1)[1]
 elif '/Special:Redirect/file/' in path:name=path.split('/Special:Redirect/file/',1)[1]
 elif '/wikipedia/commons/' in path:
  name=path.rsplit('/',1)[-1]
  name=re.sub('^[0-9]+px-','',name)
 if not name:return None
 # A separate Commons endpoint for the same original file; same historical image.
 if 'Special:FilePath' in path:
  return 'https://commons.wikimedia.org/wiki/Special:Redirect/file/'+quote(name,safe=',()_-.')+'?width=960'
 return 'https://commons.wikimedia.org/wiki/Special:FilePath/'+quote(name,safe=',()_-.')+'?width=960'

FALLBACK_SCRIPT='''<script data-hsl-media-fallbacks="1">
(function(){
  var root=document.getElementById('__ROOT_ID__');
  if(!root || root.dataset.mediaFallbackInstalled==='1')return;
  root.dataset.mediaFallbackInstalled='1';
  root.addEventListener('error',function(event){
    var image=event.target;
    if(!image || image.tagName!=='IMG')return;
    var next=image.getAttribute('data-hsl-image-fallback');
    if(next && image.getAttribute('data-hsl-fallback-tried')!=='1'){
      image.setAttribute('data-hsl-fallback-tried','1');
      image.src=next;
    }
  },true);
})();
</script>'''

def patch(path):
 raw=path.read_text('utf8');soup=BeautifulSoup(raw,'html.parser');root=soup.find('article')
 if not root:return 0
 changed=0
 for im in root.select('img[src]'):
  src=im.get('src','')
  if src.startswith('https://thumb.wikimedia.org/wikipedia/commons/thumb/'):
   im['src']=src.replace('https://thumb.wikimedia.org/','https://upload.wikimedia.org/',1)
   src=im['src'];changed+=1
  if src.startswith('http'):
   alt=alternate(src)
   if alt and im.get('data-hsl-image-fallback')!=alt:
    im['data-hsl-image-fallback']=alt
    changed+=1
 if changed and not root.select_one('script[data-hsl-media-fallbacks]'):
  js=BeautifulSoup(FALLBACK_SCRIPT.replace('__ROOT_ID__',root.get('id','')),'html.parser')
  root.append(js)
 if changed:path.write_text(str(soup),encoding='utf8')
 return changed

def main():
 total=0
 for path in sorted((ROOT/'articles/records').glob('*/revisions/*.html')):
  count=patch(path);total+=count
  if count:
   cmp=path.parent.parent/'square-embeds'/(path.stem+'_Square_Embed.txt')
   if cmp.is_file():cmp.write_bytes(path.read_bytes())
   for suffix in ('.html','_Square_Embed.txt'):
    mirror=ROOT/'article-integrations'/(path.stem+suffix)
    if mirror.exists():mirror.write_bytes(path.read_bytes())
  print(path.parent.parent.name,'normalized/fallback assets',count)
 print('Total media-attribute fixes:',total,'(network and legal image mirroring still require separate verification)')

if __name__=='__main__':main()
