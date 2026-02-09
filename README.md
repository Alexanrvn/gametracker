# GameTracker - Pipeline ETL

## Description
Projet d'automatisation de traitement de données de jeux vidéo (BUT Science des Données). 
Nettoyage de données brutes, chargement dans MySQL et génération de rapport.

## Prérequis
* Docker & Docker Compose
* Fichiers `Players.csv` et `Scores.csv` dans `data/raw/`

## Lancement
1. `docker compose up -d --build`
2. `docker compose exec app bash ./scripts/run_pipeline.sh`

## Qualité des données traitée
Le pipeline corrige les 7 problèmes suivants :
* Doublons (player_id, score_id)
* Emails invalides (sans @)
* Dates incohérentes (conversion datetime)
* Espaces parasites (strip username)
* Scores négatifs (suppression)
* Valeurs manquantes (NaN/NaT vers None)
* Références orphelines (filtrage des player_id inexistants)