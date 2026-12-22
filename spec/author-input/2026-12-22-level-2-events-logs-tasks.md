# Events, logs, tasks and alerts in a Level 2 flow

The author's input from 2026-12-22, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md). It answers the three readings left pending in [The steps of a Level 2 flow](2026-12-22-level-2-step-order.md).

## The questions

Claude asked the author, 2026-12-22, in the project thread, three questions:
- "Do events become cause steps? Your 2026-12-20 review put them in the last steps."
- "Should objects without a log, such as pool, cluster and folder, still end with a log step naming their hosts' ESXi logs?"
- "Should parallel metric steps get a marker on the chart?"

## The answers

The author, 2026-12-22, in the project thread, answered:

"We classify events into 2:
The first one is we know exactly what to search and know their impact. The impact is known and documented. Put these as part of the flow.
The second one is a catch all. VMware VCF product changes, and they may add or update events. Human expert is needed to interpret if their impact on performance is real. Put these at the last.
Same thing with logs.
Make sense?"

On the log step: "Yes. Also, vCenter server should have log entries for cluster. I think Folder has no log, only event and task? I'm unsure."

On the marker: "You decide as you know better what the LLM needs and what the code/harness will do. Recommend to me."

And: "Other than events, logs, there is also vCenter Tasks and Alerts (vCenter Alarm, VCF Operations Alerts)."

**Result:**
- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as part of R-E2-059, and in the review rules of its [flows.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flows.md).
- Events and logs with a known, documented impact are cause steps. Catch-all events and logs go last, before the knowledge base search.
- Claude's reading, pending the author's word: vCenter Tasks follow the same split as events. Alerts (vCenter alarms and VCF Operations alerts) are the first cause step, because the platform has already reached a conclusion that the expert reads before the settings.
- A folder has tasks and no events: the vSphere event base type has no folder field, and a folder's creation and deletion leave a task, not an event. Sources: the [vSphere Web Services API](https://developer.broadcom.com/xapis/vsphere-web-services-api/8.0U3/vim.event.GeneralEvent.html) and [William Lam, 2019-02-11](https://williamlam.com/tag/task). Not yet in an Agent E2 file.
- The marker is Claude's to decide. The recommendation is in the proposal in the project files, `proposals/2026-12-22-level-2-rebuilt-step-order.md`.
- Not in force until the pull request that holds it has merged. No flow is changed.
