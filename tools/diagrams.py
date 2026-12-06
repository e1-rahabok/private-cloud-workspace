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
    """README.md: the six parts, who each is for, and what flows between them; the Workshop comes last and uses the Book, the Site and the Demo."""
    k.begin(990, 720)
    k.t(20, 30, "The Book and five more parts, all fed by one knowledge base", 16, "bold")
    k.legend(20, 44, [("By people, for people", "prod"), ("For AI to read", "method"),
                      ("For people, built with AI", "shared"), ("No AI", "white")])

    part(20, 100, 250, "The Book", "Private Cloud Management, 5th edition", ["Executive Summary and 4 parts, with", "spreadsheets, slides, diagrams."], "prod", h=100)
    part(690, 100, 250, "The Site", "isvara.io", ["Public website for learning:", "the Book to read and download,", "tools, practice and Ask."], "shared", h=100)
    part(355, 270, 250, "The AI Brain", "Agent E2", ["Holds the knowledge, for AI to read.", "Answers questions; defines every", "KPI, threshold and metric name."], "method", h=100)
    part(20, 440, 250, "The Data", "VCF vCommunity Adapter", ["Management pack for VCF Operations.", "Calculates the Agent E2 KPIs;", "adds features. No AI."], "white", h=100)
    part(690, 440, 250, "The Demo", "Private Cloud Manager (PCM)", ["Web app for operations teams.", "Shows the KPIs; Agent E2 explains", "them. A demo in release 1.0."], "shared", h=100)
    part(355, 600, 250, "The Workshop", "Operationalize Your World", ["A 1-day workshop for VMware IT", "practitioners, on the SP5 Framework."], "prod", h=100)

    k.arrow([(145, 100), (145, 78), (815, 78), (815, 100)], "the Book to read and download", 480, 71)
    k.arrow([(145, 200), (145, 320), (355, 320)], "extracted; kept in agreement", 145, 260)
    k.arrow([(605, 320), (780, 320), (780, 200)], "Book text; Ask Agent E2", 690, 313)
    k.arrow([(420, 370), (420, 490), (270, 490)], "KPI definitions, names", 345, 483)
    k.arrow([(540, 370), (540, 470), (690, 470)], "explains the KPIs", 615, 463)
    k.arrow([(270, 520), (690, 520)], "KPIs, read from VCF Operations", 480, 513)
    k.arrow([(20, 150), (8, 150), (8, 650), (355, 650)], "teaches the Book", 180, 643)
    k.arrow([(815, 540), (815, 630), (605, 630)], "uses the Demo", 710, 623)
    k.arrow([(940, 150), (970, 150), (970, 670), (605, 670)], "uses the Site", 790, 663)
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
            + "; M1 leads to M2; M2 to M3 and M4; M3 to M3.5, M5 and M8; M3.5 to M3.6; M4 to M4.5, M5 and M6; M5 and M6 to M7; M4.6 and M9 have no arrow; M9 needs only M2; M10, after release 1.0, needs M9")


KIND = {"done": "prod", "in review": "method", "in progress": "guest", "not started": "white"}


