import unittest
from school import *
class SchoolTest(unittest.TestCase):
 def test_calendar(self):
  self.assertEqual(phase(datetime(2026,12,2,20,tzinfo=PARIS),[])[0],'devoirs')
  self.assertEqual(phase(datetime(2026,12,2,10,tzinfo=PARIS),[])[0],'classe')
  self.assertEqual(closed(date(2026,12,5),[]),'Week-end')
  self.assertEqual(closed(date(2026,12,25),[]),'Noël')
  self.assertEqual(next_day(date(2026,12,18),[]),date(2027,1,4))
  self.assertEqual(next_day(date(2026,12,2),[['2026-12-03','2026-12-04']]),date(2026,12,7))
 def test_bank(self):
  self.assertEqual(len(LESSONS),156)
  self.assertGreaterEqual(sum(map(len,BANK.values())),6240)
  for qs in BANK.values():
   self.assertEqual(len(set(q['id'] for q in qs)),len(qs))
   for q in qs:self.assertTrue(correct(q,q['answers'][0]))
 def test_fresh(self):self.assertEqual(fresh()['stars'],0);self.assertEqual(fresh()['index'],0)
if __name__=='__main__':unittest.main()
