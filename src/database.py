import time
import mysql.connector
from mysql.connector import Error
from contextlib import contextmanager
from src.config import Config

def get_connection():
    """Crée une connexion à la BDD en désactivant le SSL."""
    return mysql.connector.connect(
        host=Config.DB_HOST,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        database=Config.DB_NAME,
        ssl_disabled=True  # Option cruciale pour correspondre au --skip-ssl
    )

def get_connection_with_retry(max_retries=5, delay=2):
    """Tente de se connecter plusieurs fois en cas d'échec."""
    for attempt in range(max_retries):
        try:
            conn = get_connection()
            if conn.is_connected():
                return conn
        except Error as e:
            print(f"Tentative {attempt+1}/{max_retries} échouée: {e}")
            time.sleep(delay)
    raise Exception("Impossible de se connecter à la base de données après plusieurs tentatives.")

@contextmanager
def database_connection():
    """Context manager pour gérer l'ouverture/fermeture et les transactions."""
    conn = get_connection_with_retry()
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()


        