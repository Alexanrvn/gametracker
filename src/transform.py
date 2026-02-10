import pandas as pd
import numpy as np

def transform_players(df):
    """Nettoie les profils des joueurs."""
    # 1. Espaces (avant les doublons !)
    df['username'] = df['username'].astype(str).str.strip()
    
    # 2. Doublons (ShadowBlade et NightWolf disparaissent ici)
    df = df.drop_duplicates(subset=['username', 'email'], keep='first')
    
    # 3. Dates
    df['registration_date'] = pd.to_datetime(df['registration_date'], errors='coerce')
    
    # 4. Emails
    df.loc[~df['email'].astype(str).str.contains('@', na=False), 'email'] = None
    
    # S'assurer que player_id est un entier pour le filtrage
    df['player_id'] = pd.to_numeric(df['player_id'], errors='coerce')
    
    return df

def transform_scores(df, valid_player_ids):
    """Nettoie les scores et sessions."""
    # 1. Doublons d'ID score
    df = df.drop_duplicates(subset=['score_id'])
    
    # 2. Conversion de la DATE (CORRIGE TON ERREUR 'date_invalide')
    # errors='coerce' transforme 'date_invalide' en NaT (équivalent de NULL)
    df['played_at'] = pd.to_datetime(df['played_at'], errors='coerce')
    
    # 3. Nettoyage des SCORES (Supprime les négatifs et NaN)
    df['score'] = pd.to_numeric(df['score'], errors='coerce')
    df = df[df['score'] > 0] 
    
    # 4. Filtrage des ORPHELINS (Garantit les 34 scores)
    # On convertit les IDs en nombres pour que la comparaison fonctionne
    df['player_id'] = pd.to_numeric(df['player_id'], errors='coerce')
    df = df[df['player_id'].isin(valid_player_ids)]
    
    return df