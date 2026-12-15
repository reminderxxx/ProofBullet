import subprocess
import sys
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "change.py"


class ChangeTests(unittest.TestCase):
    def run_cli(self, *args, valid=True):
        result = subprocess.run([sys.executable, str(SCRIPT), *args],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 0 if valid else 2, result.stderr)
        return result.stdout.strip() if valid else result.stderr

    def test_relative(self):
        output = self.run_cli("150", "450")
        self.assertIn("相对变化 200%", output)
        self.assertIn("3 倍", output)

    def test_rates(self):
        output = self.run_cli("8", "12", "--rate")
        self.assertIn("4 个百分点", output)
        self.assertIn("相对变化 50%", output)

    def test_decline(self):
        self.assertIn("-25%", self.run_cli("80", "60"))

    def test_no_baseline(self):
        self.assertNotIn("相对变化", self.run_cli("0", "42"))

    def test_negative_baseline(self):
        self.assertNotIn("倍", self.run_cli("-8", "5"))

    def test_decimal(self):
        self.assertIn("0.3 个百分点", self.run_cli("1.1", "1.4", "--rate"))

    def test_impossible_proportion(self):
        self.assertIn("100", self.run_cli("67", "102", "--rate", valid=False))

    def test_invalid_input(self):
        self.assertNotIn("Traceback", self.run_cli("8%", "12", valid=False))

    def test_nonfinite(self):
        self.assertIn("有限", self.run_cli("NaN", "80", valid=False))


if __name__ == "__main__":
    unittest.main()
