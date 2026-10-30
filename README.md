# File Integrity Monitor (FIM)

VERIFICATION CODE: WTC-6E299CDZ

A lightweight, command-line **File Integrity Monitor** written in Python. It takes a cryptographic "snapshot" (a *baseline*) of every file in a folder, then later re-scans that folder and tells you exactly what changed: which files were **modified**, which are **new**, and which were **deleted**.

File integrity monitoring is a core security control. If an attacker (or a bug, or a careless script) alters, plants, or removes a file, the hash no longer matches the baseline and the change is flagged and written to an audit log.

---

## Table of Contents

- [Features](#features)
- [How It Works](#how-it-works)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Example Session](#example-session)
- [Configuration](#configuration)
- [Project Structure](#project-structure)
- [Module Reference](#module-reference)
- [Database Schema](#database-schema)
- [Audit Log](#audit-log)
- [Running the Tests](#running-the-tests)
- [Building a Standalone Executable](#building-a-standalone-executable)
-

---

## Features

- **Baseline creation** - recursively hashes every file in a target folder and stores the results in a local SQLite database.
- **Integrity checking** - compares the folder's current state to the baseline and reports modified, new, and deleted files.
- **SHA-256 hashing** - files are read in 1 MB chunks, so even very large files use very little memory.
- **Constant-time hash comparison** - uses `hmac.compare_digest` to avoid timing side-channels.
- **Audit trail** - every finding and error is written to a timestamped log file (`fim_audit.log`).
- **Single-file hash utility** - quickly compute the SHA-256 of any one file.
- **AES-256-GCM helpers** - `hasher.py` includes authenticated encrypt/decrypt functions (available as a library; not yet wired into the CLI).
- **Unit tests** - a test suite covering every module.

## How It Works

```
        --init <folder>                          --check <folder>
              |                                         |
      walk folder tree                          walk folder tree
              |                                         |
   SHA-256 every file                         SHA-256 every file
              |                                         |
   save to SQLite baseline  <-- compared against -->  load baseline
                                                        |
                                    +-------------------+-------------------+
                                    |                   |                   |
                                MODIFIED               NEW               DELETED
                           (hash differs)      (not in baseline)   (in baseline, gone)
                                    |                   |                   |
                                    +---------> written to fim_audit.log <--+
```

1. **Initialise** (`--init`): the tool walks the folder, computes a SHA-256 hash for each file, and stores the absolute path, hash, size, and last-modified time in `fim_baseline.db`.
2. **Check** (`--check`): the tool walks the folder again and compares each file's fresh hash to the stored one.
   - Hash differs -> **MODIFIED**
   - Path not in the baseline -> **NEW**
   - Path in the baseline but missing from disk -> **DELETED**
3. Each finding is logged at `WARNING` level, and a summary count is printed to the terminal.

## Requirements

- **Python 3.10+** (the code uses the walrus operator and was developed on Python 3.10)
- Python packages (see `requirements.txt`):

| Package | Purpose |
|---|---|
| `cryptography >= 41.0.0` | AES-256-GCM encryption helpers in `hasher.py` |
| `pyinstaller >= 6.0.0` | Optional: bundle the tool into a standalone executable |

Everything else (`hashlib`, `hmac`, `sqlite3`, `argparse`, `logging`, `os`) is part of the Python standard library.

## Installation

```bash
# 1. Clone the repository
git clone git@github.com:Owethu927/File-Integrity-Monitor.git
cd File-Integrity-Monitor

# 2. (Recommended) create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

## Usage

All functionality is exposed through `cli.py`:

```bash
python3 cli.py [--init FOLDER | --check FOLDER | --hash FILE]
```

| Option | Argument | Description |
|---|---|---|
| `--init` | `FOLDER` | Build (or update) the baseline for a folder. |
| `--check` | `FOLDER` | Compare a folder against the saved baseline and report changes. |
| `--hash` | `FILE` | Print the SHA-256 hash of a single file. |
| `-h`, `--help` | | Show help. |

Running `python cli.py` with no arguments prints the help text.

### 1. Create a baseline

Do this while the folder is in a **known-good** state.

```bash
python3 cli.py --init /path/to/monitored/folder
```

```
[*] Building baseline for: /path/to/monitored/folder
[+] Baseline complete! Processed 42 files.
```

### 2. Check integrity

Run this any time you want to verify nothing has changed.

```bash
python3 cli.py --check /path/to/monitored/folder
```

```
[*] Checking integrity for: /path/to/monitored/folder

--- Scan Results ---
Modified files : 1
New files      : 1
Deleted files  : 0
```

The terminal shows **counts only**. The full list of affected file paths is written to `fim_audit.log` (see [Audit Log](#audit-log)).

### 3. Hash a single file

```bash
python cli.py --hash /path/to/file.txt
```

```
SHA-256 (/path/to/file.txt):
526d0ddb227473fabc71054e719dd1f170cd436bfcc8e9c3eeded52d55b3124e
```

## Example Session

```bash
mkdir demo && echo "important data" > demo/config.txt

python3 cli.py --init demo          # take the baseline
python3 cli.py --check demo         # all zeros - nothing changed

echo "tampered" >> demo/config.txt # modify a file
echo "backdoor"  > demo/shell.sh   # add a file
rm demo/config.txt                 # (or delete one)

python3 cli.py --check demo         # changes detected
cat fim_audit.log                  # see exactly which files
```

## Configuration

Settings live in `config.py`:

| Setting | Default | Description |
|---|---|---|
| `CHUNK_SIZE` | `1024 * 1024` (1 MB) | Bytes read at a time when hashing a file. |
| `BASE_DIR` | folder containing `config.py` | Project root, detected automatically. |
| `DB_PATH` | `<BASE_DIR>/fim_baseline.db` | Location of the SQLite baseline database. |
| `LOG_PATH` | `<BASE_DIR>/fim_audit.log` | Location of the audit log. |

Edit these values directly to change where the database and log are stored.

## Project Structure

```
File-Integrity-Monitor/
├── cli.py              # Command-line entry point (argparse)
├── scanner.py          # Core logic: create_baseline() and check_integrity()
├── hasher.py           # SHA-256 hashing, safe compare, AES-GCM encrypt/decrypt
├── database.py         # SQLite baseline storage (CRUD helpers)
├── logger.py           # Audit logger setup
├── config.py           # Paths and constants
├── requirements.txt    # Python dependencies
├── .gitignore          # Ignores __pycache__, *.db, *.log, dist/, build/, *.spec
├── tests/
│   ├── test_cli.py
│   ├── test_config.py
│   ├── test_database.py
│   ├── test_hasher.py
│   ├── test_logger.py
│   └── test_scanner.py
├── fim_baseline.db     # (generated) baseline database
└── fim_audit.log       # (generated) audit log
```

## Module Reference

### `cli.py`
Parses command-line arguments (`build_parser()`) and dispatches to the scanner or hasher (`main()`). Validates that the supplied path exists before doing any work and exits with status `1` if it does not.

### `scanner.py`
- `create_baseline(target_folder)` - initialises the database, walks the folder, hashes each file, and saves a record for it. Files that cannot be read are logged as errors and skipped. Returns the number of files indexed.
- `check_integrity(target_folder)` - re-scans the folder and returns a dictionary:
  ```python
  {"modified": [...], "new": [...], "deleted": [...]}
  ```

### `hasher.py`
- `compute_sha256(file_path)` - returns the hex SHA-256 digest, reading in `CHUNK_SIZE` chunks.
- `constant_time_compare(a, b)` - case-insensitive, timing-safe string comparison.
- `encrypt_file(source, target, key)` - encrypts a file with AES-GCM using a random 12-byte nonce; returns `{"nonce": <hex>, "size": <bytes>}`. The key must be 16, 24, or 32 bytes (32 for AES-256).
- `decrypt_file(encrypted, key, nonce_hex)` - returns `(True, plaintext)` on success, or `(False, b"")` if the file is missing, was tampered with, or the key/nonce is wrong.

### `database.py`
- `initialize_database()` - creates the `baseline` table if it does not exist.
- `save_file_record(path, hash, size, last_modified)` - insert or update a record.
- `get_all_records()` - returns all records as `{path: {file_hash, file_size, last_modified}}`.
- `delete_file_record(path)` - removes a record.

### `logger.py`
Creates a single shared logger, `audit_logger` (name `FIM_SYSTEM`, level `INFO`), that appends to `LOG_PATH`. Import it anywhere with `from logger import audit_logger`.

## Database Schema

Table `baseline` in `fim_baseline.db`:

| Column | Type | Notes |
|---|---|---|
| `file_path` | `TEXT` | **Primary key** - absolute path to the file |
| `file_hash` | `TEXT` | SHA-256 hex digest, not null |
| `file_size` | `INTEGER` | Size in bytes, not null |
| `last_modified` | `REAL` | Modification time (Unix timestamp), not null |

You can inspect it with any SQLite tool, for example:

```bash
sqlite3 fim_baseline.db "SELECT file_path, file_hash FROM baseline;"
```

## Audit Log

`fim_audit.log` is appended to on every run, in the format `[timestamp] [LEVEL] message`:

```
[2026-10-27 07:16:34] [INFO] Created baseline for 1 files in /tmp/demo
[2026-10-27 07:16:34] [WARNING] NEW FILE: /tmp/demo/new.txt
[2026-10-27 07:16:34] [WARNING] MODIFIED FILE: /tmp/demo/a.txt
[2026-10-27 07:16:34] [WARNING] DELETED FILE: /tmp/demo/old.txt
```

| Level | Meaning |
|---|---|
| `INFO` | Baseline created |
| `WARNING` | A modified, new, or deleted file was detected |
| `ERROR` | A file could not be read or hashed (e.g. permission denied) |

## Running the Tests

The suite uses Python's built-in `unittest` - no extra packages needed.

```bash
# Run everything
python3 -m unittest discover -s tests -v

# Run a single module
python3 -m unittest tests.test_scanner -v
```

| Test file | Covers |
|---|---|
| `test_cli.py` | Argument parsing for `--init`, `--check`, `--hash` |
| `test_config.py` | Chunk size and path settings |
| `test_database.py` | Save, read, and delete records |
| `test_hasher.py` | SHA-256, constant-time compare, encrypt/decrypt round-trip |
| `test_logger.py` | Messages are written to the log file |
| `test_scanner.py` | Full baseline -> modify/add/delete -> check workflow |

The database and scanner tests redirect `DB_PATH` to a temporary file, so running them never touches your real baseline.

## Building a Standalone Executable

`pyinstaller` is included in `requirements.txt`, so you can package the tool into a single binary that runs without Python installed:

```bash
pyinstaller --onefile cli.py
./dist/cli --check /path/to/folder        # Windows: dist\cli.exe
```

Output goes to `dist/` and `build/` (both git-ignored).
