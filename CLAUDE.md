# Projet : analyse Online Retail II

## Contexte
Mini projet noté individuel, module « Python pour l'analyse de données » (HETIC).
Dataset : Online Retail II (Kaggle, source d'origine UCI), licence CC BY 4.0.
Transactions d'un e-commerce UK (cadeaux, beaucoup de grossistes), 01/12/2009 → 09/12/2011.
1 067 371 lignes, 8 colonnes : Invoice, StockCode, Description, Quantity, InvoiceDate, Price, Customer ID, Country.

## Données
- Fichier : data/raw/online_retail_II.csv (CSV, 95 Mo)
- NON versionné (> 50 Mo) : data/raw/ est dans le .gitignore, le lien et la marche à suivre sont dans le README
- data/raw n'est jamais modifié, tout passe par le code ; les fichiers nettoyés vont dans data/processed

## Défauts connus
- Customer ID : 243 007 manquants, lu en float (13085.0) → typer en str au chargement
- Description : 4 382 manquants
- 34 335 lignes dupliquées
- 19 494 annulations (Invoice commençant par "C"), quantités négatives
- Prix à 0 ou négatifs, codes produits techniques (POST, M, DOT…) à vérifier
- InvoiceDate lue en texte → parse_dates au chargement

## Questions métier
1. Comment le CA évolue-t-il dans le temps ? Y a-t-il une saisonnalité ? (resample mensuel, 2010 vs 2011)
2. Quels pays rapportent le plus hors UK ? Le CA vient-il de l'Europe ou du reste du monde ? (jointure avec une table pays → zone)
3. Quels produits génèrent le plus de CA ? Sont-ce les mêmes que les plus vendus en quantité ?
4. Quelle part des ventes est perdue à cause des annulations ? Quels pays et mois en ont le plus ?

## Structure
data/raw, data/processed, notebooks/ numérotés (01_exploration, 02_nettoyage, 03_analyse), src/ (fonctions réutilisées), figures/, requirements.txt (versions figées avec pip freeze), .gitignore, README.md.

## Contenu attendu de l'analyse
Questions en tête → chargement typé + inspection → nettoyage (journal) → exploration → agrégations (groupby, pivot_table/crosstab) → jointure → analyse temporelle → conclusions (une réponse par question + limites).

## Règles (barème)
- Les notebooks passent Restart + Run All sans erreur (sinon note plafonnée à 10/20)
- Nettoyage : chaque choix justifié ET chiffré (lignes touchées) dans une cellule Markdown (quoi / pourquoi / nb lignes)
- Chemins relatifs uniquement
- Noms de variables explicites en français, pas de df2 ; fonctions dans src/ si réutilisées
- Au moins 5 visualisations : type adapté à la variable, titre qui répond à la question, axes nommés avec unités, étiquettes en français, conclusion sous le graphique, image enregistrée dans figures/
- Jointure : compter les lignes avant/après (assert)
- Markdown qui explique le pourquoi, pas le comment
- README : question, source (lien Kaggle + UCI, licence), installation et ordre d'exécution, résultats avec 2-3 figures, limites

## Comment travailler avec moi
- Tu écris le code, mais UNE étape à la fois (une étape = une tâche logique)
- Avant chaque étape : explique en 2-3 lignes ce que tu vas faire et attends mon accord
- Après chaque étape : explique ce que fait le code pour que je puisse le défendre à l'oral
- Ne jamais enchaîner plusieurs étapes sans validation
- Réponses courtes, en français

## Git
- Un commit par étape validée, jamais plusieurs étapes dans un même commit
- Ne fais PAS de commit ni de push toi-même : propose les commandes et le message, je les lance
- Messages en français qui disent ce qui a été fait (ex. "Nettoyage : suppression des lignes sans Customer ID"), jamais "update"
- Avant de proposer un commit de notebook : vérifier qu'il passe Restart + Run All
- Push à la fin de chaque séance (le prof consulte l'historique)
- Ne jamais committer de fichier de données > 50 Mo