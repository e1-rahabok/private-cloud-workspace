# Capacity after a host failure, and Health Check against Capacity

The author's input from 2026-12-27, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-27, in the QA thread of agent-e2 pull request 753, answering the finding that question 0353 no longer gets the file can-cluster-take-more-vms. The first paragraph is the QA finding the author replied to:

> The file it no longer gets. can-cluster-take-more-vms. It is the decision tree for "can this cluster take more VMs". It is the file that covers capacity after a host failure. The question was already missing cluster-health-check before this change.

The file is not the file that covers capacity after a host failure. That should be covered by a file that is yet to be built as that scenario is rare and more complex due to HA.

Health Check and Capacity.
Health Check has 2 parts: present health and future health.
Capacity focuses on the future health, not the present health. So long there is ample capacity, it passes the health check test. It does not go beyond that.
While Health Check is done daily, Capacity monitoring & planning is weekly. The process for capacity is more manual, as it involves multiple future scenarios using What If analysis. So it goes beyond health check by looking further into the future scenarios.

Does it make sense? Thoughts?

**Result:**
- The file can-cluster-take-more-vms does not cover capacity after a host failure. Question 0353 (busy but healthy hosts and the loss of one) no longer lists it as a needed file. Written as a line in M4 of ROADMAP.md and as a rule in R-E2-094 of agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md): a ruling that changes a question's needed files is applied before the before run and the after run alike.
- A file for capacity after a host failure, with HA, is to be built later. Parked in ROADMAP.md, after release 1.0, until the author sets it.
- The second part, Health Check against Capacity, is a question to Claude. No requirement is written until the author agrees. Claude's thoughts went to the author in the thread.
- Not in force until the pull requests merge.
