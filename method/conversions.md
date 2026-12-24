# Conversions

Core: [CLAUDE.md](../CLAUDE.md). Read before porting a drawing, page or document.

- A finished drawing, page or document the author supplies is the reference. Keep its layout, order, grouping, colours, labels, arrows and panels.
- A page already in HTML is ported as HTML. A bitmap is redrawn as SVG with each element at the original's position. No new design replaces the original.
- The only differences are facts that a requirement names as corrected, each with its reason. A port that looks cruder or less tidy than the original fails QA (author's record: [round 8](../spec/author-input/interview-round-8.md)).
- Before the build, the architect writes the original's address and elements into the requirement. QA fails any element that moved, vanished or was invented.
- A diagram the author sketches (a draw.io file or screenshot) is correct in meaning: copy its words, groups, order and arrows; never merge two, add or drop an element; ask on a conflict. Its look is Claude's design, to a professional standard ([record](../spec/author-input/2026-12-23-a-given-diagram-is-correct.md)). A site check compares words and arrows.

## Diagram formats

Why the repositories hold two formats, so nobody has to find the reason again (author's record: [diagram formats](../spec/author-input/2026-12-24-diagram-formats.md), [health check and pillars](../spec/author-input/2026-12-24-health-check-and-pillars.md)).

- GitHub draws a Mermaid chart inside a Markdown file. It shows an SVG file only as a picture, on its own page, never inside the text of a file.
- Agent E2's loader leaves Mermaid charts out of the model's text ([`knowledge_loader.py`](https://github.com/e1-rahabok/agent-e2/blob/main/harness/knowledge_loader.py)). The model reads the numbered steps and the tables, so every fact in a chart is also in the text.
- Agent E2's lint compares each flow chart with its numbered steps ([`rules_check.py`](https://github.com/e1-rahabok/agent-e2/blob/main/project/tools/rules_check.py)). It cannot read a draw.io file, so a flow stays a Mermaid chart there.
- Mermaid places boxes by itself. It cannot hold relative position or grouping, and the author rejected its render of the pillars drawing for that reason.
- Rule: a flow chart, where order is the meaning, stays Mermaid in Agent E2 and is drawn as SVG for isvara.io. An infographic, where position and grouping are the meaning, is a `.drawio.svg` that Agent E2 links from a text description of its layout and a table of its arrows.
- Tested on 2026-12-24: GitHub's file page shows the pillars `.drawio.svg` as a legible picture, with its words as real text. That file uses plain SVG text. A draw.io export that keeps labels in `foreignObject` was not tested, and some viewers drop such labels, so export with plain text labels.
