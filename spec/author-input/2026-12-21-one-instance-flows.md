# A Level 2 flow is for one instance of its object

The author's input from 2026-12-21, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The ruling

The author, 2026-12-21, in the project thread, while reviewing the Level 2 flow charts, wrote: "The Level 2 is for 1 instance of the object. So VM slow means 1 VM. Cluster slow means 1 cluster. It's never about population. Things like "Many children slow" is part of the parent flow."

**Result:**
- Written as R-E2-058 in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) and in the review rules of its [flows.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flows.md).
- The author's later ruling on breadth and depth settles how a parent flow reads its children: [2026-12-21-breadth-versus-depth.md](2026-12-21-breadth-versus-depth.md).
- Claude's reading for Level 1: a question about many children (many VMs slow on one host, many members of one pool, many port groups of one switch) is answered in the parent object's flow. That flow then hands off to the child's flow for one instance.
- Not in force until the agent-e2 pull request that holds the requirement has merged.
- The audit of the existing slow flows against the ruling is a report in the project files. No flow is changed by this ruling's pull request: the flow charts are being edited with the author in a live session, and the author decides there.
