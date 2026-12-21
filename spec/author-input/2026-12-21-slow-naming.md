# Name each troubleshooting flow by the object that is slow

The author's input from 2026-12-21, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The question

The author, 2026-12-21, in the project thread, about agent-e2's `cluster-vm-contention.md`: "A cluster can be slow without VM facing CPU contention. A typical reason is power management throttling down CPU Frequency. So the VMs are still running, but at much slower speed. So the file name should be Cluster-slow. Just like we have VM slow, we should have cluster slow, ESXi slow, resource pool slow, datastore slow, port group slow, etc. So it's a consistent English word. Thoughts? Agree?"

**Result:**
- Claude's opinion and plan are in agent-e2's [flow-naming.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-naming.md) (R-E2-051 to R-E2-054).
- Nothing is renamed until the author approves the plan.
- Not in force until the agent-e2 pull request that holds the requirements has merged.
