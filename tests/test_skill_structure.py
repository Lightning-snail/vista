"""Structural checks on the canonical skill and its references."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "vista" / "SKILL.md"
REFERENCE = ROOT / "skills" / "vista" / "reference"
REQUIRED_TEMPLATES = {"dashboard", "slides", "article", "steps"}
REQUIRED_REF_FILES = {"classification.md", "chart-rules.md", "design-system.css"}


class TestCanonicalSkill(unittest.TestCase):
    def test_skill_md_exists(self):
        self.assertTrue(SKILL.exists(), "skills/vista/SKILL.md missing")

    def test_frontmatter_has_required_keys(self):
        text = SKILL.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
        self.assertIsNotNone(m, "SKILL.md must start with frontmatter")
        fm = m.group(1)
        for key in ("name", "description", "license"):
            self.assertRegex(fm, re.compile(rf"^{key}:", re.MULTILINE),
                             f"frontmatter missing {key}")

    def test_description_mentions_trigger_and_styles(self):
        text = SKILL.read_text(encoding="utf-8")
        m = re.search(r"^description:\s*(.+)$", text, re.M)
        self.assertTrue(m, "description line present")
        for token in ("preview", "dashboard", "slides"):
            self.assertIn(token, m.group(1))

    def test_reference_layout(self):
        self.assertTrue((REFERENCE / "templates").is_dir())
        for f in REQUIRED_REF_FILES:
            self.assertTrue((REFERENCE / f).exists(), f"missing reference/{f}")


class TestTemplates(unittest.TestCase):
    def test_all_required_templates_present(self):
        present = {p.stem for p in (REFERENCE / "templates").glob("*.html")}
        self.assertEqual(present, REQUIRED_TEMPLATES)

    def test_templates_are_not_blank(self):
        for p in (REFERENCE / "templates").glob("*.html"):
            self.assertGreater(len(p.read_text(encoding="utf-8")), 500, f"{p.name} too short")


if __name__ == "__main__":
    unittest.main()