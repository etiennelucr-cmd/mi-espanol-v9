import unittest, ast
from pathlib import Path
from activity_time import record,history
class ActivityTests(unittest.TestCase):
 def test_counts_and_duplicates(self):
  s={'study_time':{'old':{'matin':42}}};qs=[{'id':'1','kind':'qcm'},{'id':'2','kind':'texte'}];a={'1':'a','2':'b'}
  self.assertTrue(record(s,'devoir_1','2026-12-04','Devoir',qs,a));self.assertFalse(record(s,'devoir_1','2026-12-04','Devoir',qs,a));self.assertEqual(history(s)['2026-12-04']['seconds'],90);self.assertEqual(s['study_time']['old']['matin'],42)
 def test_weekend(self):
  s={};record(s,'revision_1','2026-12-05','Révisions',[{'id':'1'}],{'1':'a'});self.assertEqual(history(s)['2026-12-05']['Révisions'],1)
 def test_empty(self):
  s={};self.assertFalse(record(s,'x','2026-12-04','Cours',[{'id':'1'}],{'1':' '}));self.assertEqual(history(s),{})
 def test_integration(self):
  s=Path(__file__).with_name('app.py').read_text();ast.parse(s);self.assertNotIn('study_panel()',s);self.assertNotIn('study_start',s);self.assertEqual(s.count('activity.record('),4);self.assertIn('rm.record_results(',s)
