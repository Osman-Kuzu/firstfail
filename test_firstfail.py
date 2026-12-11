import subprocess
import tempfile
import unittest
from pathlib import Path


class FailTest(unittest.TestCase):
    def test_finds_command(self):
        here = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as d:
            log = Path(d) / "ci.log"
            log.write_text("$ python -m unittest\nok\nERROR: test_login\n", encoding="utf-8")
            proc = subprocess.run(
                ["python", str(here / "firstfail.py"), str(log)],
                capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 1)
            self.assertIn("line 3", proc.stdout)
            self.assertIn("python -m unittest", proc.stdout)


if __name__ == "__main__":
    unittest.main()
