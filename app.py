import streamlit as st
import hmac, copy, html
from datetime import date, datetime, timedelta
from school import *
import storage
from weather import paris_weather
from pedagogy_plus import FIRST, PAST
from conjugation import MODULES
import enrich
from mastery import update,review,pending,exam
from textbook import workshop
from progress import milestones,forecast_label,remaining_sessions
import calendar
import base64
import study_time as study
import activity_time as activity
import revision_modes as rm
st.set_page_config(page_title='Mi Español · Mon école',page_icon='🇪🇸',layout='wide')
st.markdown('''<style>.block-container{max-width:1320px;padding-top:5rem}.hero{background:linear-gradient(115deg,#713c96,#c26c88);color:white;padding:24px;border-radius:20px;display:flex;align-items:center;justify-content:space-between;gap:15px}.hero h1{font-size:2rem;color:white;margin:0}.hero p{margin:8px 0}.hero svg{max-width:35vw;height:auto}.hero img{display:block}.stMetric{background:#8080800b;border:1px solid #80808022;border-radius:12px;padding:12px}.scene{font-size:2rem;text-align:center;background:#ffffff25;border-radius:14px;padding:12px;min-width:120px}.scene small{display:block;font-size:.8rem}@media(max-width:600px){.hero h1{font-size:1.3rem}.scene{min-width:70px;font-size:1.4rem}}.livegrid{display:flex;flex-wrap:wrap;gap:12px;margin:12px 0 2px}.livegrid>div{flex:1 1 200px;border:1px solid #9273b233;border-radius:14px;padding:14px 18px;background:#9273b209}.livegrid small,.livegrid span,.livegrid strong{display:block}.livegrid strong{font-size:clamp(1.05rem,2vw,1.7rem);font-variant-numeric:tabular-nums;margin:5px 0}.livegrid small,.livegrid span{font-size:.85rem}.hero img{object-fit:cover} </style>''',unsafe_allow_html=True)
if not st.session_state.get('auth'):
 st.title('🇪🇸 Mi Español · Accès privé')
 p=st.text_input('Mot de passe',type='password')
 if st.button('Entrer'):
  if hmac.compare_digest(p,str(st.secrets['APP_PASSWORD'])):st.session_state.auth=True;st.rerun()
  else:st.error('Mot de passe incorrect.')
 st.stop()
try:s,rev=storage.load()
except Exception:
 st.error('Connexion Supabase indisponible. Vérifie les secrets et exécute schema.sql. Aucun nouvel acquis ne sera enregistré tant que la connexion est indisponible.');st.stop()
def persist():
 global rev
 try:rev=storage.save(s,rev);return True
 except Exception:st.error('Sauvegarde non confirmée. Ne ferme pas la page ; réessaie après avoir vérifié la connexion.');return False
def commit():
 if persist():st.rerun()
def state_now():return phase(now(),s['leaves'])[0]
t=now(); today=t.date().isoformat(); mode,reason=phase(t,s['leaves']); nxt=next_day(t.date(),s['leaves'])
# Corrections différées : calculées à la consultation, jamais avant la date de publication.
def released(h):
 d=release_day(h['day'],s['leaves']);return d is not None and (t.date()>d or (t.date()==d and t.hour>=8))
changed=False
for h in s['homework'].values():
 if released(h) and not h.get('graded'):
  results=grade(h['questions'],h['answers']);h['graded']=True;h['results']=results
  s['notes'].append({'type':'Devoir','date':h['day'],'score':round(20*sum(r['ok'] for r in results)/len(results),2)})
  update(s,results,today);changed=True
