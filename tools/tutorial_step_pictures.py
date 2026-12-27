"""Draws the pictures of the tutorial's six steps into images/ (R-WS-052): one of the six steps, and for each step page
`tutorial-<page>-steps` and `tutorial-<page>-example`, each in a wide and a narrow (phone) layout.

    python tools/tutorial_step_pictures.py     # then python tools/docs.py, which writes the text under each image

Blue is you, orange is the AI agent at work, green is a file that says what is true or wanted (rules, brief, specification), grey is everything else:
the scripts, checks and pages that are built, and the data they pass on (tools/guide_pictures.py)."""
from pathlib import Path

from guide_pictures import AI, CAP, LINE, OTHER, ROLE, WRITTEN, YOU, Cell, Set, below, flow, wrap

IMAGES = Path(__file__).resolve().parents[1] / "images"
STEPS = ["set-up-the-agent", "say-what-you-need", "write-the-specification", "build-one-slice", "test-before-the-merge", "correct-and-repeat"]
pictures = Set({AI: "AI agent", WRITTEN: "Written files", OTHER: "Everything else"})


def add(page, title_steps, draw_steps, title_example, draw_example):
    pictures.add(f"tutorial-{page}-steps", title_steps, draw_steps)
    pictures.add(f"tutorial-{page}-example", title_example, draw_example)


def rows(p, lines, gap=26):
    """Two or three stories, each on its own row on a wide screen, under its name; on a phone each story is a column."""
    y = 12
    for name, cells in lines:
        if name:
            p.text(p.x0, y + 14, name, 16, "start")
            y += 28
        boxes = p.row(y, cells) if p.wide else p.column(y, cells, gap=28)
        y = boxes[-1][1] + boxes[-1][3] + gap


# ---------- the six steps ----------
def six(p):
    cells = [Cell(YOU, "Set up the agent", "your rules in a file, three sessions", "page"),
             Cell(YOU, "Say what you need", "goals, limits, and what is out", "ask"),
             Cell(AI, "Write the specification", "by AI, corrected by you", "list"),
             Cell(AI, "Build one slice", "one narrow case, through every part", "spark"),
             Cell(AI, "Test before the merge", "by a session that did not build it", "warn"),
             Cell(YOU, "Correct and repeat", "the file first, then the build", "person")]
    if p.wide:
        a = p.row(12, cells[:2], x0=20, x1=620)
        y = a[0][1] + a[0][3] + 44
        b = p.row(y, cells[2:])
        x = b[0][0] + b[0][2] / 2
        p.arrow([(a[1][0] + a[1][2] + 4, a[1][1] + a[1][3] / 2), (790, a[1][1] + a[1][3] / 2), (790, y - 22), (x, y - 22), (x, y - 4)])
        below(p, b[3], b[0], "again for each new case")
    else:
        p.column(12, cells)
        p.text(p.w / 2, p.end + 24, "Repeat the last four for each new case.")


pictures.add("tutorial-six-steps", "Six steps: set up the agent, say what you need, write the specification, build one slice, test before the merge, correct and repeat. The last four repeat for each new case", six)


# ---------- set up the agent ----------
def setup_steps(p):
    you = Cell(YOU, "You", "talk to the architect", "person")
    team = [Cell(AI, "Architect", "writes the specification and the hand-offs", "list"), Cell(AI, "Implementer", "builds from a hand-off", "spark"), Cell(AI, "Tester", "tries to make the build fail", "warn")]
    rules = Cell(WRITTEN, "The rules file", "each session reads it first", "page")
    if p.wide:
        b = p.row(12, [you] + team)
        y = b[0][1] + b[0][3] + 48
        x0, x1 = b[1][0], b[3][0] + b[3][2]
        r = p.row(y, [rules], x0=x0, x1=x1)[0]
        for box in b[1:]:
            x = box[0] + box[2] / 2
            p.arrow([(x, r[1] - 4), (x, box[1] + box[3] + 4)])
    else:
        b = p.column(12, [you] + team)
        y = b[-1][1] + b[-1][3] + 40
        p.row(y, [Cell(WRITTEN, "The rules file", "architect, implementer and tester read it first", "page")])


