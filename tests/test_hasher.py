import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
import tempfile
import hasher

class TestHasher(unittest.TestCase):
    def setUp(self):
        self.fd, self.path = tempfile.mkstemp()
        os.close(self.fd)
        with open(self.path, "wb") as f:
            f.write(b"Unit test payload for hasher")

    def tearDown(self):
        if os.path.exists(self.path):
            os.remove(self.path)

    def test_compute_sha256(self):
        file_hash = hasher.compute_sha256(self.path)
        self.assertEqual(len(file_hash), 64)

    def test_constant_time_compare(self):
        file_hash = hasher.compute_sha256(self.path)
        self.assertTrue(hasher.constant_time_compare(file_hash, file_hash.upper()))
        self.assertFalse(hasher.constant_time_compare(file_hash, "invalid_hash_string"))

    def test_encrypt_and_decrypt(self):
        encrypted_path = self.path + ".enc"
        secret_key = os.urandom(32)
        encryption_result = hasher.encrypt_file(self.path, encrypted_path, secret_key)
        self.assertTrue(os.path.exists(encrypted_path))

        success, raw_data = hasher.decrypt_file(encrypted_path, secret_key, encryption_result["nonce"])
        self.assertTrue(success)
        self.assertEqual(raw_data, b"Unit test payload for hasher")

        if os.path.exists(encrypted_path):
            os.remove(encrypted_path)

if __name__ == "__main__":
    unittest.main()