"""The always-on extension and hooks parse error-free."""

import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestMjsSyntax(unittest.TestCase):
    def test_mjs_files_are_valid_js(self):
        for rel in ("hooks/always-on.mjs", "hooks/open-preview.mjs",
                    ".opencode/plugins/vista.mjs"):
            res = subprocess.run(
                ["node", "--check", str(ROOT / rel)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 0, f"{rel} failed node --check:\n{res.stderr}")


class TestTsShape(unittest.TestCase):
    def test_ts_extensions_have_default_export_and_no_obvious_syntax_breaks(self):
        # The Pi dep isn't installed here, so we can't tsc-check; guard on shape.
        src = (ROOT / "extensions/vista.ts").read_text(encoding="utf-8")
        self.assertIn("export default function vistaExtension", src)
        self.assertIn("pi.registerCommand", src)
        self.assertNotIn("fixme", src, "stray placeholder left in vista.ts")


if __name__ == "__main__":
    unittest.main()