def setup_example(p):
    rows(p, [("Without a rules file", [Cell(YOU, "Monday: you say", '"Use the test system only."'), Cell(AI, "Tuesday: a new session", "connects to the live system"), Cell(YOU, "You say it again", "and again next week")]),
             ("With a rules file", [Cell(WRITTEN, "The rules file", "Use the test system only."), Cell(AI, "Tuesday: a new session", "reads the file, uses the test system"), Cell(AI, "Next week: a new session", "reads the file, uses the test system")])])


add("set-up-the-agent",
    "You talk to the architect. It writes a hand-off for the implementer and one for the tester. All three read the rules file first", setup_steps,
    "Without a rules file you repeat yourself in every session. With one, every new session starts from your rule", setup_example)


# ---------- say what you need ----------
def say_steps(p):
    flow(p, [Cell(AI, "AI lists", "what exists today", "list"), Cell(YOU, "You write", "the goals, and what is out", "person"), Cell(AI, "AI asks", "what is missing", "ask"),
             Cell(YOU, "You answer", "and name limits and risks", "person"), Cell(WRITTEN, "The brief", "your answers in a file", "page")])


def say_example(p):
    rows(p, [(None, [Cell(AI, "Which format should the file have?"), Cell(AI, "The agent decides", "and writes down why")]),
             (None, [Cell(AI, "What are the columns called?"), Cell(AI, "The agent looks it up", "in your files")]),
             (None, [Cell(AI, "Does a template count as a virtual machine?"), Cell(YOU, "Only you know", '"No, leave templates out."'), Cell(WRITTEN, "The brief", "Templates are left out.")])],
         gap=18 if p.wide else 34)


add("say-what-you-need",
    "AI lists what exists, you write the goals, AI asks what is missing, you answer, and the brief holds the answers", say_steps,
    "Three questions of the agent: it decides one, looks up the second, and asks you the third, whose answer goes into the brief", say_example)


# ---------- write the specification ----------
def spec_steps(p):
    b = flow(p, [Cell(WRITTEN, "The brief", "goals, limits, answers", "page"), Cell(AI, "AI writes", "requirements, design, test plan", "spark"),
                 Cell(YOU, "You read", "strike out and correct", "person"), Cell(WRITTEN, "The specification", "a reason and a test for each requirement", "pages")])
    below(p, b[2], b[1], "until you agree", "Repeat until you agree.")


