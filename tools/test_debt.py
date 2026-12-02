"""Test-debt check (R-WS-020, DESIGN-8).

Lists every test scenario line that reads "to write" or "to extend", with its requirement, its milestone and its
file, grouped by milestone, and fails a milestone that has gone to review or is done while one is on the list:

- a milestone from M5 on, for its own scenarios;
- the switch-over, M7, for the scenarios of M4, M5, M6 and M7.

A lab scenario that waits for M8 reads "not run before M8", never "to write", so it is not on the list.
Requirement files are read from every repository (tools/requirement_files.py); a repository not read is reported as not run.

    python tools/test_debt.py                                                      # all repositories
    python tools/test_debt.py --repos agent-e2 PCM-Adapter private-cloud-manager   # CI of the workspace
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import milestone_review as review
from requirement_files import ReqFile, add_repos_argument, files

ROOT = Path(__file__).resolve().parents[1]
FIRST_CHECKED = 5  # the first milestone whose own review the check guards
SWITCH_OVER = 7
SWITCH_OVER_FROM = 4
SCENARIO_LINE = re.compile(r"^- (T-[A-Z0-9]+-\d{3}[a-z]) \(.*$", re.M)
DEBT = re.compile(r"\bto (?:write|extend)\b")


def number(mid: str) -> int:
    return int(re.match(r"M(\d+)", mid).group(1))


def status(line: str) -> str:
    """The parenthetical after the scenario ID, where the scenario says how it is tested; its text is not read."""
    start = line.index("(")
    depth = 0
    for i in range(start, len(line)):
        depth += {"(": 1, ")": -1}.get(line[i], 0)
        if depth == 0:
            return line[start: i + 1]
    return line[start:]


def debts(req_files: list[ReqFile], reqs: dict[str, dict]) -> list[dict]:
    """Every scenario line that reads "to write" or "to extend", with its requirement, file and milestone."""
    ms = review.milestones(reqs)
    owner = {r: mid for mid, (_, ids) in ms.items() for r in ids}
    out = []
    for rf in req_files:
        text = rf.path.read_text(encoding="utf-8")
        heads = list(review.REQ.finditer(text))
        for i, h in enumerate(heads):
            body = text[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(text)].split("\n## ", 1)[0]
            if h.group(2).startswith("Dropped:"):
                continue
            for m in SCENARIO_LINE.finditer(body):
                if DEBT.search(status(m.group(0))):
                    out.append({"scenario": m.group(1), "req": h.group(1), "file": rf.name,
                                "milestone": owner.get(h.group(1), "after release 1.0")})
    return out


def failures(found: list[dict], sections: dict[str, dict]) -> list[str]:
    problems = []
    for d in found:
        mid = d["milestone"]
        if mid not in sections:
            continue
        for gate in [mid] + ([f"M{SWITCH_OVER}"] if SWITCH_OVER_FROM <= number(mid) <= SWITCH_OVER else []):
            s = sections.get(gate)
            if not s or not (s["review"] or s["done"]):
                continue
            if number(gate) >= FIRST_CHECKED:
                who = f"{gate} is {'done' if s['done'] else 'in review'}" + ("" if gate == mid else f" and {mid} has a scenario to write")
                problems.append(f"{d['scenario']} ({d['req']}, {mid}, {d['file']}) reads to write or to extend, but {who}")
    return sorted(set(problems))


def render(found: list[dict]) -> str:
    groups: dict[str, list[dict]] = {}
    for d in found:
        groups.setdefault(d["milestone"], []).append(d)
    lines = []
    for mid in sorted(groups, key=lambda k: (number(k) if k.startswith("M") else 999, k)):
        lines.append(f"{mid}: {len(groups[mid])} scenario(s) to write or to extend")
        lines += [f"  {d['scenario']} ({d['req']}, {d['file']})" for d in groups[mid]]
    return "\n".join(lines) or "No scenario reads to write or to extend."


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    add_repos_argument(ap)
    args = ap.parse_args(argv)
    req_files, unread, missing = files(args.repos)
    if missing:
        print(f"test debt: no clone of {', '.join(missing)}; the check could not run")
        return 1
    reqs = review.requirements(req_files)
    sections = review.roadmap_sections((ROOT / "ROADMAP.md").read_text(encoding="utf-8"))
    found = debts(req_files, reqs)
    print(render(found))
    for repo in unread:
        print(f"not run: the requirements of {repo} were not read")
    problems = failures(found, sections)
    for p in problems:
        print(f"FAIL: {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
