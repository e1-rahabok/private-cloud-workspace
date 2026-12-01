"""Tests of the sibling ref choice (R-WS-024): T-WS-024a.

  python -m unittest tools/test_sibling_refs.py
"""
import io
import os
import sys
import unittest
from contextlib import redirect_stdout
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sibling_refs as sr  # noqa: E402


def lookup_with(branches, failing=()):
    def lookup(repo, branch):
        if repo in failing:
            return 128, ""
        return (0, f"abc\trefs/heads/{branch}\n") if (repo, branch) in branches else (2, "")
    return lookup


class PickTest(unittest.TestCase):
    def test_a_sibling_with_the_branch_gives_the_branch(self):
        self.assertEqual(sr.pick_ref("agent-e2", "x", lookup_with({("agent-e2", "x")}), lambda r, b: True), "x")

    def test_a_sibling_without_the_branch_gives_main(self):
        self.assertEqual(sr.pick_ref("PCM-Adapter", "x", lookup_with({("agent-e2", "x")}), lambda r, b: True), "main")

    def test_an_empty_branch_gives_main_without_a_lookup(self):
        boom = mock.Mock(side_effect=AssertionError("no lookup"))
        self.assertEqual(sr.pick_ref("agent-e2", "", boom, boom), "main")

    def test_a_lookup_error_fails_and_names_the_repository(self):
        with self.assertRaises(sr.PickError) as cm:
            sr.pick_ref("agent-e2", "x", lookup_with(set(), failing={"agent-e2"}), lambda r, b: True)
        self.assertIn("agent-e2", str(cm.exception))

    def test_a_branch_that_lacks_main_fails_and_names_the_repository(self):
        with self.assertRaises(sr.PickError) as cm:
            sr.pick_ref("agent-e2", "x", lookup_with({("agent-e2", "x")}), lambda r, b: False)
        self.assertIn("agent-e2", str(cm.exception))
        self.assertIn("merge main", str(cm.exception))

    def test_every_failure_is_reported_in_one_run(self):
        with self.assertRaises(sr.PickError) as cm:
            sr.pick_all(["a", "b"], "x", lookup_with(set(), failing={"a", "b"}), lambda r, b: True)
        self.assertIn("a:", str(cm.exception))
        self.assertIn("b:", str(cm.exception))

    def test_the_output_names_the_ref_of_each_repository(self):
        refs = sr.pick_all(["agent-e2", "PCM-Adapter"], "x", lookup_with({("agent-e2", "x")}), lambda r, b: True)
        self.assertEqual(refs, {"agent-e2": "x", "PCM-Adapter": "main"})
        out = io.StringIO()
        with redirect_stdout(out), mock.patch.object(sr, "pick_all", return_value=refs), \
                mock.patch.object(sys, "argv", ["sibling_refs.py", "--branch", "x", "--repos", "agent-e2", "PCM-Adapter"]):
            self.assertEqual(sr.main(), 0)
        self.assertEqual(out.getvalue().splitlines(), ["agent-e2: x", "PCM-Adapter: main"])


if __name__ == "__main__":
    unittest.main()