def roadmap(out: str | None = None) -> None:
    """ROADMAP.md: the milestones of release 1.0, their state and what each depends on."""
    st = {m: KIND[s] for m, s in milestone_states().items()}
    k.begin(1060, 600)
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
    b(650, 320, "M6 isvara.io practice", ["Quiz, quiz of the week;", "catalog calculators"], st["M6"])
    b(440, 420, "M4.5 Interactive diagrams", ["The Book's doors as", "text-bearing drawings"], st["M4.5"])
    b(230, 420, "M4.6 Rules trimmed", ["Core of 12 rules; task", "files, hook, size check"], st["M4.6"])
    b(860, 420, "M9 Your own vCenter", ["Standalone app, hosted on", "isvara.io; needs only M2"], st["M9"])
    b(860, 520, "M10 Live vCenter link", ["After release 1.0; on premises,", "read-only vCenter link"], st["M10"])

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
    k.arrow([(955, 490), (955, 520)])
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
    """tutorial/README.md: the method on one page: the specification written once, then the loop of each piece of work."""
    k.begin(1000, 400)
    k.t(20, 26, "The method: write the specification once, then repeat the loop", 16, "bold")
    k.legend(20, 40, [("The person", "prod"), ("Architect", "method"), ("Implementer", "data"), ("QA (quality assurance)", "guest"),
                      ("Person and architect together", "shared")])
    k.t(20, 84, "Write the specification, and keep it true", 13, "bold", "#333")
    w, h = 128, 84
    xs = [20 + n * 140 for n in range(7)]
    row1 = [("1 Map", ["What exists today;", "architect drafts,", "you correct"], "method"),
            ("2 Goals, scope", ["Outcomes, users,", "what is out"], "prod"),
            ("3 Interview", ["The architect asks;", "you answer"], "shared"),
            ("4 Conditions", ["Constraints,", "assumptions, risks,", "dependencies"], "shared"),
            ("5 Requirements", ["What each part", "must do, and how", "it is accepted"], "shared"),
            ("6 Design", ["How the parts do it,", "and why this way"], "method"),
            ("7 Test plan", ["How each is proven,", "and where"], "shared")]
    for x, (title, lines, kind) in zip(xs, row1):
        k.box(x, 94, w, title, lines, kind, h=h)
    for a in xs[:6]:
        k.arrow([(a + w, 136), (a + w + 12, 136)])
    k.t(20, 224, "Repeat for each piece of work", 13, "bold", "#333")
    row2 = [("Your input", ["A goal, an answer,", "a correction"], "prod"),
            ("Architect", ["Changes the", "specification first"], "method"),
            ("Hand-offs", ["The implementer and", "QA each get a", "written hand-off"], "method"),
            ("Build", ["The implementer", "builds on a branch"], "data"),
            ("QA", ["Runs every test;", "proof in each row"], "guest"),
            ("Merge", ["After QA passes,", "when checks pass"], "data"),
            ("Report", ["The architect says", "what QA saw"], "method")]
    for x, (title, lines, kind) in zip(xs, row2):
        k.box(x, 234, w, title, lines, kind, h=h)
    for a in xs[:6]:
        k.arrow([(a + w, 276), (a + w + 12, 276)])
    k.arrow([(xs[4] + 64, 318), (xs[4] + 64, 342), (xs[3] + 64, 342), (xs[3] + 64, 318)], "a failed test goes back", xs[3] + 64 + 60, 357)
    k.arrow([(xs[6] + 64, 318), (xs[6] + 64, 372), (xs[0] + 64, 372), (xs[0] + 64, 318)], "a correction or an answer starts the next loop", 500, 388)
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


def tutorial_chain() -> None:
    """tutorial/10: the chain from the person's input to the code, and who writes each link."""
    k.begin(1000, 250)
    k.t(20, 26, "The chain from your input to the code", 16, "bold")
    k.legend(20, 40, [("Your input", "prod"), ("Written together", "shared"), ("The architect decides", "method"), ("Code", "white")])
    w, h = 160, 84
    k.box(20, 100, w, "Your input", ["Answers to questions,", "recorded as given"], "prod", h=h)
    k.box(210, 100, w, "Brief", ["Goals, scope, principles,", "constraints, assumptions,", "risks, dependencies"], "prod", h=h)
    k.box(400, 100, w, "Requirements", ["Why, source, given,", "when, then;", "test scenarios"], "shared", h=h)
    k.box(620, 60, w, "Design", ["How, and why: choices", "with rejected options;", "contracts between parts"], "method", h=h)
    k.box(620, 150, w, "Test plan", ["Levels, environments,", "data, pass rules,", "traceability"], "shared", h=h)
    k.box(830, 105, 150, "Tests and code", ["Generated from the", "specification"], "white", h=h)
    k.arrow([(180, 142), (210, 142)])
    k.arrow([(370, 142), (400, 142)])
    k.arrow([(560, 125), (590, 125), (590, 102), (620, 102)])
    k.arrow([(560, 160), (590, 160), (590, 192), (620, 192)])
    k.arrow([(780, 102), (805, 102), (805, 130), (830, 130)])
    k.arrow([(780, 192), (805, 192), (805, 165), (830, 165)])
    k.finish(str(ROOT / "images" / "tutorial-chain.svg"))


