"""Checks of the tutorial against the rules in force (R-WS-034, R-WS-042).

- The section headings of tutorial/templates/CLAUDE.md equal those of CLAUDE.md, in the same order.
- No tutorial chapter says "two sessions" or "two kinds of session", which the three roles replaced.
- No chapter title and no chapter row of the README says "two agents" (T-WS-034e).
- No chapter but the case log holds a date, a money amount, "the author", "this project" or a project ID (T-WS-042a).
- Prose averages at most 22 words a sentence, no sentence runs past 40, and no sentence matches the tutorial_phrases
  list of writing/flagged-phrases.yaml (T-WS-042b).
- The chapters that need a drawing hold one (T-WS-042c).
- The software terms of R-WS-044 appear, in bold, in the chapter that teaches them (T-WS-044a).
- Each tutorial page, the README and the concept page define QA, CI and SDD at the first use, and none says a bare "README" (R-WS-039).
- No heading, paragraph or list line of nine words or fewer sets one counted group beside another, joins two verbs with "&" or chains words with arrows; the site's page-tagline check reads the same lines (R-WS-048).
- Each rule of CLAUDE.md and each file of method/ has an entry in tools/method_tutorial_map.yaml with the hash of its text and the chapter phrases that teach it; a changed text, a new rule or file, a missing phrase or a skip with no reason fails (R-WS-047).
- tutorial/steps.json places every chapter once; each step page keeps its sections, its two pictures, its length and who acts in each
  step; no title has a number; each colour of a picture is one of the four and is named in the key (R-WS-052).

    python tools/tutorial_check.py     # exit 1 on any problem; docs.py runs the same checks
"""
from __future__ import annotations

import hashlib
import json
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


HISTORY_CHAPTER = "case-study.md"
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
SITE_SENTENCE = 25  # isvara.io's page brevity check (R-WS-049) allows 25 words; the chapters are copied there
DRAWN = ["README", "why-small-chats-fail", "the-method", "map", "the-interview", "constraints-assumptions-risks-dependencies",
         "requirements-and-acceptance", "seams-and-owners", "test-plan-and-traceability", "checks", "slices-and-sessions",
         "working-with-the-agent", "trust-in-ai-written-content", "your-first-project", "making-it-public"]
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
                out.append(f"{name}:{n}: holds {what}; project history belongs in the case log")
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


SITE_END = re.compile(r"(?<=[.!?])\s+")


def site_sentences(text: str) -> list[tuple[int, str]]:
    """Sentences as isvara.io's page brevity check reads them (R-WS-049): table cells, the text under a drawing, quotes, list items and headings count; code does not."""
    body = FENCE.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    out = []
    for n, line in enumerate(body.splitlines(), 1):
        t = re.sub(r"</?[a-z][^>]*>", " ", line).strip()
        if not t or re.fullmatch(r"[|:\-\s]+", t) or t.startswith("!["):
            continue
        t = re.sub(r"^(>\s*)+", "", t)
        t = re.sub(r"^(\s*([-*]|\d+\.)\s+)|^#+\s+", "", t)
        t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"|\1|", t)  # isvara.io ends a line at each link
        t = re.sub(r"[`*_]", "", t)
        for cell in t.split("|"):
            out += [(n, x.strip()) for x in SITE_END.split(cell) if x.strip()]
    return out


def long_sentence_problems(root: Path) -> list[str]:
    """Sentences over 25 words, counted for each chapter against tools/tutorial_long_sentences.yaml (R-WS-042)."""
    baseline = yaml.safe_load((root / "tools" / "tutorial_long_sentences.yaml").read_text(encoding="utf-8")) or {}
    out = []
    for chapter in sorted((root / "tutorial").glob("*.md")):
        found = [(n, len(s.split())) for n, s in site_sentences(chapter.read_text(encoding="utf-8")) if len(s.split()) > SITE_SENTENCE]
        allowed = baseline.get(chapter.name, 0)
        if len(found) > allowed:
            lines = ", ".join(f"line {n} ({w} words)" for n, w in found)
            out.append(f"tutorial/{chapter.name}: {len(found)} sentences over {SITE_SENTENCE} words, {allowed} allowed ({lines}); isvara.io's brevity check fails on them")
        elif len(found) < allowed:
            out.append(f"tutorial/{chapter.name}: {len(found)} sentences over {SITE_SENTENCE} words, {allowed} in tools/tutorial_long_sentences.yaml; lower the file")
    return out


