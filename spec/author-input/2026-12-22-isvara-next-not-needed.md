# The parallel site is not needed for review

The author's input from 2026-12-22, word for word. IDs are explained in the [glossary](../glossary.md).

## Question and answer

Claude's text in the project thread: "The isvara.io page. It is planned at /infographics/health-check-level-0, which would be isvara-next.vercel.app/infographics/health-check-level-0 once built".

The author, 2026-12-22, in the project thread: "No need to go to isvara-next at all."

## What this relates to

- Today CONSTRAINT-10 in the [brief](../brief.md) says the rebuilt site runs first as a parallel site, `isvara-next`, and isvara.io is replaced only after the author's side-by-side review.
- Claude asked the author in the project thread: "do you review on isvara.io itself, or do you only not need the parallel site's address?"

The author, 2026-12-22, in the project thread: "For small changes + fixes like this, directly to isvara.io.
For the Build Your AI, since it's separate and not that good yet, I don't want to check in directly."

A later message of the same day, from the author in the project thread: "The only work in the parallel site is the Build Your AI, as that's is not good yet."

## Result

- The rule is the author's words above. Claude's reading of them, which the later message of the same day makes firmer: "small changes and fixes" are changes to pages that exist on isvara.io, such as this health check drawing, and the author reviews those on isvara.io itself; the Build Your AI page and its parts keep the parallel site and the side-by-side review of CONSTRAINT-10.
- CONSTRAINT-10 in the [brief](../brief.md) carries the ruling as an exception, with these words.
- Correction, 2026-12-22: the route exists. Since 2026-12-08 isvara.io is served by the Vercel project `isvara-next`, built from `main` of e1-rahabok/isvara ([interview round 10](interview-round-10.md#release-the-new-site-as-isvaraio)). A small change goes by a branch, a pull request, the checks and QA, a merge, and Vercel serves it. It is written in the Deploy section of isvara's project rules file, and in R-DEPLOY-001 and R-DEPLOY-004 of its deployment.md. The earlier line here, that isvara.io was still built from agent-isv/isvara and the route was not written, was wrong.
- Replies about an isvara page name its path on isvara.io (for example /infographics/health-check-level-0) and say whether the merge has been built and served.
- With the later message: the parallel site holds only Build Your AI; every other change goes to isvara.io. Claude's reading, to confirm: the Level 0 page and the other work now waiting on the parallel site follow the route to isvara.io, once it is written.
