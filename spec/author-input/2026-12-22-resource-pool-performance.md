# Performance of a resource pool

The author's input from 2026-12-22, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The question

Claude's question to the author, 2026-12-22, in the project chat: the Resource pool box of Agent E2's Performance Level 1 file says "has a performance score" and gives only "Yes", with no metric name. The author was asked for the metric name.

## The ruling

The author, 2026-12-22, in the project thread: "No metric yet. We need to build. Use the average performance of VMs. Update PCM Adapter accordingly."

**Result:**
- No metric for a resource pool exists today. It is built, in the VCF vCommunity Adapter (R-ADP-029 in PCM-Adapter's [adapter.md](https://github.com/e1-rahabok/PCM-Adapter/blob/main/spec/requirements/adapter.md)).
- Resource Pool Performance is the average of the VM Performance of the VMs in the pool. Claude chose the VM Performance Score and leaves out the VM Guest OS KPI, because the pool's contention is the contention of its VMs and a VM without VMware Tools still has a VM Performance Score. The reason is written in R-ADP-029.
- Agent E2's Performance Level 1 file names the metric in the Resource pool box: Resource Pool Performance (%) (R-E2-063 in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md)).
- Not in force until the pull requests that hold them have merged.
