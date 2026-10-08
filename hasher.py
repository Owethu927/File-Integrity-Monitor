import hashlib
import hmac
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import config


def compute_sha256(file_path):
    #creating an sha-256 object
    sha256 = hashlib.sha256()