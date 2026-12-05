"""Planted breaks for check C4 (contract-checks/knowledge_export.py): each one must make the check fail and name the record.

Writes the export of the agent-e2 clone next to this repository once, then changes copies of it in a temporary folder.
Run: python -m unittest discover -s contract-checks -p "test_*.py"
"""
from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

import knowledge_export as c4

REPOS = Path(__file__).resolve().parents[2]
AGENT_E2 = REPOS / "agent-e2"


def read(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, data) -> None:
    path.write_text(json.dumps(data, indent=1), encoding="utf-8")


@unittest.skipUnless((AGENT_E2 / "project/tools/knowledge_export.py").is_file(), "needs the clone of agent-e2 with its export tool")
class PlantedBreaks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = Path(tempfile.mkdtemp())
        assert c4.write_export(AGENT_E2, cls.base / "export")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.base)

    def setUp(self):
        self.copy = Path(tempfile.mkdtemp()) / "export"
        shutil.copytree(self.base / "export", self.copy)

    def tearDown(self):
        shutil.rmtree(self.copy.parent)

    def records(self):
        path = self.copy / "ai-knowledge/records.json"
        return path, read(path)

    def test_the_export_of_main_passes(self):  # T-EXPORT-001a
        self.assertEqual(c4.check_export(self.copy), [])

    def test_a_record_without_internal_derive_fails_and_is_named(self):  # T-EXPORT-001a
        path, data = self.records()
        victim = data["records"][3]
        del victim["internal_derive"]
        write(path, data)
        problems = c4.check_export(self.copy)
        self.assertTrue(any(victim["id"] in p and "internal_derive" in p for p in problems), problems)

    def test_a_record_without_a_fingerprint_fails(self):  # T-EXPORT-001a
        path, data = self.records()
        victim = data["records"][0]
        del victim["fingerprint"]
        write(path, data)
        self.assertTrue(any(victim["id"] in p and "fingerprint" in p for p in c4.check_export(self.copy)))

    def test_a_field_the_schema_does_not_name_fails(self):  # T-EXPORT-002a
        path, data = self.records()
        data["records"][1]["tier"] = "new"
        write(path, data)
        self.assertTrue(any("tier" in p and "not in the schema" in p for p in c4.check_export(self.copy)))

    def test_a_related_link_to_a_missing_record_fails(self):  # T-EXPORT-001a
        path, data = self.records()
        data["records"][2]["related"].append("vsphere/no/such/file")
        write(path, data)
        self.assertTrue(any("vsphere/no/such/file" in p for p in c4.check_export(self.copy)))

    def test_a_copied_note_that_differs_from_its_record_fails(self):  # T-EXPORT-001a
        note = next((self.copy / "human-knowledge/notes").glob("*.md"))
        note.write_text(note.read_text(encoding="utf-8") + "one word more\n", encoding="utf-8")
        self.assertTrue(any(note.name in p and "fingerprint" in p for p in c4.check_export(self.copy)))

    def test_a_manifest_count_that_is_wrong_fails(self):  # T-EXPORT-001a
        path = self.copy / "manifest.json"
        data = read(path)
        data["ai_knowledge_records"] += 1
        write(path, data)
        self.assertTrue(any("ai_knowledge_records" in p for p in c4.check_export(self.copy)))

    def test_a_question_that_cites_a_missing_or_changed_knowledge_file_fails(self):  # T-EXPORT-001a
        path = self.copy / "questions/records.json"
        data = read(path)
        q = next(r for r in data["records"] if r["knowledge"])
        q["knowledge"][0]["fingerprint"] = "0" * 64
        write(path, data)
        self.assertTrue(any(q["id"] in p and "fingerprint" in p for p in c4.check_export(self.copy)))
        q["knowledge"][0] = {"id": "no/such/file", "fingerprint": "0" * 64}
        write(path, data)
        self.assertTrue(any(q["id"] in p and "no/such/file" in p for p in c4.check_export(self.copy)))

    def test_main_knowledge_is_optional_and_must_be_a_listed_file(self):  # T-E2-036e
        path = self.copy / "questions/records.json"
        data = read(path)
        q = next(r for r in data["records"] if r["knowledge"])
        q.pop("main_knowledge", None)
        write(path, data)
        self.assertEqual(c4.check_export(self.copy), [])
        q["main_knowledge"] = q["knowledge"][0]["id"]
        write(path, data)
        self.assertEqual(c4.check_export(self.copy), [])
        q["main_knowledge"] = "no/such/file"
        write(path, data)
        self.assertTrue(any(q["id"] in p and "main_knowledge" in p and "no/such/file" in p for p in c4.check_export(self.copy)))
        for bad in (5, [q["knowledge"][0]["id"]], {"id": q["knowledge"][0]["id"]}):
            q["main_knowledge"] = bad
            write(path, data)
            self.assertTrue(any(q["id"] in p and "main_knowledge" in p for p in c4.check_export(self.copy)), bad)

    def test_a_question_marked_as_citing_no_file_with_a_list_fails(self):  # T-EXPORT-001a
        path = self.copy / "questions/records.json"
        data = read(path)
        q = next(r for r in data["records"] if r["knowledge"])
        q["cites_no_file"] = True
        write(path, data)
        self.assertTrue(any(q["id"] in p and "cites_no_file" in p for p in c4.check_export(self.copy)))

    def test_a_changed_question_text_or_a_wrong_count_fails(self):  # T-EXPORT-001a
        path = self.copy / "questions/records.json"
        for field, bad in (("scenario_words", 1), ("longest_option_words", 1), ("options", 1), ("correct", 0), ("attachments", 99)):
            data = read(path)
            data["records"][0][field] = bad
            write(path, data)
            self.assertTrue(any(data["records"][0]["id"] in p and field in p for p in c4.check_export(self.copy)), field)
            write(path, read(self.base / "export/questions/records.json"))
        data = read(path)
        data["records"][0]["text"] = data["records"][0]["text"].replace("## Prompt\n", "## Prompt\nextra words here\n", 1)
        write(path, data)
        self.assertTrue(any("scenario_words" in p for p in c4.check_export(self.copy)))

    def test_a_question_listed_twice_fails(self):  # T-EXPORT-001a
        path = self.copy / "questions/records.json"
        data = read(path)
        data["records"].append(data["records"][0])
        write(path, data)
        self.assertTrue(any("listed twice" in p for p in c4.check_export(self.copy)))

    def test_isvaras_copy_of_the_schema_must_equal_this_one(self):  # T-EXPORT-001a
        isvara = Path(tempfile.mkdtemp())
        try:
            (isvara / "build/website/book/export").mkdir(parents=True)
            (isvara / c4.ISVARA_PIN).write_text("{}", encoding="utf-8")
            (isvara / c4.ISVARA_SCHEMA_COPY).write_bytes(c4.SCHEMA.read_bytes())
            self.assertEqual(c4.check_isvara_copy(isvara), [])
            (isvara / c4.ISVARA_SCHEMA_COPY).write_bytes(c4.SCHEMA.read_bytes() + b" ")
            self.assertEqual(len(c4.check_isvara_copy(isvara)), 1)
        finally:
            shutil.rmtree(isvara)


if __name__ == "__main__":
    unittest.main()
