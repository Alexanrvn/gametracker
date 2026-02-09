import os

class Config:
    DB_HOST = os.getenv("DB_HOST", "etl_mysql")
    DB_USER = "etl_user"  
    DB_PASSWORD = "etl_pass"
    DB_NAME = "etl_db"
    REPORT_OUTPUT_PATH = "/app/output/rapport.txt"
    
    # Chemins des fichiers
    RAW_PLAYERS_PATH = "/app/data/raw/Players.csv"
    RAW_SCORES_PATH = "/app/data/raw/Scores.csv"
    REPORT_OUTPUT_PATH = "/app/output/rapport.txt"

    DB_HOST = os.getenv("DB_HOST", "etl_mysql")


