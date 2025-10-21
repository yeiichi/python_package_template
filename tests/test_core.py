# File: tests/test_core.py

import sys
import unittest
from io import StringIO

from src.my_package_name.core import main


class TestMainFunction(unittest.TestCase):
    def test_main_output(self):
        # Redirect stdout to capture the output of the main function
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            main()
        finally:
            sys.stdout = sys.__stdout__  # Reset stdout to its original state

        self.assertEqual("Hello, World!\n", captured_output.getvalue())


if __name__ == "__main__":
    unittest.main()
