"""Draw the SVG diagrams of this repository.

Diagrams are drawn by code, never by hand, with the drawing kit of Agent E2
(agent-e2/project/tools/diagram_kit.py, read from the clone next to this repository). The text a
machine reads is generated from each SVG by tools/docs.py and placed under the image.

    python tools/diagrams.py        # redraw every diagram into images/
    python tools/docs.py            # then refresh the text under each image
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "agent-e2" / "project" / "tools"))
sys.path.insert(0, str(ROOT / "tools"))
import diagram_kit as k  # noqa: E402


def system() -> None:
    """spec/design/system.md: the parts, where they run, and the contracts between them."""
    # No group frames: the text generator reads every text inside a rectangle as part of it, so an
    # arrow label inside a frame would be lost. Where a part runs is written in its own box.
    k.begin(960, 490)
    k.t(20, 30, "The system, release 1.0", 16, "bold")
    k.legend(20, 44, [("PCM", "data"), ("Agent E2", "method"), ("VCF vCommunity Adapter", "prod"),
                      ("isvara.io", "shared"), ("Model", "guest")])
    k.t(560, 56, "Dashed: planned, or files with no call at run time", 11.5, "normal", "#555")

    k.box(20, 90, 250, "PCM", ["Web app for operations roles;", "synthetic Acme Corp data or live data;", "the lab VM"], "data")
    k.box(350, 90, 250, "Agent E2 for PCM", ["Knowledge service over HTTP;", "owns all domain knowledge;", "same lab VM, port 8090"], "method")
    k.box(20, 300, 300, "VCF Operations", ["the lab's VCF Operations"], "white", h=180)
    k.box(40, 370, 260, "VCF vCommunity Adapter", ["Computes the KPIs inside VCF", "Operations, under vCommunity|"], "prod")

    k.box(680, 90, 260, "isvara.io", ["Public learning site;", "on Vercel; no live system"], "shared")
    k.box(680, 230, 260, "Agent E2 for isvara.io", ["Where it runs: measured and", "chosen with the public demo"], "method", dash=True)
    k.box(680, 390, 260, "Vercel AI Gateway", ["Cloud model for release 1.0"], "guest")

    k.arrow([(270, 130), (350, 130)], "Agent E2 API", 310, 123)
    k.arrow([(145, 171), (145, 300)], "KPI metric keys, via the Suite API", 145, 240)
    k.arrow([(475, 171), (475, 410), (300, 410)], "KPI definitions", 475, 300, dash=True)
    k.arrow([(600, 150), (640, 150), (640, 415), (680, 415)], "model gateway", 640, 300)
    k.arrow([(600, 110), (680, 110)], "knowledge export", 640, 103, dash=True)
    k.arrow([(810, 156), (810, 230)], "Agent E2 API", 810, 197, dash=True)
    k.arrow([(810, 296), (810, 390)], "model gateway", 810, 345, dash=True)
    k.finish(str(ROOT / "images" / "system.svg"))


def part(x, y, w, role, name, lines, kind, h=None):
    """A part with a two-line title: its role, then its name."""
    k.box(x, y, w, role, [" "] + lines, kind, h=h)
    k.t(x + 10, y + 38, name, 12, "bold")


def parts() -> None:
    """README.md: the six parts, who each is for, and what flows between them."""
    k.begin(960, 560)
    k.t(20, 30, "One body of knowledge, six parts", 16, "bold")
    k.legend(20, 44, [("By people, for people", "prod"), ("For AI to read", "method"),
                      ("For people, built with AI", "shared"), ("No AI", "white")])

    part(20, 100, 250, "The Book", "Private Cloud Management, 5th edition", ["Executive Summary and 4 parts, with", "spreadsheets, slides, diagrams."], "prod", h=100)
    part(355, 100, 250, "The Workshop", "Operationalize Your World", ["A 1-day workshop for VMware IT", "practitioners, on the SP5 Framework."], "prod", h=100)
    part(690, 100, 250, "The Site", "isvara.io", ["Public website for learning:", "the Book to read and download,", "tools, practice and Ask."], "shared", h=100)
    part(355, 270, 250, "The AI Brain", "Agent E2", ["Holds the knowledge, for AI to read.", "Answers questions; defines every", "KPI, threshold and metric name."], "method", h=100)
    part(20, 440, 250, "The Data", "VCF vCommunity Adapter", ["Management pack for VCF Operations.", "Calculates the Agent E2 KPIs;", "adds features. No AI."], "white", h=100)
    part(690, 440, 250, "The Demo", "Private Cloud Manager (PCM)", ["Web app for operations teams.", "Shows the KPIs; Agent E2 explains", "them. A demo in release 1.0."], "shared", h=100)

    k.arrow([(145, 100), (145, 78), (815, 78), (815, 100)], "the Book to download", 480, 71)
    k.arrow([(270, 150), (355, 150)], "SP5 Framework", 312, 143)
    k.arrow([(605, 150), (690, 150)], "stands behind", 648, 143)
    k.arrow([(145, 200), (145, 320), (355, 320)], "extracted; kept in agreement", 145, 260)
    k.arrow([(605, 320), (780, 320), (780, 200)], "Book text; Ask Agent E2", 690, 313)
    k.arrow([(420, 370), (420, 490), (270, 490)], "KPI definitions, names", 345, 483)
    k.arrow([(540, 370), (540, 470), (690, 470)], "explains the KPIs", 615, 463)
    k.arrow([(270, 520), (690, 520)], "KPIs, read from VCF Operations", 480, 513)
    k.finish(str(ROOT / "images" / "parts.svg"))


def milestone_states() -> dict[str, str]:
    """State of each milestone, from the headings of ROADMAP.md alone (DESIGN-33): done, in review, in progress, not started."""
    import milestone_gate
    ms = milestone_gate.milestones()
    i = milestone_gate.open_milestone(ms)
    return {m["id"]: "done" if m["done"] else "in review" if m.get("review") else "in progress" if n == i else "not started"
            for n, m in enumerate(ms)}


def half(text: str) -> str:
    """A milestone added between two shows its name without its number: a page for people holds no ID like M3.5 (R-WS-039)."""
    import re
    return re.sub(r"^M\d+\.\d+ ", "", text)


def roadmap_alt() -> str:
    """The description of the roadmap image, as ROADMAP.md holds it, written from the same states."""
    states = milestone_states()
    runs: list[tuple[str, list[str]]] = []
    order = list(states)  # ROADMAP.md's order, which the gate checks (DESIGN-21)
    for n, mid in enumerate(order):
        if runs and runs[-1][0] == states[mid] and order[n - 1] == runs[-1][1][-1]:
            runs[-1][1].append(mid)
        else:
            runs.append((states[mid], [mid]))
    parts = [f"{r[1][0]} to {r[1][-1]} {r[0]}" if len(r[1]) > 2 else " and ".join(r[1]) + f" {r[0]}" if len(r[1]) == 2 else f"{r[1][0]} {r[0]}" for r in runs]
    return ("Release 1.0 milestones and what each depends on: Claude's method done before them; " + "; ".join(parts)
            + "; M1 leads to M2; M2 to M3 and M4; M3 to M3.5, M5 and M8; M3.5 to M3.6; M4 to M4.5, M5 and M6; M5 and M6 to M7; M4.6 and M9 have no arrow; M9 needs only M2")


KIND = {"done": "prod", "in review": "method", "in progress": "guest", "not started": "white"}


def roadmap(out: str | None = None) -> None:
    """ROADMAP.md: the milestones of release 1.0, their state and what each depends on."""
    st = {m: KIND[s] for m, s in milestone_states().items()}
    k.begin(1060, 510)
    k.t(20, 26, "Release 1.0: milestones and what each depends on", 16, "bold")
    k.legend(20, 40, [("Done", "prod"), ("In review", "method"), ("In progress", "guest"), ("Not started", "white")])
    w, h = 190, 70

    boxed: list[str] = []

    def b(x, y, title, lines, kind):
        boxed.append(title.split()[0])
        k.box(x, y, w, half(title), lines, kind, h=h)

    b(20, 80, "Claude's method", ["Rules, gate, hook;", "done before the milestones"], "prod")
    b(230, 80, "M1 Release 1.0 specified", ["Every requirement, isvara.io", "design; no code"], st["M1"])
    b(440, 80, "M2 Contracts, clean-up", ["Checks in every repository;", "names, PCM folders"], st["M2"])
    b(650, 80, "M3 Agent E2 for both", ["Jobs, files, sources,", "grader, Day 2 only"], st["M3"])
    b(230, 200, "M3.5 PCM public demo", ["Synthetic demo online;", "Agent E2 within limits"], st["M3.5"])
    b(230, 320, "M3.6 Tutorial online", ["The method tutorial on", "the parallel isvara.io"], st["M3.6"])
    b(860, 80, "M8 PCM live demo", ["Adapter fixes, live L2;", "every lab test"], st["M8"])
    b(440, 200, "M4 isvara.io reading", ["The Book, courses,", "search, infographics"], st["M4"])
    b(650, 200, "M5 isvara.io Ask", ["Agent E2, messages,", "protection"], st["M5"])
    b(860, 200, "M7 isvara.io switch-over", ["Home, What's New, manual;", "old links redirected"], st["M7"])
    b(650, 320, "M6 isvara.io practice", ["Quiz, daily question;", "catalog calculators"], st["M6"])
    b(440, 420, "M4.5 Interactive diagrams", ["The Book's doors as", "text-bearing drawings"], st["M4.5"])
    b(230, 420, "M4.6 Rules trimmed", ["Core of 22 rules; task", "files, hook, size check"], st["M4.6"])
    b(860, 420, "M9 Your own vCenter", ["Standalone app, hosted on", "isvara.io; needs only M2"], st["M9"])

    k.arrow([(210, 115), (230, 115)])
    k.arrow([(420, 115), (440, 115)])
    k.arrow([(630, 115), (650, 115)])
    k.arrow([(840, 115), (860, 115)])
    k.arrow([(535, 150), (535, 200)])
    k.arrow([(700, 150), (700, 175), (325, 175), (325, 200)])
    k.arrow([(745, 150), (745, 200)])
    k.arrow([(630, 235), (650, 235)])
    k.arrow([(840, 235), (860, 235)])
    k.arrow([(535, 270), (535, 355), (650, 355)])
    k.arrow([(840, 355), (955, 355), (955, 270)])
    k.arrow([(325, 270), (325, 320)])
    k.arrow([(480, 270), (480, 420)])
    missing = [m for m in st if m not in boxed]
    if missing:  # R-WS-022: every milestone of ROADMAP.md has its own box
        raise ValueError(f"the roadmap image has no box for {', '.join(missing)}: add one to roadmap() in tools/diagrams.py")
    k.finish(out or str(ROOT / "images" / "roadmap.svg"))


def spec_chain() -> None:
    """spec/README.md: the chain from the author's input to the code, and who writes each link."""
    k.begin(1060, 270)
    k.t(20, 26, "The specification, from the author's input to the code", 16, "bold")
    k.legend(20, 40, [("The author's input", "prod"), ("Written together", "guest"),
                      ("The architect decides", "method"), ("Code", "white")])
    w, h = 160, 84
    k.box(20, 100, w, "Author input", ["Answers to questions,", "word for word", "author-input/"], "prod", h=h)
    k.box(210, 100, w, "Brief", ["Goals, scope, principles,", "constraints, assumptions,", "risks, dependencies"], "prod", h=h)
    k.box(400, 100, w, "Requirements", ["What each part must do:", "Why, Source, Given,", "When, Then; scenarios"], "guest", h=h)
    k.box(620, 60, w, "System design", ["How, and why: design choices", "with rejected options;", "the contracts between parts"], "method", h=h)
    k.box(620, 170, w, "Test plan", ["Levels, environments,", "data, criteria,", "traceability"], "guest", h=h)
    k.box(850, 115, 190, "Tests and code", ["In each repository,", "generated from the", "specification"], "white", h=h)
    k.arrow([(180, 142), (210, 142)])
    k.arrow([(370, 142), (400, 142)])
    k.arrow([(560, 125), (590, 125), (590, 102), (620, 102)])
    k.arrow([(560, 160), (590, 160), (590, 212), (620, 212)])
    k.arrow([(780, 102), (815, 102), (815, 140), (850, 140)])
    k.arrow([(780, 212), (815, 212), (815, 175), (850, 175)])
    k.t(20, 255, "tools/spec_check.py checks every link it can read; the brief and the design hold each outcome once, with its reason.", 11.5, "normal", "#555")
    k.finish(str(ROOT / "images" / "spec-chain.svg"))


