"""Planted breaks for the numbering rule of tools/milestone_gate.py (DESIGN-21)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import milestone_gate as gate  # noqa: E402


def ms(*ids):
    return [{"id": i, "title": "x", "done": False, "files": [], "next": None} for i in ids]


class Numbering(unittest.TestCase):
    def test_whole_numbers_in_order_pass(self):
        self.assertEqual(gate.structure(ms("M1", "M2", "M3")), [])

    def test_half_number_between_two_passes(self):
        self.assertEqual(gate.structure(ms("M1", "M2", "M3", "M3.5", "M4")), [])

    def test_gap_fails(self):
        self.assertTrue(gate.structure(ms("M1", "M3")))

    def test_m0_fails(self):
        self.assertTrue(gate.structure(ms("M0", "M1")))

    def test_half_number_before_m1_fails(self):
        self.assertTrue(gate.structure(ms("M0.5", "M1")))

    def test_half_number_out_of_place_fails(self):
        self.assertTrue(gate.structure(ms("M1", "M2", "M1.5")))

    def test_two_half_numbers_must_rise(self):
        self.assertEqual(gate.structure(ms("M1", "M1.5", "M1.7", "M2")), [])
        self.assertTrue(gate.structure(ms("M1", "M1.7", "M1.5", "M2")))


class InReview(unittest.TestCase):
    """A milestone waiting for the author's review does not block the next one (R-WS-021)."""

    def rows(self, *flags):
        return [{"id": f"M{n}", "title": "x", "done": d, "review": r, "files": [], "next": None}
                for n, (d, r) in enumerate(flags, 1)]

    def test_open_milestone_skips_a_milestone_in_review(self):
        self.assertEqual(gate.open_milestone(self.rows((True, False), (False, True), (False, False))), 2)

    def test_open_milestone_is_the_one_in_review_when_nothing_follows(self):
        self.assertIsNone(gate.open_milestone(self.rows((True, False), (False, True))))

    def test_heading_with_in_review_is_read_as_review(self):
        text = "### M1 Tutorial: in review\n- [ ] x\n### M2 Next\n- [ ] y\n"
        old = gate.ROOT
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "ROADMAP.md").write_text(text, encoding="utf-8")
            gate.ROOT = Path(d)
            try:
                got = gate.milestones()
            finally:
                gate.ROOT = old
        self.assertEqual([m["review"] for m in got], [True, False])
        self.assertEqual(gate.open_milestone(got), 1)


if __name__ == "__main__":
    unittest.main()
