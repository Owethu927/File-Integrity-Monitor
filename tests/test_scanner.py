import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
import tempfile
from unittest.mock import patch
import scanner
import database

class TestScanner(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.fd, self.db_path = tempfile.mkstemp()
        os.close(self.fd)
        self.patcher = patch("config.DB_PATH", self.db_path)
        self.patcher.start()

        self.sample_file = os.path.join(self.temp_dir.name, "monitored.txt")
        with open(self.sample_file, "w") as f:
            f.write("Original content")

    def tearDown(self):
        self.patcher.stop()
        self.temp_dir.cleanup()
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_scanner_integrity(self):
        added_count = scanner.create_baseline(self.temp_dir.name)
        self.assertEqual(added_count, 1)

        results = scanner.check_integrity(self.temp_dir.name)
        self.assertEqual(len(results["modified"]), 0)
        self.assertEqual(len(results["new"]), 0)
        self.assertEqual(len(results["deleted"]), 0)

        # Modify file and add new file, delete sample
        with open(self.sample_file, "w") as f:
            f.write("Tampered content")

        new_file = os.path.join(self.temp_dir.name, "intruder.txt")
        with open(new_file, "w") as f:
            f.write("I am new")

        os.remove(self.sample_file)

        results = scanner.check_integrity(self.temp_dir.name)
        self.assertEqual(len(results["new"]), 1)
        self.assertEqual(len(results["deleted"]), 1)

if __name__ == "__main__":
    unittest.main()