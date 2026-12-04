"""Selection et suivi des activités de révision, sans changement SQL."""
from school import draw
from mastery import review, update
import activity_time

MODES=('Révisions cumulatives','Cartes mémoire','Mes erreurs','Entraînement libre')

def select(state,pool,day,mode,round_no=0):
    seed=f'{day}:{mode}:{round_no}'
    if mode==MODES[0]: return review(state,pool,day)
    if mode==MODES[2]:
        errors=set(state.get('errors',[]))
        return draw([q for q in pool if q['id'] in errors],7,seed)
    if mode==MODES[1]:
        chosen=review(state,pool,day,10)
        return chosen+draw([q for q in pool if q not in chosen],10-len(chosen),seed)
    return draw(pool,10,seed)

def record_results(state,key,day,results,flash=False):
    if key in state.get('activity_time',{}): return False
    update(state,results,day)
    qs=[r['q'] for r in results]
    answers={r['q']['id']:r['answer'] for r in results}
    # Une auto-évaluation de carte est estimée à 30 secondes.
    if flash: qs=[dict(q,kind='qcm') for q in qs]
    activity_time.record(state,key,day,'Révisions',qs,answers)
    return True

def batch(state,pool,day,mode):
    batches=state.setdefault('revision_batches',{})
    key=f'{day}:{mode}'
    b=batches.get(key)
    if b is None:
        b={'round':0,'ids':[q['id'] for q in select(state,pool,day,mode)],'results':[],'done':False}
        batches[key]=b
    lookup={q['id']:q for q in pool}
    return b,[lookup[i] for i in b['ids'] if i in lookup]

def restart(state,pool,day,mode):
    key=f'{day}:{mode}'; old=state['revision_batches'][key]; n=old['round']+1
    state['revision_batches'][key]={'round':n,'ids':[q['id'] for q in select(state,pool,day,mode,n)],'results':[],'done':False}
