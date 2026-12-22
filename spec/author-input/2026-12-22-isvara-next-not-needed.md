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
- Not done yet: how a small change reaches isvara.io while isvara.io is still built from agent-isv/isvara (DESIGN-29). The architect decides the route and writes it into the deployment requirements; no change goes to isvara.io before that route is written and merged.
- Until then, replies about an isvara page name its path on isvara.io (for example /infographics/health-check-level-0) and say that the page is not live there yet.
- With the later message: the parallel site holds only Build Your AI; every other change goes to isvara.io. Claude's reading, to confirm: the Level 0 page and the other work now waiting on the parallel site follow the route to isvara.io, once it is written.
