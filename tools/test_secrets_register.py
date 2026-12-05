"""Planted breaks for tools/secrets_register.py (R-WS-030, T-WS-030a). Run: python -m unittest discover -s tools -p "test_*.py"."""
import subprocess
import tempfile
import unittest
from pathlib import Path

import secrets_register as sr

WORKFLOW = "jobs:\n  a:\n    steps:\n      - run: x\n        env:\n          T: ${{ secrets.NEW_TOKEN }}\n          G: ${{ secrets.GITHUB_TOKEN }}\n"


def clone(files: dict[str, str]) -> tempfile.TemporaryDirectory:
    tmp = tempfile.TemporaryDirectory()
    for path, text in files.items():
        (Path(tmp.name) / path).parent.mkdir(parents=True, exist_ok=True)
        (Path(tmp.name) / path).write_text(text, encoding="utf-8")
    subprocess.run(["git", "init", "-q", tmp.name], check=True)
    subprocess.run(["git", "-C", tmp.name, "add", "-A"], check=True)
    return tmp


class PlantedSecrets(unittest.TestCase):
    def missing(self, files, register):
        with clone(files) as tmp:
            return sr.missing({"r": Path(tmp)}, register)

    def test_a_workflow_secret_with_no_row_fails_and_passes_with_one(self):
        files = {".github/workflows/w.yml": WORKFLOW}
        self.assertEqual(len(self.missing(files, "no rows")), 1)
        self.assertIn("NEW_TOKEN", self.missing(files, "no rows")[0])
        self.assertEqual(self.missing(files, "- **`NEW_TOKEN`**"), [])

    def test_the_jobs_own_token_needs_no_row(self):
        self.assertEqual(self.missing({".github/workflows/w.yml": "x: ${{ secrets.GITHUB_TOKEN }}\n"}, ""), [])

    def test_a_name_read_from_the_environment_in_code_fails(self):
        for text in ("process.env.SOME_API_KEY", "os.environ.get('SOME_API_KEY')", "os.getenv(\"SOME_API_KEY\")",
                     "os.environ['SOME_API_KEY']"):
            ext = "ts" if text.startswith("process") else "py"
            self.assertEqual(len(self.missing({f"a.{ext}": text + "\n"}, "")), 1, text)

    def test_a_name_in_an_example_environment_file_fails(self):
        self.assertEqual(len(self.missing({"deploy/x.env.example": "DB_PASSWORD=\n"}, "")), 1)

    def test_a_name_that_is_not_a_secret_is_ignored(self):
        self.assertEqual(self.missing({"a.py": "os.environ.get('PCM_HOST')\n"}, ""), [])

    def test_a_test_file_that_plants_a_name_is_not_read(self):
        self.assertEqual(self.missing({"tools/test_x.py": "os.getenv('PLANTED_API_KEY')\n"}, ""), [])
        self.assertEqual(self.missing({"a/x.test.mjs": "process.env.PLANTED_API_KEY\n"}, ""), [])
        self.assertEqual(self.missing({"qa/protection-burst.mjs": "process.env.PLANTED_API_KEY\n"}, ""), [])

    def test_this_repository_passes_with_its_own_register(self):
        here = Path(__file__).resolve().parents[1]
        register = (here / "spec" / "design" / "secrets-register.md").read_text(encoding="utf-8")
        self.assertEqual(sr.missing({"w": here}, register), [])


if __name__ == "__main__":
    unittest.main()