def tutorial_problems() -> None:
    """tutorial/01: five problems of work done in small chats, and what fixes each."""
    k.begin(940, 360)
    k.t(20, 26, "Five problems of small chats, and what fixes each", 16, "bold")
    k.legend(20, 40, [("Problem", "guest"), ("What fixes it", "prod")])
    rows = [("Each chat starts empty", ["The agent forgets yesterday"], "Rules and facts in files", ["the agent reads first"]),
            ("Gaps are filled silently", ["Guesses get built upon"], "An interview first", ["Questions before the build"]),
            ("The agent judges its own work", ["\"Done\" is its opinion"], "A separate QA (quality assurance) session", ["Runs every test, shows proof"]),
            ("Facts get copied", ["Copies drift apart"], "One master copy", ["The rest are checked against it"]),
            ("Nobody tests where parts meet", ["Each side passes alone"], "A check on every seam", ["It fails when the sides differ"])]
    for n, (p, pl, f, fl) in enumerate(rows):
        y = 74 + n * 56
        k.box(20, y, 400, p, pl, "guest", h=46)
        k.box(520, y, 400, f, fl, "prod", h=46)
        k.arrow([(420, y + 23), (520, y + 23)])
    k.finish(str(ROOT / "images" / "tutorial-problems.svg"))


def tutorial_routing() -> None:
    """tutorial/02: where each kind of statement goes in the specification."""
    k.begin(1000, 330)
    k.t(20, 26, "Where each kind of statement goes", 16, "bold")
    k.legend(20, 40, [("Given by the person", "prod"), ("Decided by the architect", "method"), ("Person and architect together", "shared"), ("The file it goes in", "white")])
    top = [("An outcome", ["the product must", "bring about"], "prod", "Brief"),
           ("A limit from outside", ["budget, platform,", "policy, law"], "prod", "Brief"),
           ("A behaviour", ["a user can see", "and check"], "shared", "Requirements"),
           ("How the parts do it", ["and why this way,", "against the other options"], "method", "Design"),
           ("How it is proven", ["levels, data,", "where it runs"], "shared", "Test plan")]
    for n, (t, ls, kind, _) in enumerate(top):
        k.box(20 + n * 192, 80, 176, t, ls, kind, h=70)
    dest = {"Brief": (20, 330), "Requirements": (404, 176), "Design": (596, 176), "Test plan": (788, 176)}
    k.box(20, 230, 350, "Brief", ["Goals and scope, principles,", "constraints, assumptions,", "risks, dependencies"], "white", h=80)
    k.box(404, 230, 176, "Requirements", ["Why, source, given,", "when, then, tests"], "white", h=80)
    k.box(596, 230, 176, "Design", ["Structure, contracts,", "choices and reasons"], "white", h=80)
    k.box(788, 230, 176, "Test plan", ["Levels, environments,", "data, traceability"], "white", h=80)
    k.arrow([(108, 150), (108, 230)])
    k.arrow([(300, 150), (300, 230)])
    k.arrow([(492, 150), (492, 230)])
    k.arrow([(684, 150), (684, 230)])
    k.arrow([(876, 150), (876, 230)])
    k.finish(str(ROOT / "images" / "tutorial-routing.svg"))


