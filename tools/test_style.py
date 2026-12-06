"""Planted breaks for tools/style.py: isvara's unchanged copy of the tutorial is read as verbatim, other isvara files are not (R-WS-006). Run: python -m unittest discover -s tools -p "test_*.py"."""
import re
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
        for rel in ["public/tutorial/templates/BRIEF.md", "build/website/public/tutorial/templates/BRIEF.md"]:
            self.assertEqual(problems("isvara", rel), [], rel)

    def test_the_copied_chapters_pass_at_the_old_and_the_new_path(self):
        for rel in ["content/tutorial/01-a.md", "build/website/book/tutorial/01-a.md"]:
            self.assertEqual(problems("isvara", rel), [], rel)

    def test_another_isvara_file_still_fails(self):
        for rel in ["README.md", "public/other/a.md", "spec/visitor-experience.md", "design/visitor-experience.md"]:
            self.assertEqual(len(problems("isvara", rel)), 1, rel)


class RequirementFolderOfIsvara(unittest.TestCase):
    """R-REPO-014: requirements/ holds machine files, and the pages people read beside them keep the rules for people."""

    def test_a_requirement_file_is_a_machine_file(self):
        self.assertEqual(problems("isvara", "requirements/ask.md"), [])

    def test_the_documents_beside_the_requirements_fail_as_before(self):
        for rel in ["requirements/site-map.md", "requirements/book-structure.md", "requirements/pages/home.md"]:
            self.assertEqual(len(problems("isvara", rel)), 1, rel)


class WordingFolderOfIsvara(unittest.TestCase):
    """T-WS-045c (R-WS-045): the wording of the site is text for people; the Book's text is the author's own."""

    def flagged_problems(self, rel):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# Home\n\n## title\nA seamless way to run a private cloud\n", encoding="utf-8")
            return style.problems_of("isvara", Path(tmp), rel, {re.compile(r"\bseamless\b"): "drop it"})

    def test_a_flagged_phrase_in_the_wording_fails_and_names_the_file(self):
        found = self.flagged_problems("build/website/wording/home.md")
        self.assertEqual(len(found), 1)
        self.assertTrue(found[0].startswith("build/website/wording/home.md:"))

    def test_the_same_phrase_in_the_book_does_not_fail(self):
        self.assertEqual(self.flagged_problems("build/website/book/books/part-1.md"), [])

    def test_the_wording_folder_is_a_folder_for_people(self):
        self.assertEqual(style.group("isvara", "build/website/wording/home.md"), "people")


if __name__ == "__main__":
    unittest.main()


class PromisesOfChange(unittest.TestCase):
    """T-WS-041b: a promise of a future change is a flagged phrase, unless it is quoted."""

    def run_text(self, text: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "README.md"
            path.write_text(text, encoding="utf-8")
            flagged = {re.compile(p): use for p, use in style.phrases().items()}
            return style.problems_of("private-cloud-workspace", Path(tmp), "README.md", flagged)

    def test_a_promise_fails(self):
        for text in ["# Notes\n\nFrom now on the thread checks it.\n", "# Notes\n\nIn future we merge first.\n", "# Notes\n\nI will make sure it ships.\n", "# Notes\n\nFrom now on, QA reads it.\n", "# Notes\n\nI'll check it next time.\n"]:
            self.assertTrue(self.run_text(text), text)

    def test_the_quoted_words_pass(self):
        self.assertEqual(self.run_text('# Notes\n\nWrite no "from now on" and no "I will make sure".\n'), [])
