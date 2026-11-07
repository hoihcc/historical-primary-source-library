"""Coverage contract for contextual historical-source readers and bibliography exclusions."""
import importlib.util, json, unittest
from pathlib import Path
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location('routing',ROOT/'scripts/route_article_source_links.py')
routing=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(routing)

class SourceRoutingTests(unittest.TestCase):
 def test_normalizes_cassius_book_37_spelling(self):
  a='https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Cassius_Dio/37%2A.html'
  b='https://penelope.uchicago.edu/Thayer/e/roman/texts/cassius_dio/37*.html'
  self.assertEqual(routing.norm(a),routing.norm(b))
  lookup=routing.registry();self.assertEqual(lookup[routing.norm(a)],'cassius-dio-roman-history-37')
 def test_no_eligible_body_primary_link_external_only(self):
  count=0
  for p in (ROOT/'articles/records').glob('*/revisions/*.html'):
   soup=BeautifulSoup(p.read_text('utf8'),'html.parser'); art=soup.find('article')
   for a in art.find_all('a',href=True):
    placement=routing.placement(a,art);c=routing.classify(a['href'],a.get_text(' ',strip=True),placement)
    if placement=='body' and c=='primary_text':
     count+=1
     self.assertIsNotNone(a.get('data-hsl-source'),f'Unrouted body primary link {p}: {a}')
  self.assertGreaterEqual(count,50)
 def test_source_records_have_pending_fallbacks(self):
  audit=json.loads((ROOT/'data/article-link-audit.json').read_text('utf8'))
  self.assertEqual(len(audit['records']),2)
  self.assertEqual(sum(r['total_hyperlinks'] for r in audit['records']),330)
  for r in audit['records']:
   self.assertGreater(r['body_popup_enabled'],0)
   for entry in r['link_occurrences']:
    if entry['status']=='popup_enabled':
     p=ROOT/'sources'/entry['source_id']/'metadata.json'
     self.assertTrue(p.exists(),entry['source_id'])
 def test_current_article_text_and_images_preserved(self):
  for p in (ROOT/'articles/records').glob('*/revisions/*.html'):
   art=BeautifulSoup(p.read_text('utf8'),'html.parser').find('article')
   if 'halloween' in str(p):self.assertEqual(len(art.find_all('img')),6)
   else:self.assertEqual(len(art.find_all('img')),7)
 def test_bibliography_link_placement(self):
  for p in (ROOT/'articles/records').glob('*/revisions/*.html'):
   art=BeautifulSoup(p.read_text('utf8'),'html.parser').find('article')
   self.assertGreater(sum(1 for a in art.find_all('a',href=True) if routing.placement(a,art)=='bibliography'),0)

if __name__=='__main__':unittest.main()
