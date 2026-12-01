"""Planted breaks for tools/tutorial_check.py (T-WS-034b, T-WS-034c). Run: python -m unittest discover -s tools -p "test_*.py"."""
import unittest

import tutorial_check as tc

RULES = "# CLAUDE.md\n\n## Need\n\n- a\n\n## QA\n\n- b\n\n## Spending\n"


class TemplateHeadings(unittest.TestCase):
    def test_equal_headings_pass(self):
        self.assertEqual(tc.template_problems(RULES, RULES.replace("- a", "- <a>")), [])

    def test_a_missing_section_fails_and_is_named(self):
        got = tc.template_problems(RULES, "# T\n\n## Need\n\n## Spending\n")
        self.assertEqual(got, ["templates/CLAUDE.md lacks the section 'QA' of CLAUDE.md"])

    def test_an_extra_section_fails(self):
        got = tc.template_problems(RULES, RULES + "\n## How to think\n")
        self.assertEqual(len(got), 1)
        self.assertIn("How to think", got[0])

    def test_another_order_fails(self):
        got = tc.template_problems(RULES, "# T\n\n## QA\n\n## Need\n\n## Spending\n")
        self.assertEqual(got, ["templates/CLAUDE.md holds the sections of CLAUDE.md in another order"])

    def test_a_heading_inside_a_code_fence_is_not_a_section(self):
        self.assertEqual(tc.headings("## A\n\n```\n## B\n```\n"), ["A"])

    def test_the_real_template_matches(self):
        self.assertEqual(tc.problems(), [])


class StaleRoles(unittest.TestCase):
    def test_two_sessions_fails(self):
        self.assertEqual(len(tc.stale_problems("c.md", "the two sessions forbid it")), 1)

    def test_two_kinds_of_session_fails(self):
        self.assertEqual(len(tc.stale_problems("c.md", "memory and the Two kinds of session")), 1)

    def test_other_twos_pass(self):
        self.assertEqual(tc.stale_problems("c.md", "Two kinds of requirement. Two roles held for one day."), [])


class StaleTitles(unittest.TestCase):
    def test_a_title_with_two_agents_fails(self):
        self.assertEqual(len(tc.title_problems("c.md", "# 19. From two agents to many\n\ntext\n")), 1)

    def test_a_readme_row_with_two_agents_fails_but_its_file_name_does_not(self):
        row = "| [19. From two agents to many](19-from-two-agents-to-many.md) | x | 15 min |"
        self.assertEqual(len(tc.title_problems("README.md", row)), 1)
        ok = "| [19. From three roles to many agents](19-from-two-agents-to-many.md) | x | 15 min |"
        self.assertEqual(tc.title_problems("README.md", ok), [])

    def test_body_text_is_not_a_title(self):
        self.assertEqual(tc.title_problems("c.md", "# T\n\n- Two agents change the same file.\n"), [])


if __name__ == "__main__":
    unittest.main()