def tutorial_map() -> None:
    """tutorial/03: a sample map: what exists today apart from what is planned, and where each part is tested."""
    k.begin(960, 330)
    k.t(20, 26, "A sample map: the inventory export", 16, "bold")
    k.legend(20, 40, [("Exists today", "prod"), ("Planned, dashed", "white"), ("Tested only in the lab", "guest")])
    k.box(20, 90, 190, "vCenter", ["The lab's, read-only", "account"], "guest", h=70)
    k.box(270, 90, 190, "Export script", ["Writes the inventory", "Test: a fake vCenter"], "prod", h=70)
    k.box(520, 90, 190, "inventory.csv", ["The file the two", "parts share"], "prod", h=70)
    k.box(770, 90, 170, "Dashboard", ["Reads the file;", "test: a page test"], "prod", h=70)
    k.box(770, 220, 170, "Alert mail", ["Mails when memory", "is nearly full"], "white", h=70, dash=True)
    k.arrow([(210, 125), (270, 125)], "reads", 240, 118)
    k.arrow([(460, 125), (520, 125)], "writes", 490, 118)
    k.arrow([(710, 125), (770, 125)], "reads", 740, 118)
    k.arrow([(855, 160), (855, 220)], "planned", 855, 195, dash=True)
    k.box(20, 220, 690, "Written beside the map", ["Where each part runs and how it is built and tested, each marked anywhere or needs the lab.", "The scope says the alert mail is out of the first release."], "data", h=70)
    k.finish(str(ROOT / "images" / "tutorial-map.svg"))


def tutorial_piles() -> None:
    """tutorial/05: the agent sorts its questions into three piles; only one reaches the person."""
    k.begin(940, 330)
    k.t(20, 26, "Three piles of questions", 16, "bold")
    k.legend(20, 40, [("Reaches the person", "prod"), ("The architect decides", "method"), ("Looked up", "data")])
    k.box(340, 70, 260, "Everything the agent found", ["Conflicts, undecided items,", "unstated assumptions,", "missing requirements"], "white", h=82)
    k.box(20, 190, 280, "Input only you can give", ["Does a template count as a VM?", "Who reads the dashboard?"], "prod", h=76)
    k.box(330, 190, 280, "Design the architect decides", ["CSV or JSON for the export?", "Written with options and reasons"], "method", h=76)
    k.box(640, 190, 280, "Facts to look up", ["Which file lists the columns?", "Look the answer up in the files"], "data", h=76)
    k.arrow([(400, 152), (400, 170), (160, 170), (160, 190)])
    k.arrow([(470, 152), (470, 190)])
    k.arrow([(540, 152), (540, 170), (780, 170), (780, 190)])
    k.t(20, 300, "Only the first pile reaches you, each question with the assumption the agent works on until you answer.", 11.5, "normal", "#555")
    k.finish(str(ROOT / "images" / "tutorial-piles.svg"))


def tutorial_conditions() -> None:
    """tutorial/06: the question that sorts a statement into constraint, assumption, risk or dependency."""
    k.begin(1000, 300)
    k.t(20, 26, "Sorting a statement about the work", 16, "bold")
    qs = [("Set from outside the design?", ["A limit the design", "must accept"], "Constraint", ["Design around it;", "write its reason"]),
          ("Believed but unchecked?", ["Someone assumes it", "is true"], "Assumption", ["Check it, and limit", "the damage if false"]),
          ("Uncertain and harmful?", ["An event that could hit", "a goal"], "Risk", ["A response and an", "owner"]),
          ("Needed from someone else?", ["Something to wait for"], "Dependency", ["A date or a trigger,", "and work meanwhile"])]
    for n, (q, ql, r, rl) in enumerate(qs):
        x = 20 + n * 250
        k.box(x, 70, 195, q, ql, "method", h=84)
        k.box(x, 200, 195, r, rl, "white", h=70)
        k.arrow([(x + 97, 154), (x + 97, 200)], "if so", x + 97, 183)
        if n < 3:
            k.arrow([(x + 195, 112), (x + 250, 112)], "if not", x + 222, 100)
    k.finish(str(ROOT / "images" / "tutorial-conditions.svg"))


