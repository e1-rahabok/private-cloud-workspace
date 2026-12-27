"""The drawing kit of the two guides, Build Your AI (tutorial-build-your-ai/images/draw.py) and the steps of the tutorial
(tools/tutorial_step_pictures.py): boxes with a role, arrows, a key, each picture in a wide and a narrow (phone) layout.

A colour has one meaning in every picture, so a box takes a role and never a colour: YOU is what the reader does, AI is AI at work,
WRITTEN is what is written down, OTHER is everything else, in grey. The key under a picture is written from the roles that it uses.

The files follow the conventions of agent-e2's diagram_text.py (width and height on the root, boxes as rects, arrows as
paths with a marker, bold titles, a key of 16-pixel squares), so tools/docs.py writes each picture's text twin.
Boxes are light with dark text and the lines are mid grey, so a picture reads on a light and on a dark page."""
from pathlib import Path
from xml.sax.saxutils import escape

INK, LINE, CAP = '#1c2430', '#6b7785', '#7f8b99'
YOU, AI, WRITTEN, OTHER = 'you', 'ai', 'written', 'other'
ROLE = {YOU: ('#dbe8fb', '#3b7dd8', 'You'), AI: ('#fde6cf', '#d9822b', 'AI'),
        WRITTEN: ('#d8f0e0', '#2e9e5b', 'What you write down'), OTHER: ('#ebedf0', '#8a97a6', 'Other people and things')}

# Line drawings on a 24 x 24 grid.
ICON = {
    'person': 'M12 4a4 4 0 1 0 0 8a4 4 0 1 0 0 -8z M4 21c0-4.4 3.6-6.5 8-6.5s8 2.1 8 6.5',
    'spark': 'M11 4l2.2 5.8L19 12l-5.8 2.2L11 20l-2.2-5.800L3 12l5.800-2.200z M19 3v4 M17 5h4',
    'page': 'M6 3h8l4 4v14H6z M14 3v4h4 M9 12h6 M9 16h6',
    'pages': 'M9 3h7l4 4v10H9z M16 3v4h4 M5 7v14h11',
    'list': 'M9 6h11 M9 12h11 M9 18h11 M4 6h1 M4 12h1 M4 18h1',
    'ask': 'M4 4h16v11H11l-5 5v-5H4z M9 9.500h6',
    'web': 'M3 5h18v14H3z M3 9h18 M6 7h.1 M9 7h.1',
    'warn': 'M12 4l9 16H3z M12 10v4 M12 17v.2',
    'people': 'M9 5a3.5 3.5 0 1 0 0 7a3.5 3.5 0 1 0 0 -7z M2.500 20c0-3.800 2.900-5.500 6.500-5.500s6.500 1.700 6.500 5.500 M16 5.500a3.200 3.200 0 0 1 0 6 M18.500 15c2 .8 3 2.500 3 5',
}


def wrap(text, size, width, bold=False):
    """Lines of at most `width` pixels; `|` forces a break. The width of a letter is estimated on the wide side."""
    limit, out = width / (size * (0.56 if bold else 0.52)), []
    for part in text.split('|'):
        line = ''
        for word in part.split():
            if line and len(line) + 1 + len(word) > limit:
                out.append(line)
                line = word
            else:
                line = f'{line} {word}'.strip()
        out.append(line)
    return out


class Cell:
    """A box before it has a place: its role, a bold title, the text under it and an icon. `frac` is its share of a row."""

    def __init__(self, role, title, sub=None, icon=None, frac=1, left=False, size=18, subsize=15):
        self.role, self.title, self.sub, self.icon, self.frac, self.left, self.size, self.subsize = role, title, sub, icon, frac, left, size, subsize

    def lines(self, w):
        inner = w - (40 if self.left else 22)
        subs = self.sub if isinstance(self.sub, list) else [self.sub] if self.sub else []
        return wrap(self.title, self.size, inner, True) if self.title else [], [wrap(s, self.subsize, inner) for s in subs]

    def height(self, w):
        title, subs = self.lines(w)
        h = 28 + len(title) * self.size * 1.2 + sum(len(s) * self.subsize * 1.3 + 5 for s in subs)
        return round(h + (36 if self.icon else 0))


