#!/usr/bin/env python3
"""Draws the eleven infographics of the Build Your AI chapters, each in a wide and a narrow (phone) layout:
python3 draw.py (from this folder). The files follow the conventions of agent-e2's diagram_text.py (width and height
on the root, boxes as rects, arrows as paths with a marker, bold titles), so tools/docs.py writes each picture's text twin.
Boxes are light with dark text and the lines are mid grey, so a picture reads on a light and on a dark page."""
from xml.sax.saxutils import escape

INK, LINE, CAP = '#1c2430', '#6b7785', '#7f8b99'
FILL = {'grey': ('#e8ecf1', '#8a97a6'), 'green': ('#d8f0e0', '#2e9e5b'), 'blue': ('#dbe8fb', '#3b7dd8'),
        'orange': ('#fde6cf', '#d9822b'), 'purple': ('#e9defa', '#8a5cc7')}


class Pic:
    def __init__(self, title, w, h):
        self.title, self.w, self.h, self.parts = title, w, h, []

    def box(self, x, y, w, h, text, colour='grey', sub=None, size=19, subsize=14.5):
        fill, stroke = FILL[colour]
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>')
        lines, subs = text.split('|'), (sub.split('|') if sub else [])
        total = len(lines) * size * 1.2 + (len(subs) * subsize * 1.2 + 6 if subs else 0)
        top = y + h / 2 - total / 2 + size * 0.9
        cx = x + w / 2
        self.parts.append(self._lines(cx, top, lines, size, ' font-weight="bold"'))
        base = top + (len(lines) - 1) * size * 1.2 + subsize * 1.5
        if subs:
            self.parts.append(self._lines(cx, base, subs, subsize, ''))

    def _lines(self, cx, y, lines, size, weight):
        """One text element for the lines of a label, so that the text twin reads them as one phrase."""
        spans = ''.join(f'<tspan x="{cx:g}" dy="{0 if i == 0 else round(size * 1.2, 1)}">{escape(t + (" " if i < len(lines) - 1 else ""))}</tspan>' for i, t in enumerate(lines))
        return f'<text x="{cx:g}" y="{y:g}" text-anchor="middle" font-size="{size}"{weight} fill="{INK}">{spans}</text>'

    def text(self, x, y, t, size=16, bold=False):
        self.parts.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" {"font-weight=\"bold\" " if bold else ""}fill="{CAP}">{escape(t)}</text>')

    def arrow(self, pts, dashed=False):
        d = 'M ' + ' L '.join(f'{x} {y}' for x, y in pts)
        ds = ' stroke-dasharray="7 6"' if dashed else ''
        self.parts.append(f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="3"{ds} marker-end="url(#ah)"/>')

    def svg(self):
        body = '\n  '.join(self.parts)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" role="img" '
                f'aria-label="{escape(self.title)}" font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif">\n'
                f'  <title>{escape(self.title)}</title>\n'
                f'  <defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/></marker></defs>\n'
                f'  {body}\n</svg>\n')


# ---------- wide layout: 960 x 280 ----------
W, H = 960, 280


