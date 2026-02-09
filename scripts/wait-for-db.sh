#!/bin/bash
echo "⏳ Attente de la base de données..."

for i in {1..30}; do
    # Ajout de --skip-ssl ici
    if mysql -h"$DB_HOST" -u"$DB_USER" -p"$DB_PASSWORD" --skip-ssl -e "SELECT 1;" > /dev/null 2>&1; then
        echo "✅ MySQL est prêt !"
        exit 0
    fi
    echo "Retenue ($i/30)..."
    sleep 2
done
exit 1