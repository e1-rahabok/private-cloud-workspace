# /// script
# requires-python = ">=3.10"
# ///
"""The agent-e2 commit that isvara's export pin names, and the means to have that commit in a clone (R-E2-098).

isvara takes Agent E2 as a snapshot: `build/website/book/export-pin.json` names the agent-e2 commit of its export.
The scope check compares isvara's flow names with the scope file at that commit, so the clone of agent-e2 has to hold it.

  python contract-checks/export_pin.py --repos <folder> [--fetch]

Prints the pinned commit. With --fetch, fetches it into <folder>/agent-e2 (depth 1 only in a shallow clone) when the clone lacks it.
Exit 0: the commit is held. Exit 1: it is not held, or the fetch failed. Exit 2: the pin cannot be read.
It prints nothing and fetches nothing when the folder has no isvara clone: only isvara's own run holds one.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

PIN_FILE = "build/website/book/export-pin.json"
SHA = re.compile(r"[0-9a-f]{40}")


def read_pin(isvara: Path) -> str:
    """The pinned commit of isvara's export; raises ValueError when the file or the commit is unreadable."""
    path = isvara / PIN_FILE
    try:
        commit = json.loads(path.read_text(encoding="utf-8")).get("agent_e2_commit")
    except (OSError, ValueError, AttributeError) as e:
        raise ValueError(f"cannot read {PIN_FILE} of isvara: {e}") from e
    if not isinstance(commit, str) or not SHA.fullmatch(commit):
        raise ValueError(f"{PIN_FILE} of isvara has no agent_e2_commit of 40 hex digits")
    return commit


def holds(agent_e2: Path, commit: str) -> bool:
    return subprocess.run(["git", "-C", str(agent_e2), "cat-file", "-e", f"{commit}^{{commit}}"],
                          capture_output=True).returncode == 0


def fetch(agent_e2: Path, commit: str) -> bool:
    """Fetch the commit into the clone, unless it holds it. True when the clone holds it afterwards.
    A shallow clone gets the one commit (depth 1); a full clone stays full, so a later pull still works."""
    if holds(agent_e2, commit):
        return True
    shallow = subprocess.run(["git", "-C", str(agent_e2), "rev-parse", "--is-shallow-repository"],
                             capture_output=True, text=True).stdout.strip() == "true"
    subprocess.run(["git", "-C", str(agent_e2), "fetch", "-q", *(["--depth", "1"] if shallow else []), "origin", commit])
    return holds(agent_e2, commit)


def ensure(repos: Path) -> int:
    """0: held (or no isvara clone). 1: not held after the fetch. 2: the pin cannot be read."""
    isvara = repos / "isvara"
    if not isvara.is_dir():
        return 0
    try:
        commit = read_pin(isvara)
    except ValueError as e:
        print(f"ERROR: {e}")
        return 2
    print(f"isvara's export pin names agent-e2 commit {commit}")
    if fetch(repos / "agent-e2", commit):
        print("agent-e2 clone holds it")
        return 0
    print(f"ERROR: the agent-e2 clone does not hold commit {commit}, and the fetch failed")
    return 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repos", type=Path, default=Path(__file__).resolve().parents[2], help="the folder that holds the clones")
    ap.add_argument("--fetch", action="store_true", help="fetch the commit when the clone lacks it")
    args = ap.parse_args()
    if args.fetch:
        return ensure(args.repos)
    isvara = args.repos / "isvara"
    if not isvara.is_dir():
        return 0
    try:
        commit = read_pin(isvara)
    except ValueError as e:
        print(f"ERROR: {e}")
        return 2
    print(commit)
    return 0 if holds(args.repos / "agent-e2", commit) else 1


if __name__ == "__main__":
    sys.exit(main())
