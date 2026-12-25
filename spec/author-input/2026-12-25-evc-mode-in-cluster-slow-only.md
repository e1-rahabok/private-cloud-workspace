# EVC mode in Cluster slow only

The author's input from 2026-12-25, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-25, in the project thread, quoting Claude's findings on the EVC mode (Enhanced vMotion Compatibility):

> make it part of Cluster Slow flow, not VM. Config check.

## Claude's reading (not the author's words)

- This replaces one part of the input of 2026-12-24 ([record](2026-12-24-evc-disk-extension-fault-tolerance.md)), which put an EVC check in both flows. The disk extension and Fault Tolerance stay in VM slow.
- VM slow loses its EVC mode step. Fault Tolerance becomes step 3.7, and the flow has 14 steps.
- Cluster slow keeps its EVC mode step, among its settings. It is a check of the configuration: it reads settings and no counter.
- A VM can have an EVC mode of its own, or keep an old mode since its last power-on. The Cluster slow step now finds these VMs too, because VM slow no longer does.
- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as a change of R-E2-071 and of the step count in R-E2-066.
- The performance cost of a security mitigation (RSBA) with an older Intel EVC mode, Broadcom KB 330027, was in the quoted findings. Claude read only a search summary of the article, so it stays a lead in agent-e2's source note and out of the flow.
- isvara.io is not touched: it takes the changes of Agent E2 in one update ([record](2026-12-24-level-1-boxes-open-level-2.md)).
