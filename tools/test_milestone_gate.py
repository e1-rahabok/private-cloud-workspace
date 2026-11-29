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


if __name__ == "__main__":
    unittest.main()
