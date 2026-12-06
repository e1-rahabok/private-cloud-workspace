# Interview, round 9

The author's input from 2026-12-06, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## How the tools page is organised

The author, 2026-12-06, asked how tools should be organised on isvara.io's tools page: along Day 0, 1 and 2, along the pillars of operations management, or with several tags. The architect proposed one primary axis (the job a reader is doing) plus tags, and asked four questions ([design report](https://github.com/e1-rahabok/private-cloud-workspace), `reports/2026-12-06-tools-organization-design.md` in the project files).

The author answered: "Question number 1, yes. Question number 2, yes. Question number 3, day 1, day 2, day 0. There is no day 3. Question number 4. Yes, it is the same."

**Result (design only; no requirement and no build until the author says go):**
- Question 1: third-party tools are listed on isvara.io, on their own page.
- Question 2: the pillar tag uses the framework's five pillars (availability, performance, security, capacity, value).
- Question 3: the lifecycle tag has Day 0, Day 1 and Day 2 only; there is no Day 3. The design sets the display order ([tools-organization.md](../design/tools-organization.md)).
- Question 4: the vCommunity Management Pack is the same product as PCM-Adapter, so it belongs with this site's own tools.
