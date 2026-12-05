"""Tests of tools/core_rules.py: each planted break fails (R-WS-041)."""
import unittest

import core_rules

GOOD = "# T\n\n1. One. Checked by: a.\n2. Two. Checked by: b.\n"


class CoreRules(unittest.TestCase):
    def test_good_core_passes(self):
        self.assertEqual(core_rules.problems(GOOD), [])

    def test_rule_without_check_fails(self):
        self.assertTrue(core_rules.problems(GOOD + "3. Three.\n"))

    def test_too_many_lines_fails(self):
        text = GOOD + "".join(f"{n}. R. Checked by: x.\n" for n in range(3, 50))
        self.assertTrue(any("lines" in p for p in core_rules.problems(text)))

    def test_too_many_words_fails(self):
        text = GOOD + "3. " + "word " * 900 + "Checked by: x.\n"
        self.assertTrue(any("words" in p for p in core_rules.problems(text)))

    def test_real_total_within_budget(self):
        self.assertLessEqual(core_rules.total_words(), core_rules.MAX_TOTAL_WORDS)

    def test_real_core_passes(self):
        self.assertEqual(core_rules.problems((core_rules.ROOT / "CLAUDE.md").read_text(encoding="utf-8")), [])


if __name__ == "__main__":
    unittest.main()
