# Complete the Level 3 flows from researched sources

The author's input from 2026-12-22, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## Ruling

The author, 2026-12-22, in the project chat:

"Complete the Level 3 diagrams using materials from the Internet. Do not copy paste as they are. Follow this steps:

1. Research and compile the sources.
2. Write a document from the sources. So create a document in the [project source](https://github.com/e1-rahabok/agent-e2/tree/main/project/sources). This enables me to review the accuracy and source.
3. Using the document you created, complete the Level 3 diagrams."

**Result:**
- Claude's reading: a Level 3 diagram is the flow of one technology of one object, named "Object Technology slow" ([the author's four levels](2026-12-22-four-levels.md)).
- 14 flows are in scope: VM, ESXi host and cluster each for CPU, memory, storage and network; a resource pool for CPU and memory. A resource pool controls CPU and memory only, so it has no storage or network flow.
- Nine of the 14 exist. The four CPU flows keep their structure, which the author reviewed. The other five are thin and are completed. Five are missing and are written.
- The document comes first, in Claude's own words, with a link for each claim. Knowledge base articles that Claude could read only as a search summary are marked as such.
- The flows are then written from that document and the existing knowledge files only.
- Requirement: R-E2-063 in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md). Roadmap: M4.5.
