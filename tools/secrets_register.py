"""Every secret the repositories name has a row in the secrets register (R-WS-030, T-WS-030a).

  python tools/secrets_register.py [--repos FOLDER] [--register FILE]

Reads the tracked files of each clone in FOLDER (default: next to this repository) for the names of secrets:
`secrets.NAME` in the workflows, `NAME=` in example environment files and service files, and NAME read from
the environment (`process.env.NAME`, `os.environ.get('NAME')`, `os.getenv('NAME')`). A name counts as a secret
when it ends in KEY, TOKEN, SECRET or PASSWORD. Each must appear in backticks in spec/design/secrets-register.md.
Names the platform supplies to every job and names that are not secrets are in EXEMPT, each with its reason.
Prints one FAIL line per name with no row. Exit 0: every name has a row. Exit 1: a name has none. Exit 2: no clone read.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

REPOS = ["private-cloud-workspace", "agent-e2", "PCM-Adapter", "private-cloud-manager", "isvara"]
SECRET_NAME = r"[A-Z][A-Z0-9_]*(?:KEY|TOKEN|SECRET|PASSWORD)"
EXEMPT = {
    "GITHUB_TOKEN": "the job's own token, created for each run and expiring with it",
    "GH_TOKEN": "the name the job's own token is passed under (R-WS-024)",
}
EXEMPT_PREFIX = {"GIT_CONFIG_KEY_": "git's configuration slots, not credentials"}
PATTERNS = [
    re.compile(r"secrets\.(" + SECRET_NAME + r")\b"),
    re.compile(r"^\s*(?:export\s+)?(" + SECRET_NAME + r")=", re.M),
    re.compile(r"process\.env\.(" + SECRET_NAME + r")\b"),
    re.compile(r"(?:environ\.get|getenv)\(\s*['\"](" + SECRET_NAME + r")['\"]"),
    re.compile(r"environ\[\s*['\"](" + SECRET_NAME + r")['\"]"),
]
# Test files plant fake names on purpose, so they are not read. isvara keeps its tests in qa/.
PLANTED = re.compile(r"(^|/)(test_[^/]*\.py|[^/]*\.test\.[mc]?[jt]sx?|tests?/|qa/)")
SCANNED = re.compile(r"(\.ya?ml|\.py|\.mjs|\.js|\.ts|\.tsx|\.sh|\.service|\.example|\.env)$")


def tracked(clone: Path) -> list[str]:
    out = subprocess.run(["git", "-C", str(clone), "ls-files"], capture_output=True, text=True, check=True).stdout
    return [f for f in out.split("\n") if f and SCANNED.search(f) and "node_modules/" not in f and not PLANTED.search(f)]


def names_in(clone: Path) -> dict[str, str]:
    """name -> one file that names it."""
    found: dict[str, str] = {}
    for f in tracked(clone):
        try:
            text = (clone / f).read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for pattern in PATTERNS:
            for name in pattern.findall(text):
                found.setdefault(name, f)
    return found


def exempt(name: str) -> bool:
    return name in EXEMPT or any(name.startswith(p) for p in EXEMPT_PREFIX)


def missing(clones: dict[str, Path], register: str) -> list[str]:
    problems = []
    seen: dict[str, str] = {}
    for repo, clone in clones.items():
        for name, where in names_in(clone).items():
            seen.setdefault(name, f"{repo}: {where}")
    for name, where in sorted(seen.items()):
        if not exempt(name) and f"`{name}`" not in register:
            problems.append(f"{name} ({where}) has no row in the secrets register")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    here = Path(__file__).resolve().parents[1]
    ap.add_argument("--repos", type=Path, default=here.parent)
    ap.add_argument("--register", type=Path, default=here / "spec" / "design" / "secrets-register.md")
    args = ap.parse_args()
    clones = {r: args.repos / r for r in REPOS if (args.repos / r / ".git").exists()}
    for r in REPOS:
        if r not in clones:
            print(f"NOT RUN {r}: no clone")
    if not clones:
        return 2
    problems = missing(clones, args.register.read_text(encoding="utf-8"))
    for p in problems:
        print("FAIL", p)
    print(f"Secrets register: {len(clones)} repositories read, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
