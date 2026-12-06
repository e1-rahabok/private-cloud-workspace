"""Every requirement that waits for after release 1.0 is named in ROADMAP.md (R-WS-046).

A requirement whose "Milestone:" line says "after release 1.0" must have its ID in the section "After release 1.0" of
ROADMAP.md, as a single ID or inside a range such as "R-ADP-013 to R-ADP-017", or be on the exemption list below with a reason.
A repository that CI does not read is reported as not run, never as checked.

    python tools/roadmap_coverage.py                                              # read every repository
    python tools/roadmap_coverage.py --repos agent-e2 PCM-Adapter private-cloud-manager    # CI

tools/spec_check.py calls problems() in CI, so the workspace's workflow file needs no new step; tools/test_roadmap_coverage.py plants each break (T-WS-046a, T-WS-046b).
Exit 0: no problem. Exit 1: a requirement is not named, or an exemption has no reason. Exit 2: a clone is missing.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from requirement_files import add_repos_argument, files

ROOT = Path(__file__).resolve().parents[1]
# ID -> reason it needs no line in ROADMAP.md. Empty: the twelve the audit of 2026-12-06 found are named there instead.
EXEMPT: dict[str, str] = {}

ID = r"R-[A-Z0-9]+-\d{3}"
REQ = re.compile(rf"^### ({ID}) (.+)$", re.M)
RANGE = re.compile(rf"\b(R-[A-Z0-9]+)-(\d{{3}}) to (R-[A-Z0-9]+)-(\d{{3}})\b")
SINGLE = re.compile(rf"\b({ID})\b")
MILESTONE_LINE = re.compile(r"^Milestone: (.+)$", re.M)


def after_section(roadmap: str) -> str:
    """The text of the section '## After release 1.0', up to the next '## ' heading."""
    m = re.search(r"^## After release 1\.0\s*$", roadmap, re.M)
    if not m:
        return ""
    return re.split(r"^## ", roadmap[m.end():], maxsplit=1, flags=re.M)[0]


def named_ids(section: str) -> set[str]:
    out = set(SINGLE.findall(section))
    for prefix, a, prefix2, b in RANGE.findall(section):
        if prefix == prefix2:
            out |= {f"{prefix}-{n:03d}" for n in range(int(a), int(b) + 1)}
    return out


def waiting(text: str) -> list[tuple[str, str]]:
    """The (ID, title) of each requirement in a file whose Milestone line says after release 1.0."""
    parts = REQ.split(text)
    out = []
    for i in range(1, len(parts), 3):
        m = MILESTONE_LINE.search(parts[i + 2])
        if m and m.group(1).lower().startswith("after release 1.0"):
            out.append((parts[i], parts[i + 1].strip()))
    return out


def problems(roadmap: str, requirement_files: list[tuple[str, str]], exempt: dict[str, str] | None = None) -> list[str]:
    """requirement_files: (name, text) pairs. Returns what is wrong, one line each."""
    exempt = EXEMPT if exempt is None else exempt
    named = named_ids(after_section(roadmap))
    out = [f"exemption {i} has no reason" for i, why in exempt.items() if not why.strip()]
    for name, text in requirement_files:
        for rid, title in waiting(text):
            if rid not in named and rid not in exempt:
                out.append(f"{rid} ({title}) in {name} waits for after release 1.0 and the section After release 1.0 of ROADMAP.md does not name it")
    return out


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    add_repos_argument(ap)
    args = ap.parse_args(argv)
    req_files, unread, missing = files(args.repos)
    for repo in missing:
        print(f"ERROR no clone of {repo} next to the workspace")
    if missing:
        return 2
    roadmap = (ROOT / "ROADMAP.md").read_text(encoding="utf-8")
    found = problems(roadmap, [(f.name, f.path.read_text(encoding="utf-8")) for f in req_files])
    for p in found:
        print(f"FAIL {p}")
    if unread:
        print(f"NOT RUN for {', '.join(unread)}: their requirements were not read")
    print(f"roadmap coverage: {len(found)} problem(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
