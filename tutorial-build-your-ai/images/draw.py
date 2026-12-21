#!/usr/bin/env python3
"""Draws the ten infographics of the Build Your AI chapters: python3 draw.py (from this folder).
Each picture is self-contained: light boxes with dark text and grey lines read on a light and a dark page."""
from xml.sax.saxutils import escape

INK, LINE, CAP = '#1c2430', '#6b7785', '#8693a3'
FILL = {'grey': ('#e8ecf1', '#8a97a6'), 'green': ('#d8f0e0', '#2e9e5b'), 'blue': ('#dbe8fb', '#3b7dd8'),
        'orange': ('#fde6cf', '#d9822b'), 'purple': ('#e9defa', '#8a5cc7')}
W, H = 960, 280


class Pic:
    def __init__(self, title):
        self.title, self.parts = title, []

    def box(self, x, y, w, h, text, colour='grey', sub=None, size=19):
        fill, stroke = FILL[colour]
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>')
        lines = text.split('|')
        subs = sub.split('|') if sub else []
        total = len(lines) * size * 1.2 + (len(subs) * 17 + 6 if subs else 0)
        top = y + h / 2 - total / 2 + size
        for i, t in enumerate(lines):
            self.parts.append(f'<text x="{x + w / 2}" y="{top + i * size * 1.2}" text-anchor="middle" font-size="{size}" font-weight="700" fill="{INK}">{escape(t)}</text>')
        base = top + (len(lines) - 1) * size * 1.2 + 22
        for i, t in enumerate(subs):
            self.parts.append(f'<text x="{x + w / 2}" y="{base + i * 17}" text-anchor="middle" font-size="14.5" fill="{INK}">{escape(t)}</text>')

    def text(self, x, y, t, size=15, anchor='middle', bold=False):
        self.parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" {"font-weight=\"700\" " if bold else ""}fill="{CAP}">{escape(t)}</text>')

    def arrow(self, x1, y1, x2, y2, dashed=False):
        d = ' stroke-dasharray="7 6"' if dashed else ''
        self.parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2 - (0 if x2 == x1 else 9 if x2 > x1 else -9)}" y2="{y2 - (0 if y2 == y1 else 9 if y2 > y1 else -9)}" stroke="{LINE}" stroke-width="3"{d}/>')
        if abs(x2 - x1) >= abs(y2 - y1):
            s = 1 if x2 > x1 else -1
            self.parts.append(f'<path d="M{x2} {y2} l{-12 * s} -7 l0 14 z" fill="{LINE}"/>')
        else:
            s = 1 if y2 > y1 else -1
            self.parts.append(f'<path d="M{x2} {y2} l-7 {-12 * s} l14 0 z" fill="{LINE}"/>')

    def path(self, d, dashed=True):
        dash = ' stroke-dasharray="7 6"' if dashed else ''
        self.parts.append(f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="3"{dash}/>')

    def svg(self):
        body = '\n  '.join(self.parts)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(self.title)}" '
                f'font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif">\n  <title>{escape(self.title)}</title>\n  {body}\n</svg>\n')


