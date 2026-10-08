import unittest
import os
import config
from logger import audit_logger

class TestLogger(unittest.TestCase):

    def test_config_path_exist(self):
        #verify default paths in the config are strings and non-empty
        self.assertTrue(isinstance(config.DB_PATH,str))
        self.assertTrue(isinstance(config.LOG_PATH,str))
        self.assertEqual(config.CHUNK_SIZE, 1024* 1024)
