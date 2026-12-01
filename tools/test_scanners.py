"""Planted breaks of the scanners every repository runs (R-WS-036, T-WS-036a).

  python -m unittest discover -s tools -p "test_scanners.py"

A requirements file with a version that has a known advisory must fail pip-audit, and pass again once the version is
replaced; a Python file with a medium or high report must fail bandit at medium severity, and pass once it is removed.
A scanner that is not installed fails the test: a scanner that cannot run never passes. The test needs the network
(pip-audit reads the advisory database) and `pip install pip-audit bandit`, which cross-repo.yml does.
"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


def run(args: list[str], cwd: Path) -> int:
    try:
        return subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=300).returncode
    except FileNotFoundError:
        return 127


class PlantedScanners(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def audit(self) -> int:
        return run([sys.executable, "-m", "pip_audit", "--no-deps", "--disable-pip", "-r", "requirements.txt"], self.dir)

    def bandit(self) -> int:
        return run([sys.executable, "-m", "bandit", "-r", ".", "-ll", "-q"], self.dir)

    def test_the_scanners_are_installed(self):
        for module in ("pip_audit", "bandit"):
            self.assertEqual(run([sys.executable, "-m", module, "--help"], self.dir), 0, f"{module} cannot run")

    def test_a_dependency_with_a_known_advisory_fails_and_passes_on_removing_it(self):
        req = self.dir / "requirements.txt"
        req.write_text("requests==2.19.0\n")
        self.assertNotEqual(self.audit(), 0)
        req.write_text("requests==2.34.2\n")
        self.assertEqual(self.audit(), 0)

    def test_a_medium_report_fails_bandit_and_passes_on_removing_it(self):
        code = self.dir / "planted.py"
        code.write_text("import subprocess\nsubprocess.call('ls ' + input(), shell=True)\n")
        self.assertNotEqual(self.bandit(), 0)
        code.unlink()
        (self.dir / "ok.py").write_text("print('ok')\n")
        self.assertEqual(self.bandit(), 0)

    def test_a_scanner_that_is_missing_fails(self):
        self.assertNotEqual(run(["no-such-scanner-xyz"], self.dir), 0)


if __name__ == "__main__":
    unittest.main()
