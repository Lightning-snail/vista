"""Platform shells are present, parse, and stay aligned; Cursor mirror is byte-identical."""

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CANONICAL = (ROOT / "skills/vista/SKILL.md").read_bytes()
CURSOR_MIRROR = ROOT / ".cursor" / "skills" / "vista" / "SKILL.md"

JSON_FILES = [
    "package.json",
    "plugin.json",
    "opencode.json",
    "vista-extension.json",
    "kimi.plugin.json",
    "gemini-extension.json",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".codex-plugin/plugin.json",
    ".agents/plugins/marketplace.json",
    "hooks/hooks.json",
]


class TestCursorMirror(unittest.TestCase):
    def test_mirror_identical_to_canonical(self):
        self.assertEqual(CURSOR_MIRROR.read_bytes(), CANONICAL,
                         ".cursor mirror differs — sync it")


class TestManifests(unittest.TestCase):
    def test_json_files_parse(self):
        misses = [f for f in JSON_FILES if not (ROOT / f).exists()]
        self.assertFalse(misses, f"missing manifests: {misses}")
        for rel in JSON_FILES:
            with self.subTest(f=rel):
                json.loads((ROOT / rel).read_text(encoding="utf-8"))  # raises on bad JSON

    def test_name_field_matches(self):
        for rel in ("package.json", "plugin.json", ".claude-plugin/plugin.json",
                    ".codex-plugin/plugin.json"):
            obj = json.loads((ROOT / rel).read_text(encoding="utf-8"))
            self.assertEqual(obj.get("name"), "vista", f"{rel} name != vista")

    def test_versions_aligned(self):
        versions = set()
        for rel in ("package.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
            obj = json.loads((ROOT / rel).read_text(encoding="utf-8"))
            if "version" in obj:
                versions.add(obj["version"])
        self.assertLessEqual(len(versions), 1, f"version mismatch: {versions}")


class TestReadme(unittest.TestCase):
    def test_readme_and_zh_mirror_present(self):
        en = ROOT / "README.md"
        zh = ROOT / ".github/readme/README.zh-CN.md"
        self.assertTrue(en.exists())
        self.assertTrue(zh.exists())
        self.assertGreater(len(en.read_text()), 1000)
        self.assertGreater(len(zh.read_text()), 1000, "zh-CN README too short")

    def test_language_toggle_links_resolve(self):
        en = (ROOT / "README.md").read_text(encoding="utf-8")
        zh = (ROOT / ".github/readme/README.zh-CN.md").read_text(encoding="utf-8")
        # English README points to the Chinese mirror.
        self.assertIn(".github/readme/README.zh-CN.md", en)
        # Chinese mirror points back to the English README.
        self.assertIn("../../README.md", zh)


class TestHooks(unittest.TestCase):
    def test_hook_scripts_exist(self):
        for f in ("always-on.sh", "always-on.mjs", "always-on.ps1", "open-preview.mjs"):
            self.assertTrue((ROOT / "hooks" / f).exists(), f"hooks/{f} missing")

    def test_hooks_json_registers_sessionstart_and_stop(self):
        hooks = json.loads((ROOT / "hooks/hooks.json").read_text(encoding="utf-8"))
        for evt in ("SessionStart", "Stop"):
            self.assertIn(evt, hooks["hooks"], f"hooks.json missing {evt}")


if __name__ == "__main__":
    unittest.main()