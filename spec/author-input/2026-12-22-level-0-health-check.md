# Level 0 health check drawing, and where isvara.io shows it

The author's input from 2026-12-22, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The drawing

The author, 2026-12-22, in the project thread, with the file Health Check.drawio attached: "Draw a Level 0 diagram. It's called Health Check. See attached.

This is the starting line.
Where should you store this file in the Agent E2 repo?
Where should it be shown in isvara.io?"

**Result:**
- The drawing is a Mermaid chart in Agent E2, [`sp5-framework/concepts/health-check-level-0`](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/concepts/health-check-level-0.md), with the author's draw.io kept beside the other draw.io sources in Agent E2's [`project/sources/`](https://github.com/e1-rahabok/agent-e2/tree/main/project/sources). Claude's reading (Present Health is availability, performance and security; Future Health is capacity) is marked in the file for the author to confirm.

## Where isvara.io shows it

Claude's recommendation, 2026-12-22: "My recommendation: the Book's Proactive Operations chapter, as the opening figure above Daily Health Check. Level 1 and Level 2 are not drawn on isvara today, so there is no existing place to copy."

The author, 2026-12-22, in the project thread: "Review the content. Decide where to place."

**Result:**
- Claude reviewed the content and the Book's pages, and decided: a seventh drawing at `/infographics/health-check-level-0`, opened from the Book's Health section (Part 1, SP5 Framework), not from Daily Health Check.
- Reason: the Book's Health section already defines Present Health and Future Health, and its boxes map to the four pillar sections. Daily Health Check is a routine for dashboards, where the question order is not the topic.
- Claude's reading, for the author to confirm: the box links. Present Health and Future Health open the Health section; Is it up?, Is it fast?, Is it safe? and Capacity open the pillar sections Availability, Performance, Compliance and Security, and Capacity.
- Written as R-DIAGRAM-007 in isvara's [diagrams.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/diagrams.md).
