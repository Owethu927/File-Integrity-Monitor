import os
import hasher
import database
from logger import audit_logger

def create_baseline(target_foldder):
    database.initialize_database()
    files_added = 0

    # Walk through directory tree
    for current_folder, subdirectories, file_names in os.walk(target_folder):
        for file_name in file_names:
            full_file_path = os.path.abspath(os.path.join(current_folder, file_name))


            try:
                # Calculate file hash and get metadata
                file_hash = hasher.compute_sha256(full_file_path)
                file_size = os.path.getsize(full_file_path)
                last_modified = os.path.getmtime(full_file_path)

                # Save record into database
                database.save_file_record(full_file_path, file_hash, file_size, last_modified)
                files_added += 1
            except Exception as error:
                audit_logger.error(f"Failed to index {full_file_path}: {error}")

    audit_logger.info(f"Created baseline for {files_added} files in {target_folder}")
    return files_added            

def check_integrity(target_folder):
    baseline_records = database.get_all_records()
    found_paths = set()

    modified_files =  []
    new_files = []
    deleted_files = []

    target_absolute_path = os.path.abspath(target_folder)

    #Walk through folder and scan current files on disk
    for current_folder, subdirectories, file_names in os.walk(target_folder):
        for file_name in file_names:
            full_file_path = os.path.abspath(os.path.join(current_folder, file_name))
            scanned_paths.add(full_file_path)

            try:
                calculate_hash = hasher.compute_sha256(full_file_path)
                # Check if file existed in our baseline
                if full_file_path in baseline_records:
                    saved_hash = baseline_records[full_file_path]["file_hash"]

                    # Compare hashes securely in constant time
                    if not hasher.constant_time_compare(calculated_hash, saved_hash):
                        modified_files.append(full_file_path)
                        audit_logger.warning(f"MODIFIED FILE: {full_file_path}")
                else:
                    #File is not in baseline, so it's new
                    new_files.append(full_file_path)
                    audit_logger.warning(f"NEW FILE: {full_file_path}")
            except Exception as error:
                audit_logger.error(f"Failed to scan {full_file_path}: {error}")
    

    #checking for deleted files
    for saved_path in baseline_records:
        if saved_path.startswith(target_absolute_path) and saved_path not in scanner_path:
            deleted_files.append(saved_path)
            audit_logger.warning(f"DELETED FILE: {saved_path}")
    return {
        "modified": changed_files,
        "new": added_files,
        "deleted": removed_files
    }