def drawing_problems(root: Path) -> list[str]:
    out = []
    for key in DRAWN:
        chapter = root / "tutorial" / f"{key}.md"
        if chapter.exists() and "](../images/" not in chapter.read_text(encoding="utf-8"):
            out.append(f"tutorial/{key}.md: holds no drawing; R-WS-042 places one here")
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
    "test-plan-and-traceability.md": ["journey test", "Lighthouse"],
    "checks.md": ["Continuous integration", "linter", "type check", "build gate", "Dependabot", "CodeQL"],
    "slices-and-sessions.md": ["branch", "pull request", "merge"],
    "making-it-public.md": ["preview deployment", "root directory"],
}


def taught_problems(name: str, text: str, terms: list[str]) -> list[str]:
    """Each software term that R-WS-044 names appears in the chapter that teaches it, in a bold span or a heading."""
    spans = re.findall(r"\*\*([^*]+)\*\*", text) + re.findall(r"^#+ (.*)$", text, re.M)
    return [f"{name}: does not teach '{t}' (R-WS-044)" for t in terms if not any(t.lower() in x.lower() for x in spans)]


COUNT = r"(?:one|two|three|four|five|six|seven|eight|nine|ten|many|several|few|every|each|all|no|single|another)"
TAGLINE = re.compile(rf"\b{COUNT} [a-z-]+(?: [a-z-]+){{0,2}}[,;.] {COUNT} [a-z-]+", re.I)
VERB_PAIR = re.compile(r"^[A-Z][a-z]+ & [a-z]+$")
ARROW_CHAIN = re.compile(r"^[A-Z][a-z]+(?: (?:→|->) [A-Z][a-z]+){2,}$")


def tagline_problems(name: str, text: str) -> list[str]:
    """The site's tagline rule (R-WS-039), read at the source: a short line that sets a counted group beside another, joins two
    verbs with "&", or chains words with arrows. Headings and prose lines are read."""
    blank = lambda m: "\n" * m.group(0).count("\n")
    body = DETAILS.sub(blank, FENCE.sub(blank, text))
    out = []
    for n, line in enumerate(body.splitlines(), 1):
        t = re.sub(r"^(\s*([-*]|\d+\.|#+)\s+)", "", line).strip()
        t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
        t = re.sub(r"[`*_]", "", t)
        if not t or t[0] in "|>!":
            continue
        words = len(t.split())
        if words < 10 and TAGLINE.search(t):
            out.append(f"{name}:{n}: '{t}' sets a counted group beside another in a few words (R-WS-039); state the fact in a full sentence")
        elif words < 7 and VERB_PAIR.match(t):
            out.append(f"{name}:{n}: '{t}' joins two verbs with '&' (R-WS-039); name the topic")
        elif ARROW_CHAIN.match(t):
            out.append(f"{name}:{n}: '{t}' chains words with arrows (R-WS-039); write a sentence")
    return out



def template_tagline_problems(root: Path) -> list[str]:
    """The templates of tutorial/templates are read by the tagline rule too; chapters, the README and the teaching guide are read in problems()."""
    return [p for t in sorted((root / "tutorial" / "templates").glob("*.md"))
            for p in tagline_problems(f"tutorial/templates/{t.name}", t.read_text(encoding="utf-8"))]


RULE_LINE = re.compile(r"^(\d+)\. ")


def text_hash(text: str) -> str:
    """First 12 hex digits of the SHA-256 of the text with its white space collapsed."""
    return hashlib.sha256(" ".join(text.split()).encode("utf-8")).hexdigest()[:12]


