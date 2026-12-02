import unittest
import subprocess
import sys


class TestCLI(unittest.TestCase):

    def test_help_command(self):
        result = subprocess.call(
            [sys.executable, "main.py", "--help"]
        )

        self.assertEqual(result, 0)

    def test_invalid_group(self):
        result = subprocess.call(
            [sys.executable, "main.py", "fop-group", "--group", "5"]
        )

        self.assertEqual(result, 2)

    def test_fop_group_command(self):
        result = subprocess.call(
            [sys.executable, "main.py", "fop-group", "--group", "3"]
        )

        self.assertEqual(result, 0)

    def test_fop_income_command(self):
        result = subprocess.call(
            [sys.executable, "main.py", "fop-income", "--min", "30000", "--max", "60000"]
        )

        self.assertEqual(result, 0)

    def test_fop_taxes_command(self):
        result = subprocess.call(
            [sys.executable, "main.py", "fop-taxes", "--min", "2000", "--max", "4000"]
        )

        self.assertEqual(result, 0)

if __name__ == "__main__":
    unittest.main()