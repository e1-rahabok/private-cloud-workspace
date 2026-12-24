# Health, Health Check and Pillars of Operations, and the editable pillars drawing

The author's input from 2026-12-24, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-24, in the project thread:

> # Health vs Health Check vs Pillars of Operations
> They are 3 related concepts. That also means they are not identical.
> Pillars of Operations is what VMware Admin cares about
>
> # Diagram
> Draw the pillars of operations relationships diagram so it becomes editable (by me via UI).
>
> Mark or highlight that Health Check covers availability, performance, security, capacity and configuration.

A later message of the author, 2026-12-24, with a picture of the Health slide (Present Health: Availability, Performance, Security Compliance; Future Health: Capacity, Configuration, Inventory; "The sequence of a Health Check"):

> This diagram shows how Health (a definition or state) and Health Check (a process or action) in a single diagram. I added inventory as part of health check as it can give insight. Not something we can codify into AI yet, so need human context

Claude asked whether Inventory becomes a sixth check in the Agent E2 files or stays a human-context input shown in the drawing only. The author, 2026-12-24, in the project thread: "yes. Basically the issue is situational awareness. VCF Operations are oblivious to activities in the data center, lacking the operational context."

Claude pointed out that the slides name the pillar "Compliance" on the first slide and "Security + Compliance" on the second, and asked for one wording. The author, 2026-12-24, in the project thread: "Security. It's 1 word so it's consistent."

**Result:**
- Agent E2 keeps the drawing as a Mermaid chart in `sp5-framework/concepts/overview`, with what a Health Check covers highlighted and a section that keeps the three concepts apart.
- isvara.io gets the drawing as a `.drawio.svg` in the site's colours, so the author edits it in draw.io by drag and drop ([format record](2026-12-24-diagram-formats.md)).
- Inventory is highlighted too, as a human-context input shown in the drawing only. The five checks stay five; Inventory is not a sixth check.
- The pillar is named Security, one word, in the pillars drawings and their text. Other files are counted for the author, not renamed.
- The boxes, words and arrows are those of the author's picture; only the highlight and its key are new.
- Not in force until the pull requests that hold them have merged.
