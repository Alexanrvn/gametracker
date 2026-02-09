#!/bin/bash
# Arrêter immédiatement si une commande échoue
set -e

echo "🚀 Démarrage du pipeline complet..."

# 1. Attente de la base
bash ./scripts/wait-for-db.sh

# 2. Initialisation des tables
echo "🏗️ Initialisation des tables SQL..."
mysql -h"$DB_HOST" -u"$DB_USER" -p"$DB_PASSWORD" "$DB_NAME" --skip-ssl < ./scripts/init-db.sql

# 3. Exécution du pipeline ETL Python
echo "🐍 Exécution de l'ETL..."
# On utilise -u pour voir les logs en temps réel et on définit le PYTHONPATH
export PYTHONPATH=$PYTHONPATH:.
python3 -u src/main.py

echo "✅ Pipeline terminé avec succès."