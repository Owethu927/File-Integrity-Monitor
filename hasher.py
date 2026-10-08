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