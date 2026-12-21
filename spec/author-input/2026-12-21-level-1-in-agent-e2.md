# Where the Level 1 diagram lives, and the shape of the troubleshooting files

The author's input from 2026-12-21, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## Owner and format

The author, 2026-12-21, in the project thread: "Why are they in Private Cloud Workspace and in PNG? It should be in Agent E2 and in mermaid right? A day or so ago you said Agent E2 lacks the troubleshooting flow, which I agreed. I've been working with you to design the a complete and end to end flow."

**Result:**
- The Level 1 diagram is a Mermaid chart in Agent E2: [`sp5-framework/performance/performance-level-1`](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/performance/performance-level-1.md). Agent E2 owns it because its flow rules make the Mermaid chart the master of a flow ([flows.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flows.md)), and the knowledge base is the one master of domain facts.
- The workspace copy (PNG, SVG and the script that drew them) is removed from `images/pillar-diagrams/`; git history keeps it.

## The shape of the whole design

The author, 2026-12-21: "The diagram ultimate goal is for the code, not for human consumption. The code or harness or agent should know that there are different pillars of operations. Performance Management is one of them. In Performance Management, there is a relationship among objects. This is what we've just completed. For each object, there is a file that document the performance troubleshooting flow. You use a file naming convention Object-Type Slow. Is this going to be yaml (for code) and markdown (for my expert review)? For each of this slow file, such as VM Slow, there can be 1 or more details flow. For VM, it's VM CPU Performance, VM Memory Performance. Within each file, there is check on actual settings, metrics, logs, alarms, etc. Does it make sense? Challenge me as I value your deep and broad thinking."

**Result:**
- One Markdown master for each flow, with its steps as data in its Metadata; the kinds of check; the pillar map with an id for each relationship. Written as R-E2-055 to R-E2-057 in Agent E2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md), specification only. Detail flows stay in the technology folders and are linked by id.

## Answer to the three design decisions

The author, 2026-12-21, in the project thread, after Claude's three decisions (one Markdown master with its steps as a YAML block, detail flows in the technology folders, a relationship id named by each hand-off): "I agree."

**Result:**
- R-E2-055 to R-E2-057 stand as written.
