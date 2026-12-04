"""Every repository holds the same CLAUDE.md as this workspace, and its own CLAUDE-PROJECT.md (DESIGN-22).

CLAUDE.md is the method, for any project; CLAUDE-PROJECT.md is the repository's own rules. The clones sit
next to this repository, as for contract-checks/run_all.py.

    python tools/claude_md_copies.py                         # the four child repositories
    python tools/claude_md_copies.py agent-e2 PCM-Adapter    # only these (the workspace CI does not check out isvara)

Exit 0 when every copy is equal, 1 when one differs or a file is missing, 2 when a clone is missing.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import core_rules

ROOT = Path(__file__).resolve().parents[1]
REPOS = ["agent-e2", "PCM-Adapter", "private-cloud-manager", "isvara"]


SECTION_REF = re.compile(r"(CLAUDE(?:-PROJECT)?\.md)(?:\]\((?!http)[^)]*\))?`?,? section ([A-Z][A-Za-z ]+?)(?=[ ,.;:)]| and |$)")
SCANNED = ["method", "spec/requirements", "spec/design", "tutorial"]
SKIPPED = {"rules-trim-proposal.md", "rules-trim-map.md", "16-case-study.md"}  # records of the trim itself


def stale_sections(root: Path = ROOT) -> list[str]:
    """Section references to CLAUDE.md or CLAUDE-PROJECT.md whose heading no longer exists."""
    heads = {n: set(re.findall(r"^#+ (.+?)\s*$", (root / n).read_text(encoding="utf-8"), re.M))
             for n in ("CLAUDE.md", "CLAUDE-PROJECT.md")}
    out = []
    for d in SCANNED:
        for f in sorted((root / d).rglob("*.md")):
            if f.name in SKIPPED:
                continue
            for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                for m in SECTION_REF.finditer(line):
                    if m.group(2).strip() not in heads[m.group(1)]:
                        out.append(f"{f.relative_to(root)}:{i} cites section {m.group(2).strip()} of {m.group(1)}, which has no such heading")
    return out


def main(names: list[str]) -> int:
    method = (ROOT / "CLAUDE.md").read_bytes()
    problems = missing = 0
    for p in core_rules.problems(method.decode("utf-8")):  # the core stays short and names its checks (R-WS-041)
        print(f"FAIL {p}")
        problems += 1
    for p in stale_sections():
        print(f"FAIL {p}")
        problems += 1
    for name in names or REPOS:
        repo = ROOT.parent / name
        if not repo.is_dir():
            print(f"NOT RUN {name}: no clone at {repo}")
            missing += 1
            continue
        copy = repo / "CLAUDE.md"
        if not copy.is_file():
            print(f"FAIL {name}: no CLAUDE.md")
            problems += 1
        elif copy.read_bytes() != method:
            print(f"FAIL {name}: CLAUDE.md differs from the workspace's; copy the workspace's file")
            problems += 1
        if not (repo / "CLAUDE-PROJECT.md").is_file():
            print(f"FAIL {name}: no CLAUDE-PROJECT.md")
            problems += 1
    print(f"claude_md: {len(names or REPOS) - missing} repositories checked, {problems} problem(s)")
    return 1 if problems else 2 if missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
