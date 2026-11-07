"""Source witness retrieval must not publish incomplete or newly fetched text."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('capture',ROOT/'scripts/capture_english_witnesses.py')
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class IntakeTests(unittest.TestCase):
    HTML=b'<html><head><title>Historical English Witness</title></head><body><main><h1>Canon XXIX</h1><p>Christians must not judaize by resting on the Sabbath.</p></main></body></html>'
    def test_readable_text(self):
        title,text=mod.extract_readable_text(self.HTML,'text/html')
        self.assertEqual(title,'Historical English Witness')
        self.assertIn('Christians must not judaize',text)
        self.assertNotIn('<p>',text)
    def test_capture_remains_unverified(self):
        record={'id':'test','original_urls':['https://example.org/test'],'english_edition':{'title':'Published English','source_url':'https://example.org/test'},'intake':{'allow_private_text_snapshot':True}}
        with tempfile.TemporaryDirectory() as tmp:
            target=Path(tmp)
            response=lambda url:(self.HTML,url,'text/html')
            first=mod.capture_one(record,fetcher=response,output=target)
            self.assertEqual(first['status'],'captured')
            metadata=json.loads((target/'test/capture.json').read_text())
            self.assertFalse(metadata['verified_english_edition'])
            self.assertFalse(metadata['full_designated_passage_checked'])
            self.assertEqual(metadata['publication_status'],'not_approved_for_public_full_text')
            self.assertTrue((target/'test/candidate-reading.txt').exists())
            second=mod.capture_one(record,fetcher=response,output=target)
            self.assertEqual(second['status'],'unchanged')
    def test_rights_ambiguous_does_not_copy_text(self):
        record={'id':'test','original_urls':['https://example.org/test'],'english_edition':{'source_url':'https://example.org/test'},'intake':{'allow_private_text_snapshot':False}}
        with tempfile.TemporaryDirectory() as tmp:
            target=Path(tmp)
            mod.capture_one(record,fetcher=lambda url:(self.HTML,url,'text/html'),output=target)
            self.assertFalse((target/'test/candidate-reading.txt').exists())
            self.assertFalse(json.loads((target/'test/capture.json').read_text())['private_text_snapshot_saved'])
    def test_no_insecure_or_local_web_sources(self):
        for url in ('http://example.org/a','https://127.0.0.1/a','https://localhost/a','https://example.org:444/a'):
            with self.assertRaises(ValueError):
                mod.eligible(url,check_dns=False)

if __name__=='__main__':unittest.main()
