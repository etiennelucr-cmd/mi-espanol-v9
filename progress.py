"""Repères scolaires internes (non équivalents à une certification)."""
from school import LESSONS, LEVELS, closed, next_day, KNOWN_END, holiday
from datetime import timedelta, date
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

def remaining_sessions(s,target):
 if target is None:return 0
 # Chaque examen de niveau exige une journée distincte.
 exams=sum(1 for i,b in enumerate(BOUNDARIES[1::2]) if s['index']<=b<=target and LEVELS[i] not in s.get('level_exams',{}))
 return max(0,(target-s['index'])*5-s['stage'])+exams

def estimate(s,t,target):
 n=remaining_sessions(s,target)
 if not n:return None,False
 d=t.date()
 if t.hour>=18 or s['last_day']==d.isoformat():d+=timedelta(days=1)
 # Après le calendrier officiel, modèle indicatif: 2 semaines de repos
 # automne, Noël, hiver, printemps, et juillet-août. Jamais utilisé pour ouvrir la classe.
 limit=d+timedelta(days=365*20)
 while d<=limit:
  provisional=d>=KNOWN_END
  if provisional:
   m,day=d.month,d.day
   off=(m in (7,8) or (m==10 and day>=23) or (m==11 and day<=5) or (m==12 and day>=20) or (m==1 and day<=3) or (m==2 and 12<=day<=25) or (m==4 and 15<=day<=28))
   is_open=not (off or holiday(d) or d.weekday()>=5 or any(a<=d.isoformat()<=b for a,b in s['leaves']))
  else:is_open=not closed(d,s['leaves'])
  if is_open:
   n-=1
   if not n:return d,provisional
  d+=timedelta(days=1)
 return None,True

def forecast(s,t,target):return estimate(s,t,target)[0]
MONTHS=('janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre')
def label(d):return d.strftime('%d/%m/%Y') if d else 'Non estimé'
def forecast_label(s,t,target):
 d,provisional=estimate(s,t,target)
 if not d:return 'Non estimé'
 return ('Vers '+MONTHS[d.month-1]+' '+str(d.year)+' (provisoire)') if provisional else label(d)
