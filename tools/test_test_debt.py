"""Planted cases for tools/test_debt.py (R-WS-020, T-WS-020a to T-WS-020c). Run: python -m unittest discover -s tools -p "test_*.py"."""
import re
import unittest

import milestone_review as review
import test_debt as debt
from requirement_files import files

ROADMAP = """### M4 Four: in review

### M5 Five: in review

### M6 Six: done

### M7 Seven: in review
"""


def found(milestone, scenario="T-X-001a", req="R-X-001"):
    return [{"scenario": scenario, "req": req, "file": "x.md", "milestone": milestone}]


class Planted(unittest.TestCase):
    def sections(self, text=ROADMAP):
        return review.roadmap_sections(text)

    def without_switch_over(self):
        return self.sections(ROADMAP.replace("M7 Seven: in review", "M7 Seven: in progress"))

    def test_a_to_write_line_of_m5_in_review_fails_and_names_the_line(self):
        problems = debt.failures(found("M5"), self.without_switch_over())
        self.assertEqual(len(problems), 1)
        self.assertIn("T-X-001a", problems[0])
        self.assertEqual(len(debt.failures(found("M5"), self.sections())), 2)  # and the switch-over, M7

    def test_the_same_line_in_m4_in_review_passes_and_is_listed(self):
        self.assertEqual(debt.failures(found("M4"), self.without_switch_over()), [])
        self.assertIn("T-X-001a", debt.render(found("M4")))

    def test_the_same_scenario_written_as_a_real_test_is_not_listed(self):
        self.assertIsNone(debt.DEBT.search("- T-X-001a (anywhere, automated by `tools/x.py`): passes"))
        self.assertIsNotNone(debt.DEBT.search("- T-X-001a (anywhere, automated, to extend): x"))

    def test_a_to_extend_line_in_m6_done_fails(self):
        self.assertEqual(len(debt.failures(found("M6"), self.without_switch_over())), 1)

    def test_the_switch_over_in_review_fails_for_an_open_line_in_m4(self):
        problems = debt.failures(found("M4"), self.sections())
        self.assertEqual(len(problems), 1)
        self.assertIn("M7 is in review", problems[0])

    def test_a_milestone_still_in_progress_passes(self):
        text = ROADMAP.replace("M5 Five: in review", "M5 Five: in progress").replace("M7 Seven: in review", "M7 Seven: in progress")
        self.assertEqual(debt.failures(found("M5"), self.sections(text)), [])


class Quoting(unittest.TestCase):
    def test_a_scenario_that_quotes_the_words_in_its_text_is_not_debt(self):
        line = '- T-X-001a (anywhere, automated by [tools/x.py](../x.py)): a line that reads "to write" or "to extend" fails'
        self.assertIsNone(debt.DEBT.search(debt.status(line)))
        self.assertIsNotNone(debt.DEBT.search(debt.status(line.replace("py)):", "py), to write):"))))

    def test_the_status_survives_parentheses_inside_it(self):
        line = "- T-X-001a (anywhere, automated by a check (planned), to extend): text (more)"
        self.assertEqual(debt.status(line), "(anywhere, automated by a check (planned), to extend)")


class RealRepositories(unittest.TestCase):
    def test_the_listed_count_of_each_milestone_equals_a_plain_search(self):
        req_files, _, _ = files([])
        reqs = review.requirements(req_files)
        listed = debt.debts(req_files, reqs)
        plain = 0
        for rf in req_files:
            for line in rf.path.read_text(encoding="utf-8").splitlines():
                head = re.match(r"- T-[A-Z0-9]+-\d{3}[a-z] \(([^:]*?)\):", line)  # the status, before the first "):"
                if head and re.search(r"\bto (?:write|extend)\b", head.group(1)):
                    plain += 1
        self.assertEqual(len(listed), plain)


if __name__ == "__main__":
    unittest.main()
