"""Eval artifacts parse and pass the CI-safe structural gate."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import run_evals  # noqa: E402


class TestEvalGate(unittest.TestCase):
    def test_cases_and_rubric_exist(self):
        self.assertTrue((ROOT / "evals/cases.jsonl").exists())
        self.assertTrue((ROOT / "evals/rubric.md").exists())

    def test_cases_load(self):
        cases = run_evals.load_cases()
        self.assertGreaterEqual(len(cases), 8, "want a meaningful eval corpus")
        self.assertTrue(any(c["expectedStyle"] == "dashboard" for c in cases))
        self.assertTrue(any(c["expectedStyle"] == "slides" for c in cases))

    def test_all_required_fields_present_per_case(self):
        for c in run_evals.load_cases():
            for field in run_evals.REQUIRED_FIELDS:
                self.assertIn(field, c, f"case {c['id']} missing {field}")

    def test_validate_subcommand_ok(self):
        self.assertEqual(run_evals.cmd_validate(), 0)


if __name__ == "__main__":
    unittest.main()