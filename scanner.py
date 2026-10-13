import os
import hasher
import database
from logger import audit_logger

def check_integrity(target_folder):
    baseline_records = database.get_all_records()
    found_paths = set()

    modified_files =  []
    new_files = []
    deleted_files = []
