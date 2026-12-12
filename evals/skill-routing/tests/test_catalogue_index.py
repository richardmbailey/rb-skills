"""Prevent loss of scope and authority when generating the short catalogue."""

import importlib.util
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[3] / "rb-build-test-suite"
spec = importlib.util.spec_from_file_location("catalogue_index", ROOT / "scripts/update_catalogue_index.py")
index = importlib.util.module_from_spec(spec)
spec.loader.exec_module(index)
CATALOGUE = (ROOT / "references/catalogue.md").read_text(encoding="utf-8")


class CatalogueIndexTests(unittest.TestCase):
    def test_generated_copy_includes_each_entry_once(self):
        text = index.render_index(CATALOGUE)
        self.assertEqual(text, (ROOT / "references/catalogue-index.md").read_text(encoding="utf-8"))
        self.assertEqual(text.count("](catalogue.md#capability-"), 43)

    def test_inline_code_does_not_hide_authority_limits(self):
        before = "require separate authority for external effects."
        after = "check `external_effects` and require separate authority."
        changed = CATALOGUE.replace(before, after, 1)
        self.assertIn(after, index.render_index(changed))

    def test_missing_or_duplicate_entries_and_broken_links_fail(self):
        for altered in (
            CATALOGUE.replace("### 1. ", "## 1. ", 1),
            CATALOGUE.replace("2. `functional`", "2. `unit`", 1),
            CATALOGUE.replace('id="capability-unit"', 'id="capability-other"', 1),
            CATALOGUE.replace("**Authority/automation:**", "**Lost field:**", 1),
        ):
            with self.assertRaises(ValueError):
                index.render_index(altered)