def tutorial_requirement() -> None:
    """tutorial/07: the parts of a requirement and what each is for."""
    k.begin(960, 400)
    k.t(20, 26, "The parts of a requirement", 16, "bold")
    parts = [("Memory is exported in GB", ["The title names a behaviour"], "One behaviour, named by what a user sees"),
             ("Why", ["A total in MB would read", "1,024 times too large"], "What goes wrong for a user without it"),
             ("Source", ["The person's answer to question 2"], "The input it rests on; none means invented"),
             ("Given, When, Then", ["A VM of 8,192 MB gives memory_gb 8"], "Observable, with a number where one exists"),
             ("Test scenarios", ["Where it runs, the data, the result"], "At least one fails if the Why is unmet")]
    for n, (t, ls, note) in enumerate(parts):
        y = 60 + n * 68
        k.box(20, y, 400, t, ls, "method" if n == 0 else "white", h=60)
        k.box(520, y, 420, note, [], "guest", h=60)
        k.arrow([(520, y + 30), (420, y + 30)])
    k.finish(str(ROOT / "images" / "tutorial-requirement.svg"))


def tutorial_seams() -> None:
    """tutorial/09: three parts, two seams, and the contract written for each seam."""
    k.begin(960, 400)
    k.t(20, 26, "Parts, seams and owners", 16, "bold")
    k.legend(20, 40, [("A part", "method"), ("A contract at a seam", "guest")])
    k.box(20, 80, 200, "Export script", ["Owns the column list"], "method", h=60)
    k.box(380, 80, 200, "Dashboard", ["Reads the columns,", "applies the limits"], "method", h=60)
    k.box(740, 80, 200, "Limits sheet", ["Owns each limit's", "name and value"], "method", h=60)
    k.arrow([(220, 110), (380, 110)], "seam 1: the CSV", 300, 103)
    k.arrow([(740, 110), (580, 110)], "seam 2: the limits", 660, 103)
    k.box(20, 200, 430, "Contract of seam 1", ["Owner: the export script", "Consumer: the dashboard", "Shape: the column list in the design", "Check: the two column lists are equal", "Status: running"], "guest", h=128)
    k.box(500, 200, 440, "Contract of seam 2", ["Owner: the limits sheet", "Consumers: the dashboard, later the alert mail", "Shape: names and values in the sheet", "Check: each copy equals the sheet", "Status: planned for the next slice"], "guest", h=128)
    k.t(20, 360, "A line between two parts with no owner is a decision not yet made. A listed field that no consumer fills is a promise nobody tests.", 11.5, "normal", "#555")
    k.finish(str(ROOT / "images" / "tutorial-seams.svg"))


def tutorial_levels() -> None:
    """tutorial/10: the levels of testing by cost, and what each catches."""
    k.begin(960, 470)
    k.t(20, 26, "Levels of testing", 16, "bold")
    k.legend(20, 40, [("Seconds, anywhere", "prod"), ("Minutes, anywhere", "method"), ("Needs the lab or a person", "guest")])
    rows = [("Unit", "One function does its job; the script's tests with a fake vCenter", "prod"),
            ("Contract", "Both sides of a seam agree; the column-list check", "prod"),
            ("Specification", "The documents are complete and linked; every requirement has a test", "prod"),
            ("Page", "What a user sees works; the dashboard in a headless browser", "method"),
            ("Journey", "A path across several pages leads where it should", "method"),
            ("Lab", "The product works on the real system; read-only validation", "guest"),
            ("Acceptance", "A milestone's outcome holds, including what no script can judge", "guest")]
    for n, (t, d, kind) in enumerate(rows):
        k.box(20 + n * 10, 70 + n * 55, 920 - n * 20, t, [d], kind, h=46)
    k.finish(str(ROOT / "images" / "tutorial-levels.svg"))


def tutorial_check() -> None:
    """tutorial/11: a check reads both sides of a seam and fails when they differ; a planted break proves it can."""
    k.begin(960, 330)
    k.t(20, 26, "A check reads both sides of a seam", 16, "bold")
    k.legend(20, 40, [("A side of the seam", "method"), ("The check", "guest"), ("Result", "prod")])
    k.box(20, 80, 250, "Export script", ["Its column list"], "method", h=56)
    k.box(20, 160, 250, "Dashboard", ["Its expected columns"], "method", h=56)
    k.box(360, 100, 200, "Check script", ["Reads both lists,", "compares them,", "runs on every change"], "guest", h=88)
    k.box(660, 80, 280, "Pass", ["The lists are equal"], "prod", h=56)
    k.box(660, 160, 280, "Fail", ["Names the column that differs"], "white", h=56)
    k.arrow([(270, 108), (330, 108), (330, 130), (360, 130)])
    k.arrow([(270, 188), (330, 188), (330, 160), (360, 160)])
    k.arrow([(560, 125), (610, 125), (610, 108), (660, 108)])
    k.arrow([(560, 165), (610, 165), (610, 188), (660, 188)])
    k.box(20, 250, 920, "Prove it can fail", ["Rename one column on a copy of the script, run the check, expect Fail, restore the copy."], "data", h=56)
    k.finish(str(ROOT / "images" / "tutorial-check.svg"))


