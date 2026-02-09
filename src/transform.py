import pandas as pd
import numpy as np

def transform_players(df):
    """Nettoie les profils des joueurs[cite: 113]."""
    df = df.drop_duplicates(subset=['player_id']) # Problème 1 [cite: 34]
    df['username'] = df['username'].astype(str).str.strip() # Problème 4 [cite: 37]
    
    # Problème 3 : Formats de dates variés [cite: 36]
    df['registration_date'] = pd.to_datetime(df['registration_date'], errors='coerce')
    
    # Problème 2 : Emails sans @ [cite: 35]
    df.loc[~df['email'].astype(str).str.contains('@', na=False), 'email'] = None
    
    return df

def transform_scores(df, valid_player_ids):
    """Nettoie les scores et sessions[cite: 118]."""
    df = df.drop_duplicates(subset=['score_id']) # Problème 1 [cite: 34]
    
    # Problème 3 & 5 : Conversion numérique et scores négatifs [cite: 38]
    df['score'] = pd.to_numeric(df['score'], errors='coerce')
    df = df[df['score'] > 0] 
    
    df['played_at'] = pd.to_datetime(df['played_at'], errors='coerce')
    
    # Problème 7 : Références orphelines [cite: 40, 122]
    df = df[df['player_id'].isin(valid_player_ids)]
    
    return df