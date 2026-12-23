# 2026-12-23: a Level 3 flow returns to its parent flow

E1's ruling on how a Level 3 flow ends, in two project threads: the thread on the return line, and the thread on ESXi CPU slow.

## The input

E1, 2026-12-23, in the project thread on the return line:

> Level 3 flow should end with a step that goes back to Level 2. This enables Agent E2 to follow back up.
>
> Does it make sense? Or the LLM, Harness or Agent know what to do automatically?

E1, 2026-12-23, in the project thread on ESXi CPU slow, on a drawn box that was first offered for it:

> Label a little confusing. Your earlier suggestion of going back to parent makes sense. Use that instead.

The earlier suggestion was one plain line, "Return to the parent flow", that names the Level 2 step to continue with. It is not a drawn box.

## What Claude found

- The harness does not return by itself. Agent E2 reads a flow file whole and keeps no record of which flow opened it. The flow executor serves one step at a time and holds no parent flow (agent-e2, [`harness/flow_executor.py`](https://github.com/e1-rahabok/agent-e2/blob/main/harness/flow_executor.py)), and the reading plan reads one flow and the files it links. So the line is needed.
- Several Level 3 flows already said "Return to the VM slow flow" in the middle of a step. None ended with it.

## Result

- Written in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md) as R-E2-068, and in [flows.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flows.md), [flow-standard.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flow-standard.md) and the flow template.
- Each of the 14 Level 3 flows ends with one line that links its Level 2 flow and names the step to continue with. No box, no Stop box, every arrow stays solid.
- Not in force until the agent-e2 pull request that carries it merges.
