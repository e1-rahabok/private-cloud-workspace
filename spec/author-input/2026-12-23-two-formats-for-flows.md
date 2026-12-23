# Two formats for a flow: Mermaid for Agent E2, a drawing for isvara.io

The author's input from 2026-12-23, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

Claude asked, in the project thread, whether it should build drawings for Level 2 and Level 3 "on the Level 0 and 1 pattern". The author, 2026-12-23, in the project thread:

> what do you mean by "pattern"?
>
> As I said a few times, there are 2 formats or visual:
> 1. Agent E2 ai-knowledge for E1 to review. Can be mermaid as the LLM consumes the text underneath right?
> 2. In isvara.io for VMware admin to read. Ideally SVG so it looks professional. No need text underneath as there is no LLM.

## Claude's reading (not the author's words)

- The flow file in Agent E2 keeps its Mermaid chart and its text. The model reads the text, and the author reviews the chart there. This already exists for the 10 Level 2 flows and the 14 Level 3 flows.
- isvara.io shows each of the same 24 flows as an SVG drawing for a VMware administrator, with no text written under the drawing.
- The drawing is made from the flow file's own chart, so the steps and their order are those of the file. No second copy of a flow is kept.
- The Level 0 and Level 1 pages have a list under their drawing today. This input does not say to remove it, so it stays until the author says so.

## Where it is written

- isvara's [diagrams.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/diagrams.md), R-DIAGRAM-012 to R-DIAGRAM-015, and the M4.5 lines of [ROADMAP.md](../../ROADMAP.md).
- Not in force until the pull requests that hold them have merged. The two sample pages come first; the other 22 wait for the author's review of the samples.