def tutorial_steps() -> None:
    """tutorial/README.md: the nine steps of the method, in the order a project takes them."""
    k.begin(1060, 300)
    k.t(20, 26, "Spec-driven development: the steps in order", 16, "bold")
    k.legend(20, 40, [("Led by the person", "prod"), ("Person and architect together", "guest"), ("Led by the architect", "method"), ("Background", "white")])
    w, h = 190, 80
    xs = [20, 230, 440, 650, 860]
    row1 = [("1 What a specification is", ["The files that say what", "to build and why"], "white"),
            ("2 Set up the agent", ["Rules file, instructions,", "memory, three sessions"], "prod"),
            ("3 Input and decisions", ["The person gives input;", "the architect decides"], "guest"),
            ("4 Write the specification", ["Map, goals, requirements,", "design, test plan"], "guest"),
            ("5 Approve, then review", ["Approval before a step;", "the architect reviews it"], "prod")]
    row2 = [("6 One milestone at a time", ["The earliest open one,", "in small slices"], "method"),
            ("7 Need before cost", ["What a step serves first,", "then what it costs"], "guest"),
            ("8 Scripts hold the rules", ["A check fails when", "a rule is broken"], "method"),
            ("9 Signs of failure", ["Ask the question that", "brings the method back"], "prod")]
    for x, (title, lines, kind) in zip(xs, row1):
        k.box(x, 70, w, title, lines, kind, h=h)
    for x, (title, lines, kind) in zip(xs, row2):
        k.box(x, 200, w, title, lines, kind, h=h)
    for a in xs[:4]:
        k.arrow([(a + w, 110), (a + w + 20, 110)])
    for a in xs[:3]:
        k.arrow([(a + w, 240), (a + w + 20, 240)])
    k.arrow([(955, 150), (955, 175), (115, 175), (115, 200)])
    k.finish(str(ROOT / "images" / "tutorial-steps.svg"))


