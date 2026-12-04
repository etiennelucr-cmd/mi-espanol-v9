import unittest
from school import *
import conjugation,enrich
from mastery import *
class V116(unittest.TestCase):
 def test_exam(self):
  for level in LEVELS:
   qs=exam(level,'test');self.assertEqual(len(qs),100);self.assertEqual(len({q['id'] for q in qs}),100)
   self.assertEqual({q['lesson'] for q in qs},{l['id'] for l in LESSONS if l['niveau']==level})
 def test_gate(self):
  s=fresh();s['index']=29;self.assertEqual(pending(s),'A1');s['level_exams']={'A1':{'score':19}};self.assertIsNone(pending(s));s['index']=156;self.assertEqual(pending(s),'C2')
 def test_spacing(self):
  s=fresh();q=BANK[LESSONS[0]['id']][0];r={'q':q,'ok':True};update(s,[r],'2026-12-03');self.assertEqual(s['review_cards'][q['id']]['due'],'2026-12-04');update(s,[r],'2026-12-03');self.assertEqual(s['review_cards'][q['id']]['step'],0);self.assertEqual(review(s,[q],'2026-12-03'),[]);update(s,[r],'2026-12-04');self.assertEqual(s['review_cards'][q['id']]['due'],'2026-12-07');update(s,[{'q':q,'ok':False}],'2026-12-04');self.assertEqual(s['review_cards'][q['id']]['due'],'2026-12-05');self.assertIn(q['id'],s['errors'])
