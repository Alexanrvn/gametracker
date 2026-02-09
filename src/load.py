import pandas as pd
import numpy as np

def load_players(df, conn):
    """Charge les joueurs avec ON DUPLICATE KEY UPDATE[cite: 127]."""
    # Conversion cruciale des NaN/NaT en None pour MySQL 
    df = df.replace({np.nan: None, pd.NaT: None})
    
    cursor = conn.cursor()
    query = """
        INSERT INTO players (player_id, username, email, registration_date, country, level)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE 
        username=VALUES(username), email=VALUES(email), level=VALUES(level)
    """
    for _, row in df.iterrows():
        # On s'assure que chaque valeur est transformée en type Python natif ou None
        cursor.execute(query, [None if pd.isna(x) else x for x in row])
    print(f"✅ Chargement terminé : {len(df)} joueurs traités.")

def load_scores(df, conn):
    """Charge les scores avec ON DUPLICATE KEY UPDATE[cite: 127]."""
    df = df.replace({np.nan: None, pd.NaT: None})
    
    cursor = conn.cursor()
    query = """
        INSERT INTO scores (score_id, player_id, game, score, duration_minutes, played_at, platform)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE 
        score=VALUES(score), platform=VALUES(platform)
    """
    for _, row in df.iterrows():
        cursor.execute(query, [None if pd.isna(x) else x for x in row])
    print(f"✅ Chargement terminé : {len(df)} scores traités.")