# Windows virtualization-based security in Windows slow

The author's input from 2026-12-24, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-24, in the project chat, quoting Claude's reply on virtualization-based security (VBS):

> Windows VBS is in vSphere scope. It is a Windows security feature inside the VM, with a vSphere setting (VM Options > Virtualization Based Security). ESXi stays the hypervisor.
>
> Why it slows: Windows runs a small hypervisor inside the VM, which Broadcom calls nested virtualization that can impact performance: Performance Best Practices 9.1, p. 56.
> Host CPU matters: Skylake-EP or later is recommended: VBS best practices.
> Turning it off in vSphere only can also cause performance issues. Turn it off in Windows first: Deactivate VBS.

The author's words, under that quote:

> Add to Windows slow.

## Claude's reading (not the author's words)

- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as R-E2-070.
- Windows slow gets one new step, after the network step and before the verdict. The steps before it measure a wait. VBS is a setting, and a setting comes after the measurements, as in the [standard of a Level 2 flow](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flow-standard.md).
- It is one step because it checks one cause. The step reads the two sides of that cause, Windows and vSphere, and compares them.
- VBS that is on is a possible cause and no proof. Broadcom gives no figure for the slowdown, so the flow gives none.
- Linux slow does not change: VBS is a Windows feature.
- isvara.io is not touched: it takes the changes of Agent E2 in one update ([record](2026-12-24-level-1-boxes-open-level-2.md)).
