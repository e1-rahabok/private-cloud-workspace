# A switch between asking about the page and asking a general question

The author's input from 2026-12-27, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-27, in the project thread, answering Claude's reply on how to make a general question typed on an object's page get a general answer. The first paragraph is the option the author chose, quoted from that reply:

> Button or toggle in PCM ("Ask about this VM" or "Ask a general question"). The user states intent, so nothing is guessed. PCM sends the page figures only in the first mode. It is cheap, exact and testable.

"Just do this. Document PCM limitation that users may ask general question when they are on a specific object page."

**Result:**
- PCM's Agent E2 panel has two choices above the question box, "Ask about this {thing}" (the default) and "Ask a general question". In the second, PCM sends no facts and no screen, as isvara.io's Ask does. Written as R-PUBLIC-006 in private-cloud-manager's [public-demo.md](https://github.com/e1-rahabok/private-cloud-manager/blob/main/spec/requirements/public-demo.md), with the page spec in frame.md, section Agent E2 panel.
- It replaces the clause in Agent E2's answer instructions, R-E2-099 in agent-e2's [answer-service.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/answer-service.md), which is marked superseded and not built. The pull request that built it is closed unmerged, and no more is spent on it. This replaces the ruling of [2026-12-27-general-question.md](2026-12-27-general-question.md).
- The limit is written in frame.md, in R-PUBLIC-006 and in the first choice's tooltip: a person on an object's page who asks a general question without choosing the general mode may get an answer about the page.
- Test spend: one run of at most US$1 (T-PUBLIC-006d), below US$10.
- Changes: ROADMAP.md, the M4 line of R-E2-099 replaced by one for R-PUBLIC-006; private-cloud-manager's public-demo.md, frame.md, api.yaml and acceptance-tests.yaml; agent-e2's answer-service.md and plan.md.
- Not in force until the pull requests merge.
