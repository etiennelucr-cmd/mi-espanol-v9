"""Exercices de rappel actif à partir des expressions du catalogue."""
import re,random
from school import LESSONS,BANK,question,norm
for l in LESSONS:
 lid=l['id']; seen={norm(q['prompt']) for q in BANK[lid]}
 for i,(es,fr) in enumerate(l['expressions']):
  words=re.findall(r"[\wáéíóúüñ]+",es)
  if len(words)<4 or len(set(words))<3:continue
  # Reconstitution : conserver accents, ignorer ponctuation pour cette activité.
  shuffled=words[:];random.Random(lid+str(i)).shuffle(shuffled)
  if shuffled==words:shuffled=shuffled[1:]+shuffled[:1]
  prompt='Remets les mots en ordre (sans ponctuation) : '+' · '.join(shuffled)+' — '+fr
  if norm(prompt) in seen:continue
  q=question(prompt,[' '.join(words)],'Phrase modèle : '+es+' — '+fr)
  q.update(id=f'{lid}-ordre-{i}',lesson=lid);BANK[lid].append(q);seen.add(norm(prompt))
