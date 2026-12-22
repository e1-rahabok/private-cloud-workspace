# Level 2 calls Level 3

The author's input from 2026-12-22, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-22, in the project thread of the Level 2 page, on the VM slow flow that still holds 15 technology metrics:

> I think you made a mistake here. Here is what it should be:
> Level 2: VM slow. 1 file.
> Level 3: VM CPU slow, VM Memory slow, VM Storage slow, VM Network slow. 4 files.
>
> Level 2 file has links to the level 3 files. So in VM slow, there is 1 step called (CPU Slow). If I click it, it opens VM CPU slow.
>
> If you do that, you logically will not have 15 technology metrics right?

## Claude's reading (not the author's words)

- A Level 2 flow has one step for each technology, and each step opens the Level 3 flow of that object and technology. VM slow has four: CPU slow, Memory slow, Storage slow and Network slow.
- The technology metrics (CPU Ready, disk latency and the like) are read in the Level 3 flows, not in the Level 2 flow.
- Open, Claude's reading: VM Performance (%) is not a technology metric, so VM slow keeps it as a step of its own.
- Open: Level 2 flows of objects that have no CPU, memory, storage or network technology of their own (datastore, port group, distributed switch, VM folder) keep their metrics until the author says otherwise.

## Where it is written

- agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md), R-E2-061, and [flow-standard.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flow-standard.md).
- Not in force until the pull request that holds it has merged. The VM slow flow is rebuilt in a later change.
