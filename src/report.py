from src.database import database_connection
from src.config import Config
from datetime import datetime

def generate_report():
    print("Génération du rapport de synthèse...")
    with database_connection() as conn:
        cursor = conn.cursor()
        
        # 1. Statistiques générales
        cursor.execute("SELECT COUNT(*) FROM players")
        nb_p = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM scores")
        nb_s = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(DISTINCT game) FROM scores")
        nb_g = cursor.fetchone()[0]

        # 2. Top 5 des meilleurs scores
        cursor.execute("""
            SELECT p.username, s.game, s.score FROM scores s 
            JOIN players p ON s.player_id = p.player_id 
            ORDER BY s.score DESC LIMIT 5
        """)
        top5 = cursor.fetchall()

        # 3. Score moyen par jeu
        cursor.execute("SELECT game, AVG(score) FROM scores GROUP BY game")
        avg_scores = cursor.fetchall()

        # 4. Répartition par pays
        cursor.execute("SELECT country, COUNT(*) FROM players GROUP BY country ORDER BY COUNT(*) DESC")
        countries = cursor.fetchall()

        # 5. Sessions par plateforme (AJOUT)
        cursor.execute("SELECT platform, COUNT(*) FROM scores GROUP BY platform ORDER BY COUNT(*) DESC")
        platforms = cursor.fetchall()

    # Écriture du rapport
    with open(Config.REPORT_OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write("=======\nGAMETRACKER\n====\n")
        f.write(f"Rapport de synthèse généré le {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        f.write(f"Statistiques générales\n")
        f.write(f"Nombre de joueurs : {nb_p}\nNombre de scores : {nb_s}\nNombre de jeux : {nb_g}\n\n")
        
        f.write("Top 5 des meilleurs scores\n")
        for i, (user, game, score) in enumerate(top5, 1):
            f.write(f"{i}. {user} | {game} | {score}\n")
            
        f.write("\nScore moyen par jeu\n")
        for game, avg in avg_scores:
            f.write(f"{game} : {avg:.1f}\n")

        f.write("\nJoueurs par pays\n")
        for country, count in countries:
            f.write(f"{country} : {count}\n")
            
        f.write("\nSessions par plateforme\n") # AJOUT
        for plat, count in platforms:
            f.write(f"{plat} : {count}\n")
            
    print(f"📊 Rapport généré avec succès dans {Config.REPORT_OUTPUT_PATH}")