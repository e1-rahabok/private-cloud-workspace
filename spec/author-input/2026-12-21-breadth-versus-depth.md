# A parent always checks breadth versus depth, and looks for what the children share

The author's input from 2026-12-21, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md). It settles the open question left by [A Level 2 flow is for one instance of its object](2026-12-21-one-instance-flows.md).

## The question

Claude asked the author, 2026-12-21, in the project thread: "may a flow still read a population as a counter of its own object? Examples: cluster-slow looking at the share of its VMs that are slow, or ESXi host slow asking whether all its VMs or one are affected. I kept those on the page. Say yes or no and I record it."

## The ruling

The author, 2026-12-21, in the project thread, answered: "a parent always check for breadth versus depth problem. This is covered in Agent E2 knowledge. Breadth means population issue, many children are affected. It points to something common among them. Depth means narrow, it points to 1 or specific narrow set of children. Breadth problems have lower threshold than depth problems."

## The second ruling

Claude asked the author, 2026-12-21, in the project thread, whether this reading holds: "a parent flow reads its children's counters, then hands off to one child". The author, 2026-12-21, answered: "yes. If a cluster finds slowness on some of its VMs, an expert will try to find something common among them."

## The third answer

Claude asked the author, 2026-12-21, in the project thread, about the reading "a flow reads a population only as a counter of its own object (for example cluster-slow reading the share of its VMs that are slow". The author, 2026-12-21, answered: "sentence is unclear. I think my breadth and depth answered this. Let me know if it's unclear."

## The fourth answer

Claude's reading was that a parent checks "breadth and depth, but depth comes first". The author, 2026-12-21, in the project thread, answered: "they are either or, not sequential. They are not binary. They are 2 ends of the same spectrum."

**Result:**
- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as part of R-E2-058, and in the review rules of its [flows.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flows.md).
- Second ruling: yes to the reading that a parent reads its children's counters and then hands off to one child. Before the hand-off the parent looks for something the affected children share.
- Yes to the question: a parent flow reads its children as a population (breadth) and as the worst few (depth).
- The Agent E2 knowledge already holds breadth, depth and the lower breadth limits: [aggregation.md](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/observability/aggregation.md), section Depth and breadth, and the Breadth and Depth rows of the [performance thresholds](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/catalog/thresholds-performance.yaml). No knowledge was added.
- Third answer: the sentence is dropped from the requirement and the review rules. The breadth and depth ruling answers the question.
- Fourth answer: breadth and depth are two ends of one spectrum. A parent reads where the case falls. No order, no two bins. Written as the third ruling of R-E2-058.
- Still open: which steps of the existing child flows move to their parents. The audit report lists them, and the author decides in the live review of the flow charts.
- Not in force until the pull request that holds it has merged.
