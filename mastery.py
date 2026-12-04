"""Révisions espacées et examens internes, compatibles avec les anciens états."""
from datetime import date,timedelta
from school import BANK,LESSONS,draw
INTERVALS=(1,3,7,14,30,60,90)
def update(s,results,day):
 cards=s.setdefault('review_cards',{})
 for r in results:
  qid=r['q']['id']; c=cards.get(qid,{})
  if c.get('last')==day and r['ok']:continue
  step=min(c.get('step',-1)+1,len(INTERVALS)-1) if r['ok'] else -1
  cards[qid]={'step':step,'last':day,'due':(date.fromisoformat(day)+timedelta(days=INTERVALS[max(0,step)])).isoformat()}
  if r['ok']:s['errors']=[x for x in s['errors'] if x!=qid]
  elif qid not in s['errors']:s['errors'].append(qid)
def review(s,pool,day,n=7):
 cards=s.get('review_cards',{}); errors=set(s['errors']); due=[q for q in pool if q['id'] in cards and cards[q['id']]['due']<=day]; wrong=[q for q in due if q['id'] in errors]; legacy=[q for q in pool if q['id'] in errors and q['id'] not in cards]
 chosen=draw(wrong+legacy,min(3,n),day+'errors');chosen+=draw([q for q in due if q not in chosen],n-len(chosen),day+'due');chosen+=draw([q for q in pool if q not in chosen and q['id'] not in cards],n-len(chosen),day+'new')
 return chosen
def pending(s):
 i=s['index']
 if i and (i==len(LESSONS) or LESSONS[i-1]['niveau']!=LESSONS[i]['niveau']):
  level=LESSONS[i-1]['niveau']
  if level not in s.get('level_exams',{}):return level
 return None
def exam(level,seed):
 groups=[BANK[l['id']] for l in LESSONS if l['niveau']==level]; selected=[]
 for i,g in enumerate(groups):selected+=draw(g,100//len(groups),seed+str(i))
 rest=[q for g in groups for q in g if q not in selected];return selected+draw(rest,100-len(selected),seed+'rest')