if changed and not persist():st.stop()
scene='🏫 📚' if mode=='classe' else ('🎄 ❄️' if 'Noël' in reason else '🌙 🏫' if mode=='devoirs' or t.hour>=22 or t.hour<8 else '🔒 🏫')
if reason=='Week-end':scene='🌳 ☀️'
if 'Vacances' in reason and 'Noël' not in reason:scene='🏖️ 📚'
# Illustration SVG locale, intégrée au bandeau, sans service externe.
night=t.hour>=18 or t.hour<8; sky='#253955' if night else '#99dcef'; door='#754e43'; deco='🎄' if 'Noël' in reason else '☀️' if mode=='classe' else '🌙' if night else '🔒'
svg=f'''<svg viewBox="0 0 220 100" width="360" height="164" xmlns="http://www.w3.org/2000/svg"><rect width="220" height="100" rx="12" fill="{sky}"/><rect y="78" width="220" height="22" fill="#8eaa76"/><path d="M40 43L110 8L180 43Z" fill="#b75b63"/><rect x="49" y="43" width="122" height="42" fill="#f2d5a5"/><rect x="96" y="54" width="28" height="31" rx="2" fill="{door}"/><rect x="60" y="52" width="24" height="19" rx="2" fill="{'#344763' if night else '#f7edaa'}"/><rect x="136" y="52" width="24" height="19" rx="2" fill="{'#344763' if night else '#f7edaa'}"/><text x="110" y="39" text-anchor="middle" font-size="11" fill="white">ESCUELA</text><text x="186" y="29" font-size="24">{deco}</text><text x="110" y="75" text-anchor="middle" font-size="14">{'🔒' if night else '✦'}</text></svg>'''
if mode=='classe':
 image=base64.b64encode((P/'classroom.png').read_bytes()).decode()
 svg=f'<img src="data:image/png;base64,{image}" style="width:min(360px,35vw);border-radius:14px" alt="Salle de classe">'
if mode!='classe':
 from scenes import scene_svg
 svg=scene_svg(reason,mode,t.hour)
st.markdown(f'<div class="hero"><div><h1>🇪🇸 Mi Español · Mon école</h1><p>{html.escape(reason)}</p><small>Zone C · V11.12 · {s["stars"]} étoiles · Progression sauvegardée</small></div><div>{svg}</div></div>',unsafe_allow_html=True)
@st.fragment(run_every='1s')
def clock():
 live=now(); m,r=phase(live,s['leaves'])
 if m!=mode or live.date()!=t.date() or r!=reason:st.rerun()
 weather, stamp=paris_weather()
 opening,end=countdowns(live,s['leaves'])
 daynames=['Lundi','Mardi','Mercredi','Jeudi','Vendredi','Samedi','Dimanche']
 months=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']
 label=f'{daynames[live.weekday()]} {live.day} {months[live.month-1]} {live.year}'
 opening_label=opening.strftime('%d/%m/%Y à %Hh%M') if opening else 'Calendrier à actualiser'
 closing_label='Fermeture de la classe' if m=='classe' else 'Fin des devoirs du soir'
 st.markdown(f'<div class="livegrid"><div><small>📍 Paris · {label}</small><strong>{live:%H:%M:%S}</strong><span>{html.escape(weather)}</span></div><div><small>{"Prochaine rentrée" if m!="classe" else "Prochaine journée de classe"}</small><strong>{remaining(live,opening)}</strong><span>{opening_label}</span></div>'+ (f'<div><small>{closing_label}</small><strong>{remaining(live,end)}</strong><span>Aujourd’hui à {end:%Hh%M}</span></div>' if end else '')+'</div>',unsafe_allow_html=True)
 if stamp:st.caption('Météo : Open-Meteo · '+stamp.replace('T',' '))
clock()
choices=['Mon école','Révisions','Devoirs','Carnet','Calendrier']
page=st.segmented_control('Navigation',choices,default='Mon école',label_visibility='collapsed',key='nav') or 'Mon école'
if page!='Calendrier':st.session_state.pop('calendar_focus_day',None)
# Retire les anciens chronomètres, sans effacer leur historique.
st.session_state.pop('study_timer',None)

