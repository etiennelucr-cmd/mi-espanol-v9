import json, random, unicodedata, re
from pathlib import Path
from datetime import date, datetime, timedelta, time
from zoneinfo import ZoneInfo
from dateutil.easter import easter
P=Path(__file__).parent
PARIS=ZoneInfo('Europe/Paris')
DATA=json.loads((P/'contenu.json').read_text())
VERBS=json.loads((P/'verbes.json').read_text())
LEVELS=list(DATA['cours'])
LESSONS=[dict(l,niveau=n) for n,ls in DATA['cours'].items() for l in ls]
# Périodes inclusives au début, exclusives à la reprise.
BREAKS=[('2026-10-17','2026-11-02','Toussaint'),('2026-12-19','2027-01-04','Noël'),('2027-02-06','2027-02-22','Hiver'),('2027-04-03','2027-04-19','Printemps'),('2027-05-07','2027-05-10','Pont de l’Ascension'),('2027-07-03','2027-09-02','Été')]
# Arrêté du 21 juillet 2026, publié au JO du 23 juillet 2026.
# La rentrée 2028 n'est pas confirmée : aucune ouverture après le 4 juillet.
BREAKS += [('2027-10-23','2027-11-08','Toussaint'),('2027-12-18','2028-01-03','Noël'),('2028-02-12','2028-02-28','Hiver'),('2028-04-15','2028-05-02','Printemps'),('2028-05-26','2028-05-28','Pont de l’Ascension')]
KNOWN_END=date(2028,7,5)  # dernier jour de classe : mardi 4 juillet

def now(): return datetime.now(PARIS)
def holiday(d):
 e=easter(d.year); fixed={(1,1):'Jour de l’an',(5,1):'Fête du Travail',(5,8):'Victoire 1945',(7,14):'Fête nationale',(8,15):'Assomption',(11,1):'Toussaint',(11,11):'Armistice',(12,25):'Noël'}
 return fixed.get((d.month,d.day)) or {e+timedelta(days=1):'Lundi de Pâques',e+timedelta(days=39):'Ascension',e+timedelta(days=50):'Lundi de Pentecôte'}.get(d)
def closed(d,leaves):
 if holiday(d): return holiday(d)
 for a,b,n in BREAKS:
  if date.fromisoformat(a)<=d<date.fromisoformat(b): return 'Vacances de '+n
 if not date(2026,9,1)<=d<KNOWN_END: return 'Calendrier scolaire à actualiser'
 for a,b in leaves:
  if a<=d.isoformat()<=b:return 'Congés personnels'
 if d.weekday()>=5:return 'Week-end'
 return ''
def next_day(d,leaves):
 for i in range(1,370):
  x=d+timedelta(days=i)
  if not closed(x,leaves):return x
 return None
def phase(t,leaves):
 reason=closed(t.date(),leaves)
 if reason:return 'repos',reason
 if 8<=t.hour<18:return 'classe','Classe ouverte'
 if 18<=t.hour<22:return 'devoirs','Classe fermée · Devoirs du soir'
 return 'repos','Classe fermée · Hors horaires'
def norm(x):return ' '.join(unicodedata.normalize('NFC',x or '').casefold().replace('’',"'").strip(' .!?¿¡').split())
def question(prompt,answers,explanation,kind='texte',options=None):return dict(prompt=prompt,answers=answers,explanation=explanation,kind=kind,options=options or [])
def bank(l):
 out=[]; seen=set()
 def add(q):
  if norm(q['prompt']) not in seen:seen.add(norm(q['prompt']));out.append(q)
 for es,fr in l['vocabulaire']+l['expressions']:
  add(question('En français : '+es,[fr]+(fr.split(' / ') if ' / ' in fr and len(fr.split())<6 else []),f'{es} → {fr}'))
  add(question('En espagnol : '+fr,[es]+(es.split(' / ') if ' / ' in es and len(es.split())<6 else []),f'{fr} → {es}'))
 for q in l['questions']:
  add(question(q['question'],[q['options'][q['reponse']]],q.get('explication',''), 'qcm',q['options']))
 # Questions de rappel des règles, avec titre comme réponse attendue.
 for title,body in l['grammaire'] if len(l['grammaire'])>=3 else []:
  add(question('Quelle règle correspond à cette explication ? '+body,[title],body,'qcm',[x[0] for x in l['grammaire']] if len(l['grammaire'])>1 else [title]))
 for i,q in enumerate(out):q.update(id=f"{l['id']}-{i}",lesson=l['id'])
 return out
