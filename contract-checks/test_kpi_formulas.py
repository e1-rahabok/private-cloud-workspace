"""Planted breaks for the formula part of check C1 (contract-checks/kpi_formulas.py): each one must fail and name the rule.

Reads the clones of agent-e2 and PCM-Adapter next to this repository, as the check does, and changes nothing in them.
Run: python -m unittest discover -s contract-checks -p "test_*.py"
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

import kpi_formulas as formulas
from knowledge_folder import knowledge_folder

REPOS = Path(__file__).resolve().parents[2]
AGENT_E2, ADAPTER = REPOS / "agent-e2", REPOS / "PCM-Adapter"


@unittest.skipUnless(AGENT_E2.is_dir() and ADAPTER.is_dir(), "needs the clones of agent-e2 and PCM-Adapter")
class PlantedBreaks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ADAPTER / "Management Pack" / "app"))
        formulas.stub_sdk()
        cls.knowledge = AGENT_E2 / knowledge_folder(AGENT_E2)

    def test_the_main_branches_agree(self):
        self.assertEqual(formulas.compare(formulas.CASES, self.knowledge), [])

    def test_threads_in_place_of_cores_fails(self):
        case = formulas.CASES[0]
        broken = case._replace(value=lambda m: m.cpu_monster_ratio(formulas.host(m, 128, 128, vcpus=64)))
        problems = formulas.compare([broken], self.knowledge)
        self.assertEqual(len(problems), 1)
        self.assertIn("Agent E2's rule gives 2.0", problems[0])

    def test_every_case_fails_on_another_result(self):
        for case in formulas.CASES:
            with self.subTest(case.rule):
                broken = case._replace(value=lambda m, c=case: c.value(m) + 1)
                self.assertEqual(len(formulas.compare([broken], self.knowledge)), 1)

    def test_a_missing_value_fails(self):
        broken = formulas.CASES[0]._replace(value=lambda m: None)
        self.assertEqual(len(formulas.compare([broken], self.knowledge)), 1)

    def test_a_changed_sentence_in_agent_e2_fails(self):
        for case in formulas.CASES:
            with self.subTest(case.rule):
                problems = formulas.compare([case._replace(quote=case.quote + " changed")], self.knowledge)
                self.assertEqual(len(problems), 1)
                self.assertIn("no longer says", problems[0])


if __name__ == "__main__":
    unittest.main()
