# Map of the rules trim

Where each rule of the old CLAUDE.md and the old CLAUDE-PROJECT.md of this workspace went. It serves [R-WS-041](../requirements/workspace.md) and its test scenario T-WS-041c. The proposal behind it is [rules-trim-proposal.md](rules-trim-proposal.md). Terms: [glossary](../glossary.md).

## Count

- The old two files held 204 rule lines.
- 195 stand in the new files with the same opening words: they moved to a task file or stayed in CLAUDE-PROJECT.md.
- 9 changed or left. Each is listed below with its reason.
- The author's quoted words that stood inside rule lines are in [interview round 8](../author-input/interview-round-8.md), section Quotes moved out of the rule files.

## New place of each section

| Old section | New place |
|---|---|
| Need, Spending | [spending.md](../../method/spending.md) |
| Order of work, Roles | [roles-and-order-of-work.md](../../method/roles-and-order-of-work.md) |
| QA | [quality-assurance.md](../../method/quality-assurance.md) |
| Replies, Before acting, Stop and ask | [replies-and-questions.md](../../method/replies-and-questions.md) |
| Requirements, Tests and checks, Best-practice review | [requirements-and-tests.md](../../method/requirements-and-tests.md) |
| Writing | [writing.md](../../method/writing.md) |
| Git, Several repositories | [git-and-merging.md](../../method/git-and-merging.md) |
| Where rules live, Session end | [where-rules-live.md](../../method/where-rules-live.md) |
| Sessions | [project-chat-and-threads.md](../../method/project-chat-and-threads.md) |
| Conversions | [conversions.md](../../method/conversions.md) |
| Domain, The lab, Vercel | [lab-vercel-domain.md](../../method/lab-vercel-domain.md) |

## Rules that changed or left

- **Earliest milestone not done.** Replaced by the project's definition of the open milestone, which skips a milestone in review. The two files read differently before.
- **Every requirement has a test scenario.** Left: the specification check fails a requirement without one.
- **Tick a roadmap line only with a QA link.** Left: the status check fails a ticked line without its QA mark.
- **A step below the budget still needs the go.** Reworded: the author's standing rule is the go for a step under US$10. The old line read as the opposite of that rule.
- **Every diagram is an SVG drawn by the script.** Left: the diagram check fails a diagram that differs from the script's output.
- **Branches not ahead of main are deleted by the workflow.** Shortened to "a session never deletes a branch".
- **A branch still on GitHub after cleanup is a bug.** Left: the branch cleanup tool has its own tests.
- **The open milestone is the first not done or in review.** Moved into the roles file with the first rule above.
- **Before a paid step, name its need.** Left: the same line is in the spending file from the method.

## Rule added

- **Rulings in chat.** Rule 22 of the core: every ruling of the author is recorded word for word in the specification before any thread acts on it. The old rule was one bullet in the Sessions section of the project file, for the architect only.

## Contradictions settled

- **When a milestone is done.** A milestone heading says done after the author's review. A build step is ticked, never marked done, when QA has passed it.
- **Which milestone is open.** The first whose heading ends with neither done nor in review.
- **Where a question goes.** The repository's own question file, written with full context. A question that binds several repositories goes to the workspace's.
- **Spending.** One standing rule under US$10, stated once.
- **File links.** Replies leave out file paths unless the author must open the file. Documents link every file reference.
- **Stop or go on without the lab.** Before M8 a lab test is reported as not run and the work goes on.
- **Design or scope.** Scope is what the product does, for whom, and where release 1.0 ends. Design is how it is built.
