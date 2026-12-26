#!/usr/bin/env python3
"""Draws the nine pictures of the Build Your AI guide, each in a wide and a narrow (phone) layout:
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


# 01, what AI misses
def w1(p):
    xs, w = row(p, [('Twenty real|questions', 'grey', 'from people who|asked you'), ('General AI', 'orange', 'answers each one'), ('Your mark', 'purple', 'right, shallow|or wrong'), ('Your topics', 'green', 'shallow and|wrong answers')], y=65, h=125, gap=46)
    p.text(480, 240, 'Leave out what AI already answers well.', 17)


def n1(p):
    ys, end = column(p, [('Twenty real questions', 'grey', 'from people who asked you'), ('General AI', 'orange', 'answers each one'), ('Your mark', 'purple', 'right, shallow or wrong'), ('Your topics', 'green', 'shallow and wrong answers')], h=78, gap=30)
    return caption(p, end + 34, ['Leave out what AI', 'already answers well.'])


add('01-what-ai-misses', 'Twenty real questions go to AI, each answer is marked right, shallow or wrong, and the shallow and wrong ones become your topics', w1, n1)


# 02, the map of the field: a verb on each arrow
def labelled(p, pts, x, y, t, size=15):
    p.arrow(pts)
    p.text(x, y, t, size)


def w2(p):
    p.h = 420
    p.box(30, 175, 170, 70, 'Weather', 'blue')
    p.box(330, 20, 190, 64, 'Trips and driver', 'grey')
    p.box(330, 120, 190, 64, 'Engine', 'grey')
    p.box(330, 236, 190, 64, 'Tyres', 'grey')
    p.box(330, 336, 190, 64, 'Brakes', 'grey')
    p.box(740, 165, 190, 90, 'Fuel use', 'orange', 'what the owner notices')
    labelled(p, [(202, 195), (328, 156)], 255, 160, 'cools')
    labelled(p, [(202, 225), (328, 264)], 250, 272, 'softens')
    labelled(p, [(202, 210), (738, 210)], 612, 204, 'thickens the air')
    p.arrow([(425, 86), (425, 118)])
    p.text(505, 108, 'keep it cold', 15)
    labelled(p, [(522, 152), (738, 192)], 668, 146, 'burns more when cold')
    labelled(p, [(522, 268), (738, 228)], 672, 284, 'harder to roll when soft')
    labelled(p, [(522, 368), (835, 368), (835, 257)], 670, 356, 'hold the car back when they drag')


def n2(p):
    p.box(40, 20, 180, 66, 'Weather', 'blue', size=21)
    p.box(260, 20, 180, 66, 'Trips, driver', 'grey', size=21)
    p.box(8, 175, 130, 66, 'Tyres', 'grey', size=21)
    p.box(192, 175, 130, 66, 'Engine', 'grey', size=21)
    p.box(342, 175, 130, 66, 'Brakes', 'grey', size=21)
    p.box(110, 345, 260, 84, 'Fuel use', 'orange', 'what the owner notices', size=22, subsize=17)
    p.arrow([(95, 88), (85, 173)])
    p.text(48, 135, 'softens', 16)
    p.arrow([(195, 88), (232, 173)])
    p.text(242, 128, 'cools', 16)
    p.arrow([(165, 88), (165, 343)])
    p.text(210, 285, 'thickens', 16)
    p.text(210, 305, 'the air', 16)
    p.arrow([(350, 88), (290, 173)])
    p.text(385, 135, 'keep it cold', 16)
    p.arrow([(75, 243), (130, 343)])
    p.text(48, 305, 'hard to roll', 16)
    p.arrow([(262, 243), (262, 343)])
    p.text(314, 300, 'burns more', 16)
    p.arrow([(410, 243), (340, 343)])
    p.text(425, 300, 'drag', 16)
    return 440


add('02-map-of-the-field', 'The map of a car mechanic: weather, trips, engine, tyres and brakes lead to fuel use, with a verb on each arrow', w2, n2)


# 03, one list
def w3(p):
    p.h = 290
    for i, t in enumerate(['Blog posts', 'Videos and talks', 'Documents', 'Emails']):
        p.box(30, 20 + i * 62, 200, 50, t, 'grey', size=17)
        p.arrow([(232, 45 + i * 62), (328, 118 + i * 16)])
    p.box(332, 85, 240, 115, 'One list of claims', 'green', 'each with its source|and its date')
    for i, (t, c, s) in enumerate([('Keep', 'green', 'you still stand behind it'), ('Correct', 'blue', 'true under a condition'), ('Drop', 'purple', 'with the reason')]):
        p.box(690, 20 + i * 84, 240, 68, t, c, s, size=18)
        p.arrow([(574, 125 + i * 18), (688, 54 + i * 84)])


def n3(p):
    ys, end = column(p, [('Your scattered sources', 'grey', 'posts, videos, documents, emails'), ('One list of claims', 'green', 'each with its source and its date'), ('Your decision', 'purple', 'keep, correct or drop')], h=84, gap=32)
    return caption(p, end + 34, ['AI collects the claims.', 'You decide on each one.'])


add('03-one-list', 'Posts, videos, documents and emails become one list of claims, and you decide to keep, correct or drop each one', w3, n3)


# 04, the interview
def w4(p):
    row(p, [('A real case', 'grey', 'told aloud,|start to end'), ('The interviewer', 'orange', 'what did you see first?|what did you rule out?|when does the rule fail?'), ('Your experience', 'green', 'reasons, exceptions,|warning signs')], y=60, h=130, gap=60)
    p.text(480, 240, 'The interviewer can be a curious beginner, or AI.', 17)


def n4(p):
    ys, end = column(p, [('A real case', 'grey', 'told aloud, start to end'), ('The interviewer', 'orange', 'what did you see first?|what did you rule out?|when does the rule fail?'), ('Your experience', 'green', 'reasons, exceptions, warning signs')], h=112, gap=30)
    return caption(p, end + 34, ['The interviewer can be', 'a curious beginner, or AI.'])


add('04-interview', 'You tell a real case, an interviewer asks about it, and the answers hold your reasons, exceptions and warning signs', w4, n4)


# 05, a wrong belief
def w5(p):
    row(p, [('The belief', 'purple', '"The dashboard shows|my exact fuel use."'), ('What is true', 'blue', 'It shows a number.'), ('Why it fails', 'orange', 'The car calculates it,|so it is an estimate.'), ('Look instead', 'green', 'at the litres you|fill at the pump')], y=60, h=125, gap=44)
    p.text(480, 235, 'A belief without a reason beside it stays out.', 17)


def n5(p):
    ys, end = column(p, [('The belief', 'purple', '"The dashboard shows|my exact fuel use."'), ('What is true', 'blue', 'It shows a number.'), ('Why it fails', 'orange', 'The car calculates it,|so it is an estimate.'), ('Look instead', 'green', 'at the litres you|fill at the pump')], h=94, gap=28)
    return caption(p, end + 34, ['A belief without a reason', 'beside it stays out.'])


add('05-wrong-belief', 'A wrong belief in four parts: the belief in quotation marks, what is true in it, why it fails, and what to look at instead', w5, n5)


# 06, the order of the checks
def w6(p):
    xs, w = row(p, [('1  Measure', 'blue', 'how much more fuel?'), ('2  Ask', 'orange', 'shorter trips?|colder weather?'), ('3  Look', 'orange', 'soft tyre?|a brake that drags?'), ('4  Read', 'orange', 'engine fault codes')], y=45, h=110, gap=44)
    p.box(xs[0], 205, W - 60, 52, 'The search ends at the first check that explains the problem', 'green', size=17)
    for x in xs:
        p.arrow([(x + w // 2, 157), (x + w // 2, 203)], dashed=True)


def n6(p):
    ys, end = column(p, [('1  Measure', 'blue', 'how much more fuel?'), ('2  Ask', 'orange', 'shorter trips? colder weather?'), ('3  Look', 'orange', 'soft tyre? a brake that drags?'), ('4  Read', 'orange', 'engine fault codes')], h=78, gap=30)
    return caption(p, end + 34, ['The search ends at the first check', 'that explains the problem.'])


add('06-order-of-checks', 'Four checks in order: measure the fuel use, ask about trips and weather, look at tyres and brakes, read the engine fault codes', w6, n6)


# 07, the form
def w7(p):
    p.h = 290
    p.box(30, 80, 210, 120, 'Your lists', 'grey', 'claims, wrong beliefs|and checks')
    p.arrow([(244, 140), (346, 140)])
    p.box(350, 75, 250, 130, 'Fuel use of a car', 'green', 'one topic, one fact on each line,|one word for each idea', size=18, subsize=14)
    p.box(690, 30, 240, 80, 'Engine', 'green', 'its own file', size=18)
    p.box(690, 170, 240, 80, 'Tyres', 'green', 'its own file', size=18)
    p.arrow([(602, 115), (688, 75)])
    p.arrow([(602, 165), (688, 205)])
    p.text(645, 145, 'links', 15)


def n7(p):
    ys, end = column(p, [('Your lists', 'grey', 'claims, wrong beliefs and checks'), ('Fuel use of a car', 'green', 'one topic, one fact on each line,|one word for each idea')], h=96, gap=34)
    p.box(20, end + 60, 205, 74, 'Engine', 'green', 'its own file', size=20, subsize=16)
    p.box(255, end + 60, 205, 74, 'Tyres', 'green', 'its own file', size=20, subsize=16)
    p.arrow([(190, end + 4), (125, end + 56)])
    p.arrow([(290, end + 4), (355, end + 56)])
    p.text(240, end + 40, 'links', 16)
    return end + 134


add('07-form', 'Your claims, wrong beliefs and checks become small files, each with one topic and one fact on each line, joined by links', w7, n7)


# 08, the review loop
def w8r(p):
    xs, w = row(p, [('Read the file', 'purple', 'lost conditions:|when, only, unless'), ('Ask again', 'orange', 'the questions|from page 1'), ('Find the cause', 'purple', 'missing, wrong,|unused or misread'), ('Correct|the file', 'green')], y=45, h=110, gap=44)
    p.arrow([(xs[3] + w // 2, 157), (xs[3] + w // 2, 205), (xs[1] + w // 2, 205), (xs[1] + w // 2, 159)], dashed=True)
    p.text(480, 245, 'Correct the file, then ask the questions again.', 17)


def n8r(p):
    ys, end = column(p, [('Read the file', 'purple', 'lost conditions: when, only, unless'), ('Ask again', 'orange', 'the questions from page 1'), ('Find the cause', 'purple', 'missing, wrong, unused or misread'), ('Correct the file', 'green')], h=78, gap=30)
    p.arrow([(BX + BW + 4, ys[3] + 39), (BX + BW + 22, ys[3] + 39), (BX + BW + 22, ys[1] + 39), (BX + BW + 4, ys[1] + 39)], dashed=True)
    return caption(p, end + 34, ['Correct the file, then ask', 'the questions again.'])


add('08-review', 'A review loop: read the file, ask the questions again, find the cause of a wrong answer, correct the file, and ask again', w8r, n8r)


# 09, in public
def w9p(p):
    p.h = 290
    xs, w = row(p, [('A visitor', 'grey', 'asks a question'), ('Your website', 'blue', 'finds the matching|passages'), ('AI service', 'orange', 'writes from|the passages'), ('The answer', 'grey', 'names the file')], y=30, h=100, gap=50)
    p.box(xs[1], 200, w, 66, 'Your files', 'green', 'public, with your name')
    p.arrow([(xs[1] + w // 2, 198), (xs[1] + w // 2, 132)])
    p.arrow([(xs[3] + w // 2, 132), (xs[3] + w // 2, 233), (xs[1] + w + 4, 233)], dashed=True)
    p.text(690, 222, 'the visitor can open the file', 15)


def n9p(p):
    ys, end = column(p, [('A visitor', 'grey', 'asks a question'), ('Your website', 'blue', 'finds the matching passages'), ('AI service', 'orange', 'writes from the passages'), ('The answer', 'grey', 'names the file'), ('Your files', 'green', 'public, with your name')], h=74, gap=30)
    return caption(p, end + 34, ['The visitor can open the file', 'behind the answer.'])


add('09-in-public', 'A visitor asks on your website, the matching passages from your files go to an AI service, and the answer names its file', w9p, n9p)


# the framework, for the page that opens the guide
STAGES = [('Find', 'blue', '1  What AI does not have|2  The map of your field'), ('Recall', 'orange', '3  One list of claims|4  Unwritten experience'), ('Shape', 'purple', '5  The wrong beliefs|6  The order of checks|7  A form for AI'), ('Share', 'green', '8  Your review|9  Files and answers')]


def w0(p):
    xs, w = row(p, STAGES, y=40, h=130, gap=40, left=20, right=20)
    p.arrow([(xs[3] + w // 2, 172), (xs[3] + w // 2, 220), (xs[0] + w // 2, 220), (xs[0] + w // 2, 174)], dashed=True)
    p.text(480, 255, 'Then the next topic', 17)


def n0(p):
    ys, end = column(p, STAGES, h=108, gap=30)
    p.arrow([(BX + BW + 4, ys[3] + 54), (BX + BW + 22, ys[3] + 54), (BX + BW + 22, ys[0] + 54), (BX + BW + 4, ys[0] + 54)], dashed=True)
    return caption(p, end + 34, ['Then the next topic'])


add('framework', 'Four stages, nine pages: find, recall, shape and share, and then the next topic', w0, n0)

for name, pic in pics.items():
    open(f'{name}.svg', 'w').write(pic.svg())
print(len(pics), 'pictures')