def row(p, items, y=70, h=110, gap=40, left=30, right=30, arrows=True):
    n = len(items)
    w = (W - left - right - gap * (n - 1)) / n
    xs = [round(left + i * (w + gap)) for i in range(n)]
    for x, it in zip(xs, items):
        p.box(x, y, round(w), h, it[0], it[1], it[2] if len(it) > 2 else None)
    if arrows:
        for i in range(n - 1):
            p.arrow([(xs[i] + round(w) + 4, y + h // 2), (xs[i + 1] - 4, y + h // 2)])
    return xs, round(w)


# ---------- narrow layout: 480 wide, boxes stacked ----------
NW, BX, BW = 480, 40, 400


def column(p, items, y=20, h=84, gap=34, arrows=True):
    """Boxes one under the other; returns the y of each box and the next free y."""
    ys = []
    for i, it in enumerate(items):
        p.box(BX, y, BW, h, it[0], it[1], it[2] if len(it) > 2 else None, size=22, subsize=17)
        ys.append(y)
        if arrows and i < len(items) - 1:
            p.arrow([(NW // 2, y + h + 4), (NW // 2, y + h + gap - 4)])
        y += h + gap
    return ys, y - gap


def caption(p, y, lines, size=17):
    for i, l in enumerate(lines):
        p.text(NW // 2, y + i * (size + 7), l, size)
    return y + len(lines) * (size + 7)


def finish_narrow(title, build):
    p = Pic(title, NW, 0)
    end = build(p)
    p.h = end + 20
    return p


pics = {}


def add(name, title, wide, narrow):
    pw = Pic(title, W, H)
    wide(pw)
    pics[name] = pw
    pics[name + '-narrow'] = finish_narrow(title, narrow)


# 01
def w01(p):
    xs, w = row(p, [('Your knowledge', 'green', 'files a model reads'), ('Agent code', 'blue', 'decides the order'), ('Small open model', 'orange', 'reads and writes'), ('Answer', 'grey', 'names a file|for each claim')], gap=46, arrows=False)
    p.text(xs[0] + w + 23, 133, '+', 30, True)
    p.text(xs[1] + w + 23, 133, '+', 30, True)
    p.arrow([(xs[2] + w + 4, 125), (xs[3] - 4, 125)])
    p.text(480, 235, 'Your code calls the model and decides the order.', 17)


def n01(p):
    ys, end = column(p, [('Your knowledge', 'green', 'files a model reads'), ('Agent code', 'blue', 'decides the order'), ('Small open model', 'orange', 'reads and writes'), ('Answer', 'grey', 'names a file for each claim')], arrows=False)
    for y in ys[:2]:
        p.text(NW // 2, y + 84 + 25, '+', 30, True)
    p.arrow([(NW // 2, ys[2] + 88), (NW // 2, ys[3] - 4)])
    return caption(p, end + 36, ['Your code calls the model', 'and decides the order.'])


add('01-small-model', 'Your knowledge, agent code and a small open model together produce an answer with a file for each claim', w01, n01)


# 02
def w02(p):
    xs, w = row(p, [('Case', 'blue', 'question to facts'), ('Reading|plan', 'blue', 'which files'), ('Exact|tools', 'blue', 'numbers by code'), ('Model', 'orange', 'reads and writes'), ('Check', 'blue', 'compares answer|with your files')], y=70, h=110, gap=34, left=24, right=24)
    p.text(480, 235, 'Code runs the blue stages. The model reads and writes.', 17)


def n02(p):
    ys, end = column(p, [('1  Case', 'blue', 'question to facts'), ('2  Reading plan', 'blue', 'which files'), ('3  Exact tools', 'blue', 'numbers by code'), ('4  Model', 'orange', 'reads and writes'), ('5  Check', 'blue', 'compares the answer with your files')], h=78, gap=30)
    return caption(p, end + 34, ['Code runs the blue stages.', 'The model reads and writes.'])


add('02-path-of-an-answer', 'Five stages in a fixed order: case, reading plan, exact tools, model, check. Code runs four of them.', w02, n02)


# 03
def w03(p):
    p.w, p.h = W, 270
    row_items = [('Messy files', 'grey', 'you clean them|into source notes'), ('Knowledge|for the model', 'green', 'read by|the model'), ('Review copy', 'purple', 'you review|this copy')]
    n, gap, left = 3, 70, 60
    w = round((W - 2 * left - gap * (n - 1)) / n)
    xs = [round(left + i * (w + gap)) for i in range(n)]
    for x, it in zip(xs, row_items):
        p.box(x, 30, w, 130, it[0], it[1], it[2], size=19, subsize=15.5)
    mid = 95
    p.arrow([(xs[0] + w + 4, mid), (xs[1] - 4, mid)])
    p.arrow([(xs[1] + w + 4, mid), (xs[2] - 4, mid)])
    p.arrow([(xs[1] + w // 2, 162), (xs[1] + w // 2, 190), (xs[0] + w // 2, 190), (xs[0] + w // 2, 162)], dashed=True)
    p.text(480, 225, 'A wrong answer is traced back to its source.', 17)
    p.text(480, 252, 'Clean your files first. A model repeats their mistakes.', 15)


def n03(p):
    ys, end = column(p, [('Messy files', 'grey', 'you clean them into source notes'), ('Knowledge for the model', 'green', 'read by the model'), ('Review copy', 'purple', 'you review this copy')], h=78, gap=30)
    p.arrow([(BX + BW + 4, ys[1] + 39), (BX + BW + 22, ys[1] + 39), (BX + BW + 22, ys[0] + 39), (BX + BW + 4, ys[0] + 39)], dashed=True)
    return caption(p, end + 36, ['A wrong answer is traced', 'back to its source.'])


add('03-three-places', 'Three places of knowledge, each with one reader: messy files, knowledge for the model, review copy. Messy files are cleaned into source notes and extracted into knowledge; you review the review copy.', w03, n03)


# 04
def w04(p):
    row(p, [('Messy files', 'grey', 'notes, slides,|old reports'), ('Sort and cut', 'grey', 'keep what|you trust'), ('Source note', 'grey', 'claims tied|to evidence'), ('Knowledge|files', 'green', 'one fact each')], y=75, h=120, gap=46)
    p.text(480, 245, 'The note stays in the sources folder. The model never reads it.', 17)


def n04(p):
    ys, end = column(p, [('Messy files', 'grey', 'notes, slides, old reports'), ('Sort and cut', 'grey', 'keep what you trust'), ('Source note', 'grey', 'claims tied to evidence'), ('Knowledge files', 'green', 'one fact each')], h=78, gap=30)
    return caption(p, end + 34, ['The note stays in the sources folder.', 'The model never reads it.'])


add('04-messy-files', 'From messy files to a clean source note with evidence, then to knowledge files', w04, n04)


# 05
def w05(p):
    row(p, [('Prose', 'green', 'the reason'), ('Misconception|line', 'purple', 'a wrong reading|and its fix'), ('Catalog row', 'blue', 'an exact number'), ('Numbered|steps', 'orange', 'the order|of checks')], y=70, h=130, gap=34, arrows=False)
    p.text(480, 245, 'One fact in each bullet or row', 17)


def n05(p):
    ys, end = column(p, [('Prose', 'green', 'the reason'), ('Misconception line', 'purple', 'a wrong reading and its fix'), ('Catalog row', 'blue', 'an exact number'), ('Numbered steps', 'orange', 'the order of checks')], h=78, gap=22, arrows=False)
    return caption(p, end + 34, ['One fact in each bullet or row'])


add('05-forms', 'Four forms of knowledge: prose, misconception line, catalog row, numbered steps', w05, n05)


# 07, tags and links
def w06(p):
    p.box(360, 85, 240, 100, 'Knowledge file', 'green', 'one metric or topic')
    p.box(30, 40, 250, 80, 'Tags', 'blue', 'filter search')
    p.box(30, 150, 250, 80, 'Links', 'purple', 'read together')
    p.box(680, 40, 250, 80, 'Tag examples', 'blue', 'technology, object, layer', size=16)
    p.box(680, 150, 250, 80, 'Link kinds', 'purple', 'same name, same meaning,|derived from, related', size=16, subsize=14)
    p.arrow([(282, 80), (358, 120)])
    p.arrow([(282, 190), (358, 150)])
    p.arrow([(602, 120), (678, 80)])
    p.arrow([(602, 150), (678, 190)])


def n06(p):
    ys, end = column(p, [('Knowledge file', 'green', 'one metric or topic'), ('Tags', 'blue', 'filter search: technology, object, layer'), ('Links', 'purple', 'read together: same name, same meaning,|derived from, related')], h=78, gap=30, arrows=False)
    p.arrow([(NW // 2, ys[0] + 82), (NW // 2, ys[1] - 4)])
    p.arrow([(BX - 4, ys[0] + 39), (20, ys[0] + 39), (20, ys[2] + 39), (BX - 4, ys[2] + 39)])
    return end


add('07-tags-links', 'A knowledge file carries tags that filter search and links that name the files read together', w06, n06)


# 07, tags and links
def w06(p):
    p.box(360, 85, 240, 100, 'Knowledge file', 'green', 'one metric or topic')
    p.box(30, 40, 250, 80, 'Tags', 'blue', 'filter search')
    p.box(30, 150, 250, 80, 'Links', 'purple', 'read together')
    p.box(680, 40, 250, 80, 'Tag examples', 'blue', 'technology, object, layer', size=16)
    p.box(680, 150, 250, 80, 'Link kinds', 'purple', 'same name, same meaning,|derived from, related', size=16, subsize=14)
    p.arrow([(282, 80), (358, 120)])
    p.arrow([(282, 190), (358, 150)])
    p.arrow([(602, 120), (678, 80)])
    p.arrow([(602, 150), (678, 190)])


def n06(p):
    ys, end = column(p, [('Knowledge file', 'green', 'one metric or topic'), ('Tags', 'blue', 'filter search: technology, object, layer'), ('Links', 'purple', 'read together: same name, same meaning,|derived from, related')], h=78, gap=30, arrows=False)
    p.arrow([(NW // 2, ys[0] + 82), (NW // 2, ys[1] - 4)])
    p.arrow([(BX - 4, ys[0] + 39), (20, ys[0] + 39), (20, ys[2] + 39), (BX - 4, ys[2] + 39)])
    return end


add('07-tags-links', 'A knowledge file carries tags that filter search and links that name the files read together', w06, n06)


# 06, the order of checks in a flow
def wflow(p):
    p.h = 290
    xs, w = row(p, [('Problem', 'blue', 'measure how slow|the car is'), ('Cause', 'orange', 'warning lights, settings,|recent repairs'), ('Closing', 'grey', 'all other repairs,|then known faults')], y=30, h=110, gap=70, left=60, right=60)
    bx, bw = xs[0] + w // 2 - 40, xs[1] + w // 2 + 40 - (xs[0] + w // 2 - 40)
    p.box(bx, 195, bw, 62, 'Engine flow', 'green', 'opened by the step called Engine', size=17, subsize=14)
    p.arrow([(xs[0] + w // 2, 142), (xs[0] + w // 2, 193)], dashed=True)
    p.arrow([(xs[1] + w // 2, 142), (xs[1] + w // 2, 193)], dashed=True)


def nflow(p):
    ys, end = column(p, [('Problem', 'blue', 'measure how slow the car is'), ('Cause', 'orange', 'warning lights, settings, recent repairs'), ('Closing', 'grey', 'all other repairs, then known faults')], h=78, gap=30)
    return caption(p, end + 36, ['The step called Engine', 'opens the engine flow.'])


add('06-flow-order', 'The slow car flow in three parts, in order: problem, cause and closing. The step called Engine opens the engine flow.', wflow, nflow)


# 08, checks
def w07(p):
    row(p, [('Lint', 'purple', 'every merge'), ('Retrieval check', 'purple', 'right files found?|no model needed'), ('Benchmark', 'purple', 'whole system|answers correctly?')], y=65, h=120, gap=60)
    p.text(480, 240, 'Run the free checks first. Run the benchmark before a release.', 17)


def n07(p):
    ys, end = column(p, [('1  Lint', 'purple', 'every merge'), ('2  Retrieval check', 'purple', 'right files found? no model needed'), ('3  Benchmark', 'purple', 'whole system answers correctly?')], h=84, gap=30)
    return caption(p, end + 34, ['Run the free checks first.', 'Run the benchmark before a release.'])


add('08-checks', 'Three checks in order: lint on every merge, retrieval check without a model, benchmark of the whole system', w07, n07)


# 09, review
def w08(p):
    xs, w = row(p, [('Knowledge|file', 'green', 'status draft'), ('Your|review', 'purple', 'read as the|model sees it'), ('Reviewed', 'green', 'status reviewed')], y=50, h=110, gap=70)
    p.arrow([(xs[2] + w // 2, 162), (xs[2] + w // 2, 215), (xs[0] + w // 2, 215), (xs[0] + w // 2, 162)], dashed=True)
    p.text(480, 250, 'Trace a wrong answer to a missing fact, a retrieval miss or a model error.', 16)


def n08(p):
    ys, end = column(p, [('Knowledge file', 'green', 'status draft'), ('Your review', 'purple', 'read as the model sees it'), ('Reviewed', 'green', 'status reviewed')], h=78, gap=30)
    p.arrow([(BX + BW + 4, ys[2] + 39), (BX + BW + 22, ys[2] + 39), (BX + BW + 22, ys[0] + 39), (BX + BW + 4, ys[0] + 39)], dashed=True)
    return caption(p, end + 34, ['Trace a wrong answer to a', 'missing fact, a retrieval miss', 'or a model error.'])


add('09-review', 'Review loop: a knowledge file is read as the model sees it, reviewed, and you trace a wrong answer back to the source', w08, n08)


# 10, model
def w09(p):
    row(p, [('Knowledge', 'green', 'stays'), ('Agent code', 'blue', 'stays'), ('Open-weight|model', 'orange', 'not fine-tuned,|swap for a better one')], y=65, h=120, gap=60, arrows=False)
    p.text(480, 240, 'Same files, same code, a different model', 17)


def n09(p):
    ys, end = column(p, [('Knowledge', 'green', 'stays'), ('Agent code', 'blue', 'stays'), ('Open-weight model', 'orange', 'not fine-tuned, swap for a better one')], h=78, gap=22, arrows=False)
    return caption(p, end + 34, ['Same files, same code,', 'a different model'])


add('10-model', 'Three layers: knowledge and agent code stay, the open model can be swapped for a better one', w09, n09)


# 11, first base
def w10(p):
    xs, w = row(p, [('Ten|questions', 'grey'), ('One source|note', 'grey'), ('Knowledge|files', 'green'), ('Lint', 'purple'), ('Ask the|ten', 'orange'), ('Fix at the|source', 'grey')], y=80, h=100, gap=22, left=20, right=20)
    p.arrow([(xs[5] + w // 2, 182), (xs[5] + w // 2, 225), (xs[1] + w // 2, 225), (xs[1] + w // 2, 182)], dashed=True)
    p.text(480, 262, 'Repeat until the ten answers hold', 16)


def n10(p):
    ys, end = column(p, [('1  Ten questions', 'grey'), ('2  One source note', 'grey'), ('3  Knowledge files', 'green'), ('4  Lint', 'purple'), ('5  Ask the ten', 'orange'), ('6  Fix at the source', 'grey')], h=56, gap=26)
    p.arrow([(BX + BW + 4, ys[5] + 28), (BX + BW + 22, ys[5] + 28), (BX + BW + 22, ys[1] + 28), (BX + BW + 4, ys[1] + 28)], dashed=True)
    return caption(p, end + 34, ['Repeat until the ten answers hold'])


add('11-first-base', 'Six steps of a first knowledge base: ten questions, one source note, knowledge files, lint, ask, fix at the source', w10, n10)

for name, pic in pics.items():
    open(f'{name}.svg', 'w').write(pic.svg())
print(len(pics), 'pictures')
