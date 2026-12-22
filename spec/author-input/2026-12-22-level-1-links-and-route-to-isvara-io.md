# Level 1 boxes open Level 2, and the route to isvara.io

The author's input from 2026-12-22, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## Level 1 opens Level 2

The author, 2026-12-22, in the project thread, with a picture of the Level 1 chart attached: "Level 1 diagram should be clickable to Level 2. You've done this actually in the past, so continue that."

**Result:**
- Each Level 1 box that has a Level 2 flow opens it. Boxes with none stay plain. Built in agent-e2 [pull request 645](https://github.com/e1-rahabok/agent-e2/pull/645): the section Next flow of each box of the Level 1 file, as in the Level 0 file.
- Claude's reading, for the author to confirm: Guest OS has two Level 2 flows, Windows and Linux, so its box offers both.

## Where the pages go

The author, 2026-12-22, in the project thread, answering whether Level 1 and Level 2 pages are also built on the parallel site: "I already replied. Direct to isvara.io."

**Result:**
- Every page except Build Your AI goes to isvara.io. The author's words on the parallel site are recorded once, in [the parallel site is not needed](2026-12-22-isvara-next-not-needed.md).

## The route to isvara.io, as far as Claude has read it

Correction, 2026-12-22: the facts below describe the old project `isvara`, which stopped serving isvara.io on 2026-12-08. isvara.io is served by the project `isvara-next`, built from `main` of e1-rahabok/isvara, so the route is: branch, pull request, checks and QA, merge, Vercel serves it ([interview round 10](interview-round-10.md#release-the-new-site-as-isvaraio); isvara's CLAUDE-PROJECT.md, section Deploy). The last line, "Not written: the route itself", is withdrawn. The list below is kept as the record of what the first reading said.

- Vercel project `isvara`, team Agent ISV. Domains: isvara.io and three Vercel addresses. Built from the repository agent-isv/isvara, branch `main`. Read through the Vercel connector on 2026-12-22.
- The last production deployments are commits on `main`: a feature commit and the bot commit "chore: auto-refresh content from Blob". Each commit to `main` deploys to isvara.io.
- Its code is the old design. Pages written for e1-rahabok/isvara, such as the Level 0 page ([isvara pull request 312](https://github.com/e1-rahabok/isvara/pull/312)), do not run there as they are.
- Not known, because agent-isv/isvara is outside this project's GitHub access (answer: HTTP 403; a second repository named isvara cannot join this session): its branch rules, who may merge, how the book export reaches it, and which of today's pages read from Agent E2.
- Not written: the route itself. No change goes to isvara.io before the architect writes it into [deployment.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/deployment.md) and QA passes it.
