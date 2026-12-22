# Level 2 and Level 3 are separate

The author's input from 2026-12-22, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-22, in the project thread of the Level 2 page, looking at the picture of VM slow with 15 metric steps for CPU, memory, disk and network: "Level 2 is mixing with "Level 3". A VM Slow is level 2. It then call the 4 tech slow: VM CPU Slow, VM Memory Slow, VM Storage Slow, and VM Network Slow. Is it clear?"

The author, 2026-12-22, in the same thread, on the levels: "L0: Overall. Concept
L1: Pillars of Operations. Example: Performance Management.
L2: Object Type. Example: VM Slow.
L3: Technology. Example: VM CPU Slow."

**Result:**
- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as part of R-E2-061 and in [flow-standard.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flow-standard.md).
- The author's levels: L0 is the overall concept. L1 is the pillars of operations, such as performance management. L2 is the object type, such as VM slow. L3 is the technology, such as VM CPU slow. VM slow calls four Level 3 flows: VM CPU slow, VM memory slow, VM storage slow and VM network slow.
- Claude's reading, pending the author's word: the detailed metrics of a technology (CPU Ready, disk latency and the like) belong to its Level 3 flow, and Level 2 reads only the metrics that tell which Level 3 flow to call. The author has not said what Level 2 itself measures. The Windows and Linux flows are Level 2 (answered in [four-levels.md](2026-12-22-four-levels.md)).
- Not in force until the pull request that holds it has merged.
