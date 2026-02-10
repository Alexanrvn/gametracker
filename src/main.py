from src.extract import extract
from src.transform import transform_players, transform_scores
from src.load import load_players, load_scores
from src.database import database_connection
from src.report import generate_report
from src.config import Config

def main():
    print("--- Démarrage du Pipeline GameTracker ---")
    
    # 1. Extraction [cite: 110]
    df_players_raw = extract(Config.RAW_PLAYERS_PATH)
    df_scores_raw = extract(Config.RAW_SCORES_PATH)
    

    
    # 2. Transformation [cite: 112]
    print("Nettoyage des données...")
    df_players_clean = transform_players(df_players_raw)
    valid_ids = df_players_clean['player_id'].tolist()
    df_scores_clean = transform_scores(df_scores_raw, valid_ids)
    
    # 3. Chargement avec validation (Commit) automatique [cite: 99, 126]
    print("Chargement en base de données...")
    with database_connection() as conn:
        load_players(df_players_clean, conn)
        load_scores(df_scores_clean, conn)
    # Les données sont validées ici à la sortie du bloc "with"
        
    # 4. Rapport [cite: 137]
    generate_report()
    
    print("--- Pipeline terminé avec succès ---")

if __name__ == "__main__":
    main()