def tutorial_slices() -> None:
    """tutorial/12: a thin slice through every part against building one part at a time."""
    k.begin(960, 330)
    k.t(20, 26, "A thin slice against one part at a time", 16, "bold")
    k.legend(20, 40, [("Built", "prod"), ("Not built yet", "white")])
    for g, (x0, title, built) in enumerate([(20, "One part at a time", "col"), (500, "A thin slice", "row")]):
        k.t(x0, 84, title, 13, "bold", "#333")
        for c, part in enumerate(["Script", "CSV", "Dashboard"]):
            k.t(x0 + c * 150 + 70, 108, part, 11.5, "bold", "#333", "middle")
        for r, case in enumerate(["memory", "cpu", "datastore"]):
            for c in range(3):
                on = (c == 0) if built == "col" else (r == 0)
                k.box(x0 + c * 150, 120 + r * 50, 140, case, [], "prod" if on else "white", h=40)
    k.t(20, 300, "A slice goes end to end across every part but covers one narrow case. After each slice the whole system works and every check passes.", 11.5, "normal", "#555")
    k.finish(str(ROOT / "images" / "tutorial-slices.svg"))


def tutorial_states() -> None:
    """tutorial/12: the four states of a milestone."""
    k.begin(1000, 220)
    k.t(20, 26, "The four states of a milestone", 16, "bold")
    k.legend(20, 40, [("Not started", "white"), ("In progress", "guest"), ("In review", "method"), ("Done", "prod")])
    st = [("Not started", ["Nothing built;", "work waits its turn"], "white"),
          ("In progress", ["The open one: the", "first that is neither", "in review nor done"], "guest"),
          ("In review", ["Finished; waits for", "the person. The next", "one may open"], "method"),
          ("Done", ["The person reviewed", "it; the heading says so"], "prod")]
    for n, (t, ls, kind) in enumerate(st):
        k.box(20 + n * 260, 80, 180, t, ls, kind, h=84)
    k.arrow([(200, 122), (280, 122)], "starts", 240, 110)
    k.arrow([(460, 122), (540, 122)], "finishes", 500, 110)
    k.arrow([(720, 122), (800, 122)], "reviewed", 760, 110)
    k.finish(str(ROOT / "images" / "tutorial-states.svg"))


def tutorial_rules_home() -> None:
    """tutorial/13: the rules live in repository files; memory and project instructions hold pointers."""
    k.begin(960, 330)
    k.t(20, 26, "Where the rules live", 16, "bold")
    k.legend(20, 40, [("Holds every rule", "method"), ("Holds pointers only", "data"), ("A new session", "white")])
    k.box(20, 90, 420, "Repository files", ["The rules file and the project rules file", "The specification: brief, requirements, design", "Reviewed, versioned, checked by scripts"], "method", h=96)
    k.box(520, 90, 420, "Platform memory and project instructions", ["Where the rules are", "The person's standing permissions, in their words", "Where things are stored in the platform"], "data", h=96)
    k.arrow([(520, 138), (440, 138)], "points to", 480, 131)
    k.box(20, 230, 420, "A new session", ["Reads the rules file first,", "then the specification"], "white", h=64)
    k.arrow([(230, 186), (230, 230)], "read first", 230, 213)
    k.t(520, 250, "If memory and a file differ, the file wins. A rule the platform offers to", 11.5, "normal", "#555")
    k.t(520, 266, "remember goes into the file, and memory keeps a pointer.", 11.5, "normal", "#555")
    k.finish(str(ROOT / "images" / "tutorial-rules-home.svg"))


