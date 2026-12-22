# The steps of a Level 2 flow: the problem first, then the cause, then logs and the knowledge base

The author's input from 2026-12-22, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The ruling

The author, 2026-12-22, in the project thread, wrote: "For the level 2 drawing, where it is per object, standardize the flow. First steps, determine the problem, the what. This is typically matrix, a set of matrix. It is never an event because the matrix quantifies the problems. 1 step per metric. It can be parallel as the metrics are independent.

Once we know the problems, then we can look for the cause. This is where step 2 onwards are. The cause can be settings, can be events, can be property.

The last steps are always always the same regardless of object types. We're checking for logs and known bugs, the knowledge base. Obviously the log entries and queries are different for each type, and obviously the KB article query search are different per object."

(The author wrote "matrix" where the flow files say metric.)

**Result:**
- Written as R-E2-059 in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) and in the review rules of its [flows.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flows.md).
- The audit of the eight slow flows against the ruling is a report in the project files, `reports/2026-12-22-level-2-step-order-audit.md`.
- Claude's reading, pending the author's word:
  - The problem steps may be several, so the cause steps start after the last of them, not at step 2.
  - Events are cause steps. The author's review of 2026-12-20 put events in the last steps with logs and the knowledge base. Claude reads the new ruling as replacing that placement. The author confirms or corrects.
  - An object with no log of its own still ends with a log step that names the nearest logs, the ESXi logs of its hosts.
  - The chart and the lint need a way to mark the independent metric steps as parallel.
- No flow is changed by this ruling's pull request. The audit report lists the gaps, and the author decides in the live review of the flow charts.
- Not in force until the pull request that holds it has merged.
