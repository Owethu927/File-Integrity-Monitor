import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
import cli

class TestCLI(unittest.TestCase):
    def test_cli_parser(self):
        parser = cli.build_parser()

        args_init = parser.parse_args(["--init", "./some_folder"])
        self.assertEqual(args_init.init, "./some_folder")

        args_check = parser.parse_args(["--check", "./some_folder"])
        self.assertEqual(args_check.check, "./some_folder")

        args_hash = parser.parse_args(["--hash", "main.py"])
        self.assertEqual(args_hash.hash, "main.py")

if __name__ == "__main__":
    unittest.main()