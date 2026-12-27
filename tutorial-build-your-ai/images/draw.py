#!/usr/bin/env python3
"""Draws the pictures of the Build Your AI guide, two for each page, each in a wide and a narrow (phone) layout:
python3 draw.py (from this folder). `NN-steps` shows the steps of a page, `NN-example` shows the car mechanic's example.

The boxes, the roles and their colours (R-CONTENT-034 in isvara's content.md) are in tools/guide_pictures.py."""
import sys

sys.path.insert(0, '../../tools')
from guide_pictures import AI, CAP, Cell, LINE, OTHER, ROLE, Set, WRITTEN, YOU, below, flow, wrap  # noqa: E402

pictures = Set()
add = pictures.add


# ---------- 01, knowledge that AI does not have ----------
def s1(p):
    flow(p, [Cell(OTHER, 'Twenty real questions', "in people's own words", 'ask'), Cell(AI, 'AI answers', 'each one in a new conversation', 'spark'),
             Cell(YOU, 'You mark', 'right, shallow or wrong', 'person'), Cell(WRITTEN, 'Your own lines', 'what you would have said, grouped by topic', 'list')])


def e1(p):
    rows = [('Where do I find the right tyre pressure?', 'On the label in the door frame.', 'Right', None),
            ('Why does my car use more fuel than before?', 'A list of ten causes.', 'Shallow', 'Shorter trips are a common cause.'),
            ('Does a new air filter save fuel?', 'Yes.', 'Wrong', 'Not in a modern car.')]
    y = 12
    for q, a, m, own in rows:
        last = Cell(WRITTEN, own, frac=1.3, size=16) if own else None
        if p.wide:
            cells = [Cell(OTHER, q, frac=1.5, size=16), Cell(AI, None, a, frac=1.1), Cell(YOU, m, frac=0.6, size=16)]
            # A right answer needs no line, so its row ends at the mark; the shares keep the columns of the rows aligned.
            room = p.x1 - p.x0 - 3 * 34
            b = p.row(y, cells + [last], gap=34) if last else p.row(y, cells, gap=34, x1=p.x0 + 2 * 34 + room * 3.2 / 4.5)
            y = b[0][1] + b[0][3] + 14
        else:
            b = p.row(y, [Cell(OTHER, q, size=17)])
            y2 = b[0][1] + b[0][3] + 8
            b = p.row(y2, [Cell(AI, None, a, frac=1.7, subsize=16), Cell(YOU, m, size=17)])
            if last:
                b = p.row(b[0][1] + b[0][3] + 8, [Cell(WRITTEN, own, size=17)])
            y = b[0][1] + b[0][3] + 28


add('01-steps', 'Twenty real questions go to AI. You mark each answer right, shallow or wrong, and write your own line where AI fell short', s1)
add('01-example', "Three questions for the car mechanic, with AI's answer, the mechanic's mark and the line the mechanic would have said", e1)


