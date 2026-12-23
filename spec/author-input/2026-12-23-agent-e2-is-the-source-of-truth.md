# 2026-12-23: Agent E2 is the source of truth, and the adapter implements it

E1's words on the CPU formulas of the VCF vCommunity Adapter and on which repository leads, with what Claude made of them.

## The input

E1, 2026-12-23, in the project chat:

> Basically, the ESXi CPU Core or Thread is less relevant than the formula itself. If it's core, then the percentage will be 2x than if it's thread. So the formula matters more.
>
> https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/cluster/cluster_risk_metrics.py is the implementation. Ensure it's in-sync with Agent E2.
>
> Did you check with Agent E2 and PCM Adapter? If not, why not?

E1, 2026-12-23, in the project chat, on Claude's line "The formula is what matters, so the adapter is the source of truth":

> Wrong. The source of truth is Agent E2 ai-knowledge. The PCM Adapter implements that in the form of VCF Operations management pack.
>
> This is clearly documented in the PCM Workspace repository. Work with all repo as if they are one because they do not duplicate.

## Claude's reading (not the author's words)

- The ruling repeats DESIGN-2 in the [system design](../design/system.md): domain knowledge has one master, in Agent E2, and the adapter follows. No requirement changes.
- A difference between the two is a fault to report against Agent E2. Agent E2 is not rewritten to match the code.
- A CPU percentage is read with its formula. With Hyper-Threading, 50% of the physical cores of a host is the same VM size as 25% of its threads.

## What Claude found

- The 12 rows of Cluster Risk agree between Agent E2 and the adapter: formula, divisor and limits. The size of a monster VM is among them: more vCPUs than half the physical cores of the host.
- Four other rules differ. They are in Q-WS-154 of the [open questions](../../OPEN-QUESTIONS.md).
