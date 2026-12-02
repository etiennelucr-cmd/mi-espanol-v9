"""Repères scolaires internes (non équivalents à une certification)."""
from school import LESSONS, LEVELS, closed, next_day
from datetime import timedelta
CLASSES=['CP','CE1','CE2','CM1','CM2','6e','5e','4e','3e','2de','1re','Terminale']
BOUNDARIES=[]
start=0
for level in LEVELS:
 n=sum(l['niveau']==level for l in LESSONS)
 BOUNDARIES.extend([start+(n+1)//2,start+n]);start+=n

def milestones(index):
 if index>=len(LESSONS):return 'Terminé','C2',None,None
 i=next(i for i,b in enumerate(BOUNDARIES) if index<b)
 return CLASSES[i],LEVELS[i//2],BOUNDARIES[i],BOUNDARIES[i//2*2+1]

def forecast(s,t,target):
 if target is None:return None
 n=(target-s['index'])*5-s['stage']
 if n<=0:return None
 d=t.date()
 if closed(d,s['leaves']) or t.hour>=18 or s['last_day']==d.isoformat():d=next_day(d,s['leaves'])
 for _ in range(n-1):
  if d is None:return None
  d=next_day(d,s['leaves'])
 return d

def label(d):return d.strftime('%d/%m/%Y') if d else 'Au-delà du calendrier connu'