# ---------- 02, the map of your field ----------
def sketch(p, x, y, stage):
    """A map of four things, 170 x 120, as it stands after a step."""
    at = {'a': (0, 6), 'b': (100, 0), 'c': (10, 84), 'd': (104, 72)}
    if stage >= 2:
        for (x1, y1, x2, y2) in ((62, 22, 97, 18), (34, 40, 38, 81), (74, 98, 101, 92), (134, 34, 136, 69)):
            p.line(x + x1, y + y1, x + x2, y + y2, head=True)
    for k, (dx, dy) in at.items():
        role = WRITTEN if stage == 4 and k == 'd' else OTHER
        fill, stroke, _ = ROLE[role]
        p.roles.add(role)
        p.parts.append(f'<rect x="{x + dx}" y="{y + dy}" width="62" height="32" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
    blue = ROLE[YOU][1]
    if stage >= 3:
        p.parts.append(f'<ellipse cx="{x + 135}" cy="{y + 88}" rx="46" ry="28" fill="none" stroke="{blue}" stroke-width="2.6"/>')
        for k in 'ac':
            p.line(x + at[k][0] + 22, y + at[k][1] + 16, x + at[k][0] + 29, y + at[k][1] + 23, blue, 3)
            p.line(x + at[k][0] + 29, y + at[k][1] + 23, x + at[k][0] + 42, y + at[k][1] + 9, blue, 3)
    p.end = max(p.end, y + 118)


def s2(p):
    cells = [Cell(YOU, '1  Write the things', 'about ten boxes', size=17), Cell(YOU, '2  Draw the arrows', 'with a verb on each', size=17),
             Cell(YOU, '3  Mark the trouble', 'circle the problem, tick the causes', size=17), Cell(YOU, '4  Place your topic', 'the boxes joined to it are its neighbours', size=17)]
    if p.wide:
        for i, b in enumerate(p.row(12, cells)):
            sketch(p, b[0] + b[2] / 2 - 85, b[1] + b[3] + 26, i + 1)
    else:
        y = 12
        for i in (0, 2):
            bs = p.row(y, cells[i:i + 2])
            for j, b in enumerate(bs):
                sketch(p, b[0] + b[2] / 2 - 85, b[1] + b[3] + 22, i + j + 1)
            y = p.end + 30


def e2(p):
    def thing(x, y, w, h, t, size=18):
        p.box(x, y, w, h, Cell(OTHER, t, size=size))

    def verb(pts, x, y, t):
        p.arrow(pts)
        p.text(x, y, t)
    if p.wide:
        thing(20, 175, 170, 62, 'Weather')
        for y, t in ((12, 'Short trips'), (118, 'Engine'), (232, 'Tyres'), (332, 'Brakes')):
            thing(330, y, 190, 62, t)
        p.box(740, 157, 200, 96, Cell(WRITTEN, 'Fuel use', 'the first topic to write about'))
        verb([(192, 193), (328, 152)], 250, 155, 'cools')
        verb([(192, 219), (328, 260)], 246, 266, 'softens')
        verb([(192, 206), (738, 206)], 616, 199, 'thickens the air')
        verb([(425, 76), (425, 116)], 440, 101, '')
        p.text(436, 101, 'keep it cold', anchor='start')
        verb([(522, 149), (738, 182)], 660, 146, 'burns more when cold')
        verb([(522, 263), (738, 230)], 668, 276, 'harder to roll when soft')
        verb([(522, 363), (840, 363), (840, 256)], 670, 353, 'hold the car back when they drag')
    else:
        thing(30, 12, 180, 62, 'Weather')
        thing(270, 12, 180, 62, 'Short trips')
        thing(8, 168, 126, 62, 'Tyres')
        thing(196, 168, 126, 62, 'Engine')
        thing(344, 168, 128, 62, 'Brakes')
        p.box(110, 340, 260, 88, Cell(WRITTEN, 'Fuel use', 'the first topic to write about'))
        verb([(85, 76), (76, 166)], 44, 128, 'softens')
        verb([(195, 76), (236, 166)], 246, 120, 'cools')
        verb([(165, 76), (165, 338)], 214, 282, 'thickens|the air')
        verb([(355, 76), (294, 166)], 388, 128, 'keep it cold')
        verb([(72, 232), (130, 338)], 46, 296, 'hard to roll')
        verb([(262, 232), (262, 338)], 310, 268, 'burns more')
        verb([(408, 232), (346, 338)], 412, 296, 'drag')


add('02-steps', 'A map in four steps: write the things in your field, draw the arrows between them, mark the problem and its causes, and place your topic', s2)
add('02-example', "The car mechanic's map: weather, short trips, engine, tyres and brakes lead to fuel use, with a verb on each arrow", e2)


# ---------- 03, one list from scattered sources ----------
def s3(p):
    rest = [Cell(AI, 'AI lists the claims', 'one statement each, with its source and date', 'spark'), Cell(YOU, 'You decide', 'keep, correct or drop each claim', 'person'),
            Cell(WRITTEN, 'Your list of claims', 'each with what it rests on', 'list')]
    names = ['Blog posts', 'Videos and talks', 'Documents', 'Emails']
    if p.wide:
        bs = p.row(30, rest, x0=250)
        mid = bs[0][1] + bs[0][3] / 2
        for i, t in enumerate(names):
            y = mid - 92 + i * 48
            p.box(20, y, 170, 40, Cell(OTHER, t, size=15.5))
            p.arrow([(192, y + 20), (246, mid - 24 + i * 16)])
    else:
        p.row(12, [Cell(OTHER, t, size=17) for t in names[:2]], arrows=False)
        b = p.row(68, [Cell(OTHER, t, size=17) for t in names[2:]], arrows=False)
        y = b[0][1] + b[0][3]
        p.arrow([(240, y + 4), (240, y + 28)])
        p.column(y + 32, rest)


def decisions(p, rows):
    y = 12
    for src, claim, mark, why, out in rows:
        a, b, c = Cell(OTHER, src, claim, frac=1.3, size=16), Cell(YOU, mark, why, frac=1, size=16), Cell(WRITTEN, None, out, frac=1.5)
        if p.wide:
            bs = p.row(y, [a, b, c])
            y = bs[0][1] + bs[0][3] + 14
        else:
            bs = p.column(y, [a, b, c], gap=24)
            y = p.end + 26


def e3(p):
    decisions(p, [('Blog post, 2009', 'A new air filter saves fuel.', 'Correct', 'true only in old cars', 'A new air filter saves fuel in old cars only. (engine manuals)'),
                  ('Email, 2012', 'Fill the tyre to the number on its side.', 'Drop', 'that number is the maximum', 'At the end of the list, with the reason. (tyre maker)'),
                  ('Video, 2021', 'Use the pressure on the label in the door frame.', 'Keep', 'still true', 'Use the pressure on the label in the door frame. (car maker)')])


add('03-steps', 'Posts, videos, documents and emails go to AI, which lists their claims. You decide on each claim, and the result is one list', s3)
add('03-example', 'Three claims of the car mechanic from three sources: one is corrected, one is dropped and one is kept', e3)


# ---------- 04, your unique experience ----------
def s4(p):
    bs = flow(p, [Cell(YOU, 'You tell a case', 'from the first sign to the end', 'person'), Cell(AI, 'AI asks', 'What did you notice first? When does your rule fail?', 'ask', frac=1.2),
                  Cell(YOU, 'You answer', 'and say what "it depends" on', 'person'), Cell(WRITTEN, 'Your list grows', 'reasons, exceptions, warning signs', 'list')])
    below(p, bs[2], bs[1], 'the next question', 'AI asks again after each answer.')


def e4(p):
    talk = [(YOU, 'The mechanic', 'A car used far more fuel than the year before. The tyres, the brakes and the engine were fine. But the owner had changed jobs, and a 40-minute drive had become a 5-minute one.'),
            (AI, 'AI', 'When does your rule about short trips fail?'), (YOU, 'The mechanic', 'It depends.'), (AI, 'AI', 'On what?'),
            (YOU, 'The mechanic', 'On the season. In winter a short trip costs a lot more fuel.')]
    y = 12
    for role, who, words in talk:
        chars = len(words) * 15 * 0.52 + 60
        w = round(min(560 if p.wide else 370, max(150, chars)))
        c = Cell(role, who, words, left=True, size=15, subsize=15.5 if p.wide else 16)
        h = c.height(w)
        p.box(p.x1 - w if role == YOU else p.x0, y, w, h, c)
        y += h + 10
    y += 4
    p.arrow([(p.w / 2, y), (p.w / 2, y + 26)])
    y += 30
    claim = Cell(WRITTEN, 'Into the list of claims', 'Short trips raise fuel use, and more so in winter, because a cold engine burns more fuel.', size=16)
    check = Cell(WRITTEN, 'Kept for page 6', 'Ask about the trips before you search the car.', size=16)
    if p.wide:
        p.row(y, [claim, check], arrows=False)
    else:
        b = p.row(y, [claim])
        p.row(y + b[0][3] + 12, [check])


add('04-steps', 'You tell a real case, AI asks what you noticed and when your rule fails, you answer, and your list gains reasons, exceptions and warning signs', s4)
add('04-example', 'A talk between the car mechanic and AI. The questions bring out that short trips cost more fuel in winter, and that line goes into the list', e4)


# ---------- 05, the wrong beliefs in your field ----------
def s5(p):
    src = [Cell(AI, "AI's wrong answers", 'page 1', size=16), Cell(WRITTEN, 'Claims you corrected or dropped', 'page 3', size=16), Cell(OTHER, 'What a beginner would do', 'page 4', size=16)]
    you = Cell(YOU, 'You explain', 'why the conclusion fails', 'person')
    entry = Cell(WRITTEN, 'One entry for each belief', ['1. The belief, in quotation marks', '2. What is true in it', '3. Why it fails', '4. What to look at instead'], 'list', left=True)
    if p.wide:
        y, mids = 12, []
        for c in src:
            h = c.height(250)
            p.box(20, y, 250, h, c)
            mids.append(y + h / 2)
            y += h + 12
        mid = (12 + y - 12) / 2
        h = you.height(200)
        p.box(340, mid - h / 2, 200, h, you)
        for i, m in enumerate(mids):
            p.arrow([(274, m), (336, mid + (i - 1) * 18)])
        h = entry.height(330)
        p.box(610, max(12, mid - h / 2), 330, h, entry)
        p.arrow([(544, mid), (606, mid)])
    else:
        y = 12
        for c in src:
            b = p.row(y, [c])
            y += b[0][3] + 8
        p.arrow([(240, y - 4), (240, y + 20)])
        p.column(y + 24, [you, entry])


def e5(p):
    beliefs = [('"The dashboard shows my exact fuel use."', 'It does show a number for fuel use.', 'The car calculates it, so it is an estimate.', 'The litres you fill at the pump.'),
               ('"A new air filter saves fuel."', 'It did, in old cars.', 'A modern engine adjusts the fuel to the air.', 'The trips, the tyres and the brakes.')]
    y = 12
    for b, true, why, instead in beliefs:
        cells = [Cell(WRITTEN, 'The belief', b, size=16), Cell(WRITTEN, 'What is true', true, size=16), Cell(WRITTEN, 'Why it fails', why, size=16), Cell(WRITTEN, 'Look instead', instead, size=16)]
        if p.wide:
            bs = p.row(y, cells, arrows=False)
            y = bs[0][1] + bs[0][3] + 16
        else:
            for c in cells:
                y += p.row(y, [c])[0][3] + 6
            y += 20


add('05-steps', "Wrong beliefs come from AI's answers, from the claims you corrected and from beginners. You explain why each one fails, and write an entry in four parts", s5)
add('05-example', 'Two wrong beliefs about fuel use, each with what is true in it, why it fails and what to look at instead', e5)


# ---------- 06, the order of your checks ----------
def s6(p):
    bs = flow(p, [Cell(YOU, 'You write your checks', 'in the order you really do them', 'person'),
                  Cell(WRITTEN, 'Your list of checks', ['Make it safe', 'Measure the problem', 'Cheap and common causes', 'The other causes', 'Nothing found'], 'list', frac=1.15),
                  Cell(OTHER, 'A beginner follows it', "you watch and don't help", 'people'), Cell(YOU, 'You add what is missing', 'each question they ask shows a gap', 'person')])
    below(p, bs[3], bs[1], 'try the list again', 'Then the beginner tries the list again.')


def e6(p):
    danger = Cell(WRITTEN, 'Before the checks', 'A wheel smells of burning, or the car pulls to one side? Stop driving, and go to check 3.', 'warn' if not p.wide else None, size=16)
    checks = [('1  Measure', 'litres for each 100 kilometres, against last year', 'Not higher: stop.', 'higher'), ('2  Ask', 'shorter trips? colder weather?', 'Yes: tell the owner, and measure again later.', 'no'),
              ('3  Look', 'a soft tyre? a wheel hotter than the others?', 'Yes: fill the tyre or repair the brake, and measure again.', 'still|high'),
              ('4  Read', "the engine's fault codes", "A code: follow the maker's instructions, and measure again.", 'no|code'), ('5  Pass it on', 'to a specialist, with what you ruled out', None, None)]
    top = p.row(12, [danger])[0]
    if p.wide:
        y = top[1] + top[3] + 24
        bs = p.row(y, [Cell(WRITTEN, t, s, size=16.5, subsize=14) for t, s, _, _ in checks], gap=52, labels=[c[3] for c in checks[:4]])
        y2 = bs[0][1] + bs[0][3] + 40
        ends = [Cell(WRITTEN, None, c[2], subsize=14) for c in checks[:4]]
        h = max(c.height(b[2]) for c, b in zip(ends, bs))
        for c, b in zip(ends, bs):
            p.box(b[0], y2, b[2], h, c)
            p.arrow([(b[0] + b[2] / 2, y2 - 36), (b[0] + b[2] / 2, y2 - 4)], dashed=True)
    else:
        y = top[1] + top[3] + 24
        for i, (t, s, out, nxt) in enumerate(checks):
            left, right = Cell(WRITTEN, t, s, size=17), Cell(WRITTEN, None, out, subsize=15.5) if out else None
            h = max(left.height(226), right.height(180) if right else 0)
            p.box(14, y, 226, h, left)
            if right:
                p.box(286, y, 180, h, right)
                p.arrow([(244, y + h / 2), (282, y + h / 2)], dashed=True)
                p.arrow([(127, y + h + 4), (127, y + h + 30)])
                p.text(140, y + h + 22, nxt.replace('|', ' '), anchor='start')
            y += h + 34


add('06-steps', 'You write your checks in the order you do them, a beginner follows the list while you watch, and you add the lines that were missing', s6)
add('06-example', "The car mechanic's five checks in order: measure, ask, look, read the fault codes, pass the car on. Each check has a way out", e6)


# ---------- 07, a form that AI can digest ----------
def s7(p):
    flow(p, [Cell(WRITTEN, 'Your three lists', 'claims, wrong beliefs and checks', 'list'), Cell(AI, 'AI writes a draft', 'and adds nothing of its own', 'spark'),
             Cell(YOU, 'You review it', 'on page 8', 'person'), Cell(WRITTEN, 'One file for one topic', 'one fact on each line, and links to its neighbours', 'page')])


def e7(p):
    lines = [('Also called: petrol consumption, how far a tank goes.', 'the words that people ask with'),
             ("Fuel use is the number of litres that a car burns over 100 kilometres. (car maker's manual)", 'what the fact rests on'),
             ('Short trips raise fuel use, because a cold engine burns more fuel. The warm-up of an engine is in the file Engine. (case, 2024)', 'a fact, its reason, and the file where the rest stands'),
             ('Soft tyres raise fuel use, because soft tyres are harder to roll. The right pressure is in the file Tyres. (measurement, 2021)', 'soft tyres are named twice, and "it" is nowhere'),
             ('Wrong belief: "A new air filter saves fuel." A new air filter saved fuel in old cars. A modern engine adjusts the fuel to the air. Look at the trips, the tyres and the brakes. (engine manuals)', 'a wrong belief, with its answer'),
             ('Check 1: measure fuel use at the pump. If fuel use has not gone up, stop. If fuel use has gone up, go to check 2. (judgment)', 'a check, with every result'),
             ('Status: draft.', 'nobody has reviewed it yet')]
    fill, stroke, _ = ROLE[AI]
    p.roles.add(AI)

    def paper(x, y, w, h):
        p.parts.append(f'<rect x="{x}" y="{y:g}" width="{w}" height="{h:g}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        p.end = max(p.end, y + h)

    def name(x, y):
        p.icon('page', x + 18, y + 12, 26, stroke)
        p._lines(x + 54, y + 32, ['Fuel use of a car'], 19, True, 'start')
    if p.wide:  # one sheet, with a note beside each line
        size, x, w, y, rows = 15.5, 20, 600, 64, []
        for text, note in lines:
            ls = wrap(text, size, w - 44)
            rows.append((y, ls, note))
            y += len(ls) * size * 1.3 + 14
        paper(x, 12, w, y - 12)
        name(x, 12)
        for ry, ls, note in rows:
            p._lines(x + 22, ry + size, ls, size, False, 'start')
            p.line(x + w + 6, ry + 11, x + w + 34, ry + 11, LINE, 1.6)
            p._lines(x + w + 42, ry + 16, wrap(note, 15, 270), 15, False, 'start', CAP)
    else:  # the sheet cut into its lines, with the note above each, outside the colour
        size, x, w, y = 16, 14, 452, 66
        paper(x, 12, w, 50)
        name(x, 12)
        for text, note in lines:
            p._lines(x + 4, y + 18, [note], 14.5, False, 'start', CAP)
            ls = wrap(text, size, w - 44)
            h = len(ls) * size * 1.3 + 20
            paper(x, y + 26, w, h)
            p._lines(x + 22, y + 26 + 12 + size * 0.9, ls, size, False, 'start')
            y += 26 + h + 6


add('07-steps', 'AI turns your three lists into a draft. After your review it is one file for one topic, with one fact on each line and links to its neighbours', s7)
add('07-example', "AI's draft of the car mechanic's file on fuel use, with a note beside each line that says what the line is for", e7)


# ---------- 08, your review ----------
def s8(p):
    bs = flow(p, [Cell(YOU, 'You read', 'look for lost words: when, only, unless', 'person'), Cell(AI, 'AI answers', 'the questions from page 1, from your file only', 'spark'),
                  Cell(YOU, 'You find the cause', 'of each shallow or wrong answer', 'person'), Cell(WRITTEN, 'The corrected file', 'signed when every answer is right', 'page')])
    below(p, bs[3], bs[1], 'ask again after each correction', 'Ask again after each correction.')


def e8(p):
    flow(p, [Cell(WRITTEN, 'Your list', 'Short trips raise fuel use, and more so in winter.', 'list'), Cell(AI, "AI's draft", 'Short trips raise fuel use.', 'spark'),
             Cell(YOU, 'You notice', 'The winter is gone. A driver who asks in January gets half an answer.', 'person', frac=1.1),
             Cell(WRITTEN, 'The reviewed file', 'Short trips raise fuel use, and more so in winter.', 'page')])


add('08-steps', 'A loop: you read the file, AI answers your questions from it, you find the cause of each wrong answer, correct the file and ask again', s8)
add('08-example', "AI's draft lost the words about winter from the car mechanic's list. The mechanic notices, and puts them back in the reviewed file", e8)


# ---------- 09, your knowledge in public ----------
def s9(p):
    you, files, read = Cell(YOU, 'You publish', 'only what is yours, and reviewed', 'person'), Cell(WRITTEN, 'Your files', 'with your name and the date', 'pages'), Cell(OTHER, 'People read them', 'and send corrections', 'people')
    ask, site, ai, ans = Cell(OTHER, 'A visitor asks', None, 'ask'), Cell(OTHER, 'Your website', 'finds the matching passages', 'web'), Cell(AI, 'AI writes', 'from those passages', 'spark'), Cell(AI, 'The answer', 'names its file', 'page')
    if p.wide:
        w = (920 - 3 * 44) / 4
        top = p.row(12, [you, files, read], x1=20 + 3 * w + 88)
        y = top[1][1] + top[1][3]
        low = p.row(y + 62, [ask, site, ai, ans])
        cx = low[1][0] + low[1][2] / 2
        p.arrow([(cx, y + 4), (cx, y + 58)])
        p.text(cx + 12, y + 36, 'passages', anchor='start')
    else:
        top = p.column(12, [you, files])
        y = top[1][1] + top[1][3]
        bs = p.row(y + 34, [read, site], arrows=False)
        for b in bs:
            p.arrow([(240 + (-50 if b[0] < 200 else 50), y + 4), (b[0] + b[2] / 2, y + 30)])
        y = bs[1][1] + bs[1][3]
        b2 = p.row(y + 34, [ask, ai], arrows=False)
        p.arrow([(b2[0][0] + b2[0][2] - 30, b2[0][1] - 4), (bs[1][0] + 24, y + 4)])
        p.arrow([(b2[1][0] + b2[1][2] / 2 + 20, y + 4), (b2[1][0] + b2[1][2] / 2 + 20, y + 30)])
        y = b2[1][1] + b2[1][3]
        a = p.row(y + 34, [ans], x0=b2[1][0])
        p.arrow([(b2[1][0] + b2[1][2] / 2, y + 4), (b2[1][0] + b2[1][2] / 2, y + 30)])


def e9(p):
    cells = [Cell(OTHER, 'A visitor asks', '"Our car drinks petrol since we moved house. Why?"', 'ask'),
             Cell(AI, 'The answer', ['Measure at the pump first. Did your trips get shorter? A cold engine burns more fuel, and more so in winter.', 'From the file: Fuel use of a car'], 'spark', frac=1.4),
             Cell(WRITTEN, 'Fuel use of a car', ['Short trips raise fuel use, and more so in winter, because a cold engine burns more fuel.', "The mechanic's name, the date, reviewed"], 'page', frac=1.3)]
    if p.wide:
        a, b, c = p.row(12, cells[:3], gap=60, arrows=False)
        y = a[1] + a[3] / 2
        p.arrow([(a[0] + a[2] + 4, y), (b[0] - 4, y)])
        p.arrow([(c[0] - 4, y), (b[0] + b[2] + 4, y)])
    else:
        y, bs = 12, []
        for cell in cells:
            bs += p.row(y, [cell])
            y = bs[-1][1] + bs[-1][3] + 34
        p.arrow([(240, bs[0][1] + bs[0][3] + 4), (240, bs[1][1] - 4)])
        p.arrow([(240, bs[2][1] - 4), (240, bs[1][1] + bs[1][3] + 4)])


add('09-steps', 'You publish your files, and people read them. A visitor can also ask: your website finds the passages, AI writes from them, and the answer names its file', s9)
add('09-example', 'A visitor asks why the car uses more petrol. The answer comes from the file Fuel use of a car, and the visitor can open that file', e9)


pictures.write('.')