def tutorial_sessions() -> None:
    """tutorial/13: the architect, the implementer and QA as three sessions, joined by the hand-off."""
    k.begin(1300, 380)
    k.t(20, 26, "Three sessions: the architect, the implementer and QA", 16, "bold")
    k.legend(20, 40, [("The person", "prod"), ("Architect session", "method"), ("Implementer session", "data"),
                      ("QA session", "guest"), ("Specification", "guest"), ("Code and tests", "white")])
    k.box(20, 90, 180, "The person", ["Domain expert and user;", "gives input, reviews"], "prod", h=80)
    k.box(320, 90, 240, "Architect session", ["The one the person talks to;", "writes the specification and", "hand-off; reviews each build"], "method", h=80)
    k.box(720, 90, 240, "Implementer session", ["Starts from the hand-off;", "reads the specification;", "changes no specification file"], "data", h=80)
    k.box(320, 260, 240, "Specification", ["Brief, requirements, design,", "test plan, roadmap;", "merged before the build"], "guest", h=80)
    k.box(720, 260, 240, "Code and tests", ["Built only from the", "merged specification"], "white", h=80)
    k.arrow([(200, 115), (320, 115)], "input", 260, 108)
    k.arrow([(320, 150), (200, 150)], "questions, results", 260, 168)
    k.arrow([(560, 115), (720, 115)], "hand-off", 640, 108)
    k.arrow([(720, 150), (560, 150)], "report, for review", 640, 168)
    k.arrow([(440, 170), (440, 260)], "writes, merges", 440, 218)
    k.arrow([(840, 170), (840, 260)], "builds", 840, 218)
    k.box(1040, 90, 240, "QA session", ["Tests the build from the", "hand-off; changes no file;", "never the one who built it"], "guest", h=80)
    k.arrow([(960, 115), (1040, 115)], "asks for QA", 1000, 108)
    k.arrow([(1040, 150), (960, 150)], "pass or back", 1000, 168)
    k.arrow([(1160, 90), (1160, 72), (440, 72), (440, 90)], "verdict", 800, 66)
    k.t(20, 365, "The person never talks to the implementer or to QA. When the specification is wrong or silent, the implementer or QA stops and reports to the architect.", 11.5, "normal", "#555")
    k.finish(str(ROOT / "images" / "tutorial-sessions.svg"))


