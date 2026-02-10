Write-Host "🚀 Démarrage global du projet GameTracker..." -ForegroundColor Cyan
docker compose up -d --build
Write-Host "⚙️ Lancement du pipeline ETL..." -ForegroundColor Yellow
docker compose exec app bash ./scripts/run_pipeline.sh
Write-Host "✅ Terminé ! Le rapport est disponible dans le dossier output/." -ForegroundColor Green