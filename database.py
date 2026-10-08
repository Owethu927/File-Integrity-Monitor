import sqlite3
import os
import config

def get_connection():
    #connecting to SQLite database file
    return sqlite3.connect(config.DB_PATH)

def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS baseline (
            file_path TEXT PRIMARY KEY,
            file_hash TEXT NOT NULL,
            file_size INTEGER NOT NULL,
            last_modified REAL NOT NULL
        )
    """)

    connection.commit()
    connection.close()