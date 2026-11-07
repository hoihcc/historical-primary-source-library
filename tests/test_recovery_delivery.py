"""Ensure catastrophic-resumption context is bundled privately, not published."""
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

class RecoveryTest(unittest.TestCase):
 def test_complete_recovery_dossier_in_repository_not_public_site(self):
  doc=ROOT/'PROJECT_RECOVERY_AND_RESUMPTION.md'
  self.assertTrue(doc.exists())
  txt=doc.read_text('utf8')
  for content in ('MASTER RESUMPTION PROMPT','Square Online','GitHub Actions','Cassius Dio','Halloween','Sunday Worship','Catastrophic-recovery','UNRESOLVED'):
   self.assertIn(content,txt)
  self.assertFalse((ROOT/'site'/doc.name).exists())
  self.assertFalse((ROOT/'independent-site'/doc.name).exists())
if __name__=='__main__':unittest.main()
