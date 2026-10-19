import os
import sys

# Allow running this file directly (python tests/<file>.py) as well as via unittest discovery
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tests  

import unittest

import config


class TestConfig(unittest.TestCase):

    def test_chunk_size_is_one_megabyte(self):
        self.assertEqual(config.CHUNK_SIZE, 1024 * 1024)

    def test_base_dir_is_project_folder(self):
        self.assertTrue(os.path.isabs(config.BASE_DIR))
        self.assertTrue(os.path.isfile(os.path.join(config.BASE_DIR, "config.py")))

    def test_db_path_is_a_string_inside_base_dir(self):
        self.assertIsInstance(config.DB_PATH, str)
        self.assertEqual(os.path.basename(config.DB_PATH), "fim_baseline.db")
        self.assertEqual(os.path.dirname(config.DB_PATH), config.BASE_DIR)

    def test_log_path_is_a_string(self):
        self.assertIsInstance(config.LOG_PATH, str)
        self.assertTrue(config.LOG_PATH.endswith(".log"))


if __name__ == "__main__":
    unittest.main()