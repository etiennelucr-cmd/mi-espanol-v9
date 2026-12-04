import unittest
from school import fresh,lesson_pool
from revision_modes import *
class RevisionModesTests(unittest.TestCase):
 def setUp(self):
  self.s=fresh();self.s['studied']=['a1-01'];self.pool=lesson_pool(self.s);self.day='2026-12-05'
 def test_modes(self):
  for mode in (MODES[0],MODES[1],MODES[3]):
   qs=select(self.s,self.pool,self.day,mode);self.assertTrue(qs);self.assertTrue(all(q in self.pool for q in qs))
  self.assertEqual(select(self.s,self.pool,self.day,MODES[2]),[])
 def test_errors(self):
  self.s['errors']=[self.pool[0]['id']];self.assertEqual(select(self.s,self.pool,self.day,MODES[2]),self.pool[:1])
 def test_batch_resume(self):
  b,qs=batch(self.s,self.pool,self.day,MODES[1]);b['results'].append({'ok':True});self.assertEqual(batch(self.s,self.pool,self.day,MODES[1])[0]['results'],[{'ok':True}]);restart(self.s,self.pool,self.day,MODES[1]);self.assertEqual(batch(self.s,self.pool,self.day,MODES[1])[0]['round'],1)
 def test_flash_record(self):
  q=self.pool[0];r=dict(q=q,answer='À revoir',ok=False);self.assertTrue(record_results(self.s,'card',self.day,[r],True));self.assertFalse(record_results(self.s,'card',self.day,[r],True));self.assertIn(q['id'],self.s['errors']);self.assertEqual(self.s['activity_time']['card']['seconds'],30)
