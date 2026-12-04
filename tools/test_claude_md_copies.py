"""Tests of the stale-section check in tools/claude_md_copies.py: each planted stale reference fails (R-WS-041)."""
import tempfile
import unittest
from pathlib import Path

import claude_md_copies


class StaleSections(unittest.TestCase):
    def run_text(self, text: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "CLAUDE.md").write_text("# T\n\n## Rules\n", encoding="utf-8")
            (root / "CLAUDE-PROJECT.md").write_text("# P\n\n## Domain\n", encoding="utf-8")
            for d in claude_md_copies.SCANNED:
                (root / d).mkdir(parents=True)
            (root / "method" / "a.md").write_text(text, encoding="utf-8")
            return claude_md_copies.stale_sections(root)

    def test_a_missing_heading_fails_in_each_form(self):
        for text in ["See [CLAUDE.md](../CLAUDE.md), section QA.\n", "See CLAUDE.md, section QA.\n",
                     "See `CLAUDE-PROJECT.md`, section Sessions.\n", "See [CLAUDE-PROJECT.md](x), section Sessions and more.\n"]:
            self.assertEqual(len(self.run_text(text)), 1, text)

    def test_an_existing_heading_passes(self):
        for text in ["See [CLAUDE.md](../CLAUDE.md), section Rules.\n", "See CLAUDE-PROJECT.md, section Domain.\n"]:
            self.assertEqual(self.run_text(text), [], text)


if __name__ == "__main__":
    unittest.main()
