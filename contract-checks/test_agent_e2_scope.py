"""Planted breaks for check C6 (contract-checks/agent_e2_scope.py, R-E2-044, R-E2-046, T-E2-044a, T-E2-044b, T-E2-046a): each break fails and names
what is wrong, and the shipped scope file passes against agent-e2's own flow files. Run: python -m unittest discover -s contract-checks -p "test_*.py".
"""
import copy
import tempfile
import unittest
from pathlib import Path

import yaml

import agent_e2_scope as c6

FLOWS = {"a/troubleshooting/one": "troubleshooting", "a/two-health-check": "health-check"}
IDS = set(FLOWS) | {"a/file-x"}
GOOD = {
    "answered_with_flow": [
        {"id": "one", "question": "q", "object": "VirtualMachine", "kind": "troubleshooting", "flow": "a/troubleshooting/one", "entered_from": [], "hands_off_to": [], "examples": ["w"]},
        {"id": "two", "question": "q", "object": "VirtualMachine", "kind": "health-check", "flow": "a/two-health-check", "entered_from": [], "hands_off_to": [], "examples": ["w"]},
    ],
    "answered_from_knowledge": [{"id": "k", "question": "q", "files": ["a/file-x"], "examples": ["w"]}],
    "thin": [{"id": "t", "what": "w", "holds": "h", "source": "s"}],
    "outside_scope": [{"id": "o", "what": "w", "examples": ["w"], "source": "s", "answer": "a"}],
}


def check(scope, flows=FLOWS):
    return c6.check_scope(scope, flows, IDS, Path(tempfile.gettempdir()))


def broken(edit):
    s = copy.deepcopy(GOOD)
    edit(s)
    return check(s)


class PlantedBreaks(unittest.TestCase):
    def test_a_good_scope_passes(self):
        self.assertEqual(check(GOOD), [])

    def test_a_flow_file_without_an_entry_fails(self):
        out = check(GOOD, {**FLOWS, "a/troubleshooting/new": "troubleshooting"})
        self.assertEqual(out, ["flow file a/troubleshooting/new has no entry in scope.yaml"])

    def test_an_entry_naming_a_missing_flow_fails(self):
        out = broken(lambda s: s["answered_with_flow"][0].update(flow="a/troubleshooting/gone"))
        self.assertTrue(any("names flow a/troubleshooting/gone" in m for m in out), out)

    def test_a_missing_field_fails(self):
        out = broken(lambda s: s["thin"][0].pop("source"))
        self.assertTrue(any("thin entry t has no source" in m for m in out), out)

    def test_an_outside_scope_entry_without_an_answer_fails(self):
        out = broken(lambda s: s["outside_scope"][0].pop("answer"))
        self.assertTrue(any("outside_scope entry o has no answer" in m for m in out), out)

    def test_another_top_level_key_fails(self):
        out = broken(lambda s: s.update(meta={"id": "x"}))
        self.assertTrue(any("key meta" in m for m in out), out)

    def test_a_missing_list_fails(self):
        out = broken(lambda s: s.pop("outside_scope"))
        self.assertTrue(any("no list outside_scope" in m for m in out), out)

    def test_an_entry_naming_a_missing_file_fails(self):
        out = broken(lambda s: s["answered_from_knowledge"][0].update(files=["a/gone"]))
        self.assertTrue(any("file a/gone" in m for m in out), out)

    def test_two_entries_for_one_flow_fail(self):
        def edit(s):
            e = copy.deepcopy(s["answered_with_flow"][0])
            e["id"] = "one-again"
            s["answered_with_flow"].append(e)
        out = broken(edit)
        self.assertTrue(any("a/troubleshooting/one has 2 entries" in m for m in out), out)


class CallerNames(unittest.TestCase):
    ENTRY_FLOWS = set(FLOWS)

    def names(self, text):
        return c6.named_flows(text, FLOWS, self.ENTRY_FLOWS) - self.ENTRY_FLOWS

    def test_a_caller_naming_an_entry_passes(self):
        self.assertEqual(self.names("see vsphere/x/y and a/troubleshooting/one"), set())

    def test_a_caller_naming_a_flow_with_no_entry_fails(self):
        self.assertEqual(self.names("calls vsphere/technology/cpu/troubleshooting/cpu-gone"),
                         {"vsphere/technology/cpu/troubleshooting/cpu-gone"})

    def test_a_health_check_name_with_no_entry_fails(self):
        self.assertEqual(self.names("runs vsphere/object-types/host/host-health-check"),
                         {"vsphere/object-types/host/host-health-check"})

    def test_a_placeholder_is_not_a_flow_name(self):
        self.assertEqual(self.names("guest-os/system/troubleshooting/x"), set())


class CallerNotes(unittest.TestCase):
    """R-E2-046, T-E2-046a: each caller's note on how it calls Agent E2 exists and links the service contract and the scope file."""
    API = "https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/requirements/agent-e2-api.md"
    SCOPE = "https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/catalog/scope.yaml"

    def repo(self, name, text):
        root = Path(tempfile.mkdtemp()) / name
        if text is not None:
            path = root / c6.CALLER_NOTES[name]
            path.parent.mkdir(parents=True)
            path.write_text(text, encoding="utf-8")
        else:
            root.mkdir(parents=True)
        return root

    def test_a_note_with_both_links_passes(self):
        for name in c6.CALLER_NOTES:
            self.assertEqual(c6.note_problems(self.repo(name, f"[a]({self.API}) and [b]({self.SCOPE})")), [])

    def test_a_missing_note_fails(self):
        for name in c6.CALLER_NOTES:
            out = c6.note_problems(self.repo(name, None))
            self.assertEqual(len(out), 1)
            self.assertIn("is missing", out[0])

    def test_a_note_without_the_service_contract_link_fails(self):
        out = c6.note_problems(self.repo("isvara", f"[b]({self.SCOPE})"))
        self.assertEqual(len(out), 1)
        self.assertIn("agent-e2-api.md", out[0])

    def test_a_note_without_the_scope_link_fails(self):
        out = c6.note_problems(self.repo("private-cloud-manager", f"[a]({self.API})"))
        self.assertEqual(len(out), 1)
        self.assertIn("scope.yaml", out[0])

    def test_a_repository_with_no_note_named_has_no_problem(self):
        self.assertEqual(c6.note_problems(self.repo("isvara", "x").parent / "PCM-Adapter"), [])

    def test_the_shipped_notes_pass_in_the_clones(self):
        base = Path(__file__).resolve().parents[2]
        for name in c6.CALLER_NOTES:
            if not (base / name / c6.CALLER_NOTES[name]).is_file():
                self.skipTest(f"{name} clone has no note yet")
            self.assertEqual(c6.note_problems(base / name), [])


class ShippedFile(unittest.TestCase):
    def test_the_shipped_scope_passes_in_the_clone(self):
        agent_e2 = Path(__file__).resolve().parents[2] / "agent-e2"
        path = agent_e2 / "ai-knowledge" / "catalog" / "scope.yaml"
        if not path.is_file():
            self.skipTest("agent-e2 clone has no scope.yaml")
        flows, ids = c6.knowledge_files(agent_e2)
        scope = yaml.safe_load(path.read_text(encoding="utf-8"))
        self.assertEqual(c6.check_scope(scope, flows, ids, agent_e2 / "ai-knowledge"), [])


if __name__ == "__main__":
    unittest.main()