BANK={l['id']:bank(l) for l in LESSONS}
def correct(q,a):return norm(a) in {norm(x) for x in q['answers']}
def grade(qs,answers):return [dict(q=q,answer=answers.get(q['id'],'') or '',ok=correct(q,answers.get(q['id'],''))) for q in qs]
def fresh():return dict(index=0,stage=0,last_day='',leaves=[],studied=[],notes=[],homework={},errors=[],drafts={},stars=0)
def draw(pool,n,seed):return random.Random(seed).sample(pool,min(n,len(pool)))
def lesson_pool(s):return [q for lid in s['studied'] for q in BANK.get(lid,[])]
def release_day(day,leaves):return next_day(date.fromisoformat(day),leaves)
PRONOUNS=['yo','tú','él/ella/usted','nosotros','vosotros','ellos/ellas/ustedes']
TENSES=['Présent','Passé simple','Imparfait','Futur simple']
TENSE_NOTES=[
 ('Le présent exprime les habitudes, les faits et les situations actuelles. Le sujet est souvent omis, car la terminaison indique la personne.','-ar : o, as, a, amos, áis, an ; -er : o, es, e, emos, éis, en ; -ir : o, es, e, imos, ís, en.','Ser, estar, ir et tener sont irréguliers. Attention aux alternances e→ie et o→ue : quiero, puedo, mais queremos, podemos.','Cada día hablo español. — Chaque jour je parle espagnol.'),
 ('Le pretérito indefinido présente un événement passé comme achevé dans un cadre révolu : ayer, anoche, el año pasado. Il fait avancer le récit.','-ar : é, aste, ó, amos, asteis, aron ; -er/-ir : í, iste, ió, imos, isteis, ieron. Les radicaux irréguliers (tuv-, estuv-, pud-, pus-, sup-, vin-, quis-) prennent e, iste, o, imos, isteis, ieron sans accent. Dij- et traj- donnent dijeron et trajeron.','Ser et ir ont les mêmes formes : fui, fuiste, fue, fuimos, fuisteis, fueron. Hacer donne hice mais hizo. Buscar → busqué ; llegar → llegué ; empezar → empecé. Dormir → durmió/durmieron ; pedir → pidió/pidieron. Ne pas confondre hablé et habló.','Ayer llegué a casa y cené. — Hier je suis arrivé chez moi et j’ai dîné. Antes cenaba tarde. — Avant je dînais tard. Le premier récit avance, le second décrit une habitude.'),
 ('L’imparfait décrit le cadre, les habitudes et les actions en cours dans le passé. Il ne présente pas leur fin.','-ar : aba, abas, aba, ábamos, abais, aban ; -er/-ir : ía, ías, ía, íamos, íais, ían.','Trois verbes irréguliers : ser (era), ir (iba), ver (veía). Attention à l’accent de hablábamos et des formes en -ía.','Mientras estudiaba, sonó el teléfono. — Pendant que j’étudiais, le téléphone a sonné.'),
 ('Le futur simple situe un fait dans l’avenir et peut exprimer une supposition au présent.','Ajouter à l’infinitif : é, ás, á, emos, éis, án.','Radicaux irréguliers : tendr-, podr-, querr-, har-, dir-, saldr-, vendr-, pondr-, sabr-, habr-.','Mañana estudiaré. — Demain j’étudierai. ¿Dónde estará? — Où peut-il bien être ?')]

# Exercices supplémentaires de conjugaison, sans modifier les identifiants historiques.
for l in LESSONS:
    lid=l['id']; pool=BANK[lid]
    if lid=='a1-01':
        for verb,forms in [('ser',VERBS['ser'][2]),('llamarse',['me llamo','te llamas','se llama','nos llamamos','os llamáis','se llaman'])]:
            for i,form in enumerate(forms):
                q=question(f'Au présent, conjugue {verb} avec {PRONOUNS[i]} (sans sujet).',[form],f'{PRONOUNS[i]} : {form}.')
                q.update(id=f'{lid}-plus-{verb}-{i}',lesson=lid);pool.append(q)

# Exercices du chapitre « Événements passés » : formes vérifiables, sans IA.
for verb in ['hablar','comer','vivir','ser','ir','tener','estar','hacer','poder','poner','decir','venir','querer','saber']:
    if verb not in VERBS: continue
    for i,form in enumerate(VERBS[verb][3]):
        q=question(f'Au passé simple (indefinido), conjugue {verb} avec {PRONOUNS[i]} (sans sujet).',[form],f'{PRONOUNS[i]} : {form}. Vérifie le radical et la terminaison du passé simple.')
        q.update(id=f'a2-ext-02-plus-{verb}-{i}',lesson='a2-ext-02');BANK['a2-ext-02'].append(q)

def next_opening(t, leaves):
    if not closed(t.date(), leaves) and t.hour < 8:
        d = t.date()
    else:
        d = next_day(t.date(), leaves)
    return datetime.combine(d, time(8), PARIS) if d else None

def countdowns(t, leaves):
    mode, _ = phase(t, leaves)
    opening = next_opening(t, leaves)
    end = datetime.combine(t.date(), time(18 if mode == 'classe' else 22), PARIS) if mode in ('classe', 'devoirs') else None
    return opening, end

def remaining(t, target):
    if target is None: return 'Calendrier à actualiser'
    seconds = max(0, int(target.timestamp() - t.timestamp()))
    days, seconds = divmod(seconds, 86400)
    hours, seconds = divmod(seconds, 3600)
    minutes, seconds = divmod(seconds, 60)
    return (f'{days} j ' if days else '') + f'{hours:02d} h {minutes:02d} min {seconds:02d} s'
