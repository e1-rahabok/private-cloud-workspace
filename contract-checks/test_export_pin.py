"""Planted breaks for the fetch of isvara's pinned agent-e2 commit (contract-checks/export_pin.py, R-E2-098). Run:
python -m unittest discover -s contract-checks -p "test_*.py".
"""
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import export_pin as ep


def git(path, *args):
    return subprocess.run(["git", "-C", str(path), *args], capture_output=True, text=True, check=True).stdout.strip()


class Fixture:
    """A remote agent-e2 with two commits, a shallow clone at the second, and an isvara folder whose pin names the first."""

    def __init__(self):
        self.root = Path(tempfile.mkdtemp())
        remote = self.root / "remote"
        remote.mkdir()
        git(remote, "init", "-q", "-b", "main")
        git(remote, "config", "user.email", "t@example.com")
        git(remote, "config", "user.name", "t")
        git(remote, "config", "uploadpack.allowReachableSHA1InWant", "true")
        (remote / "a").write_text("1")
        git(remote, "add", "a")
        git(remote, "commit", "-q", "-m", "one")
        self.first = git(remote, "rev-parse", "HEAD")
        (remote / "a").write_text("2")
        git(remote, "commit", "-qam", "two")
        subprocess.run(["git", "clone", "-q", "--depth", "1", f"file://{remote}", str(self.root / "agent-e2")], check=True)
        (self.root / "isvara" / Path(ep.PIN_FILE).parent).mkdir(parents=True)

    def pin(self, commit):
        (self.root / "isvara" / ep.PIN_FILE).write_text(json.dumps({"agent_e2_commit": commit}), encoding="utf-8")


class PinFetch(unittest.TestCase):
    def test_a_shallow_clone_lacks_the_older_commit_and_the_fetch_adds_it(self):
        f = Fixture()
        self.assertFalse(ep.holds(f.root / "agent-e2", f.first))
        f.pin(f.first)
        self.assertEqual(ep.ensure(f.root), 0)
        self.assertTrue(ep.holds(f.root / "agent-e2", f.first))

    def test_a_full_clone_older_than_the_pin_stays_full_and_still_pulls(self):
        f = Fixture()
        remote, full = f.root / "remote", f.root / "full"
        subprocess.run(["git", "clone", "-q", f"file://{remote}", str(full)], check=True)
        git(full, "reset", "-q", "--hard", f.first)
        (remote / "a").write_text("3")
        git(remote, "commit", "-qam", "three")
        newer = git(remote, "rev-parse", "HEAD")
        shutil.rmtree(f.root / "agent-e2")
        full.rename(f.root / "agent-e2")
        f.pin(newer)
        self.assertEqual(ep.ensure(f.root), 0)
        self.assertEqual(git(f.root / "agent-e2", "rev-parse", "--is-shallow-repository"), "false")
        git(f.root / "agent-e2", "pull", "-q", "--ff-only")
        self.assertEqual(git(f.root / "agent-e2", "rev-parse", "HEAD"), newer)

    def test_a_shallow_clone_older_than_the_pin_still_pulls(self):
        f = Fixture()
        remote = f.root / "remote"
        (remote / "a").write_text("3")
        git(remote, "commit", "-qam", "three")
        newer = git(remote, "rev-parse", "HEAD")
        f.pin(newer)
        self.assertEqual(ep.ensure(f.root), 0)
        git(f.root / "agent-e2", "pull", "-q", "--ff-only")
        self.assertEqual(git(f.root / "agent-e2", "rev-parse", "HEAD"), newer)

    def test_a_pin_that_names_a_commit_the_remote_lacks_fails(self):
        f = Fixture()
        f.pin("0" * 40)
        self.assertEqual(ep.ensure(f.root), 1)

    def test_an_unreadable_pin_cannot_run(self):
        f = Fixture()
        (f.root / "isvara" / ep.PIN_FILE).write_text("not json", encoding="utf-8")
        self.assertEqual(ep.ensure(f.root), 2)

    def test_a_pin_without_a_commit_cannot_run(self):
        f = Fixture()
        f.pin("main")
        self.assertEqual(ep.ensure(f.root), 2)

    def test_no_isvara_clone_means_nothing_to_fetch(self):
        f = Fixture()
        (f.root / "isvara" / ep.PIN_FILE).unlink(missing_ok=True)
        shutil.rmtree(f.root / "isvara")
        self.assertEqual(ep.ensure(f.root), 0)


if __name__ == "__main__":
    unittest.main()