def row(p, items, y=70, h=110, gap=40, left=30, right=30, arrows=True):
    n = len(items)
    w = (W - left - right - gap * (n - 1)) / n
    xs = [left + i * (w + gap) for i in range(n)]
    for x, it in zip(xs, items):
        p.box(round(x), y, round(w), h, it[0], it[1], it[2] if len(it) > 2 else None)
    if arrows:
        for i in range(n - 1):
            p.arrow(round(xs[i] + w + 4), y + h // 2, round(xs[i + 1] - 4), y + h // 2)
    return [round(x) for x in xs], round(w)


pics = {}

p = Pic('Your knowledge, agent code and a small open model together produce an answer with a file for each claim')
xs, w = row(p, [('Your knowledge', 'green', 'files a model reads'), ('Agent code', 'blue', 'decides the order'), ('Small open model', 'orange', 'reads and writes'), ('Answer', 'grey', 'a file for each claim')], gap=46, arrows=False)
p.arrow(xs[2] + w + 4, 125, xs[3] - 4, 125)
for i in range(2):
    p.text(xs[i] + w + 23, 133, '+', 30, bold=True)
p.parts[-1:] = [p.parts[-1]]
p.text(480, 235, 'The model is called. It does not drive.', 17)
pics['01-small-model'] = p

p = Pic('Five stages in a fixed order: case, reading plan, exact tools, model, check. Code runs four of them.')
xs, w = row(p, [('Case', 'blue', 'question to facts'), ('Reading|plan', 'blue', 'which files'), ('Exact|tools', 'blue', 'numbers by code'), ('Model', 'orange', 'reads and writes'), ('Check', 'blue', 'answer vs files')], y=95, h=110, gap=34, left=24, right=24)
p.text(480, 50, 'The code decides', 19, bold=True)
p.path(f'M{xs[0]} 76 L{xs[0]} 66 L{xs[2] + w} 66 L{xs[2] + w} 76', dashed=False)
p.path(f'M{xs[4]} 76 L{xs[4]} 66 L{xs[4] + w} 66 L{xs[4] + w} 76', dashed=False)
p.text(xs[3] + w // 2, 235, 'The model reads and writes', 17, bold=True)
pics['02-path-of-an-answer'] = p

p = Pic('Four places of knowledge, each with one reader: sources, knowledge for the model, review copy, the Book')
xs, w = row(p, [('Sources', 'grey'), ('Knowledge|for the model', 'green'), ('Review copy', 'green'), ('The Book', 'blue')], y=60, h=100, gap=50, arrows=False)
p.arrow(xs[0] + w + 4, 110, xs[1] - 4, 110)
p.arrow(xs[2] - 4, 110, xs[1] + w + 4, 110, dashed=True)
for x, t in zip(xs, ['Input to extraction', 'Read by the model', 'Read by the expert', 'Read by the learner']):
    p.text(x + w // 2, 195, t, 17, bold=True)
for x, t in zip(xs, ['project/sources/', 'ai-knowledge/', 'human-knowledge/', 'HTML pages of Isvara']):
    p.text(x + w // 2, 222, t, 15)
pics['03-four-places'] = p

p = Pic('From the expert to a source note with evidence, then to knowledge files')
row(p, [('Expert', 'grey', 'tacit judgment'), ('Interview', 'grey', 'when a reading|misleads'), ('Source note', 'grey', 'claims tied|to evidence'), ('Knowledge|files', 'green', 'one fact each')], y=75, h=120, gap=46)
p.text(480, 245, 'The note stays in the sources folder. The model never reads it.', 17)
pics['04-source-note'] = p

p = Pic('Four forms of knowledge: prose, misconception line, catalog row, numbered steps')
row(p, [('Prose', 'green', 'the reason'), ('Misconception|line', 'purple', 'a wrong reading|and its fix'), ('Catalog row', 'blue', 'an exact number'), ('Numbered|steps', 'orange', 'the order|of checks')], y=70, h=130, gap=34, arrows=False)
p.text(480, 245, 'One fact in each bullet or row', 17)
pics['05-forms'] = p

p = Pic('A knowledge file carries tags that filter search and links that name the files read together')
p.box(360, 85, 240, 100, 'Knowledge file', 'green', 'one metric or topic')
p.box(30, 40, 250, 80, 'Tags', 'blue', 'filter search')
p.box(30, 150, 250, 80, 'Links', 'purple', 'read together')
p.box(680, 40, 250, 80, 'technology  object  layer', 'blue', size=16)
p.box(680, 150, 250, 80, 'same name  same meaning|derived from  related', 'purple', size=15)
p.arrow(282, 80, 358, 120)
p.arrow(282, 190, 358, 150)
p.arrow(602, 120, 678, 80)
p.arrow(602, 150, 678, 190)
pics['06-tags-links'] = p

p = Pic('Three checks in order: lint on every merge, retrieval check without a model, benchmark of the whole system')
row(p, [('Lint', 'purple', 'every merge'), ('Retrieval check', 'purple', 'right files found?|no model needed'), ('Benchmark', 'purple', 'whole system|answers correctly?')], y=65, h=120, gap=60)
p.text(480, 240, 'Free checks first. The benchmark proves a release.', 17)
pics['07-checks'] = p

p = Pic('Review loop: a knowledge file is read as the model sees it, reviewed, and a wrong answer is traced back to the source')
xs, w = row(p, [('Knowledge|file', 'green', 'status draft'), ('Expert|review', 'purple', 'read as the|model sees it'), ('Reviewed', 'green', 'status reviewed')], y=50, h=110, gap=70)
p.path(f'M{xs[2] + w // 2} 162 L{xs[2] + w // 2} 215 L{xs[0] + w // 2} 215 L{xs[0] + w // 2} 168', dashed=True)
p.text(480, 245, 'A wrong answer is traced to a missing fact, a retrieval miss or a model error.', 16)
pics['08-review'] = p

p = Pic('Three layers: knowledge and agent code stay, the open model can be swapped for a better one')
row(p, [('Knowledge', 'green', 'stays'), ('Agent code', 'blue', 'stays'), ('Open-weight|model', 'orange', 'not fine-tuned|swap for a better one')], y=65, h=120, gap=60, arrows=False)
p.text(480, 240, 'Same files, same code, a different model', 17)
pics['09-model'] = p

p = Pic('Six steps of a first knowledge base: ten questions, one source note, digest, lint, ask, fix at the source')
xs, w = row(p, [('Ten|questions', 'grey'), ('One source|note', 'grey'), ('Digest', 'green'), ('Lint', 'purple'), ('Ask the|ten', 'orange'), ('Fix at the|source', 'grey')], y=80, h=100, gap=22, left=20, right=20)
p.path(f'M{xs[5] + w // 2} 182 L{xs[5] + w // 2} 225 L{xs[1] + w // 2} 225 L{xs[1] + w // 2} 188', dashed=True)
p.text(480, 258, 'Repeat until the ten answers hold', 16)
pics['10-first-base'] = p

for name, pic in pics.items():
    open(f'{name}.svg', 'w').write(pic.svg())
print(len(pics), 'pictures')
