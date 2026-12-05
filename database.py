import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fitness.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_tables():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS profiles (
            user_id INTEGER PRIMARY KEY,
            name    TEXT NOT NULL,
            age     INTEGER NOT NULL,
            gender  TEXT NOT NULL,
            height  REAL NOT NULL,
            weight  REAL NOT NULL,
            goal    TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()