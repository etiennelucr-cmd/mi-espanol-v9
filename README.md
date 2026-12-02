# Mi Español V11 — correctif scolaire (prototype)
Application personnelle Streamlit, sans IA ni oral. Nouveau stockage indépendant : aucun effacement des tables historiques. Le JSON V6.6 original reste hors de l'application.

## Installation
1. Créer une branche GitHub de test et remplacer son contenu applicatif par ces fichiers (supprimer notamment l'ancien dossier pages/ pour éviter un accès parallèle aux anciennes pages).
2. Exécuter schema.sql dans SQL Editor de Supabase avec le propriétaire de la base.
3. Conserver les secrets Streamlit existants : APP_PASSWORD et section [postgres] avec host, port, dbname, user, password. Le rôle doit avoir accès à la table V11. Ne pas publier les secrets.
4. Déployer app.py sur Streamlit. Le premier accès crée une progression vierge. Ne pas importer le JSON historique.
5. Tester une réponse, fermer, rouvrir et vérifier la reprise. Un seul profil personnel est prévu.

## Fonctionnement
Paris, 08–18 classe, 18–22 devoirs, révisions libres. Calendrier officiel zone C 2026–2027 : https://www.service-public.gouv.fr/particuliers/actualites/A18563 ; hors période prise en charge, les cours restent fermés jusqu'à mise à jour du calendrier. Les corrections sont calculées et publiées lors de la première consultation à partir de 08h du prochain jour de classe (pas de tâche nocturne externe). Les réponses sont enregistrées lors de leur validation ou changement de champ, pas chaque frappe. Une coupure avant confirmation peut perdre la réponse. Les devoirs doivent être rendus avant 22h.

## Limites
Le ZIP fourni ne correspond pas exactement à l'interface de la capture. Cette version est une nouvelle interface compacte fondée sur son catalogue de 156 leçons. Les questions sont dérivées automatiquement des traductions et règles existantes : ce n'est pas une banque entièrement rédigée et vérifiée à la main. Le correcteur est déterministe et n'accepte pas toutes les traductions libres. Les leçons originales restent souvent courtes, enrichies par quatre fiches de temps et tableaux ; les autres temps, programme scolaire CP–Terminale distinct, prévisions de passage, révisions espacées complètes et examens de niveau ne sont pas encore implémentés. Le calendrier devra être actualisé après 2026–2027. Tests unitaires locaux seulement ; pas de test réel Supabase ni navigateur.

## Correctif V11.2
Remplacer les fichiers de la V11 par ceux du ZIP, y compris classroom.png, weather.py et pedagogy_plus.py. Aucun changement SQL ni remise à zéro nécessaire : la même ligne `personal` dans `public.mi_espanol_v11_state` est utilisée. Conserver les secrets existants. Reboot app après publication.
Horloge Europe/Paris actualisée toutes les 30 secondes tant que la page reste ouverte. Météo Paris via Open-Meteo, cache 15 minutes, sans clé API ; indisponibilité non bloquante. Les conditions sont des données de modèle météo, pas une mesure de station. Connexion HTTP sortante nécessaire.
Premier chapitre A1 enrichi en cinq séances et fiche du passé simple étoffée, exercices supplémentaires associés. Les autres chapitres restent à enrichir. La banque demeure majoritairement issue de la génération à partir du catalogue. Illustration de classe extraite de la capture fournie, autres états en SVG. Tests unitaires locaux uniquement, déploiement Streamlit et météo distante non vérifiés.

## V11.3 — cumulatif
Même table Supabase et mêmes identifiants de chapitres. Ajouter conjugation.py avec app.py et les autres fichiers. 20 modules de conjugaison intégrés aux chapitres existants, exercices ciblés et tableaux. Les leçons anciennes restent présentes. Les modules sont des compléments, pas un manuel exhaustif ; les questions sont en partie générées. Les chapitres déjà dépassés ne sont pas automatiquement réouverts. Les dates scolaires restent limitées à 2026–2027. Tests locaux uniquement, pas de test Supabase réel.

## V11.4 — Horloge et comptes à rebours
- Horloge Paris et échéances actualisées chaque seconde lorsque la page est active.
- Fermeture à 18 h, fin des devoirs à 22 h et prochaine ouverture à 8 h selon le calendrier et les congés.
- Bandeau météo et horloge placé sous le titre pour éviter le masquage par la barre Streamlit.
- Même table Supabase et mêmes identifiants de chapitres. Aucun changement de schéma.
- 7 tests locaux : `python -m unittest -v`. Pas de validation sur Streamlit Cloud.
- Illustrations existantes conservées ; les cours, parcours CP–Terminale et prévisions ne sont pas enrichis dans ce correctif.
