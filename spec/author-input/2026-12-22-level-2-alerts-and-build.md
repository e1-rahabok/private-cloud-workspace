# Alerts first among the causes, no limit on problem steps, and the go-ahead to build

The author's input from 2026-12-22, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md). It settles the readings left pending in [Events, logs, tasks and alerts](2026-12-22-level-2-events-logs-tasks.md).

## The questions

Claude asked the author, 2026-12-22, in the project thread, in a proposal for the rebuilt step order of the eight slow flows:
- "Is an alert the first cause step? That is my reading, since the platform has already drawn a conclusion."
- "VM slow has 15 problem steps. Keep all 15, or cut to 10 and leave consumption to the technology flows?"

## The answers

The author, 2026-12-22, in the project thread, answered the first: "Yes". The second: "no limit. Can be 100 if needed." And added: "Go ahead and build".

**Result:**
- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as part of R-E2-059, and as R-E2-060 for the parallel group.
- An alert, a vCenter alarm or a VCF Operations alert, is the first cause step. The author's yes settles that reading.
- The problem steps have no limit. The chart's limit of about 15 nodes counts the problem group as one node.
- Claude's reading of "Go ahead and build": it covers the proposal's parallel marker, which the author left to Claude, and the rebuilt order of the eight flows. The closing order (catch-all events and tasks, catch-all logs, then the knowledge base) is part of that proposal and stays Claude's design, open to the author's correction in the live review.
- Not in force until the pull request that holds it has merged.
