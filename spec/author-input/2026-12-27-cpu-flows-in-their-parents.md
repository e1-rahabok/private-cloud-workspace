# Two CPU flows that stand apart from VM CPU slow

The author's input from 2026-12-27, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-27, in the project thread, on two files of Agent E2, vm-other-wait-high and run-vs-used-gap, each next to vm-cpu-slow: "why is it a separate file as opposed to be part of [vm-cpu-slow]? Is it because it's easier for Agent E2?

Why is [run-vs-used-gap] a separate flow, as opposed to be part of [vm-cpu-slow]? Is it because it's easier for Agent E2? If it's to answer "someone asks whether the VM needs more vCPUs.", that should be part of VM Capacity flow.

Thoughts?"

Claude's reply proposed to keep Other Wait separate, to move the vCPU question to VM Capacity, and to keep the Run and Used reading as a linked comparison. The author, 2026-12-27, answered on Other Wait: "Why not make it part of the overall VM CPU Slow? So it's a Level 3 not Level 4 diagram. I'm okay with Level 4 so long it benefits Agent E2. As a human, I prefer Level 3 so I can see the bigger picture"

The author, 2026-12-27, on Run and Used: "Go"

**Result:**
- Facts found before the ruling: no rule or requirement gives a reason for either file. Both began as `diagnosis` files before the flow standard, and R-E2-062 only says that they keep their names. Agent E2 reads a flow whole, so a small file helps it, but that is no reason the author accepts.
- Run vs Used: the question "does the VM need more vCPUs" moves to VM Capacity, as a decision tree beside the downsizing one. The reading of Run against Used stays as a comparison file that the VM, ESXi and cluster flows link. The flow is retired. Written as R-E2-091 in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md).
- Other Wait: becomes a phase of VM CPU slow, so the drawing is one Level 3 picture. Claude's condition, so that the author's own condition ("so long it benefits Agent E2") holds: the picture stays readable and the retrieval check does not fall. If either fails, the files stay apart and the author decides. Written as R-E2-090 in the same file.
- Claude's call: the snapshot step of Other Wait goes to VM Storage slow, which already has a snapshot step, as the rules put a snapshot in the storage flow.
- Changes: ROADMAP.md, two lines in M4.5; agent-e2's flow-structure.md and plan.md.
- Not in force until the pull requests merge.
