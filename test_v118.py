import unittest
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
from study_time import slot,credit,totals,fmt
from school import phase
class StudyTests(unittest.TestCase):
 def setUp(self):self.t=datetime(2026,12,3,9,tzinfo=ZoneInfo('Europe/Paris'));self.s={}
 def test_slots(self):
  self.assertEqual(slot(self.t,'classe','Mon école'),'matin')
  self.assertEqual(slot(self.t.replace(hour=13),'classe','Révisions'),'apres_midi')
  self.assertEqual(slot(self.t.replace(hour=20),'devoirs','Devoirs'),'soir')
  self.assertIsNone(slot(self.t,'classe','Carnet'))
 def test_credit(self):
  self.assertEqual(credit(self.s,self.t,self.t+timedelta(seconds=15),'classe','Mon école','matin'),15)
  self.assertEqual(totals(self.s,'2026-12-03')['matin'],15)
 def test_interruption(self):
  self.assertEqual(credit(self.s,self.t,self.t+timedelta(seconds=60),'classe','Mon école','matin'),0)
  self.assertEqual(totals(self.s,'2026-12-03')['matin'],0)
 def test_boundary(self):
  t=self.t.replace(hour=11,minute=59,second=55)
  self.assertEqual(credit(self.s,t,t+timedelta(seconds=15),'classe','Mon école','matin'),0)
 def test_closed(self):
  for d in (self.t.replace(day=5),self.t.replace(day=25),self.t.replace(hour=23)):
   m,_=phase(d,[]);self.assertIsNone(slot(d,m,'Révisions'))
 def test_legacy_and_format(self):
  self.assertEqual(sum(totals({},'2026-12-03').values()),0)
  self.assertEqual(fmt(5400),'1 h 30 min')
