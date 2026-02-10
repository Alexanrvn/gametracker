import pandas as pd
import numpy as np

def transform_players(df):
    """Nettoie les profils des joueurs et supprime les doublons réels."""
    
    # ÉTAPE A : Nettoyer les espaces PARASITES d'abord (Problème n°4)
    # On le fait avant les doublons pour que " NightWolf " devienne "NightWolf"
    df['username'] = df['username'].astype(str).str.strip()
    
    # ÉTAPE B : Supprimer les DOUBLONS (Problème n°1)
    # Note : On utilise 'username' et 'email' car dans ton fichier, 
    # les doublons ont des player_id différents (ex: ID 4 et ID 15)
    df = df.drop_duplicates(subset=['username', 'email'], keep='first')
    
    # ÉTAPE C : Gérer les DATES (Problème n°3)
    df['registration_date'] = pd.to_datetime(df['registration_date'], errors='coerce')
    
    # ÉTAPE D : Gérer les EMAILS invalides (Problème n°2)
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