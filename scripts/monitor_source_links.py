#!/usr/bin/env python3
"""Weekly non-destructive external link health audit; never edits a cited URL.

All URLs from final article links are considered, including art provenance and
modern scholarship, but failures cannot be treated as evidence a source vanished:
many archival servers reject automated requests. No automatic removal/rewrite.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen, build_opener
from urllib.error import HTTPError,URLError
from urllib.parse import urlsplit
import json, sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from capture_english_witnesses import eligible, PublicHTTPSRedirectHandler
OUTPUT=ROOT/'research'/'LINK_HEALTH_REPORT.json'

def check(one):
 url=one['url']; result={'url':url,'status':'unconfirmed','http_status':None,'diagnostic':None}
 try:
  if urlsplit(url).scheme!='https':
   result['status']='not_checked_non_https'
   return result
  eligible(url)
  req=Request(url,headers={'User-Agent':'HOIHCC-Research-Citation-Link-Checker/1.0','Accept':'text/html,application/pdf,image/*;q=0.7'},method='HEAD')
  opener=build_opener(PublicHTTPSRedirectHandler())
  try:
   with opener.open(req,timeout=9) as response:
    result['http_status']=response.getcode();result['status']='responded'
  except HTTPError as e:
   result['http_status']=e.code
   result['status']='unconfirmed_bot_or_server_response' if e.code in (403,405,429,500,502,503) else ('not_found_check_manually' if e.code in (404,410) else 'http_response')
 except Exception as exc:
  result['status']='unconfirmed_network_or_policy'
  result['diagnostic']=str(exc)[:180]
 return result

def main():
 inputs=json.loads((ROOT/'data/discovered-sources.json').read_text('utf8'))
 answers=[]
 with ThreadPoolExecutor(max_workers=8) as pool:
  pending=[pool.submit(check,x) for x in inputs]
  for work in as_completed(pending):answers.append(work.result())
 payload={'checked_at_utc':datetime.now(timezone.utc).isoformat(),
          'note':'Automated link check is a hint, not source-level verification; preserve all original article URLs. Rejected HEAD or unavailable web access does not establish that a historical edition is missing.',
          'total_unique_urls':len(inputs), 'results':sorted(answers,key=lambda x:x['url'])}
 OUTPUT.parent.mkdir(parents=True,exist_ok=True)
 OUTPUT.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 print('Link audit:',len(answers),'links;',sum(x['status']=='responded' for x in answers),'HTTP responses. Report is non-public.')

if __name__=='__main__':main()
