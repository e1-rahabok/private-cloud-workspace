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
- Four other rules differ: the tier score, the business application score, a powered-off host, and planned downtime.
- All four are answered below.

## Answer on the tier score of a business application

E1, 2026-12-23, in the project chat, on Claude's line "Tier score: the adapter averages VM Performance and Guest OS Performance. Agent E2 says VM Performance only. I recommend fixing the adapter.":

> Agent E2 is wrong

Claude's reading: the tier score is the average, over the VMs of the tier, of VM Performance and Guest OS Performance. The adapter stays as it is.

- Agent E2 is corrected in the files that give the tier score, first [business-application-kpi.md](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/performance/business-application-kpi.md). Not in force until that agent-e2 pull request has merged.
- Agent E2 stays the source of truth: the correction is made there, and the adapter already agrees with it.

## Answer on the business application score

E1, 2026-12-23, in the project chat, on Claude's line "Business application score: the adapter takes the highest of the Kubernetes namespace scores and the worst tier. Agent E2 says worst tier. I recommend fixing the adapter.":

> yes it should be worst (K8 Namespace, VM Tier)

Claude's reading: the score is the lowest value among the application's Kubernetes namespaces and its tiers.

- Agent E2 named only the tier, so it gains the namespace. This answers item 2 of Q-E2-270 in its [author questions](https://github.com/e1-rahabok/agent-e2/blob/main/project/author-questions.md).
- The adapter takes the highest value today. It changes to the lowest: R-ADP-030, in the adapter's [requirements](https://github.com/e1-rahabok/PCM-Adapter/blob/main/spec/requirements/adapter.md).
- Not in force until the two pull requests have merged, and on a customer's screen only after a new pack is installed.

## Answer on approved planned downtime

E1, 2026-12-23, in the project chat, on Claude's line "Approved planned downtime: the adapter counts it, and Agent E2 leaves it out. I recommend keeping the adapter and documenting it.":

> Not possible to count as there is no input to VCF Operations. Document as limitation in Agent E2

Claude's reading: VCF Operations receives no approved start and end times, so the availability metric cannot leave planned downtime out. A host in maintenance mode lowers the score whether or not the work was approved.

- Agent E2 states it as a limitation of the metric. The rule for the SLA, which excludes the agreed change window, stays.
- The adapter does not change.

## Question on the powered-off host

E1, 2026-12-23, in the project chat, on Claude's line "Powered-off host: the adapter allows up to 75% availability. Agent E2 says 0%. I recommend fixing the adapter.":

> ? Context? No idea. Ideally show me the URL

The explanation and the links went to the project thread.

E1, 2026-12-24, in the project thread, on Claude's line "Example: a host is powered off but still meets the other three. The adapter shows 75%.":

> that's a bug. Show me the code

Claude's reading: a powered-off host is 0% available, as Agent E2 says. This answers Q-WS-154 in the [open questions](../../OPEN-QUESTIONS.md).

- The adapter gives 0% to a host that is not powered on, and scores the other three conditions only on a powered-on host: R-ADP-031, in the adapter's [requirements](https://github.com/e1-rahabok/PCM-Adapter/blob/main/spec/requirements/adapter.md).
- Agent E2 keeps its 0%. Its sentence on the calculation gave one point for each condition on its own, which led to the 75%, and is corrected.
- Not in force until the two pull requests have merged, and on a customer's screen only after a new pack is installed.
