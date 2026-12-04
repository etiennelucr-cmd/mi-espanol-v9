import unittest
from datetime import datetime,date
from school import *
import conjugation,enrich
from progress import *
from scenes import scene_svg
class V115(unittest.TestCase):
 def test_classes(self):
  self.assertEqual(milestones(0),('CP','A1',15,29));self.assertEqual(milestones(15)[0],'CE1');self.assertEqual(milestones(29)[0],'CE2');self.assertEqual(milestones(156)[0],'Terminé')
 def test_forecast(self):
  s=fresh();s.update(index=14,stage=4)
  t=datetime(2026,12,18,19,tzinfo=PARIS)
  self.assertEqual(forecast(s,t,15),date(2027,1,4))
  s['leaves']=[['2027-01-04','2027-01-05']];self.assertEqual(forecast(s,t,15),date(2027,1,6))
 def test_bank_full(self):
  for qs in BANK.values():
   self.assertEqual(len(qs),len({q['id'] for q in qs}))
   for q in qs:self.assertTrue(correct(q,q['answers'][0]))
  self.assertGreater(sum(map(len,BANK.values())),7202)
 def test_scene(self):
  self.assertIn('¡Feliz Navidad!',scene_svg('Noël','repos',12))
  self.assertIn('Hasta mañana',scene_svg('Devoirs','devoirs',20))