if page=='Mon école':
 classe,niveau,school_target,level_target=milestones(s['index'])
 c0,c1,c2,c3,c4=st.columns(5)
 c0.metric('Classe interne',milestones(s['index']-1)[0] if pending(s) else classe)
 c1.metric('Niveau CECRL',pending(s) or niveau)
 c2.metric('Chapitres validés',f"{s['index']}/{len(LESSONS)}")
 c3.metric('Étoiles',s['stars'])
 c4.metric('Notes enregistrées',len(s['notes']))
 if pending(s):
  st.info("Examen interne "+pending(s)+" à réussir avant de poursuivre.")
 elif school_target is not None:
  with st.container(border=True):
   a,b=st.columns(2)
   a.write('🎯 Passage de classe : **'+forecast_label(s,t,school_target)+'**')
   b.write('🎯 Bilan interne '+niveau+' : **'+forecast_label(s,t,level_target)+'**')
   a.caption(f'{remaining_sessions(s,school_target)} journées scolaires restantes')
   b.caption(f'{remaining_sessions(s,level_target)} journées scolaires restantes, examen compris')
   st.caption('Estimations : 5 séances par chapitre et 1 jour par examen de niveau, sans échec ni absence supplémentaire. Calendrier officiel jusqu’au 4 juillet 2028 ; au-delà, mois indicatif seulement. Classes internes.')
l=LESSONS[min(s['index'],len(LESSONS)-1)]; lid=l['id']; stage=s['stage']; stages=['Découvrir','Comprendre','Appliquer','Consolider','Contrôle']
def render_questions(qs,key,action='Enregistrer',draft=True):
 answers={};old=s['drafts'].get(key,{})
 for i,q in enumerate(qs):
  k=f'{key}_{q["id"]}'
  if k not in st.session_state:st.session_state[k]=old.get(q['id']) or (None if q['kind']=='qcm' else '')
  def change(qid=q['id'],widget=k):
   s['drafts'].setdefault(key,{})[qid]=st.session_state[widget] or '';persist()
  if q['kind']=='qcm':a=st.radio(f'{i+1}. {q["prompt"]}',q['options'],index=None,key=k,on_change=change if draft else None)
  else:a=st.text_input(f'{i+1}. {q["prompt"]}',key=k,on_change=change if draft else None)
  answers[q['id']]=a or ''
 return answers if st.button(action,key=key+'_submit',type='primary') else None
def show_results(rs):
 for r in rs:
  with st.expander(('✅ ' if r['ok'] else '❌ ')+r['q']['prompt'],expanded=not r['ok']):
   st.write('Ta réponse :',r['answer'] or '—');st.write('Réponse attendue :', ' / '.join(r['q']['answers']));st.caption(r['q']['explanation'])
def course(l,stage):
 if l['id']=='a1-01':
  title,body=FIRST[stage];st.subheader(title);st.markdown(body)
 if stage in (0,1,2,3):
  st.write(l['objectif'])
  st.markdown('**Objectif de la séance**')
  st.write(['Comprendre les notions et repérer le vocabulaire dans les exemples.','Expliquer les règles et comparer les formes, sans apprendre uniquement par cœur.','Appliquer les règles : écrire, traduire et reconstruire les phrases.','Rappeler les connaissances sans regarder le cours, puis vérifier les erreurs.'][stage])
  if stage==2:
   for es,fr in l['exemples']:
    with st.expander('Retrouve en espagnol : '+fr):st.write(es)
  if stage==3:
   st.markdown('**Fiche de rappel**')
   for title,body in l['grammaire']:
    with st.expander(title):st.write(body)
  if stage in (0,1):
   for title,body in l['grammaire']:st.markdown('**'+title+'**');st.write(body)
  if stage in (0,3):
   st.subheader('Vocabulaire essentiel');st.table([{'Espagnol':a,'Français':b} for a,b in l['vocabulaire']])
  if stage in (1,2,3):
   st.subheader('Expressions en contexte');st.table([{'Espagnol':a,'Français':b} for a,b in l['expressions']])
  if l['id'] in MODULES:
   m=MODULES[l['id']]
   st.subheader(m['title'])
   for heading,body in [('Quand utiliser cette forme ?',m['use']),('Comment la construire ?',m['form']),('Exceptions et erreurs fréquentes',m['trap'])]:
    st.markdown('**'+heading+'**');st.write(body)
   if m['models']:
    st.table([{'Personne':p,**{v:fs[i] for v,fs in m['models'].items()}} for i,p in enumerate(PRONOUNS)])
   for ex in m['examples']:st.write(ex)
   if l['id']=='a2-03':
    with st.expander('Approfondir le passé simple'):
     for title,body in PAST:st.markdown('**'+title+'**');st.write(body)
   if l['id']=='a2-06':
    st.table([{'Personne':p,'Hablar +':a,'Hablar −':'no '+b} for p,a,b in zip(['tú','usted','nosotros','vosotros','ustedes'],'habla hable hablemos hablad hablen'.split(),'hables hable hablemos habléis hablen'.split())])
   st.caption('Méthode : repère le contexte, identifie la personne, écris la forme, puis vérifie accents et irrégularités.')
