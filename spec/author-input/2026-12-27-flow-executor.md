# Build the flow executor

The author's input from 2026-12-27, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The input

The author, 2026-12-27, in the project thread, after Claude said that the step-by-step flow executor is not built and that today the model reads a flow whole: "build it. It's a generic code that does not need to wait until every flow is defined right? Will it increase the total time to answer as the code and model goes back and forth while VMware Admin staring at the prompt?"

**Result:**
- The executor is built now. It is generic: it reads the steps of any flow in the dotted form, so it does not wait for the flow clean-up. Written as R-E2-096 in agent-e2's [flow-structure.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/flow-structure.md).
- Claude's answer to the time question: a back and forth costs time for each model call, so the design limits the calls. Code decides a step that has a catalog row and a value in the case, with no model call. The steps of one phase go to the model in one call. The model is called for a step code cannot decide and for the answer. The requirement measures the time of an answer with and without the executor, and the executor stays only if the answers are no worse and the time stays within a limit set in the requirement.
- Changes: ROADMAP.md, a line in M4; agent-e2's flow-structure.md and plan.md.
- Not in force until the pull requests merge.

## Second input: time and progress

The author, 2026-12-27, in the project thread, after Claude said that the executor may cost 3 to 4 model calls on VM CPU slow instead of 1: "I'm okay to additional time as it's better to take 5 minutes but correct than 1 minute but wrong. During the 3-4 calls, does user get informed or Agent E2 looks hang?
5 minute total to have correct answer is fine as waiting for human expert can easily be >10 minutes."

**Result:**
- The time limit of R-E2-096 is 5 minutes in total for an answer with the executor on. It is measured as at least 9 of 10 answers within 300 seconds, with the median and the slowest reported, and every answer stays within the job limit of 10 minutes. The limit of 1.5 times the time without it is dropped.
- Agent E2 already reports a stage and a change time every 10 seconds for a long answer (R-E2-007). The executor adds the phase it is in to that report, so the reader sees the work move at each phase, with the flow's own number and count of phases. Written in R-E2-096 and R-E2-007 with a test, T-E2-096g.
- The caller asks for the executor with `"flow_executor": true`. The Ask screen of isvara.io asks for it in M4. The MCP tool `ask_isvara` gives up at 280 seconds today, and PCM asks in one request that gives up at 180 seconds, so neither asks until its job and progress path is built: `get_answer` in M7 (isvara's R-MCP-007) and the jobs of R-E2-020 in M8.
- Changes: agent-e2's flow-structure.md, answer-service.md and plan.md; isvara's requirements/ask.md (a new R-ASK-014, and T-MCP-007i in mcp.md); the M4 line of ROADMAP.md. Pull requests: [agent-e2](https://github.com/e1-rahabok/agent-e2/pulls?q=head%3Aclaude%2Fflow-executor-progress) and [isvara](https://github.com/e1-rahabok/isvara/pulls?q=head%3Aclaude%2Fflow-executor-progress), on the same branch name.
- Not in force until the pull requests merge.

## Third input: park it

The author, 2026-12-27, in the project thread, after the executor build (agent-e2 #744) and its QA finding that the steps were right but the final answer lost detail, asked how to go on and chose to park it: "park. Remind me as outstanding item"

**Result:**
- The executor is parked. R-E2-096 and R-ASK-014 carry the Milestone line "after release 1.0", and the `phase` field of R-E2-007 is marked "parked with R-E2-096, not built", so nothing says the executor is coming.
- The M4 line of ROADMAP.md moves to the section After release 1.0 as an outstanding item, with the finding: the steps are right (208 of 208 with it, 206 of 208 without), the final answer loses detail (0.86 to 0.89 with it, 0.93 without, on 16 new QA questions), three wordings of the answer step were tried, and an untested idea is to write today's answer first and then check it against the decided steps (about US$5, a requirement change). Revisit if a smaller local model is chosen.
- The question how often the Ask screen reads the job (every 10 seconds today) is moot while the executor is parked. It stays with the outstanding item and is not asked again until the executor returns.
- Not in force until the pull requests merge.

## Fourth input: the read interval, for when the executor returns

The author, 2026-12-27, in the project thread, answering Claude's three options for how often the Ask screen reads the job (A: every 2 seconds and Agent E2 also lists the finished phases; B: every 2 seconds only; C: keep 10 seconds): "How about A but every 4 seconds?"

**Result:**
- When the executor returns, the Ask screen reads the job every 4 seconds while it runs (today R-ASK-002 says every 10 seconds, and it stays so while the executor is parked), and the job report also lists the phases already finished, so a skipped read still shows every phase.
- It is recorded with the parked item in ROADMAP.md, in R-E2-096 and in R-ASK-014. R-ASK-002 and R-E2-007 do not change now.
- Not in force until the pull requests merge.
