# Two performance flows for each object: troubleshooting and health check

The author's input from 2026-12-25, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-25, in the project thread:

> Troubleshooting is a subset of health check. Not all checks performed in health check is relevant for troubleshooting. Troubleshooting is about fixing a problem. A problem exists and you try to find out which specific one that explains the issue.
> Health check is about prevention. You do not have a problem. You are checking every single settings, metricc,  events to prevent a problem.
>
> Make sense?
>
> If yes, start a thread using Opus to separate performance troubleshooting (e.g. VM slow) from performance health check (e.g. VM health). Every objects should have 2 separate flows. The health check starts with troubleshooting to rule out problem then perform the preventive check. Thoughts?

Claude agreed and proposed one change: the health check runs only the problem checks of the slow flow, and opens the full slow flow when one of them is not green. The proposal also said: the five checks of a health check stay, and the new flow is what the performance check opens; early signs report a trend and invent no limit; the unused port groups move from Distributed switch is slow to the health check; ten new flows, the VM first, and the author reads it on GitHub before the other nine are built; isvara.io is not touched.

The author, 2026-12-25, in the project thread, answering that proposal:

> Makes sense. Build and merge

The VM performance health check was merged, and the author was asked to read it. The author, 2026-12-25, in the project thread:

> What about event, logs, vCenter Tasks?

## Claude's reading (not the author's words)

- The answer accepts the proposal as written, with its order: the VM first, then the author's reading, then the other nine.
- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as R-E2-086 to R-E2-088.
- "Every objects" is read as the ten objects that have a slow flow: VM, ESXi host, cluster, resource pool, datastore, port group, distributed switch, VM folder, Windows and Linux. A technology such as CPU gets no health check of its own, because it is a part of its object.
- The author's ruling of 2026-12-23 that a health check always has five checks ([record](2026-12-23-a-given-diagram-is-correct.md)) stays in force.
- When a problem check is not green, the preventive checks still run. Their findings are reported after the problem.
- The question about events, logs and tasks is read as a gap to close. The VM flow had one step for events and tasks, which looked only for changes, and no step for logs. The last phase of a performance health check now reads the tasks, the events, the logs and the known bugs, one step each (R-E2-086). The other nine objects follow the same rule.
