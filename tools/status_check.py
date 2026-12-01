"""Check that ROADMAP.md is the one source of milestone status (R-WS-016, DESIGN-33).

- A milestone whose heading ends with `: done` or `: in review` has no unticked work line, except one that says `Waiting for the author:` (R-WS-022).
- A ticked work line of a milestone that is not done holds its QA mark: `QA:` with a link to QA's report, `QA: none, specification only`, `QA: passed before the repository reset of 2026-12-01`, or `QA: waived by the author` with a date and a reason (ROADMAP.md, Rules of the milestones).
- The roadmap image and its description in ROADMAP.md equal what tools/diagrams.py draws from the headings.

    python tools/status_check.py        # exit 1 on any problem
"""
from __future__ import annotations

import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ROOT = HERE.parent

import diagrams  # noqa: E402

HEADING = re.compile(r"^### (M\d+(?:\.\d+)?) (.+?)\s*$", re.M)
ALT = re.compile(r"!\[(Release 1\.0 milestones[^\]]*)\]\(images/roadmap\.svg\)")


def unticked_in_done(roadmap: str) -> list[str]:
    heads = list(HEADING.finditer(roadmap))
    out = []
    for i, m in enumerate(heads):
        state = "done" if m.group(2).endswith(": done") else "in review" if m.group(2).endswith(": in review") else None
        if not state:
            continue
        end = heads[i + 1].start() if i + 1 < len(heads) else len(roadmap)
        for line in roadmap[m.end(): end].split("\n## ", 1)[0].splitlines():
            if line.startswith("- [ ] ") and "Waiting for the author:" not in line:
                out.append(f"{m.group(1)} is {state} but has an unticked line: {line[6:80]}")
    return out


REPOS = "(?:private-cloud-workspace|agent-e2|PCM-Adapter|private-cloud-manager|isvara)"
QA_LINK = re.compile(r"QA:\s*\[[^\]]+\]\(https://github\.com/e1-rahabok/" + REPOS + r"/(?:pull|issues)/\d+[^)\s]*\)", re.I)
QA_NONE = re.compile(r"QA: none, specification only")
QA_RESET = re.compile(r"QA: passed before the repository reset of 2026-12-01\b")
QA_WAIVED = re.compile(r"QA: waived by the author\b(.*)")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def waiver_ok(line: str) -> bool:
    """A waiver holds a date and a reason of at least three words (ROADMAP.md, Rules of the milestones)."""
    m = QA_WAIVED.search(line)
    if not m or not DATE.search(m.group(1)):
        return False
    reason = re.sub(r"[^\w\s]", " ", DATE.sub(" ", m.group(1)))
    return len(reason.split()) >= 3


def ticked_without_qa(roadmap: str) -> list[str]:
    heads = list(HEADING.finditer(roadmap))
    out = []
    for i, m in enumerate(heads):
        if m.group(2).endswith(": done"):
            continue
        end = heads[i + 1].start() if i + 1 < len(heads) else len(roadmap)
        for line in roadmap[m.end(): end].split("\n## ", 1)[0].splitlines():
            if line[:6].lower() == "- [x] " and not (QA_LINK.search(line) or QA_NONE.search(line) or QA_RESET.search(line) or waiver_ok(line)):
                out.append(f"{m.group(1)} has a ticked line without a QA mark: {line[6:80]}")
    return out


def image_problems(roadmap: str, svg_now: str, svg_drawn: str, alt_drawn: str) -> list[str]:
    out = []
    m = ALT.search(roadmap)
    if not m:
        out.append("ROADMAP.md has no roadmap image description")
    elif m.group(1) != alt_drawn:
        out.append(f"the roadmap image description differs from the headings: expected \"{alt_drawn}\"")
    if svg_now != svg_drawn:
        out.append("images/roadmap.svg differs from the headings: run python tools/diagrams.py")
    return out


def main() -> int:
    roadmap = (ROOT / "ROADMAP.md").read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d) / "roadmap.svg"
        try:
            diagrams.roadmap(str(tmp))
        except ValueError as e:
            print(f"FAIL {e}")
            return 1
        drawn = tmp.read_text(encoding="utf-8")
    now = (ROOT / "images" / "roadmap.svg").read_text(encoding="utf-8")
    problems = unticked_in_done(roadmap) + ticked_without_qa(roadmap) + image_problems(roadmap, now, drawn, diagrams.roadmap_alt())
    for p in problems:
        print(f"FAIL {p}")
    print(f"Status check: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
