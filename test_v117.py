import unittest
from datetime import datetime,date
from school import fresh,PARIS,closed,next_day
from progress import estimate,remaining_sessions,forecast_label
class V117(unittest.TestCase):
 def test_rentree(self):
  self.assertEqual(next_day(date(2027,7,2),[]),date(2027,9,2))
  self.assertTrue(closed(date(2028,5,26),[]))
  self.assertTrue(closed(date(2028,9,4),[]))
 def test_a1(self):
  s=fresh();t=datetime(2026,12,2,23,tzinfo=PARIS)
  self.assertEqual(remaining_sessions(s,29),146)
  self.assertEqual(estimate(s,t,29),(date(2027,10,11),False))
  self.assertEqual(estimate(s,t,15),(date(2027,4,29),False))
 def test_absence(self):
  s=fresh();s['leaves']=[['2027-10-11','2027-10-15']]
  self.assertEqual(estimate(s,datetime(2026,12,2,23,tzinfo=PARIS),29),(date(2027,10,18),False))
 def test_provisional(self):
  s=fresh();t=datetime(2026,12,2,23,tzinfo=PARIS)
  self.assertTrue(estimate(s,t,156)[1]);self.assertIn('provisoire',forecast_label(s,t,156))
 def test_pending_exam(self):
  s=fresh();s['index']=29
  self.assertEqual(remaining_sessions(s,29),1)
  s['level_exams']={'A1':{'score':20}}
  self.assertEqual(remaining_sessions(s,29),0)
