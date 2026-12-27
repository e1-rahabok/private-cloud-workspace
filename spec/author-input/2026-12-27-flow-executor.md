# Build the flow executor

The author's input from 2026-12-27, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-27, in the project thread, after Claude said that the step-by-step flow executor is not built and that today the model reads a flow whole: "build it. It's a generic code that does not need to wait until every flow is defined right? Will it increase the total time to answer as the code and model goes back and forth while VMware Admin staring at the prompt?"

**Result:**
- The executor is built now. It is generic: it reads the steps of any flow in the dotted form, so it does not wait for the flow clean-up. Written as R-E2-096 in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md).
- Claude's answer to the time question: a back and forth costs time for each model call, so the design limits the calls. Code decides a step that has a catalog row and a value in the case, with no model call. The steps of one phase go to the model in one call. The model is called for a step code cannot decide and for the answer. The requirement measures the time of an answer with and without the executor, and the executor stays only if the answers are no worse and the time stays within a limit set in the requirement.
- Changes: ROADMAP.md, a line in M4; agent-e2's flow-structure.md and plan.md.
- Not in force until the pull requests merge.
