"""Checks of the tutorial against the rules in force (R-WS-034, T-WS-034b and T-WS-034c).

- The section headings of tutorial/templates/CLAUDE.md equal those of CLAUDE.md, in the same order.
- No tutorial chapter says "two sessions" or "two kinds of session", which the three roles replaced.
- No chapter title and no chapter row of the README says "two agents" (T-WS-034e).

    python tools/tutorial_check.py     # exit 1 on any problem; docs.py runs the same checks
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STALE = re.compile(r"\btwo (kinds of )?sessions?\b", re.I)
FENCE = re.compile(r"^```.*?^```", re.S | re.M)


def headings(text: str) -> list[str]:
    """The `## ` headings of a Markdown file, outside code fences."""
    return [line[3:].strip() for line in FENCE.sub("", text).splitlines() if line.startswith("## ")]


def template_problems(rules: str, template: str) -> list[str]:
    """A heading of the rules file that the template lacks or holds in another place, and the reverse."""
    want, have = headings(rules), headings(template)
    out = [f"templates/CLAUDE.md lacks the section '{h}' of CLAUDE.md" for h in want if h not in have]
    out += [f"templates/CLAUDE.md holds the section '{h}', which CLAUDE.md lacks" for h in have if h not in want]
    if not out and want != have:
        out.append("templates/CLAUDE.md holds the sections of CLAUDE.md in another order")
    return out


def stale_problems(name: str, text: str) -> list[str]:
    return [f"{name}:{n}: says '{m.group(0)}' of the roles; the method has three roles" for n, line in enumerate(text.splitlines(), 1)
            for m in STALE.finditer(line)]


TITLE_STALE = re.compile(r"\btwo agents\b", re.I)


def title_problems(name: str, text: str) -> list[str]:
    """The first heading of a chapter, and each chapter row of the README (a table row that starts with a link)."""
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        title = line.startswith("# ") and n == 1
        row = line.startswith("| [")
        if (title or row) and TITLE_STALE.search(re.sub(r"\]\([^)]*\)", "]", line)):
            out.append(f"{name}:{n}: a title says 'two agents'; the method has three roles")
    return out


def problems(root: Path = ROOT) -> list[str]:
    out = template_problems((root / "CLAUDE.md").read_text(encoding="utf-8"),
                            (root / "tutorial" / "templates" / "CLAUDE.md").read_text(encoding="utf-8"))
    for chapter in sorted((root / "tutorial").glob("*.md")):
        text = chapter.read_text(encoding="utf-8")
        out += stale_problems(f"tutorial/{chapter.name}", text) + title_problems(f"tutorial/{chapter.name}", text)
    return out


def main() -> int:
    found = problems()
    for p in found:
        print(f"FAIL {p}")
    print(f"tutorial: {len(found)} problem(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
