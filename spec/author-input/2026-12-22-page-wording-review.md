# The author's review of the health check page

The author's input from 2026-12-22, word for word. IDs are explained in the [glossary](../glossary.md).

## The review of the health check page on isvara.io

The author, 2026-12-22, in the project thread, with a screenshot of the page at /infographics/health-check-level-0:

> Remove the word "Level 0", "Level 1", etc as this is just for me to tell you. These levels are irrelevant to readers.
>
> Remove duplicate. The paragraph above the title "The text of every box" is redundant.
>
> Reduce AI-speak.
>
> Reduce verbosity. For example, the title "The text of every box" is not even needed. Remove the paragraph "Source:" at the bottom.

## The review of the Level 1 page, same day

The author, 2026-12-22, in the project thread, with a screenshot of the head of the Performance Level 1 page (line 1 is the small word "INFOGRAPHIC", line 2 the title, line 3 the sentence under the title, line 4 the hint to scroll the drawing sideways):

> Level 1.
> See attached.
> Remove Line 1, Line 3, and Line 4. They are not even needed.

## Result

- Rule from the first message: the words "Level 0", "Level 1" and the like are the author's private labels for talking to Claude. No page a reader sees shows them: not in a title, heading, text, picture text or page title. The Book's own use of "Level 1", "Level 2" and "Level 3" for support staff is the author's text and stays (CONSTRAINT-11). Written as a standing rule in R-WS-039 of [workspace.md](../requirements/workspace.md), with its pattern in `page_id_patterns` of [flagged-phrases.yaml](../../writing/flagged-phrases.yaml).
- Rule from the same message: a drawing's page holds no paragraph that repeats the list of box texts, no heading above that list and no source line at the foot. Written in R-DIAGRAM-001 and R-DIAGRAM-003 of isvara's [diagrams.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/diagrams.md).
- Rule from the second message, which the coordinator passed to the health check page too: a drawing's page has no small kind word above the title, no sentence under the title and no scroll hint. Claude's reading, to confirm: the three lines go from every drawing's page, not only from the Level 1 page, since one component draws them all (R-DIAGRAM-001).
- The wording of the box texts is Agent E2's, in the Boxes table of `health-check-level-0.md`; Claude shortened it there, with the meaning unchanged.
