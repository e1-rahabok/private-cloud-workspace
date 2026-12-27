# Answer a general question in general

The author's input from 2026-12-27, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-27, in the project thread, after Claude brought the finding that questions worded in general, such as why the VMs of a folder are slow after an agent update, were taken as questions about the open page, and proposed a requirement and a test: "fix it"

**Result:**
- A general question typed on a page gets a general answer: no opening, no figure of the page, and the flow of that kind is read. Written as R-E2-099 in agent-e2's [answer-service.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/answer-service.md), with the tests T-E2-099a to T-E2-099d.
- The fix is one clause in the prompt of the answer shape call. No keyword or pattern is added in code, as the repository rule for a bad answer says.
- The test is run on the real model before and after: 24 general wordings and 16 neighbours (T-E2-099a), the 8 failing questions of the object batch in their first wording, 3 runs each, with the bar on the five the clause can change (T-E2-099b), and the existing cases and memory questions (T-E2-099c). The four limits add to US$8.50, below US$10 in total.
- The 8 questions are not reworded again.
- Changes: ROADMAP.md, a line in M4; agent-e2's answer-service.md and plan.md.
- Not in force until the pull requests merge.
- Replaced the same day by [2026-12-27-ask-mode-switch.md](2026-12-27-ask-mode-switch.md): the author chose a switch in PCM's panel, and R-E2-099 is not built.
