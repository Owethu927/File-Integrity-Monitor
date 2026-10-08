import sqlite3
import os
import config

def get_connection():
    #connecting to SQLite database file
    return sqlite3.connect(config.DB_PATH)