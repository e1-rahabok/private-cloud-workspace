# EVC, disk extension and Fault Tolerance in VM slow, EVC in Cluster slow

The author's input from 2026-12-24, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-24, in the project chat, after Claude's research on causes of a slow VM outside CPU, memory, storage and network:

> Add to VM Slow:
> EVC. Ensure EVC setting is not behind the actual CPU. EVC can slow software that uses a CPU feature it hides.
> Disk extension. If there was a disk extension task at the time of slowness, check the stun time was below threshold.
> Fault Tolerant. Check the performance impact.
>
> Add to Cluster Slow:
> EVC. Ensure EVC setting is not behind the actual CPU. EVC can slow software that uses a CPU feature it hides.

## Claude's reading (not the author's words)

- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as R-E2-071. The step count of VM slow in R-E2-066 changes from 13 to 15.
- In VM slow, the EVC mode and Fault Tolerance are two more checks of the group Others, beside VMware Tools and the virtual hardware version. The group is for settings of the VM that belong to no single technology.
- The disk extension goes in the step for known vCenter events and tasks, beside the vMotion and its stun time. It is a task with a known impact.
- In Cluster slow, the EVC mode is a setting of the cluster. It stands after the DRS settings and before the host differences.
- "Behind the actual CPU" has two readings in a cluster with several CPU generations. The EVC mode cannot be newer than the CPU of the oldest host. So the step separates a mode that can be raised from a mode that the oldest host holds down.
- The threshold of the stun: no vendor document gives one for a disk extension. Claude uses the limit that Agent E2 already has for the vMotion stun time, because in both cases the VM is paused. The author can correct it in agent-e2's question file.
- Windows virtualization-based security and VM encryption were in the same research. The author did not name them here, so neither flow checks them.
- isvara.io is not touched: it takes the changes of Agent E2 in one update ([record](2026-12-24-level-1-boxes-open-level-2.md)).