def tutorial_approval() -> None:
    """tutorial/13: one step, from the person's approval to the architect's review and the optional review by the person."""
    k.begin(1060, 260)
    k.t(20, 26, "One step, from approval to done", 16, "bold")
    k.legend(20, 40, [("The person", "prod"), ("Architect session", "method"), ("Implementer session", "data"), ("QA session", "guest")])
    w, h = 155, 100
    steps = [("1 Approve", ["The person gives the", "architect input or", "permission to start"], "prod", False),
             ("2 Plan, hand off", ["The architect updates", "the specification and", "hands off the build"], "method", False),
             ("3 Build", ["The implementer builds", "and reports to the", "architect"], "data", False),
             ("4 QA tests", ["QA runs every test", "of the hand-off and", "shows its proof"], "guest", False),
             ("5 Merge, report", ["The implementer merges;", "the architect marks it", "done and reports"], "method", False),
             ("6 Person's review", ["Optional: the person", "reads the finished", "work"], "prod", True)]
    for n, (title, lines, kind, dash) in enumerate(steps):
        x = 20 + n * (w + 20)
        k.box(x, 80, w, title, lines, kind, h=h, dash=dash)
        if n:
            k.arrow([(x - 20, 130), (x, 130)])
    k.arrow([(622, 180), (622, 210), (447, 210), (447, 180)], "back to the implementer", 535, 225)
    k.t(20, 250, "The person talks only to the architect. Dashed: optional.", 11.5, "normal", "#555")
    k.finish(str(ROOT / "images" / "tutorial-approval.svg"))


