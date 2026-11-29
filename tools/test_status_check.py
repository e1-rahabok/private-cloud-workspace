"""Planted breaks for tools/status_check.py (R-WS-016, T-WS-016a). Run: python -m unittest discover -s tools -p "test_*.py"."""
import unittest

import status_check as sc

GOOD = """### M1 First: done

- [x] Work.
- [x] Review: the author reviewed M1.

### M2 Second

- [ ] Work.
"""
ALT = "Release 1.0 milestones and what each depends on: M1 done; M2 in progress"
PAGE = f"![{ALT}](images/roadmap.svg)\n"


class StatusCheck(unittest.TestCase):
    def test_done_milestone_with_every_line_ticked_passes(self):
        self.assertEqual(sc.unticked_in_done(GOOD), [])

    def test_done_milestone_with_an_unticked_line_fails(self):
        problems = sc.unticked_in_done(GOOD.replace("- [x] Work.", "- [ ] Work."))
        self.assertEqual(len(problems), 1)
        self.assertIn("M1", problems[0])

    def test_open_milestone_may_have_unticked_lines(self):
        self.assertEqual(sc.unticked_in_done(GOOD), [])

    def test_half_numbered_milestone_after_a_done_one_keeps_its_own_lines(self):
        roadmap = GOOD.replace("### M2 Second", "### M1.5 Inserted\n\n- [ ] Its work.\n\n### M2 Second")
        self.assertEqual(sc.unticked_in_done(roadmap), [])

    def test_matching_image_and_description_pass(self):
        self.assertEqual(sc.image_problems(PAGE, "<svg a/>", "<svg a/>", ALT), [])

    def test_image_that_shows_another_state_fails(self):
        self.assertEqual(len(sc.image_problems(PAGE, "<svg old/>", "<svg new/>", ALT)), 1)

    def test_description_that_names_another_state_fails(self):
        self.assertEqual(len(sc.image_problems(PAGE, "<svg a/>", "<svg a/>", ALT.replace("M2 in progress", "M2 not started"))), 1)

    def test_missing_description_fails(self):
        self.assertEqual(len(sc.image_problems("no image", "<svg a/>", "<svg a/>", ALT)), 1)


if __name__ == "__main__":
    unittest.main()
