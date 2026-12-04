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

## V11.5 — cumulatif
- Même table, mêmes secrets, aucun changement de schéma ni remise à zéro.
- Classes internes CP–Terminale : deux repères par niveau CECRL, sans prétendre reproduire le programme scolaire officiel. Prévisions calculées sur cinq séances par chapitre, hors jours fermés et congés ; pas de date au-delà du calendrier connu. À partir du 3 décembre 2026, sans absence ni échec, le passage CP–CE1 est estimé au 29 avril 2027.
- 8 537 questions au chargement complet, dont 1 335 reconstitutions de phrases générées depuis le catalogue. Le contenu n'est pas intégralement vérifié à la main. Les réponses aux reconstitutions doivent correspondre à la phrase modèle sans ponctuation.
- Objectifs de séance, rappels actifs et fiches de rappel dans tous les chapitres ; les cours théoriques existants ne sont pas tous approfondis individuellement.
- Calendrier mensuel visuel, illustrations SVG plus détaillées, version affichée. Illustration de classe d'origine conservée. Pas de nouvelles images photoréalistes.
- Les devoirs et séances ne peuvent être rendus avec des réponses vides. Les révisions gardent la même sélection pendant la session du navigateur.
- 11 tests unitaires locaux (`python -m unittest -v`), syntaxe vérifiée. Pas de test en navigateur ni avec Supabase réel. Remplacer tous les fichiers applicatifs du ZIP, notamment progress.py, scenes.py et enrich.py. Le calendrier 2026–2027 reste la seule année prise en charge.

## V11.6 — consolidation pédagogique
- Examens internes A1 à C2 de 100 questions, couverture de tous les chapitres du niveau, seuil 95 %, accessibles seulement les jours de classe. Les anciennes validations ne sont pas effacées ; un examen est demandé à la prochaine frontière de niveau.
- Révisions espacées avec échéances 1, 3, 7, 14, 30, 60, 90 jours, retour à un jour après erreur. Jusqu'à 7 questions par jour, priorité aux erreurs échues. Les anciennes cartes sont initialisées au fil des réponses, pas rétroactivement.
- Ateliers actifs sur les 156 chapitres et compléments rédigés sur 11 chapitres. Les autres cours ne sont pas encore des manuels exhaustifs. Les examens utilisent la banque existante et ne constituent pas une certification CECRL.
- Même table Supabase ; nouveaux champs JSON facultatifs. Pas de migration SQL. Calendrier 2026–2027 inchangé. Illustrations vectorielles V11.5 conservées.
- Tests locaux : `python -m unittest -v`. Le déploiement Streamlit et la connexion réelle Supabase ne sont pas testés ici.

## V11.7 — calendrier et prévisions
Calendrier officiel zone C 2027–2028 ajouté (arrêté du 21 juillet 2026 : https://www.legifrance.gouv.fr/jorf/id/JORFARTI000054457299 ; dates : https://www.service-public.gouv.fr/particuliers/actualites/A18008?lang=fr). Rentrée le 2 septembre 2027 ; dernier jour de classe le 4 juillet 2028. Au-delà, la classe reste fermée jusqu'à actualisation manuelle du calendrier. Les prévisions uniquement utilisent un modèle approximatif de vacances et affichent un mois provisoire. Le nombre de journées inclut une journée par examen interne restant et suppose la réussite du premier coup. Même table Supabase et mêmes identifiants. Aucun changement de contenu pédagogique. Installer tous les fichiers du ZIP. Tests locaux uniquement.

## V11.8 — Objectif quotidien de 90 minutes

- Trois créneaux indicatifs de 30 minutes : 08–12h, 12–18h, 18–22h (Paris), les jours de classe.
- Démarrer / mettre en pause le compteur volontaire. Enregistrement dans le payload Supabase existant toutes les 15 secondes ; pas de migration SQL. Une interruption de plus de 25 secondes, un changement de page/créneau ou une séance de 30 minutes arrête le compteur. Le compteur ne mesure pas l'attention et peut comptabiliser du temps d'onglet ouvert ; mettre en pause en cas d'absence. Une fermeture peut perdre les dernières secondes non sauvegardées. Une seule session de travail recommandée à la fois.
- Carnet : historique des 30 derniers jours enregistrés. Ateliers facultatifs après validation du cours quotidien, sans accélérer le programme.
- Les dates prévisionnelles et le nombre de séances obligatoires restent ceux de V11.7 : les 90 minutes constituent un objectif de travail, pas une accélération automatique. Contenu pédagogique principal inchangé.
- Tests unitaires locaux : calendrier, prévisions, progression, révisions et compteur. Connexion réelle et rendu Streamlit Cloud non vérifiés.


V11.9 — Correctif du carnet : remplacement de l’expression conditionnelle Streamlit par un bloc if/else explicite pour empêcher l’affichage de DeltaGenerator. Aucun changement de stockage ni de contenu pédagogique.

## V11.10 — Calendrier et navigation
- Calendrier centré sur le mois en cours à l'ouverture, jour actuel mis en évidence en violet (heure Europe/Paris), bouton Aujourd’hui pour revenir au mois courant. Le jour férié, les vacances et les congés restent visibles ; le calendrier n'est pas modifié.
- Tableau de bord complet (temps d'étude, classe, niveau, étoiles, notes, prévisions) uniquement dans Mon école. Les onglets Révisions et Devoirs conservent uniquement la commande de démarrage/pause du compteur pendant les créneaux autorisés ; Carnet conserve son historique, Calendrier ne comporte plus le tableau de bord.
- Même stockage Supabase, aucune migration, aucun changement pédagogique. Tests unitaires locaux, pas de test du navigateur ni de la connexion Supabase réelle.

## V11.11 — Temps estimé par activité
Suppression du chronomètre manuel et du bloc objectif 90 minutes. Le carnet comptabilise automatiquement les questions rendues (cours, ateliers, révisions même les jours de repos, devoirs, examens), à raison de 30 secondes par QCM et 60 secondes par réponse écrite. Estimation, pas mesure réelle ; lecture non comptée. Les brouillons et corrections différées ne sont pas comptés une seconde fois. L'ancien historique du compteur reste distinct, sans reconstruction rétroactive. Même table Supabase et progression, aucun SQL à exécuter. Prévisions inchangées.

## V11.12 — Révisions interactives

L’onglet Révisions propose quatre activités : révisions cumulatives quotidiennes (jusqu’à 7 questions dues ou nouvelles), cartes mémoire à retourner (jusqu’à 10), mes erreurs (jusqu’à 7) et entraînement libre (jusqu’à 10). Les trois derniers modes peuvent être renouvelés. Toutes les activités se limitent aux chapitres commencés et restent accessibles durant les fermetures scolaires. Les cartes utilisent les questions existantes, sans nouvelle banque indépendante ; l’auto-évaluation est sauvegardée après chaque carte. La durée estimée est de 30 secondes par carte évaluée. Les séries et résultats utilisent le même payload Supabase, sans migration SQL. Aucun changement de progression ni de calendrier. Les tests unitaires ne remplacent pas un test Streamlit Cloud.
