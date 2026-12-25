# Places of the EVC mode check and the VBS check

The author's input from 2026-12-25, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The EVC mode

The author, 2026-12-25, in the project thread, quoting Claude's findings on the EVC mode (Enhanced vMotion Compatibility):

> make it part of Cluster Slow flow, not VM. Config check.

**Claude's reading (not the author's words):**

- This replaces one part of the input of 2026-12-24 ([record](2026-12-24-evc-disk-extension-fault-tolerance.md)), which put an EVC check in both flows. The disk extension and Fault Tolerance stay in VM slow.
- VM slow loses its EVC mode step. Cluster slow keeps its EVC mode step, among its settings. It is a check of the configuration: it reads settings and no counter.
- A VM can have an EVC mode of its own, or keep an old mode since its last power-on. The Cluster slow step now finds these VMs too, because VM slow no longer does.
- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as a change of R-E2-071.
- The performance cost of a security mitigation (RSBA) with an older Intel EVC mode, Broadcom KB 330027, was in the quoted findings. Claude read only a search summary of the article, so it stays a lead in agent-e2's source note and out of the flow.

## Windows virtualization-based security

The author, 2026-12-25, in the project thread, quoting Claude's findings on Windows virtualization-based security (VBS), which begin with "it is in vSphere scope":

> add to VM slow then not Guest OS. Part of setting or config check

**Claude's reading (not the author's words):**

- This replaces the input of 2026-12-24 ([record](2026-12-24-windows-vbs-in-windows-slow.md)), "Add to Windows slow."
- The VBS step moves from Windows slow to VM slow, beside the other settings of the VM: VMware Tools, the virtual hardware version and Fault Tolerance. It applies to a Windows VM only.
- The step still reads both sides, the VM setting in vSphere and the state in Windows. The two can differ, and Broadcom states that this can cause performance issues.
- VM slow keeps 15 steps: the EVC mode leaves and VBS comes in.
- Windows slow has no VBS step. The VBS line of the Guest OS configuration review stays, because it lists a setting of Windows and is not a flow. Its link goes to VM slow.
- Written in agent-e2's flow-structure.md as a change of R-E2-070.

## Slowness in short bursts

The author, 2026-12-25, in the project thread, quoting Claude's sentence that a disk extension "explains a brief freeze and not a VM that is slow all day":

> lasting all day continuously. It is normally microbursts and random, so it may be slow for just 5 seconds, and then it is normal for the next 55 seconds. So a 1 minute monitoring will miss that.
>
> check the internet on microburst. Is it a common issue? If yes how many seconds does it last? What is the impact? How to detect?

**Claude's reading (not the author's words):**

- A complaint that a VM is slow does not mean that it is slow without a pause. The disk extension step of VM slow loses its sentence about a VM that is slow all day.
- The questions were answered in the thread. Agent E2 already reads the 20-second peak for this reason, and names the 2-second data for shorter bursts.

isvara.io is not touched by any of these changes: it takes the changes of Agent E2 in one update ([record](2026-12-24-level-1-boxes-open-level-2.md)).
