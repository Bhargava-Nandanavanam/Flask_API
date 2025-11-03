import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

def get_connection():
    """Establish and return a new MySQL connection."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print("Error connecting to database:", e)
        return None