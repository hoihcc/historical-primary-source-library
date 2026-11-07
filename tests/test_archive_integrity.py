"""Regression tests for portable article archiving, source limits and integrity."""
from __future__ import annotations
import importlib.util
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts' / 'archive_articles.py'
spec = importlib.util.spec_from_file_location('archive_articles_for_tests', SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class ArchiveTests(unittest.TestCase):
    def test_complete_current_article_preserved_verbatim(self):
        rows=json.loads((ROOT/'data'/'archived-articles.json').read_text(encoding='utf8'))
        self.assertGreaterEqual(len(rows),2)
        for item in rows:
            original=ROOT/'articles/records'/item['id']/'revisions'/item['current_revision']
            standalone=ROOT/'articles/records'/item['id']/'standalone.html'
            independent=ROOT/'independent-site/articles'/item['id']/'index.html'
            self.assertEqual(hashlib.sha256(original.read_bytes()).hexdigest(), item['sha256'])
            src=BeautifulSoup(original.read_text(encoding='utf8'),'html.parser').find('article')
            self.assertIsNotNone(src)
            for path in (standalone,independent):
                soup=BeautifulSoup(path.read_text(encoding='utf8'),'html.parser')
                self.assertIsNotNone(soup.find('html'))
                self.assertEqual(src.get_text(' ',strip=True),soup.find('article').get_text(' ',strip=True))
                self.assertGreaterEqual(len(soup.find_all('figure')), len(src.find_all('figure')))
            self.assertEqual(len(item['revisions']),1)
            self.assertFalse((ROOT/'independent-site/articles'/item['id']/'revisions.html').exists())
            self.assertFalse((ROOT/'independent-site/articles'/item['id']/'revisions').exists())
            import zipfile
            prior=ROOT/'articles/private-review'/item['id']/'approved-prior-editions.zip'
            self.assertTrue(prior.exists())
            with zipfile.ZipFile(prior) as zipped:
                self.assertTrue(any(n.startswith('revisions/') and n.endswith('.html') for n in zipped.namelist()))

    def test_article_count_does_not_limit_sources(self):
        anchors=''.join(f'<a href="https://example.org/edition-{i}">Edition {i}</a>' for i in range(265))
        test=BeautifulSoup('<article><h2>Historical evidence</h2>'+anchors+'</article>','html.parser')
        rows=mod.catalog_sources(test,'new-research','draft-001.html')
        self.assertEqual(len(rows),265)
        self.assertEqual(rows[241]['href'],'https://example.org/edition-241')

    def test_only_approved_final_and_technical_editions_are_cataloged(self):
        rows=json.loads((ROOT/'data'/'archived-articles.json').read_text(encoding='utf8'))
        self.assertEqual(len(rows),2)
        for article in rows:
            self.assertEqual(article['archive_policy'],'approved_finals_only')
            self.assertEqual(len(article['revisions']),1)
            classifications={revision['classification'] for revision in article['revisions']}
            self.assertEqual(classifications,{'technical_improvement'})
            config=json.loads((ROOT/'articles'/'records'/article['id']/'publication.json').read_text(encoding='utf8'))
            self.assertEqual(set(x['filename'] for x in config['approved_editions']),
                             set(x['filename'] for x in article['revisions']))
            self.assertEqual(config['editorial_text_sha256'],mod.editorial_digest(ROOT/'articles/records'/article['id']/'revisions'/article['current_revision']))

    def test_unapproved_draft_cannot_be_added_without_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp)
            inbox=tmp/'inbox'; records=tmp/'records'
            slug='new-article'
            source=inbox/slug/'Example_Draft.html';source.parent.mkdir(parents=True)
            source.write_text('<article><h1>Draft</h1></article>',encoding='utf8')
            with patch.object(mod,'INBOX',inbox), patch.object(mod,'RECORDS',records):
                self.assertEqual(mod.ingest_inbox(),[])
                self.assertFalse((records/slug).exists())

    def test_technical_revision_must_preserve_editorial_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp); src=tmp/'Final.html'
            records=tmp/'records'
            src.write_text('<article><h1>Evidence</h1><p>Primary argument unchanged.</p></article>',encoding='utf8')
            successor=tmp/'Viewer.html'
            successor.write_text('<article><h1>Evidence</h1><p>A different argument.</p></article>',encoding='utf8')
            with patch.object(mod,'RECORDS',records):
                saved=mod.approve_record('example-article',src,'final_pass',set_current=True)
                self.assertTrue(saved.exists())
                with self.assertRaisesRegex(ValueError,'modified editorial text'):
                    mod.approve_record('example-article',successor,'technical_improvement',based_on='Final.html',set_current=True)
                self.assertFalse((records/'example-article'/'revisions'/'Viewer.html').exists())

    def test_technical_viewer_controls_are_permitted(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp); records=tmp/'records'
            final=tmp/'Final.html'; viewer=tmp/'Viewer.html'
            final.write_text('<article><h1>Evidence</h1><p>Published text.</p></article>',encoding='utf8')
            viewer.write_text('<article><h1>Evidence</h1><p>Published text.</p><a data-hsl-source="example" href="/source/example/">Read complete source</a></article>',encoding='utf8')
            with patch.object(mod,'RECORDS',records):
                mod.approve_record('example-article',final,'final_pass',set_current=True)
                saved=mod.approve_record('example-article',viewer,'technical_improvement',based_on='Final.html',set_current=True)
                self.assertTrue(saved.exists())

    def test_offline_library_fallback_paths(self):
        path=ROOT/'independent-site/articles/halloween-part-i/index.html'
        html=path.read_text(encoding='utf8')
        self.assertIn('../../library/assets/source-popup.js',html)
        self.assertIn('library/source/',html)
        self.assertNotIn('src="https://historical-primary-source-library.pages.dev/assets/source-popup.js"',html)

    def test_english_verified_full_text_gate(self):
        rows=json.loads((ROOT/'site/data/catalog.json').read_text(encoding='utf8'))
        for source in rows:
            if source['full_text_status']=='complete':
                self.assertEqual(source['review_status'],'verified_english_edition')
                self.assertTrue(source['english_edition'].get('verified_against_source'))
            else:
                self.assertFalse(source.get('sections'))

    def test_backup_script_never_writes_inside_repo(self):
        spec2=importlib.util.spec_from_file_location('export_backup_for_tests',ROOT/'scripts/export_backup.py')
        exp=importlib.util.module_from_spec(spec2)
        spec2.loader.exec_module(exp)
        with self.assertRaises(SystemExit):
            exp.run(ROOT/'backup.zip')

if __name__=='__main__':unittest.main()