def method_sources(root: Path) -> dict[str, str]:
    """The text of each rule of CLAUDE.md ("rule 4") and of each file of method/ ("method/git-and-merging.md")."""
    out = {}
    for line in (root / "CLAUDE.md").read_text(encoding="utf-8").splitlines():
        m = RULE_LINE.match(line)
        if m:
            out[f"rule {m.group(1)}"] = line
    for f in sorted((root / "method").glob("*.md")):
        out[f"method/{f.name}"] = f.read_text(encoding="utf-8")
    return out


def sync_problems(sources: dict[str, str], mapping: dict, chapters: dict[str, str]) -> list[str]:
    """The tutorial stays in step with the method: every source has an entry whose hash matches its text and whose phrases
    stand in the named chapters (R-WS-047)."""
    entries = {f"rule {k}": v for k, v in (mapping.get("rules") or {}).items()}
    entries.update({f"method/{k}": v for k, v in (mapping.get("method") or {}).items()})
    out = []
    for name, text in sources.items():
        entry = entries.get(name)
        if entry is None:
            out.append(f"{name} has no entry in tools/method_tutorial_map.yaml; teach it in a chapter, or give it a skip with a reason")
            continue
        now = text_hash(text)
        if str(entry.get("sha")) != now:
            out.append(f"{name} changed since the tutorial was last read against it; reread the chapters it names, change them if "
                       f"the new text needs it, and set sha: {now} in tools/method_tutorial_map.yaml")
        if entry.get("skip"):
            continue
        phrases = entry.get("taught") or []
        if not phrases:
            out.append(f"{name} names no chapter phrase in tools/method_tutorial_map.yaml and has no skip reason")
        for chapter, phrase in phrases:
            body = " ".join(chapters.get(chapter, "").split()).casefold()
            if " ".join(str(phrase).split()).casefold() not in body:
                out.append(f"{name}: tutorial/{chapter} lacks the phrase {phrase!r} that teaches it")
    out += [f"tools/method_tutorial_map.yaml names {n}, which no longer exists" for n in entries if n not in sources]
    return out


STEP_SECTIONS = ["The steps", "The example", "Tips", "Your result", "Read more"]
STEP_WORDS = 280
STEP_LEAD = re.compile(r"^\d+\. \*\*(You|With AI): [^*]+\*\*")
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’.-]*")


def placement_problems(steps: dict, chapters: set[str]) -> list[str]:
    """T-WS-052a: every chapter of tutorial/ stands in steps.json once, and steps.json names no other file."""
    named = [*steps["before"], *steps["more"], *(c for s in steps["steps"] for c in [s["page"], *s["chapters"]])]
    out = [f"tutorial/steps.json lacks {c}; place it before the steps, under one step, or in more" for c in sorted(chapters - set(named))]
    out += [f"tutorial/steps.json names {c}, which tutorial/ lacks" for c in sorted(set(named) - chapters)]
    out += [f"tutorial/steps.json names {c} twice" for c in sorted({c for c in named if named.count(c) > 1})]
    if len(steps["steps"]) > 6:
        out.append(f"tutorial/steps.json has {len(steps['steps'])} steps; at most 6")
    return out


def step_page_problems(name: str, text: str, page: str, chapters: list[str]) -> list[str]:
    """T-WS-052a: the form of a step page."""
    body = DETAILS.sub("", text)
    out = []
    if headings(body) != STEP_SECTIONS:
        out.append(f"{name}: has the sections {headings(body)}, a step page has {STEP_SECTIONS}")
    want = [f"../images/tutorial-{page}-steps.svg", f"../images/tutorial-{page}-example.svg"]
    if re.findall(r"!\[[^\]]*\]\(([^)]*)\)", body) != want:
        out.append(f"{name}: needs its two pictures, {want[0]} and {want[1]}, in that order")
    prose, _, more = body.partition("## Read more")
    prose = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", lambda m: "" if m.group(0)[0] == "!" else m.group(1), prose)
    words = len(WORD.findall("\n".join(line for line in prose.splitlines() if not line.startswith(">"))))
    if words > STEP_WORDS:
        out.append(f"{name}: has {words} words; at most {STEP_WORDS}")
    steps = [line for line in body.splitlines() if re.match(r"\d+\. ", line)]
    out += [f"{name}: a step does not open with 'You' or 'With AI': {line[:50]!r}" for line in steps if not STEP_LEAD.match(line)]
    linked = re.findall(r"^- \[[^\]]*\]\(([a-z-]+)\.md\)", more, re.M)
    if linked != chapters:
        out.append(f"{name}: Read more links to {linked}, tutorial/steps.json has {chapters}")
    return out


