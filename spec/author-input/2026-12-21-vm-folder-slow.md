# A VM folder has a slow flow: what its VMs share

The author's input from 2026-12-21, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The ruling

The author, 2026-12-21, in the project thread, answering the audit line "No flow for vSphere VM Folder: it has no resource control and no counter, and Level 1 gives it one arrow, to Guest OS", wrote: "A folder is nothing but a collection or group. If all the VMs in the folder has a problem, that indicates something common in that folder. This typically points to Guest OS, as folder typically group same applications. For example, the web servers for Internet Banking may be placed in the same folder, while another folder has web servers for corporate banking."

**Result:**
- Agent E2 gets a slow flow for one VM folder, [`vm-folder-slow`](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/vsphere/object-types/vm-folder/vm-folder-slow.md), written in the agent-e2 pull request for this ruling and listed in the object-naming list of [flow-naming.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-naming.md).
- Claude's reading: the folder has no counter and no control, so the flow reads the counters of its VMs for breadth, finds what the slow VMs share, and hands off to one Guest OS flow, through the Level 1 relationship from the folder to the Guest OS. A shared host, pool, datastore or port group means the folder is not the cause.
- Level 1 has no arrow from the folder to the VM, so the flow cannot hand off to the VM flow by relationship id. Claude proposes that arrow to the author; the chart is not changed by this ruling's pull request.
- Not in force until the agent-e2 pull request has merged.
