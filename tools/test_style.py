"""Planted breaks for tools/style.py: isvara's unchanged copy of the tutorial is read as verbatim, other isvara files are not (R-WS-006). Run: python -m unittest discover -s tools -p "test_*.py"."""
import tempfile
import unittest
from pathlib import Path

import style

LONG_HEADING = "## " + " ".join(["word"] * 11) + "\n"


def problems(repo: str, rel: str) -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# Title\n\n" + LONG_HEADING + "\ntext\n", encoding="utf-8")
        return style.problems_of(repo, Path(tmp), rel, {})


class TutorialCopyOnTheWebsite(unittest.TestCase):
    def test_the_copied_templates_pass_at_the_old_and_the_new_path(self):
        for rel in ["public/tutorial/templates/BRIEF.md", "website/public/tutorial/templates/BRIEF.md"]:
            self.assertEqual(problems("isvara", rel), [], rel)

    def test_the_copied_chapters_pass_at_the_old_and_the_new_path(self):
        for rel in ["content/tutorial/01-a.md", "website/book/tutorial/01-a.md"]:
            self.assertEqual(problems("isvara", rel), [], rel)

    def test_another_isvara_file_still_fails(self):
        for rel in ["README.md", "public/other/a.md", "spec/visitor-experience.md"]:
            self.assertEqual(len(problems("isvara", rel)), 1, rel)


if __name__ == "__main__":
    unittest.main()