def number_problems(name: str, text: str) -> list[str]:
    """T-WS-052a: a chapter's title has no number, and no link text is a chapter number."""
    out = [f"{name}: the title starts with a number"] if re.match(r"# \d+\.", text) else []
    return out + [f"{name}: calls a chapter by a number: {m.group(0)}" for m in re.finditer(r"\[(?:[Cc]hapters? )?\d+\]\([^)]*\.md[^)]*\)", text)]


PICTURE_ROLES = {"#dbe8fb": "You", "#fde6cf": "AI agent", "#d8f0e0": "Written files"}
NEUTRAL = {"#ebedf0", "#ffffff", "#fafafa"}


def colour_problems(name: str, svg: str) -> list[str]:
    """T-WS-052b: a colour has one meaning in every picture of the tutorial, and the key names each one used."""
    fills = set(re.findall(r'<rect [^>]*fill="(#[0-9a-fA-F]{6})"', svg))
    out = [f"{name}: a box has the colour {c}, which has no meaning in the tutorial" for c in sorted(fills - set(PICTURE_ROLES) - NEUTRAL)]
    for fill, label in PICTURE_ROLES.items():
        if fill in fills and not re.search(rf'<rect [^>]*width="1[46]"[^>]*fill="{fill}"[^>]*/>\s*<text [^>]*>{label}</text>', svg):
            out.append(f"{name}: uses the colour of '{label}', and its key does not name it")
    return out


def step_problems(root: Path) -> list[str]:
    folder = root / "tutorial"
    steps = json.loads((folder / "steps.json").read_text(encoding="utf-8"))
    out = placement_problems(steps, {f.stem for f in folder.glob("*.md")})
    for step in steps["steps"]:
        page = folder / f"{step['page']}.md"
        if page.exists():
            out += step_page_problems(f"tutorial/{page.name}", page.read_text(encoding="utf-8"), step["page"], step["chapters"])
    for f in [*sorted(folder.glob("*.md")), *sorted((folder / "templates").glob("*.md"))]:
        out += number_problems(str(f.relative_to(root)), f.read_text(encoding="utf-8"))
    for f in sorted((root / "images").glob("tutorial-*.svg")):
        out += colour_problems(f"images/{f.name}", f.read_text(encoding="utf-8"))
    return out


def problems(root: Path = ROOT) -> list[str]:
    out = template_problems((root / "CLAUDE.md").read_text(encoding="utf-8"),
                            (root / "tutorial" / "templates" / "CLAUDE.md").read_text(encoding="utf-8"))
    phrases = tutorial_phrase_patterns(root)
    for chapter in sorted((root / "tutorial").glob("*.md")):
        text = chapter.read_text(encoding="utf-8")
        name = f"tutorial/{chapter.name}"
        out += stale_problems(name, text) + title_problems(name, text) + history_problems(name, text)
        out += sentence_problems(name, text, phrases) + abbreviation_problems(name, text) + tagline_problems(name, text)
        out += taught_problems(name, text, TAUGHT.get(chapter.name, []))
    out += template_tagline_problems(root)
    for other in ("README.md", "spec/concept.md"):
        out += abbreviation_problems(other, (root / other).read_text(encoding="utf-8"))
    mapping = yaml.safe_load((root / "tools" / "method_tutorial_map.yaml").read_text(encoding="utf-8")) or {}
    chapters = {c.name: c.read_text(encoding="utf-8") for c in (root / "tutorial").glob("*.md")}
    out += sync_problems(method_sources(root), mapping, chapters)
    return out + long_sentence_problems(root) + drawing_problems(root) + step_problems(root)


def main() -> int:
    found = problems()
    for p in found:
        print(f"FAIL {p}")
    print(f"tutorial: {len(found)} problem(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