if page=='Mon école':
 if mode!='classe':
  st.info('🌙 Bonne soirée ! La classe est fermée. Retrouve tes révisions quand tu le souhaites.' if reason.endswith('Hors horaires') else 'La classe est fermée. Les révisions des notions étudiées restent disponibles.')
  if mode=='devoirs':st.caption('Les devoirs du soir sont accessibles dans leur onglet jusqu’à 22h.')
  st.stop()
 level_exam=pending(s)
 if level_exam:
  st.subheader('Examen interne '+level_exam+' · 100 questions')
  if s['last_day']==today:st.info('Examen disponible au prochain jour de classe.');st.stop()
  key='exam_'+level_exam+'_'+today
  qs=exam(level_exam,key)
  a=render_questions(qs,key,'Rendre mon examen')
  if a is not None and state_now()=='classe':
   if not all(a.values()):st.warning('Complète toutes les réponses.');st.stop()
   rs=grade(qs,a);score=20*sum(r['ok'] for r in rs)/len(rs);update(s,rs,today)
   activity.record(s,key,today,'Examen',qs,a)
   s['notes'].append({'type':'Examen '+level_exam,'date':today,'score':score});s['last_day']=today;s['last_results']=rs;s['drafts'].pop(key,None)
   if score>=19:s.setdefault('level_exams',{})[level_exam]={'score':score,'date':today}
   if persist():st.success(f'Note : {score:.1f}/20');show_results(rs)
  st.stop()
 if s['index']>=len(LESSONS):st.success('Catalogue terminé.');st.stop()
 st.subheader(f'{l["niveau"]} · {l["titre"]}');st.caption(f'Chapitre {s["index"]+1}/{len(LESSONS)} · séance {stage+1}/5 : {stages[stage]}');st.progress(stage/5)
 if s['last_day']==today:
  st.success('Séance du jour terminée. Le prochain cours sera disponible au prochain jour de classe.')
  st.markdown('**Atelier complémentaire facultatif** · poursuis ton entraînement sans avancer de chapitre.')
  pool=lesson_pool(s)
  if pool:
   round_key='extra_round_'+today
   n=st.session_state.get(round_key,0)
   if round_key not in st.session_state:
    while f'extra_{today}_{n}' in s.get('activity_time',{}):n+=1
    st.session_state[round_key]=n
   key=f'extra_{today}_{n}'
   qs=draw(pool,min(8,len(pool)),key)
   a=render_questions(qs,key,'Corriger mon atelier',draft=False)
   if a is not None and state_now()=='classe':
    if not all(a.values()):st.warning('Complète les réponses.');st.stop()
    rs=grade(qs,a);update(s,rs,today)
    activity.record(s,key,today,'Atelier',qs,a)
    if persist():show_results(rs);st.session_state['extra_done_'+key]=True
   if st.session_state.get('extra_done_'+key) and st.button('Nouvel atelier',key='next_'+key):
    st.session_state[round_key]=n+1;st.rerun()
  st.stop()
 course(l,stage)
 workshop(st,l,stage)
 if lid not in s['studied'] and st.button('Commencer la séance'):
  if state_now()=='classe':s['studied'].append(lid);commit()
 if lid not in s['studied']:st.stop()
 key=f'cours_{lid}_{stage}_{today}';qs=draw(BANK[lid],20 if stage==4 else 6,key)
 if lid in MODULES:
  targeted=[q for q in BANK[lid] if '-conj-' in q['id'] or '-imp-' in q['id']]; selected=draw(targeted,10 if stage==4 else 3,key);qs=selected+draw([q for q in BANK[lid] if q not in selected],(20 if stage==4 else 6)-len(selected),key)
 a=render_questions(qs,key,'Valider la séance')
 if a is not None and state_now()=='classe':
  if not all(a.values()):st.warning('Réponds à toutes les questions avant de rendre la séance.');st.stop()
  rs=grade(qs,a);score=20*sum(r['ok'] for r in rs)/len(rs);update(s,rs,today);s['drafts'].pop(key,None)
  activity.record(s,key,today,'Cours',qs,a)
  s['last_day']=today;s['stars']+=sum(r['ok'] for r in rs)
  if stage==4:s['notes'].append({'type':'Contrôle','date':today,'score':score})
  if stage<4:s['stage']+=1
  elif score>=19:s['index']+=1;s['stage']=0
  s['last_results']=rs
  if persist():st.success(f'Enregistré · {score:.1f}/20');show_results(rs)
