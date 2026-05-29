import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]

class ScriptTests(unittest.TestCase):
    def test_validate_skill(self):
        subprocess.run([sys.executable, str(ROOT / "scripts" / "validate_skill.py"), str(ROOT)], check=True)

    def test_bottleneck_script(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "score_bottlenecks.py"), str(ROOT / "assets" / "sample_bottleneck_nodes.csv")], check=True, capture_output=True, text=True)
        self.assertIn("bottleneck_pressure_score", result.stdout)
        self.assertIn("Advanced packaging", result.stdout)

    def test_company_script(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "score_companies.py"), str(ROOT / "assets" / "sample_company_scores.csv")], check=True, capture_output=True, text=True)
        self.assertIn("company_opportunity_score", result.stdout)
        self.assertIn("Example Hidden Supplier", result.stdout)

if __name__ == "__main__":
    unittest.main()
