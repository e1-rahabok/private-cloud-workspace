# Consistency of the hosts of a cluster

The author's input from 2026-12-21, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The question

The author, 2026-12-21, in the project thread: "In the Cluster Performance, check for consistency among the hosts. Many settings should ideally be identical. Many of these setting check are known, such as BIOS, drivers, firmware.  So implementation wise, should it be AI or code?"

**Result:**
- Code compares the hosts and the model explains the differences (R-E2-047 in agent-e2's [host-consistency.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/host-consistency.md)).

## Yes to the specification, and who supplies the values

The author, 2026-12-21, in the project thread, in reply to the design: "yes. Minimally, add the list of settings to check. No need to implement yet." and "I assume Agent E2 access many adapters, not just the PCM adapter. The PCM adapter is a thin add on to existing vCenter adapter."

**Result:**
- The list of settings, with a rule, an impact level, a source and a knowledge file for each, is written in the requirements (R-E2-049). Nothing is built.
- Agent E2 states the value it needs for each host and setting, and each caller decides how to supply them (R-E2-048). The adapter gaps that the design listed (BIOS version, power policy, time servers, ESXi build, storage paths) are the callers' to close, and none is a requirement of the PCM adapter.
- Not in force until the agent-e2 pull request that holds the requirements has merged.
- The Level 1 drawing of Performance ([images/pillar-diagrams/](../../images/pillar-diagrams)) lists "Hosts set up differently (BIOS, power policy, drivers, firmware)" as a cause on the arrow from Cluster to ESXi host (R-E2-050), next to DRS balance, affinity rules, resource pools and EVC. Not in force until the pull request that changes the drawing has merged.