elif page=='Révisions':
 st.subheader('Révisions · à ton rythme')
 st.caption('Disponibles tous les jours, même pendant les vacances. Aucun nouveau chapitre débloqué ici.')
 pool=lesson_pool(s)
 if not pool:st.info('Les révisions seront débloquées après ton premier cours.');st.stop()
 choice=st.radio('Activité',rm.MODES,horizontal=True,key='revision_mode')
 if choice==rm.MODES[0] and s.get('revision_day')==today:
  st.success('Révision quotidienne terminée.');show_results(s.get('revision_results',[]));st.stop()
 batch,qs=rm.batch(s,pool,today,choice)
 key=f'rev12_{today}_{rm.MODES.index(choice)}_{batch["round"]}'
 if not qs:
  st.info('Aucune erreur à revoir pour le moment.' if choice==rm.MODES[2] else 'Aucune question prévue pour cette activité.')
  if choice!=rm.MODES[0] and st.button('Actualiser',key=key+'_refresh'):
   rm.restart(s,pool,today,choice);commit()
  st.stop()
 if batch['done']:
  st.success('Activité terminée et sauvegardée.')
  if choice==rm.MODES[1]:
   st.write(f"{sum(r['ok'] for r in batch['results'])}/{len(batch['results'])} cartes connues (auto-évaluation).")
  else:show_results(batch['results'])
  if choice!=rm.MODES[0] and st.button('Nouvelle série',key=key+'_next'):
   rm.restart(s,pool,today,choice);commit()
  st.stop()
 if choice==rm.MODES[1]:
  i=len(batch['results']);q=qs[i];cardkey=f'{key}_{i}'
  st.caption(f'Carte {i+1}/{len(qs)} · {sum(r["ok"] for r in batch["results"])} connues')
  st.progress(i/len(qs))
  with st.container(border=True):
   st.subheader(q['prompt'])
   revealed=st.session_state.get(cardkey+'_revealed',False)
   if not revealed:
    if st.button('Retourner la carte',key=cardkey+'_flip',type='primary'):
     st.session_state[cardkey+'_revealed']=True;st.rerun()
   else:
    st.markdown('**Réponse :** '+ ' / '.join(q['answers']))
    st.caption(q['explanation'])
    left,right=st.columns(2)
    missed=left.button('🔄 À revoir',key=cardkey+'_miss',use_container_width=True)
    known=right.button('✅ Je connais',key=cardkey+'_known',use_container_width=True)
    if missed or known:
     r=dict(q=q,answer='Je connais' if known else 'À revoir',ok=known)
     rm.record_results(s,cardkey,today,[r],flash=True)
     batch['results'].append(r);batch['done']=len(batch['results'])==len(qs);commit()
 else:
  st.caption(f'{len(qs)} questions · '+('priorité aux rappels dus et aux erreurs' if choice==rm.MODES[0] else 'connaissances déjà étudiées'))
  a=render_questions(qs,key,'Corriger')
  if a is not None:
   if not all(str(v).strip() for v in a.values()):st.warning('Complète les réponses.');st.stop()
   rs=grade(qs,a)
   rm.record_results(s,key,today,rs)
   batch['results']=rs;batch['done']=True;s['drafts'].pop(key,None)
   if choice==rm.MODES[0]:s['revision_day']=today;s['revision_results']=rs
   commit()
