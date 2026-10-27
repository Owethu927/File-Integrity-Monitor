import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
import tempfile
from unittest.mock import patch
import database

class TestDatabase(unittest.TestCase):
    def setUp(self):
        self.fd, self.db_path = tempfile.mkstemp()
        os.close(self.fd)
        self.patcher = patch("config.DB_PATH", self.db_path)
        self.patcher.start()
        database.initialize_database()

    def tearDown(self):
        self.patcher.stop()
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_database_crud(self):
        test_path = "/path/to/mock_file.txt"
        database.save_file_record(test_path, "samplehash123", 250, 123456.0)

        records = database.get_all_records()
        self.assertIn(test_path, records)
        self.assertEqual(records[test_path]["file_hash"], "samplehash123")
        self.assertEqual(records[test_path]["file_size"], 250)

        database.delete_file_record(test_path)
        updated_records = database.get_all_records()
        self.assertNotIn(test_path, updated_records)

if __name__ == "__main__":
    unittest.main()