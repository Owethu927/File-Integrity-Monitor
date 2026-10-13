import os
import hasher
import database
from logger import audit_logger

def create_baseline(target_foldder):
    database.initialize_database(
        files_added = 0
    )

def check_integrity(target_folder):
    baseline_records = database.get_all_records()
    found_paths = set()

    modified_files =  []
    new_files = []
    deleted_files = []

    target_absolute_path = os.path.abspath(target_folder)

    #scan the current files on the disk
    
