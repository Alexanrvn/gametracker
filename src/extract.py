import pandas as pd
import os

def extract(filepath):
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Fichier introuvable : {filepath}")
    df = pd.read_csv(filepath)
    print(f"Extraction : {len(df)} lignes lues depuis {filepath}")
    return df