# Spending

Read when the task matches. The mandatory core is in [CLAUDE.md](../CLAUDE.md). Read before a step that spends money.

## Method

- Before a step enters a plan, a milestone or a pull request: name the need it serves, a goal or a requirement of the specification or a change it verifies. When no need can be named: drop the step.
- Before running, building or buying anything: name its need the same way.
- Need comes before cost and time. Cost and time decide how a needed step is done, and never make an unneeded step worth doing.

- Before a step that spends the author's money enters the specification or a milestone: tell the author its need (section Need), then its cost, its time and the cheaper test it was weighed against.
- Start a step that spends money only on the author's go for that step, or under a standing rule in the author's own words that names that kind of step and its limit.
- A budget caps what a step may spend. The standing rule below, in the author's words, is the go for a step under US$10.
- A limit on how often a step may run never becomes a requirement that it runs.
- When asking the author for a key, an account or a payment: name the step it pays for and its cost. Giving a key starts nothing.
- Size every test to what changed, by the test plan's table of changes and tests. Run no larger test.
- After a step that spent money: report what it spent and what its budget has left.

## In this project

- When the step costs under US$10: start it without asking, under the standing-rule bullet of [CLAUDE.md](../CLAUDE.md), section Spending. The author's words are in the record (round 8, section Quotes moved out of the rule files) (CONSTRAINT-1 in [spec/brief.md](../spec/brief.md)).
- Give such a step a spending limit below US$10. When several runs make one step, split the limit so their sum stays below US$10.
- When the step costs US$10 or more: wait for the author's go, given after its need, its cost and its time.
- The full benchmark round never runs, whatever it costs (DESIGN-31).
- After a paid step: report what it spent and what the key has left.
- The Vercel AI Gateway key is the variable `AI_GATEWAY_API_KEY` of the project's cloud environment, so every thread can spend. Before reporting the key missing: read the environment.
- Before a paid step: read `main` and the list of threads for the same step, run or running.
- Claude's own sessions do not run through the Vercel AI Gateway: it saves no money (checked 2026-11-28).
