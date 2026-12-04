"""Ateliers de lecture active fondés sur le catalogue, compléments rédigés."""
from school import LESSONS
DETAIL={
'a1-02': [('Accorder le groupe nominal','Le déterminant, le nom et l’adjectif s’accordent en genre et en nombre. Un hermano pequeño / una hermana pequeña / unos hermanos pequeños. Les adjectifs en -e ne changent souvent pas au féminin : inteligente. Le pluriel prend généralement -s après une voyelle et -es après une consonne : joven → jóvenes.'),('Décrire sans confondre','Mi hermana es alta décrit une caractéristique ; mi hermana está cansada décrit un état. Tengo dos hermanos indique la possession ou la relation. Pour l’âge : tiene diez años, jamais es diez años.')],
'a1-03':[('Localisation et existence','Hay introduce une existence sans préciser un objet déjà connu : Hay una mesa en la cocina. Estar localise un objet identifié : La mesa está en la cocina. Ser identifie : Es una mesa de madera.'),('Les couleurs','Blanco, negro, rojo et amarillo s’accordent : las paredes blancas. Azul et verde ne changent pas au féminin, mais prennent le pluriel : las puertas azules.')],
'a1-ext-02':[('Construire les nombres','De 16 à 19 : dieciséis, diecisiete, dieciocho, diecinueve. De 21 à 29, un seul mot : veintiuno, veintidós. À partir de 31, dizaine + y + unité : treinta y uno. Devant un nom masculin, uno devient un : veintiún euros.'),('Prix et quantité','¿Cuánto cuesta el pan? pour un objet singulier ; ¿Cuánto cuestan los tomates? au pluriel. Cuánto s’accorde devant un nom : ¿Cuántas manzanas quieres?')],
'a1-ext-03':[('Écrire une date','El lunes 5 de abril. Les jours et les mois prennent une minuscule. Pour le premier du mois, primero ou uno selon les régions ; pour les autres, nombres cardinaux. Hoy es lunes ; estamos a cinco de abril.'),('Repères','Ayer = hier ; hoy = aujourd’hui ; mañana = demain. El lunes peut désigner un lundi précis ; los lunes une habitude.')],
'a1-ext-04':[('Lire l’heure','Es la una, son las dos. Pour les minutes : son las tres y diez ; son las cuatro menos cuarto. Pour un rendez-vous, a la una ou a las dos. De nueve a diez exprime une plage horaire.')],
'a1-ext-18':[('Routine et ordre des actions','Les verbes pronominaux prennent me, te, se, nos, os, se : me despierto, me ducho, me acuesto. Primero, después, luego et por último organisent une suite. Cada día et normalmente introduisent une habitude.')],
'a2-ext-03':[('Décrire et raconter','Cuando era niño, jugaba en el parque décrit une période habituelle. Un día encontré un perro introduce un événement ponctuel. Mientras leía, llegó Ana : l’imparfait construit le cadre, le passé simple fait avancer le récit.')],
'b1-ext-03':[('Hypothèses','Si tengo tiempo, iré : condition possible. Si tuviera tiempo, iría : situation hypothétique. Si hubiera tenido tiempo, habría ido : situation passée non réalisée. Ne pas mettre le conditionnel directement après si dans ces constructions.')],
'b2-ext-16':[('Argumenter par écrit','Présenter la thèse, justifier avec un argument et un exemple, introduire une concession, puis conclure. Aunque peut introduire un fait admis à l’indicatif ou une éventualité au subjonctif. Sin embargo oppose deux idées ; por consiguiente indique une conséquence.')],
'c1-ext-06':[('Synthèse et attribution','Distinguer ce que la source affirme de ce que tu déduis. Según el autor attribue une idée ; de ello se desprende que marque une inférence. Éviter de transformer une hypothèse en certitude. Comparer les sources par thème et non par ordre de lecture.')],
'c2-ext-08':[('Traduction et registre','Traduire le sens dans son contexte, non chaque mot isolément. Préserver le registre, les présupposés et l’effet pragmatique. Actual signifie actuel, non réel ; eventualmente peut signifier éventuellement selon le contexte. Comparer deux formulations et justifier le choix.')]
}
def workshop(st,l,stage):
 if stage in (0,1):
  for title,body in DETAIL.get(l['id'],[]):
   st.markdown('**'+title+'**');st.write(body)
 if stage in (1,2):
  st.markdown('**Atelier : observer, comprendre, réutiliser**')
  for es,fr in l['exemples']+l['expressions'][:4]:
   with st.expander(fr):
    st.write(es);st.caption('Repère les mots connus, le verbe et les accords éventuels. Change ensuite une information et compare avec le modèle.')
 if stage==3:
  st.markdown('**Auto-vérification avant le contrôle**')
  for title,body in l['grammaire']:
   with st.expander('Explique sans regarder : '+title):st.write(body)
