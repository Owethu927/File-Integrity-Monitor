import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
import config
from logger import audit_logger

class TestLogger(unittest.TestCase):
    def test_logger_output(self):
        test_message = "UNITTEST_LOGGER_CHECK"
        audit_logger.info(test_message)
        
        self.assertTrue(os.path.exists(config.LOG_PATH))
        with open(config.LOG_PATH, "r") as f:
            self.assertIn(test_message, f.read())

if __name__ == "__main__":
    unittest.main()