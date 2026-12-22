# Expandable reservation is a setting of the resource pool flow

The author's input from 2026-12-22, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The question

Claude asked the author, 2026-12-22, in the project thread: "Should I add the expandable reservation step to the resource pool flow?" The flow on main had no such step before the rebuild, and the rebuild did not add one.

## The answer

The author, 2026-12-22, in the project thread: "Yes. Expandable reservation is a setting"

**Result:**
- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as part of R-E2-059: a setting is a cause step, so the pool flow gets one step for the Fixed or Expandable setting of the pool and its parents, among the setting steps after reservations.
- Not in force until the pull request that holds it has merged.
