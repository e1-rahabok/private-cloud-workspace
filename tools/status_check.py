"""Check that ROADMAP.md is the one source of milestone status (R-WS-016, DESIGN-33).

- A milestone whose heading ends with `: done` has no unticked work line.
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
        if not m.group(2).endswith(": done"):
            continue
        end = heads[i + 1].start() if i + 1 < len(heads) else len(roadmap)
        for line in roadmap[m.end(): end].split("\n## ", 1)[0].splitlines():
            if line.startswith("- [ ] "):
                out.append(f"{m.group(1)} is done but has an unticked line: {line[6:80]}")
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
        diagrams.roadmap(str(tmp))
        drawn = tmp.read_text(encoding="utf-8")
    now = (ROOT / "images" / "roadmap.svg").read_text(encoding="utf-8")
    problems = unticked_in_done(roadmap) + image_problems(roadmap, now, drawn, diagrams.roadmap_alt())
    for p in problems:
        print(f"FAIL {p}")
    print(f"Status check: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