def tutorial_risks() -> None:
    """tutorial/15: the two risks of published AI-written content and the measure for each."""
    k.begin(960, 300)
    k.t(20, 26, "Two risks of AI-written content", 16, "bold")
    k.legend(20, 40, [("Risk", "guest"), ("Measure", "prod")])
    k.box(20, 80, 430, "The source is wrong", ["A fact in your notes is false"], "guest", h=56)
    k.box(510, 80, 430, "The derivation is wrong", ["A correct fact is changed on its way into a page or a summary"], "guest", h=56)
    k.box(20, 170, 430, "Measures", ["Expert review of the exposed pages", "Citations to vendor documents", "Reader reports, with evidence"], "prod", h=100)
    k.box(510, 170, 430, "Measures", ["Test each rewrite against its source file", "Numbers in one list, checked by script", "Examples every build must reproduce"], "prod", h=100)
    k.arrow([(235, 136), (235, 170)])
    k.arrow([(725, 136), (725, 170)])
    k.finish(str(ROOT / "images" / "tutorial-risks.svg"))


def tutorial_week() -> None:
    """tutorial/17: the seven days of the first project."""
    k.begin(1000, 330)
    k.t(20, 26, "The first project in seven days", 16, "bold")
    k.legend(20, 40, [("You lead", "prod"), ("Architect leads", "method"), ("Together", "shared"), ("Implementer and QA (quality assurance)", "data")])
    days = [("Day 1", ["Set up the agent", "Map and brief"], "prod"),
            ("Day 2", ["Interview", "Conditions"], "shared"),
            ("Day 3", ["Three requirements,", "one worked in full"], "method"),
            ("Day 4", ["Design, test plan,", "first check"], "method"),
            ("Day 5", ["Roadmap, merge,", "hand-offs"], "method"),
            ("Day 6", ["Build, QA, merge,", "the report"], "data"),
            ("Day 7", ["One correction", "through the spec"], "prod")]
    for n, (t, ls, kind) in enumerate(days):
        k.box(20 + n * 140, 80, 128, t, ls, kind, h=70)
    for n in range(6):
        k.arrow([(148 + n * 140, 115), (160 + n * 140, 115)])
    k.box(20, 200, 920, "The loop of day 6 and day 7", ["Your input or a correction, the specification changes first, the hand-offs go out, the build, QA's report,", "a failed test goes back to the implementer, the merge after QA passes, and the architect's report to you."], "white", h=70)
    k.finish(str(ROOT / "images" / "tutorial-week.svg"))


def tutorial_public() -> None:
    """tutorial/20: the audit rows that gate making a repository public."""
    k.begin(960, 300)
    k.t(20, 26, "Before a repository goes public", 16, "bold")
    k.legend(20, 40, [("Audit", "guest"), ("Gate", "method"), ("The person's go", "prod")])
    k.box(20, 80, 330, "Audit, on the full history", ["Secrets · personal data", "Third-party material · licence", "Security policy · branch protection", "Scanning · workflows", "Documentation · code quality"], "guest", h=116)
    k.box(400, 80, 260, "Gate", ["Every row passes, or the", "person waived it with a", "date and a reason"], "method", h=116)
    k.box(710, 80, 230, "The person's go", ["Given after the audit,", "never before"], "prod", h=116)
    k.arrow([(350, 138), (400, 138)])
    k.arrow([(660, 138), (710, 138)])
    k.t(20, 240, "A public repository cannot be made private again with its copies, forks and caches. A secret stays readable in its history.", 11.5, "normal", "#555")
    k.finish(str(ROOT / "images" / "tutorial-public.svg"))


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
    tutorial_chain()
    tutorial_problems()
    tutorial_routing()
    tutorial_map()
    tutorial_piles()
    tutorial_conditions()
    tutorial_requirement()
    tutorial_seams()
    tutorial_levels()
    tutorial_check()
    tutorial_slices()
    tutorial_states()
    tutorial_rules_home()
    tutorial_risks()
    tutorial_week()
    tutorial_public()
