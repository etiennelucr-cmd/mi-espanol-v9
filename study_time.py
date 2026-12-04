"""Temps de séance déclaré : compteur borné par les créneaux et les interruptions."""
from datetime import timedelta
SLOTS=('matin','apres_midi','soir')
TARGET=1800

def slot(t,mode,page):
 if mode=='classe' and page in ('Mon école','Révisions'):
  return 'matin' if t.hour<12 else 'apres_midi'
 if mode=='devoirs' and page in ('Devoirs','Révisions'):return 'soir'
 return None

def totals(s,day):
 d=s.get('study_time',{}).get(day,{})
 return {k:max(0,int(d.get(k,0))) for k in SLOTS}

def credit(s,previous,current,mode,page,previous_slot):
 k=slot(current,mode,page)
 elapsed=(current-previous).total_seconds()
 if not k or k!=previous_slot or previous.date()!=current.date() or not 0<elapsed<=25:return 0
 n=int(elapsed)
 day=current.date().isoformat()
 d=s.setdefault('study_time',{}).setdefault(day,{})
 d[k]=int(d.get(k,0))+n
 return n

def fmt(n):return f'{n//3600} h {(n%3600)//60:02d} min' if n>=3600 else f'{n//60} min {n%60:02d} s'
