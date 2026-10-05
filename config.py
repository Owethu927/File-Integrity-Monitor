import os

# we are reading the files in 1 MB chunks to save memory

CHUNK_SIZE = 1024 * 1024

# Getting the current project folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "fim_baseline.db")
LOG_PATH = os.path.join(BASE_DIR, "fim_audit.log")