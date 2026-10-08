import hashlib
import hmac
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import config


def compute_sha256(file_path):
    #creating an sha-256 object
    sha256 = hashlib.sha256()

    #reading the file in 1 MB chunks
    with open(file_path, "rb") as f:
        while chunk := f.read(config.CHUNK_SIZE):
            sha256.update(chunk)
    return sha256.hexdigest()


def constant_time_compare(val1, val2):
    # Compare strings safely in constant time
    return hmac.compare_digest(val1.lower(), val2.lower())


def encrypt_file(source_file, target_file, secret_key):
    #creating a encryption tool that will have 12 random byte security code
    encryption_engine = AESGCM(secret_key)
    random_code = os.urandom(12)

    #we read the unecrypted file content
    with open(source_file, "rb") as file:
        raw_data = file.read()
    # Encrypt data and write to output file
    encrypted_data = encryption_engine.encrypt(random_code, raw_data, associated_data=None)
    with open(target_file, "wb") as file:
        file.write(encrypted_data)

    return {
        "nonce": random_code.hex(),
        "size": os.path.getsize(target_file)
    }

def decrypt_file(encrypted_file, secret_key, random_code_hex):
    # Check if the encrypted file exists
    if not os.path.exists(encrypted_file):
        return False, b""

    # Re-create encryption engine and convert hex back to bytes
    encryption_engine = AESGCM(secret_key)
    random_code = bytes.fromhex(random_code_hex)


    # Read encrypted content
    with open(encrypted_file, "rb") as file:
        encrypted_data = file.read()

    try:
        # Decrypt data and verify safety tag
        raw_data = encryption_engine.decrypt(random_code, encrypted_data, associated_data=None)
        return True, raw_data
    except Exception:
        # Return False if the file was modified, corrupted, or key is wrong
        return False, b""