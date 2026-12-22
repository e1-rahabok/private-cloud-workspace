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

**Result, first reading (replaced below):**
- Claude decided on the Health section only and read Daily Health Check as a dashboard routine. The author's next message corrects that reading.

## Daily Health Check is the one Health Check

The author, 2026-12-22, in the project thread, replying to Claude's first reading: "There is only 1 Health Check. It's done daily, not on-demand and not weekly. So it's a periodic, predictable, snapshot of the environment. Over time, the results themselves can be input to a trend check.

Health Check should be automated as much as possible. Since VCF Operations have no awareness of the real world context (e.g. human is doing planned migration or upgrade), human expert health check is necessary. Human uses dashboards and pages.

Makes sense? Questions?"

**Result:**
- The Health Check is the Daily Health Check: one check, daily, a snapshot of the environment; its results feed a trend check over time. Automated as far as possible; a human expert still reviews it with dashboards and pages, because VCF Operations does not know the real-world context.
- Claude's reading, for the author to confirm: Level 0 is the starting line of that one check, so it belongs with both the Book's Health section (where health is defined) and the Daily Health Check section (where the check is run each day). The drawing page is the same for both.
- Open, for the author: Agent E2's [health-check.md](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/concepts/health-check.md) says the check also runs on request (before a change, after a migration) and weekly and monthly with a longer data range, and [proactive-operations.md](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/concepts/proactive-operations.md) says it runs twice a day. These differ from the author's words. Not changed until the author answers.
- Claude's reading, for the author to confirm: the box links. Present Health and Future Health open the Health section; Is it up?, Is it fast?, Is it safe? and Capacity open the pillar sections Availability, Performance, Compliance and Security, and Capacity.
- Written as R-DIAGRAM-007 in isvara's [diagrams.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/diagrams.md).

## Level 0 is concept only

Claude's question, 2026-12-22: "Does the human-expert point belong in the Level 0 drawing text?"

The author, 2026-12-22, in the project thread: "Level 0 is just concept. It's not showing actual task. Man or Machine is rather irrelevant. Am I missing something?"

**Result:**
- The drawing's text holds the concept only: no task, and no word on whether a person or a machine does it. Claude agrees. The daily, snapshot, trend and human-expert points belong to the Daily Health Check section and to Agent E2's health check file, not to Level 0.

## Box links stay in the text; wording for the model

The author, 2026-12-22, in the project thread, after seeing the editable drawing with the green boxes: "Remove all the "Opens:" cards.
The content simply exist in the text version, as it's for code, not human.

I notice you keep my English as it is. Go ahead and optimize for LLM consumption."

**Result:**
- The editable drawing is the author's own drawing, with no link cards. The box links are in the text version only.
- Agent E2's Level 0 file is rewritten for the model: each box has a pillar, a question and a meaning, in short plain statements. The meaning of the author's words is kept. Done in [agent-e2 pull request 636](https://github.com/e1-rahabok/agent-e2/pull/636).

## The six box links are confirmed

The author, 2026-12-22, in the project thread, answering Claude's request: "Confirm the six box links. They are in the text only: Present and Future Health open Health, and up, fast, safe and Capacity open their pillar sections. Comment on the live page if any is wrong." The author's answer: "Confirm."

**Result:**
- The six box links in Agent E2's Level 0 file are the author's: Present Health and Future Health open the Health section; Is it up?, Is it fast?, Is it safe? and Capacity open their pillar sections.
- The markers "pending the author's confirmation" in that file change to "confirmed by the author, 2026-12-22".
- The isvara build of R-DIAGRAM-007 starts.
