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



def save_file_record(file_path, file_hash, file_size, last_modified):
        #save and update a file baseline record
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
        INSERT OR REPLACE INTO baseline (file_path, file_hash, file_size, last_modified)
        VALUES (?, ?, ?, ?)
    """, (file_path, file_hash, file_size, last_modified))

        connection.commit()
        connection.close()


def get_all_records():
     # Load all baseline records into a dictionary
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT file_path, file_hash, file_size, last_modified FROM baseline")
    rows = cursor.fetchall()
    connection.close()

    records = {}
    for row in rows:
        records[row[0]] = {
            "file_hash": row[1],
            "file_size": row[2],
            "last_modified": row[3]
        }

    return records

def delete_file_record(file_path):
    # Remove a file record from baseline database
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM baseline WHERE file_path = ?", (file_path,))

    connection.commit()
    connection.close()