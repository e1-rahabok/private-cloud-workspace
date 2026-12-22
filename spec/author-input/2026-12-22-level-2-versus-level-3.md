# Level 2 and Level 3 are separate

The author's input from 2026-12-22, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-22, in the project thread of the Level 2 page, looking at the picture of VM slow with 15 metric steps for CPU, memory, disk and network: "Level 2 is mixing with "Level 3". A VM Slow is level 2. It then call the 4 tech slow: VM CPU Slow, VM Memory Slow, VM Storage Slow, and VM Network Slow. Is it clear?"

**Result:**
- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as part of R-E2-061 and in [flow-standard.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flow-standard.md).
- Level 2 is the slow flow of one object, such as VM slow. Level 3 is the four technology flows that VM slow calls: VM CPU slow, VM memory slow, VM storage slow and VM network slow.
- Claude's reading, pending the author's word: the detailed metrics of a technology (CPU Ready, disk latency and the like) belong to its Level 3 flow, and Level 2 reads only the metrics that tell which Level 3 flow to call. The author has not said what Level 2 itself measures. Whether the Windows and Linux flows are Level 3 is also open.
- Not in force until the pull request that holds it has merged.
