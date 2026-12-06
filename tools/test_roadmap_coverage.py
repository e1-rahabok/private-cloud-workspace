"""Planted breaks for tools/roadmap_coverage.py (R-WS-046, T-WS-046a and T-WS-046b). Run: python -m unittest discover -s tools -p "test_*.py"."""
import unittest

import roadmap_coverage as rc

ROADMAP = """### M4 Reading: in progress

- [ ] A line that names R-X-003.

## After release 1.0

- A line that names R-X-001 and a range R-X-010 to R-X-012.

## Notes

- R-X-099 is named after the section.
"""


def req(rid: str, milestone: str = "after release 1.0 (SCOPE-17).") -> str:
    return f"### {rid} Title of {rid}\n\nWhy: a reason.\n\nMilestone: {milestone}\n\n- Given a thing\n"


class Coverage(unittest.TestCase):
    def check(self, *texts, exempt=None):
        return rc.problems(ROADMAP, [(f"f{i}.md", t) for i, t in enumerate(texts)], exempt or {})

    def test_planted_gap_fails_and_names_the_id(self):
        found = self.check(req("R-X-002"))
        self.assertEqual(len(found), 1)
        self.assertIn("R-X-002", found[0])

    def test_single_and_range_mentions_pass(self):
        self.assertEqual(self.check(req("R-X-001"), req("R-X-010"), req("R-X-011"), req("R-X-012")), [])

    def test_range_ends_are_inclusive_and_the_next_id_is_not_named(self):
        self.assertEqual(len(self.check(req("R-X-013"))), 1)

    def test_an_id_named_only_in_a_milestone_section_fails(self):
        self.assertEqual(len(self.check(req("R-X-003"))), 1)

    def test_an_id_named_after_the_section_fails(self):
        self.assertEqual(len(self.check(req("R-X-099"))), 1)

    def test_a_requirement_of_a_milestone_is_not_listed(self):
        self.assertEqual(self.check(req("R-X-002", "M4.")), [])

    def test_the_phrase_outside_the_milestone_line_is_not_listed(self):
        text = "### R-X-002 Title\n\nWhy: it waits until after release 1.0.\n\nMilestone: M4.\n"
        self.assertEqual(self.check(text), [])

    def test_an_exemption_with_a_reason_passes_and_without_fails(self):
        self.assertEqual(self.check(req("R-X-002"), exempt={"R-X-002": "a reason"}), [])
        self.assertEqual(len(self.check(req("R-X-002"), exempt={"R-X-002": " "})), 1)

    def test_a_roadmap_with_no_section_names_nothing(self):
        found = rc.problems("### M1 First\n", [("f.md", req("R-X-001"))], {})
        self.assertEqual(len(found), 1)


class RealRoadmap(unittest.TestCase):
    def test_the_items_of_the_audit_are_named(self):
        text = (rc.ROOT / "ROADMAP.md").read_text(encoding="utf-8")
        named = rc.named_ids(rc.after_section(text))
        for rid in ["R-ADP-013", "R-ADP-014", "R-ADP-015", "R-ADP-016", "R-ADP-017", "R-ADP-024", "R-E2-005",
                    "R-LAB-001", "R-LAB-002", "R-LAB-003", "R-LAB-004", "R-LIVE-034"]:
            self.assertIn(rid, named)


if __name__ == "__main__":
    unittest.main()
