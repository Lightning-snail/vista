"""Every template must be self-contained: offline-openable, inlined styles."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_html  # noqa: E402

TEMPLATES = sorted((ROOT / "skills/vista/reference/templates").glob("*.html"))


class TestSelfContainment(unittest.TestCase):
    def test_all_templates_pass_check_html(self):
        self.assertTrue(TEMPLATES, "no templates found")
        for path in TEMPLATES:
            errors, _ = check_html.check(str(path))
            self.assertEqual(errors, [], f"{path.name}: {errors}")

    def test_no_external_stylesheets_across_all_templates(self):
        for path in TEMPLATES:
            src = path.read_text(encoding="utf-8")
            self.assertNotIn("<link", src.lower().replace("<link rel", "<LINK"), f"{path.name} has <link>")
            self.assertNotIn("stylesheet", src.lower())


if __name__ == "__main__":
    unittest.main()