class Pic:
    def __init__(self, title, w, labels=None):
        self.title, self.w, self.parts, self.roles, self.end = title, w, [], set(), 0
        self.labels = {role: label for role, (_, _, label) in ROLE.items()} | (labels or {})
        self.wide = w > 600
        self.x0, self.x1 = (20, w - 20) if self.wide else (14, w - 14)

    def _lines(self, x, y, lines, size, bold, anchor='middle', colour=INK, lead=1.3):
        """One text element for the lines of a label, so that the text twin reads them as one phrase."""
        spans = ''.join(f'<tspan x="{x:g}" dy="{0 if i == 0 else round(size * lead, 1)}">{escape(t + (" " if i < len(lines) - 1 else ""))}</tspan>' for i, t in enumerate(lines))
        weight = ' font-weight="bold"' if bold else ''
        self.parts.append(f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-size="{size}"{weight} fill="{colour}">{spans}</text>')

    def box(self, x, y, w, h, cell):
        fill, stroke, _ = ROLE[cell.role]
        self.roles.add(cell.role)
        self.end = max(self.end, y + h)
        self.parts.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        title, subs = cell.lines(w)
        top = y + 14 if cell.left else y + (h - cell.height(w)) / 2 + 14
        tx, anchor = (x + 20, 'start') if cell.left else (x + w / 2, 'middle')
        if cell.icon:
            self.icon(cell.icon, tx if cell.left else tx - 15, top, 30, stroke)
            top += 36
        if title:
            self._lines(tx, top + cell.size * 0.92, title, cell.size, True, anchor, lead=1.2)
            top += len(title) * cell.size * 1.2
        for s in subs:
            top += 5
            self._lines(tx, top + cell.subsize * 0.95, s, cell.subsize, False, anchor)
            top += len(s) * cell.subsize * 1.3

    def icon(self, name, x, y, size, colour):
        self.parts.append(f'<g transform="translate({x:g} {y:g}) scale({size / 24:g})"><path d="{ICON[name]}" fill="none" stroke="{colour}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></g>')

    def text(self, x, y, t, size=15, anchor='middle'):
        self._lines(x, y, t.split('|'), size, False, anchor, CAP, 1.2)
        self.end = max(self.end, y + (len(t.split('|')) - 1) * size * 1.2 + 6)

    def arrow(self, pts, dashed=False, both=False):
        d = 'M ' + ' L '.join(f'{x:g} {y:g}' for x, y in pts)
        self.parts.append(f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="2.6"{" stroke-dasharray=\"7 6\"" if dashed else ""}{" marker-start=\"url(#ah)\"" if both else ""} marker-end="url(#ah)"/>')
        self.end = max([self.end] + [y for _, y in pts])

    def line(self, x1, y1, x2, y2, colour=LINE, width=2, head=False):
        """A line of a small sketch, without a marker: the text twin leaves it out."""
        import math
        d = f'M{x1:g} {y1:g}L{x2:g} {y2:g}'
        if head:
            a = math.atan2(y2 - y1, x2 - x1)
            for s in (2.6, -2.6):
                d += f'M{x2:g} {y2:g}L{x2 + 8 * math.cos(a + s):g} {y2 + 8 * math.sin(a + s):g}'
        self.parts.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round"/>')

    def row(self, y, cells, gap=None, arrows=True, labels=None, x0=None, x1=None):
        """Boxes side by side with one height, an arrow between two neighbours; returns [(x, y, w, h)]."""
        x0, x1 = self.x0 if x0 is None else x0, self.x1 if x1 is None else x1
        gap = gap if gap is not None else (44 if self.wide else 26) if arrows else 12
        room = x1 - x0 - gap * (len(cells) - 1)
        total = sum(c.frac for c in cells)
        ws = [room * c.frac / total for c in cells]
        h = max(c.height(w) for c, w in zip(cells, ws))
        out, x = [], x0
        for c, w in zip(cells, ws):
            self.box(round(x), y, round(w), h, c)
            out.append((round(x), y, round(w), h))
            x += w + gap
        if arrows:
            for i, (a, b) in enumerate(zip(out, out[1:])):
                self.arrow([(a[0] + a[2] + 4, y + h / 2), (b[0] - 4, y + h / 2)])
                if labels and labels[i]:
                    n = labels[i].count('|')
                    self.text((a[0] + a[2] + b[0]) / 2, y + h / 2 - 12 - n * 16, labels[i], 13.5)
        return out

    def column(self, y, cells, gap=30, labels=None, x0=None, x1=None):
        """Boxes one under the other, joined by arrows; returns [(x, y, w, h)]."""
        x0, x1 = self.x0 if x0 is None else x0, self.x1 if x1 is None else x1
        out = []
        for i, c in enumerate(cells):
            h = c.height(x1 - x0)
            self.box(x0, y, x1 - x0, h, c)
            out.append((x0, y, x1 - x0, h))
            if i < len(cells) - 1:
                cx = (x0 + x1) / 2
                self.arrow([(cx, y + h + 4), (cx, y + h + gap - 4)])
                if labels and labels[i]:
                    self.text(cx + 14, y + h + gap / 2 + 5, labels[i], 15, 'start')
            y += h + gap
        return out

    def key(self):
        """The key under the picture: each role that the picture uses, on a second line when the first is full."""
        y, x = round(self.end + 26), self.x0
        for r in [r for r in (YOU, AI, WRITTEN, OTHER) if r in self.roles]:
            fill, stroke, label = *ROLE[r][:2], self.labels[r]
            w = 24 + len(label) * 8
            if x + w > self.x1:
                x, y = self.x0, y + 26
            self.parts.append(f'<rect x="{x}" y="{y}" width="16" height="16" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
            self.parts.append(f'<text x="{x + 24}" y="{y + 13}" text-anchor="start" font-size="15" fill="{CAP}">{label}</text>')
            x += w + 26
        self.h = y + 24

    def svg(self):
        body = '\n  '.join(self.parts)
        t = escape(self.title, {'"': '&quot;'})
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" role="img" '
                f'aria-label="{t}" font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif">\n'
                f'  <title>{escape(self.title)}</title>\n'
                f'  <defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/></marker></defs>\n'
                f'  {body}\n</svg>\n')


class Set:
    """The pictures of one guide, each in a wide and a narrow layout. `labels` replaces words of the key where a guide needs its own."""

    def __init__(self, labels=None):
        self.labels, self.pics = labels, {}

    def add(self, name, title, draw):
        """`draw` takes a picture and reads `p.wide` to choose its layout."""
        for suffix, w in (('', 960), ('-narrow', 480)):
            p = Pic(title, w, self.labels)
            draw(p)
            p.key()
            self.pics[name + suffix] = p

    def write(self, folder, stale='*.svg'):
        """Writes every picture into `folder` and removes the files matching `stale` that the set no longer holds."""
        for old in Path(folder).glob(stale):
            if old.stem not in self.pics:
                old.unlink()
        for name, pic in self.pics.items():
            (Path(folder) / f'{name}.svg').write_text(pic.svg(), encoding='utf-8')
        print(len(self.pics), 'pictures')


def flow(p, cells, y=12):
    """The usual path of a page: side by side on a wide screen, one under the other on a phone."""
    return p.row(y, cells) if p.wide else p.column(y, cells)


def below(p, box, other, label, narrow_label=None):
    """A dashed arrow back from `box` to `other`: under the row on a wide screen, beside the column on a phone."""
    if p.wide:
        y = box[1] + box[3]
        a, b = box[0] + box[2] / 2, other[0] + other[2] / 2
        p.arrow([(a, y + 4), (a, y + 34), (b, y + 34), (b, y + 4)], dashed=True)
        p.text((a + b) / 2, y + 56, label)
    else:
        p.text(p.w / 2, p.end + 24, narrow_label or label)
