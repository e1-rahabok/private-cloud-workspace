# Diagram formats

Why the repositories hold two formats, so nobody has to find the reason again (author's record: [diagram formats](../author-input/2026-12-24-diagram-formats.md), [health check and pillars](../author-input/2026-12-24-health-check-and-pillars.md)).

- GitHub draws a Mermaid chart inside a Markdown file. It also shows an SVG file as a picture on the file's own page (tested). Whether it shows an SVG embedded in Markdown with an image tag was not tested here, so this record claims nothing about it.
- Agent E2's loader leaves Mermaid charts out of the model's text ([`knowledge_loader.py`](https://github.com/e1-rahabok/agent-e2/blob/main/harness/knowledge_loader.py)). The model reads the numbered steps and the tables, so every fact in a chart is also in the text.
- Agent E2's lint compares each flow chart with its numbered steps ([`rules_check.py`](https://github.com/e1-rahabok/agent-e2/blob/main/project/tools/rules_check.py)). It cannot read a draw.io file, so a flow stays a Mermaid chart there.
- Mermaid places boxes by itself. It cannot hold relative position or grouping, and the author rejected its render of the pillars drawing for that reason.
- Rule: a flow chart, where order is the meaning, stays Mermaid in Agent E2 and is drawn as SVG for isvara.io. An infographic, where position and grouping are the meaning, is a `.drawio.svg` that Agent E2 links from a text description of its layout and a table of its arrows.
- Tested on 2026-12-24 by opening the file's page on github.com: GitHub shows the pillars `.drawio.svg` as a legible picture, with its words as real text. That file uses plain SVG text. A draw.io export that keeps labels in `foreignObject` was not tested, and some viewers drop such labels, so export with plain text labels.
