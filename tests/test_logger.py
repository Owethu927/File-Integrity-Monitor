import os
import sys

# Allow running this file directly (python tests/<file>.py) as well as via unittest discovery
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tests  # noqa: E402,F401  (redirects the audit log to a temp file)

import logging
import os
import re
import unittest

import config
import logger
from logger import audit_logger
from tests.base import FimTestCase


class TestLogger(unittest.TestCase):

    def test_config_path_exist(self):
        #verify default paths in the config are strings and non-empty
        self.assertTrue(isinstance(config.DB_PATH,str))
        self.assertTrue(isinstance(config.LOG_PATH,str))
        self.assertEqual(config.CHUNK_SIZE, 1024* 1024)
