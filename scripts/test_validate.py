"""Regression cases for catalog defects that regex-only validation missed."""

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from validate import ROOT, local_path, validate


class CatalogValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in (".github", ".claude-plugin", "plugins"):
            shutil.copytree(ROOT / name, self.root / name)
        for name in ("README.md", "CONTRIBUTING.md", "LICENSE"):
            shutil.copy2(ROOT / name, self.root / name)

    def test_current_catalog(self):
        self.assertEqual(validate(self.root), [])

    def test_unquoted_colon_is_invalid_yaml(self):
        path = self.root / "plugins/aca/skills/aca-troubleshoot/SKILL.md"
        text = path.read_text(encoding="utf-8")
        start = text.index("description:")
        end = text.index("\n", start)
        path.write_text(text[:start] + "description: Diagnose failures: startup" + text[end:], encoding="utf-8")
        self.assertTrue(any("mapping values" in error for error in validate(self.root)))

    def test_manifest_drift(self):
        path = self.root / ".claude-plugin/marketplace.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["name"] = "different"
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertTrue(any("marketplace mirrors differ" in error for error in validate(self.root)))

    def test_missing_reference_and_unknown_route(self):
        path = self.root / "plugins/aca/skills/aca-expert/SKILL.md"
        with path.open("a", encoding="utf-8") as file:
            file.write("\n[Missing](references/missing.md)\nUse `aca-missing`.\n")
        errors = validate(self.root)
        self.assertTrue(any("broken local link" in error for error in errors))
        self.assertTrue(any("unknown skill reference" in error for error in errors))

    def test_paths_stay_inside_package(self):
        for value in ("../outside.md", "%2e%2e/outside.md", "C:\\outside.md", "/outside.md"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                local_path(self.root, value, self.root)

    def test_unreachable_reference(self):
        path = self.root / "plugins/aca/skills/aca-expert/references/orphan.md"
        path.write_text("# Unreachable\n", encoding="utf-8")
        self.assertTrue(any("not reachable" in error for error in validate(self.root)))


if __name__ == "__main__":
    unittest.main()
