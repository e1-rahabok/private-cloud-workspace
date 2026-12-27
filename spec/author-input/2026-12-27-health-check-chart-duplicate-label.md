# 2026-12-27: a health check chart names a thing once, and its link boxes are not steps

E1's ruling on the five-step health check charts of the VM, the ESXi host and the cluster, in the project thread of the duplicate label. IDs are explained in the [glossary](../glossary.md).

## The input

E1, 2026-12-27, sent the chart of the VM health check (steps 1 Availability, 2 Performance, 3 Security and Compliance, 4 Capacity, 5 Configuration Check, and a box "VM: performance health check" with an arrow labelled "performance" from step 2) and wrote: "Does it make sense? You duplicate performance 2x"

E1, 2026-12-27, then: "fix it. Also review all other object types"

**Result (Claude's reading, not E1's words):**
- The arrow label repeats the name of the box it points to. No arrow of the three charts carries a label any more.
- The box beside steps 3 to 5 looked like a sixth step. A box that opens another flow is drawn with a dashed border and a grey fill, and its text starts with "Details:" (the hand-over from the ESXi host to the cluster starts with "Next object:").
- Every arrow stays solid ([2026-12-23-solid-lines-in-flows.md](2026-12-23-solid-lines-in-flows.md)): the difference is in the box.
- The arrow from the cluster's DRS box back to step 3 is removed: a detail box leads nowhere, the text says "→ step 3".
- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as R-E2-100. The other seven objects have only a performance health check, whose arrows carry the condition and not the name of the box; they stay.
- Extended the same day to the chart of every performance flow, after QA found the same pattern in VM CPU slow: R-E2-100 now covers all of them, with a check and batches.
