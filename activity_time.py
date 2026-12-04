"""Estimated work from submitted questions, not elapsed time."""
CATEGORIES=('Cours','Atelier','Révisions','Devoir','Examen')

def record(state, key, day, category, questions, answers):
    if category not in CATEGORIES: raise ValueError(category)
    ledger=state.setdefault('activity_time', {})
    if key in ledger: return False
    completed={q['id']:q for q in questions if str(answers.get(q['id']) or '').strip()}
    if not completed: return False
    seconds=sum(30 if q.get('kind')=='qcm' else 60 for q in completed.values())
    ledger[key]={'day':day,'category':category,'count':len(completed),'seconds':seconds}
    return True

def history(state):
    days={}
    for item in state.get('activity_time',{}).values():
        d=days.setdefault(item['day'],{'count':0,'seconds':0,**{c:0 for c in CATEGORIES}})
        d['count']+=item['count'];d['seconds']+=item['seconds'];d[item['category']]+=item['count']
    return days
