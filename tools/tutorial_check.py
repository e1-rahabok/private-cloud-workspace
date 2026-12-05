"""Checks of the tutorial against the rules in force (R-WS-034, R-WS-042).

- The section headings of tutorial/templates/CLAUDE.md equal those of CLAUDE.md, in the same order.
- No tutorial chapter says "two sessions" or "two kinds of session", which the three roles replaced.
- No chapter title and no chapter row of the README says "two agents" (T-WS-034e).
- No chapter but the case log (16) holds a date, a money amount, "the author", "this project" or a project ID (T-WS-042a).
- Prose averages at most 22 words a sentence, no sentence runs past 40, and no sentence matches the tutorial_phrases
  list of writing/flagged-phrases.yaml (T-WS-042b).
- The chapters that need a drawing hold one (T-WS-042c).
- The software terms of R-WS-044 appear, in bold, in the chapter that teaches them (T-WS-044a).
- Each tutorial page, the README and the concept page define QA, CI and SDD at the first use, and none says a bare "README" (R-WS-039).

    python tools/tutorial_check.py     # exit 1 on any problem; docs.py runs the same checks
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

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


HISTORY_CHAPTER = "16-case-study.md"
HISTORY = [
    (re.compile(r"\b20\d\d-\d\d-\d\d\b"), "a date"),
    (re.compile(r"US\$|\$\d"), "a money amount"),
    (re.compile(r"\bthe author\b", re.I), "'the author'"),
    (re.compile(r"\bthis (project|workspace)\b", re.I), "'this project'"),
    (re.compile(r"\b(Agent E2|isvara|benchmark|knowledge base|parallel site|PCM)\b", re.I), "a project noun"),
    (re.compile(r"\bD-\d+\b"), "a decision ID"),
    (re.compile(r"\b(R|T|Q)-[A-Z]+-\d+[a-z]?\b|\b(GOAL|SCOPE|DESIGN|CONSTRAINT|ASSUMPTION|RISK|DEPENDENCY)-\d+\b"), "a project ID"),
]
MAX_AVERAGE = 22
MAX_SENTENCE = 40
DRAWN = ["README", "01", "02", "03", "05", "06", "07", "09", "10", "11", "12", "13", "15", "17", "20"]
DETAILS = re.compile(r"<details>.*?</details>", re.S)
SENTENCE_END = re.compile(r"(?<=[.!?:])\s+(?=[A-Z\"(`\[])")


def prose_lines(text: str) -> list[tuple[int, str]]:
    """Lines of running text with their numbers: no code, table, heading, image, block quote, details or blank line."""
    body = DETAILS.sub(lambda m: "\n" * m.group(0).count("\n"), FENCE.sub(lambda m: "\n" * m.group(0).count("\n"), text))
    out = []
    for n, line in enumerate(body.splitlines(), 1):
        t = line.strip()
        if not t or t[0] in "|>#!":
            continue
        t = re.sub(r"^(\s*([-*]|\d+\.)\s+)", "", line).strip()
        t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
        t = re.sub(r"[`*_]", "", t)
        out.append((n, t))
    return out


def sentences(text: str) -> list[tuple[int, str]]:
    return [(n, s.strip()) for n, line in prose_lines(text) for s in SENTENCE_END.split(line) if s.strip()]


def tutorial_phrase_patterns(root: Path) -> list[re.Pattern]:
    data = yaml.safe_load((root / "writing" / "flagged-phrases.yaml").read_text(encoding="utf-8"))
    return [re.compile(k) for k in (data.get("tutorial_phrases") or {})]


def history_problems(name: str, text: str) -> list[str]:
    if name.endswith(HISTORY_CHAPTER):
        return []
    blank = lambda m: "\n" * m.group(0).count("\n")
    body = DETAILS.sub(blank, FENCE.sub(blank, text))
    out = []
    for n, line in enumerate(body.splitlines(), 1):
        if line.lstrip().startswith("|"):
            continue  # a table row names the worked-example repositories
        line = re.sub(r"\]\([^)]*\)", "]", line)  # a link target is no text
        for pattern, what in HISTORY:
            if pattern.search(line):
                out.append(f"{name}:{n}: holds {what}; project history belongs in chapter 16")
    return out


def sentence_problems(name: str, text: str, phrases: list[re.Pattern]) -> list[str]:
    found = sentences(text)
    out = []
    for n, s in found:
        words = len(s.split())
        if words > MAX_SENTENCE:
            out.append(f"{name}:{n}: a sentence has {words} words; at most {MAX_SENTENCE}")
        out += [f"{name}:{n}: matches the tutorial phrase {p.pattern!r}" for p in phrases if p.search(s)]
    if found:
        average = sum(len(s.split()) for _, s in found) / len(found)
        if average > MAX_AVERAGE:
            out.append(f"{name}: sentences average {average:.1f} words; at most {MAX_AVERAGE}")
    return out


def drawing_problems(root: Path) -> list[str]:
    out = []
    for key in DRAWN:
        files = sorted((root / "tutorial").glob("README.md" if key == "README" else f"{key}-*.md"))
        for f in files:
            if "](../images/" not in f.read_text(encoding="utf-8"):
                out.append(f"tutorial/{f.name}: holds no drawing; R-WS-042 places one here")
    return out


TERMS = {
    "QA": [r"quality assurance \(QA\)", r"QA \(quality assurance\)"],
    "CI": [r"continuous integration \(CI\)", r"CI \(continuous integration\)"],
    "SDD": [r"spec-driven development \(SDD\)", r"SDD stands for spec-driven development"],
}
BARE_README = re.compile(r"\bREADME\b(?!\.md)")


def abbreviation_problems(name: str, text: str) -> list[str]:
    """The first use of each listed term sits inside its definition; a bare README is a file with no extension."""
    blank = lambda m: "\n" * m.group(0).count("\n")
    body = FENCE.sub(blank, text)
    body = re.sub(r"\]\([^)]*\)", "]", body)  # a link target is no text
    out = []
    for term, definitions in TERMS.items():
        first = re.search(rf"\b{term}\b", body)
        if not first:
            continue
        defined = any(m.start() <= first.start() < m.end() for d in definitions for m in re.finditer(d, body, re.I))
        if not defined:
            out.append(f"{name}:{body.count(chr(10), 0, first.start()) + 1}: uses {term} before defining it on the page")
    for n, line in enumerate(body.splitlines(), 1):
        if BARE_README.search(line):
            out.append(f"{name}:{n}: says README with no file extension; write README.md")
    return out


TAUGHT = {
    "10-test-plan-and-traceability.md": ["journey test", "Lighthouse"],
    "11-checks.md": ["Continuous integration", "linter", "type check", "build gate", "Dependabot", "CodeQL"],
    "12-slices-and-sessions.md": ["branch", "pull request", "merge"],
    "20-making-it-public.md": ["preview deployment", "root directory"],
}


def taught_problems(name: str, text: str, terms: list[str]) -> list[str]:
    """Each software term that R-WS-044 names appears in the chapter that teaches it, in a bold span or a heading."""
    spans = re.findall(r"\*\*([^*]+)\*\*", text) + re.findall(r"^#+ (.*)$", text, re.M)
    return [f"{name}: does not teach '{t}' (R-WS-044)" for t in terms if not any(t.lower() in x.lower() for x in spans)]


def problems(root: Path = ROOT) -> list[str]:
    out = template_problems((root / "CLAUDE.md").read_text(encoding="utf-8"),
                            (root / "tutorial" / "templates" / "CLAUDE.md").read_text(encoding="utf-8"))
    phrases = tutorial_phrase_patterns(root)
    for chapter in sorted((root / "tutorial").glob("*.md")):
        text = chapter.read_text(encoding="utf-8")
        name = f"tutorial/{chapter.name}"
        out += stale_problems(name, text) + title_problems(name, text) + history_problems(name, text)
        out += sentence_problems(name, text, phrases) + abbreviation_problems(name, text)
        out += taught_problems(name, text, TAUGHT.get(chapter.name, []))
    for other in ("README.md", "spec/concept.md"):
        out += abbreviation_problems(other, (root / other).read_text(encoding="utf-8"))
    return out + drawing_problems(root)


def main() -> int:
    found = problems()
    for p in found:
        print(f"FAIL {p}")
    print(f"tutorial: {len(found)} problem(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