elif page=='Devoirs':
 h=s['homework'].get(today)
 if mode!='devoirs':st.info('Devoirs disponibles les jours de classe de 18h à 22h.');st.stop()
 if h:st.success('Devoir rendu et sauvegardé. Correction au prochain jour de classe à 08h.');st.stop()
 pool=lesson_pool(s)
 if not pool:st.info('Commence d’abord un cours.');st.stop()
 key='devoir_'+today;qs=draw(pool,10,key);st.subheader('Devoirs du soir · 10 questions');a=render_questions(qs,key,'Rendre mes devoirs')
 if a is not None and state_now()=='devoirs':
  if not all(a.values()):st.warning('Complète les devoirs avant de les rendre.');st.stop()
  activity.record(s,key,today,'Devoir',qs,a)
  s['homework'][today]={'day':today,'questions':qs,'answers':a,'graded':False};s['drafts'].pop(key,None);commit()
elif page=='Carnet':
 st.subheader('Carnet de notes et corrections');
 hist=activity.history(s)
 if hist:
  st.markdown('**Temps de travail estimé par activité**')
  st.table([{'Date':d,'Questions':v['count'],**{c:v[c] for c in activity.CATEGORIES},'Durée estimée':study.fmt(v['seconds'])} for d,v in sorted(hist.items(),reverse=True)[:30]])
  st.caption('Estimation : 30 s par QCM, 1 min par réponse écrite rendue. La lecture des cours et les pauses ne sont pas mesurées.')
 if s.get('study_time'):
  st.markdown('**Ancien historique du chronomètre (avant V11.11)**');st.table([{'Date':d,'Matin':study.fmt(v['matin']),'Après-midi':study.fmt(v['apres_midi']),'Soir':study.fmt(v['soir']),'Total':study.fmt(sum(v.values()))} for d in sorted(s['study_time'],reverse=True)[:30] for v in [study.totals(s,d)]])
 st.caption(f"{len(s.get('review_cards',{}))} cartes suivies · {len(s.get('level_exams',{}))} examens validés")
 if s['notes']:
  st.table(s['notes'])
 else:
  st.info('Aucune note pour le moment.')
 if s.get('last_results'):
  st.markdown('**Dernière séance**');show_results(s['last_results'])
 for day,h in reversed(list(s['homework'].items())):
  st.markdown('**Devoir du '+day+'**')
  if h.get('graded'):show_results(h['results'])
  else:st.caption('Correction en attente du prochain jour de classe à 08h.')
elif page=='Calendrier':
 st.subheader('Zone C · Congés personnels')
 # Focus on the current Paris date each time the calendar is opened.
 from calendar_view import calendar_html, today_label
 if st.session_state.get('calendar_focus_day')!=today:
  st.session_state['month_view']=t.date().replace(day=1)
  st.session_state['calendar_focus_day']=today
 def return_today():
  st.session_state['month_view']=now().date().replace(day=1)
 a,b=st.columns([3,1],vertical_alignment='bottom')
 month=a.date_input('Mois à afficher',value=t.date().replace(day=1),key='month_view')
 b.button('Aujourd’hui',on_click=return_today,use_container_width=True)
 st.markdown(today_label(t.date(),s['leaves']))
 st.markdown(calendar_html(month,t.date(),s['leaves']),unsafe_allow_html=True)
 st.caption('🏫 Classe · 🏖️ Repos ou congés · 🎄 Noël · 🟣 Aujourd’hui')
 st.table([{'Début':a,'Reprise':b,'Vacances':n} for a,b,n in BREAKS])
 with st.form('leave'):
  a=st.date_input('Premier jour',min_value=t.date());b=st.date_input('Dernier jour',min_value=t.date());submit=st.form_submit_button('Poser mes congés')
 if submit:
  if b<a:st.error('La fin doit suivre le début.')
  else:s['leaves'].append([a.isoformat(),b.isoformat()]);commit()
 for i,(a,b) in enumerate(s['leaves']):
  c,d=st.columns([4,1]);c.write(a+' → '+b)
  if d.button('Annuler',key=f'leave{i}'):s['leaves'].pop(i);commit()
 st.download_button('Exporter ma progression (secours)',json.dumps(s,ensure_ascii=False,indent=2),'progression_v11.json','application/json')
