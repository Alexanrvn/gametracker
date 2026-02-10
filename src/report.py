from src.database import database_connection
from src.config import Config
from datetime import datetime

def generate_report():
    print("Génération du rapport de synthèse enrichi...")
    with database_connection() as conn:
        cursor = conn.cursor()
        
        # 1. Statistiques générales
        cursor.execute("SELECT COUNT(*) FROM players")
        nb_p = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM scores")
        nb_s = cursor.fetchone()[0]
        
        # NOUVEAU : Temps de jeu total et Niveau moyen
        cursor.execute("SELECT SUM(duration_minutes) FROM scores")
        total_time = cursor.fetchone()[0] or 0
        cursor.execute("SELECT AVG(level) FROM players")
        avg_level = cursor.fetchone()[0] or 0

        # 2. Top 5 des meilleurs scores
        cursor.execute("""
            SELECT p.username, s.game, s.score FROM scores s 
            JOIN players p ON s.player_id = p.player_id 
            ORDER BY s.score DESC LIMIT 5
        """)
        top5 = cursor.fetchall()

        # 3. NOUVEAU : Analyse détaillée par jeu (Score moyen et Durée moyenne)
        cursor.execute("""
            SELECT game, AVG(score), AVG(duration_minutes), COUNT(*) 
            FROM scores GROUP BY game ORDER BY COUNT(*) DESC
        """)
        game_stats = cursor.fetchall()

        # 4. Répartition par pays
        cursor.execute("SELECT country, COUNT(*) FROM players GROUP BY country ORDER BY COUNT(*) DESC")
        countries = cursor.fetchall()

        # 5. Sessions par plateforme
        cursor.execute("SELECT platform, COUNT(*) FROM scores GROUP BY platform ORDER BY COUNT(*) DESC")
        platforms = cursor.fetchall()

    # Écriture du rapport
    with open(Config.REPORT_OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write("==========================================\n")
        f.write("         GAMETRACKER - DASHBOARD          \n")
        f.write("==========================================\n")
        f.write(f"Rapport généré le : {datetime.now().strftime('%d/%m/%Y à %H:%M:%S')}\n\n")
        
        f.write("--- INDICATEURS CLÉS ---\n")
        f.write(f"• Communauté : {nb_p} joueurs enregistrés\n")
        f.write(f"• Niveau moyen des joueurs : {avg_level:.1f}\n")
        f.write(f"• Activité : {nb_s} sessions de jeu\n")
        f.write(f"• Temps de jeu total : {total_time} minutes ({round(total_time/60, 1)} heures)\n\n")
        
        f.write("--- TOP 5 PERFORMANCES ---\n")
        for i, (user, game, score) in enumerate(top5, 1):
            f.write(f"{i}. {user.ljust(15)} | {game.ljust(15)} | Score: {score}\n")
            
        f.write("\n--- ANALYSE PAR JEU ---\n")
        f.write(f"{'Jeu'.ljust(15)} | {'Sessions'.ljust(8)} | {'Score Moy.'.ljust(10)} | {'Durée Moy.'}\n")
        f.write("-" * 55 + "\n")
        for game, avg_s, avg_d, count in game_stats:
            f.write(f"{game.ljust(15)} | {str(count).ljust(8)} | {str(round(avg_s,1)).ljust(10)} | {round(avg_d,1)} min\n")

        f.write("\n--- RÉPARTITION GÉOGRAPHIQUE ---\n")
        for country, count in countries:
            f.write(f"• {country.ljust(12)} : {count} joueurs\n")
            
        f.write("\n--- UTILISATION DES PLATEFORMES ---\n")
        for plat, count in platforms:
            f.write(f"• {plat.ljust(12)} : {count} sessions\n")
            
        f.write("\n==========================================\n")
            
    print(f"📊 Rapport enrichi généré : {Config.REPORT_OUTPUT_PATH}")