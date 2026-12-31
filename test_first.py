import subprocess
import sys
import unittest
from pathlib import Path


class FirstSmokeTests(unittest.TestCase):
    def run_python(self, *args):
        result = subprocess.run(
            [sys.executable, *args],
            cwd=Path(__file__).parent,
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_import_succeeds(self):
        self.run_python("-c", "import first")

    def test_script_exits_successfully(self):
        self.run_python("first.py")
