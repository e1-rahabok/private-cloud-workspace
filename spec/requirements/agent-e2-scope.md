# Requirements: the Agent E2 scope

Contract [C6, the Agent E2 scope](../glossary.md#c6): the table of what Agent E2 answers, which PCM, isvara.io and a larger program read. Agent E2 owns the file, [`ai-knowledge/catalog/scope.yaml`](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/catalog/scope.yaml); the workspace keeps the requirement on the contract and its check, `agent_e2_scope.py` in contract-checks (DESIGN-4). What the file holds, and its lint, are in agent-e2's [embedding.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/requirements/embedding.md) (R-E2-041). The design choice is DESIGN-38. The author's input is in [2026-12-19-embeddable-agent-e2.md](../author-input/2026-12-19-embeddable-agent-e2.md). These requirements belong to milestone M4 in [ROADMAP.md](../../ROADMAP.md).

### R-E2-044 The scope file is a contract, and a check keeps both sides in step

Why: PCM, isvara.io and a larger program each name Agent E2 flows in their code or specification, for example the flow PCM passes with a question. A flow that is renamed or removed in agent-e2, or a flow that a consumer names and that never existed, breaks the consumer without a failing test, as the other contracts show (DESIGN-5).

Source: DESIGN-38; DESIGN-5 (every contract has a check); the author, 2026-12-19: "I assume this is part of your overall software architecture. I agree."

- Given agent-e2's [`ai-knowledge/catalog/scope.yaml`](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/catalog/scope.yaml) and its flow files, and the specification or code of each consumer that names a flow
- When the check `agent_e2_scope.py` in contract-checks runs
- Then the file parses to the four lists of R-E2-041: `answered_with_flow`, `answered_from_knowledge`, `thin` and `outside_scope`, with the fields that requirement names
- And every flow file of agent-e2 has exactly one entry in `answered_with_flow`
- And every entry names a flow that exists
- And every flow id that PCM, isvara.io or the PCM-Adapter names in its code or specification is an entry of the file
- And the check is run by [contract-checks/run_all.py](../../contract-checks/run_all.py) and prints the counts of entries and flows
- And a change to the scope file follows "Changing a contract" in the [system design](../design/system.md#changing-a-contract): the owner adds the new shape, each consumer moves, then the old shape goes

Milestone: M4.

Test scenarios:
- T-E2-044a (anywhere, automated by `test_agent_e2_scope.py` in contract-checks, to write, as [test_kpi_definitions.py](../../contract-checks/test_kpi_definitions.py) does for C1): the shipped file passes. A fixture flow with no entry fails the check. A fixture entry that names a missing flow fails. A fixture consumer that names a flow with no entry fails. A fixture file with a missing field fails. The test fails if the check accepts any of the four.
- T-E2-044b (anywhere, the same test): two entries for one flow fail the check.