def spec_example(p):
    lines = [("Memory is shown in GB, rounded to one decimal.", "one behaviour"),
             ("Why: a number in MB is easily read as GB, and is then 1,024 times too large.", "the reason, which you can judge"),
             ("Source: your goal in the brief.", "nobody invented it"),
             ("Test: given a virtual machine with 8,192 MB, when the script runs, then the file says 8.", "real numbers"),
             ("Test: given a virtual machine whose memory is missing, when the script runs, then the file says unknown.", "bad input")]
    fill, stroke, _ = ROLE[WRITTEN]
    p.roles.add(WRITTEN)

    def paper(x, y, w, h):
        p.parts.append(f'<rect x="{x}" y="{y:g}" width="{w}" height="{h:g}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        p.end = max(p.end, y + h)
    size, title = 16, "Requirement 1"
    if p.wide:
        x, w, y, placed = 20, 600, 64, []
        for text, note in lines:
            ls = wrap(text, size, w - 44)
            placed.append((y, ls, note))
            y += len(ls) * size * 1.3 + 14
        paper(x, 12, w, y - 12)
        p.icon("page", x + 18, 24, 26, stroke)
        p._lines(x + 54, 44, [title], 19, True, "start")
        for ry, ls, note in placed:
            p._lines(x + 22, ry + size, ls, size, False, "start")
            p.line(x + w + 6, ry + 11, x + w + 34, ry + 11, LINE, 1.6)
            p._lines(x + w + 42, ry + 16, [note], 15, False, "start", CAP)
    else:
        x, w, y = 14, 452, 66
        paper(x, 12, w, 50)
        p.icon("page", x + 18, 24, 26, stroke)
        p._lines(x + 54, 44, [title], 19, True, "start")
        for text, note in lines:
            p._lines(x + 4, y + 18, [note], 14.5, False, "start", CAP)
            ls = wrap(text, size, w - 44)
            h = len(ls) * size * 1.3 + 20
            paper(x, y + 26, w, h)
            p._lines(x + 22, y + 26 + 12 + size * 0.9, ls, size, False, "start")
            y += 26 + h + 6


add("write-the-specification",
    "AI writes the requirements, the design and the test plan from the brief, and you read and correct them until you agree", spec_steps,
    "One requirement, with a note beside each line that says what the line is for", spec_example)


# ---------- build one slice ----------
def slice_steps(p):
    b = flow(p, [Cell(YOU, "You choose", "one narrow case", "person"), Cell(AI, "Architect", "writes the hand-off", "list"),
                 Cell(AI, "Implementer", "builds on a branch", "spark"), Cell(OTHER, "One slice", "every part, one case", "pages")])
    below(p, b[2], b[1], "asks when the specification is silent", "The implementer asks the architect at a gap.")


def slice_example(p):
    parts = ["The script", "The file", "The web page"]
    subs = [["the reading", "one column", "the display"], ["later", "later", "later"], ["later", "later", "later"]]
    y, left = 40, 130 if p.wide else 14
    cols = None
    for (case, note), sub in zip([("Memory", "first slice"), ("Processor", ""), ("Disk space", "")], subs):
        first = sub[0] != "later"
        if p.wide:
            p._lines(20, y + 34, [case], 17, True, "start", CAP)
            if note:
                p._lines(20, y + 54, [note], 14, False, "start", CAP)
        else:
            p._lines(14, y + 14, [f"{case}, {note}" if note else case], 15, True, "start", CAP)
            y += 24
        cells = [Cell(AI if first else OTHER, "AI builds" if first else "Later", text if first else None, size=16, subsize=14.5) for text in sub]
        cols = p.row(y, cells, x0=left, arrows=first, gap=None if first else (44 if p.wide else 26))
        y += cols[0][3] + (16 if p.wide else 18)
    for c, part in zip(cols, parts):
        p.text(c[0] + c[2] / 2, 26, part, 15)


add("build-one-slice",
    "You choose one narrow case, the architect writes the hand-off, and the implementer builds it on a branch and asks when the specification is silent", slice_steps,
    "The first slice takes memory through the script, the file and the web page. Processor and disk space come later", slice_example)


# ---------- test before the merge ----------
def test_steps(p):
    b = flow(p, [Cell(AI, "Implementer", "builds or repairs", "spark"), Cell(OTHER, "Checks", "scripts, on every change", "list"), Cell(AI, "Tester", "runs each test, shows proof", "warn"),
                 Cell(OTHER, "Merged", "the version people use", "pages"), Cell(YOU, "You try it", "read the proof, try one case", "person")])
    below(p, b[2], b[0], "a failure goes back", "A failure goes back to the implementer.")


def test_example(p):
    flow(p, [Cell(AI, "Implementer", ["8,192 MB shows 8 GB.", '"Done."'], "spark"), Cell(AI, "Tester", ["512 MB shows 0 GB.", '"Failed."'], "warn"),
             Cell(AI, "Implementer", ["repairs the rounding", '"Done."'], "spark"), Cell(AI, "Tester", ["512 MB shows 0.5 GB.", '"Passed."'], "warn")])


add("test-before-the-merge",
    "The build passes the checks and a tester who did not build it. A failure goes back. When every test passes, the build is merged, and you try it", test_steps,
    "The implementer tested the easy case and said done. The tester tried a small machine, found a fault, and tested again after the repair", test_example)


# ---------- correct and repeat ----------
def correct_steps(p):
    b = flow(p, [Cell(YOU, "You say", "what you saw and expected", "person"), Cell(WRITTEN, "The specification", "is corrected first", "pages"), Cell(AI, "AI adds", "a check that would have caught it", "list"),
                 Cell(AI, "AI repairs", "the tester tests it", "spark")])
    below(p, b[3], b[0], "the next correction, or the next slice", "Then comes the next correction, or the next slice.")


def correct_example(p):
    flow(p, [Cell(YOU, "You say", "The page shows old numbers, and nobody can tell.", "person"), Cell(WRITTEN, "The specification", "The page shows when the file was written, and warns after one day.", "pages", frac=1.15),
             Cell(OTHER, "The check", "gives the page a file that is two days old", "list"), Cell(OTHER, "The page", "now shows a warning", "web")])


add("correct-and-repeat",
    "You say what is wrong, the specification is corrected first, AI adds a check, and the build is repaired and tested. Then it starts again", correct_steps,
    "A page showed old numbers. The specification, a check and the page were corrected, in that order", correct_example)


if __name__ == "__main__":
    pictures.write(IMAGES, "tutorial-never-stale.svg")