def tutorial_agents() -> None:
    """tutorial/19: many agents around one specification; the person talks only to the architect."""
    k.begin(1060, 400)
    k.t(20, 26, "Many agents around one specification", 16, "bold")
    k.legend(20, 40, [("The person", "prod"), ("Architect", "method"), ("Builders", "data"), ("Checkers", "guest")])
    w, h = 170, 90
    k.box(20, 160, w, "The person", ["Goals, scope, money,", "facts from the field,", "milestone review"], "prod", h=h)
    k.box(240, 160, w, "Architect", ["Keeps the specification,", "hands off slices,", "reviews and reports"], "method", h=h)
    k.box(460, 70, w, "Specification reviewer", ["Reads every change", "to the specification", "before a build"], "guest", h=h)
    k.box(460, 250, w, "Implementers", ["One per slice or", "repository, each on", "its own branch"], "data", h=h)
    k.box(680, 190, w, "QA", ["Tests every build", "from the hand-off,", "never from the code"], "guest", h=h)
    k.box(680, 300, w, "Security reviewer", ["Secrets, rights,", "dependencies, what", "a visitor can reach"], "guest", h=h)
    k.box(880, 250, 160, "Release", ["Merges only when", "every check and", "review has passed"], "data", h=h)
    k.arrow([(190, 205), (240, 205)], "input", 215, 195)
    k.arrow([(410, 185), (435, 185), (435, 115), (460, 115)], "change", 410, 140)
    k.arrow([(410, 225), (435, 225), (435, 295), (460, 295)], "hand-off", 400, 280)
    k.arrow([(630, 280), (655, 280), (655, 235), (680, 235)])
    k.arrow([(630, 310), (655, 310), (655, 345), (680, 345)])
    k.arrow([(850, 235), (865, 235), (865, 280), (880, 280)])
    k.arrow([(850, 345), (865, 345), (865, 310), (880, 310)])
    k.t(20, 385, "Every result reports back to the architect. Only the architect talks to the person.", 11.5, "normal", "#555")
    k.finish(str(ROOT / "images" / "tutorial-agents.svg"))


def write_roadmap_alt() -> None:
    """Put the description line of the roadmap image into ROADMAP.md."""
    import re
    path = ROOT / "ROADMAP.md"
    text = path.read_text(encoding="utf-8")
    path.write_text(re.sub(r"!\[Release 1\.0 milestones[^\]]*\]\(images/roadmap\.svg\)",
                           lambda m: f"![{roadmap_alt()}](images/roadmap.svg)", text), encoding="utf-8")


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "tools"))
    system()
    roadmap()
    write_roadmap_alt()
    parts()
    spec_chain()
    tutorial_steps()
    tutorial_sessions()
    tutorial_approval()
    tutorial_agents()
