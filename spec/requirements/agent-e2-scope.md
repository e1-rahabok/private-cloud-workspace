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
- And every flow id that PCM or the PCM-Adapter names in its code or specification is an entry of the newest file, and every flow id that isvara.io names is an entry of the file at the commit of isvara's export pin (R-E2-098)
- And the check is run by [contract-checks/run_all.py](../../contract-checks/run_all.py) and prints the counts of entries and flows
- And a change to the scope file follows "Changing a contract" in the [system design](../design/system.md#changing-a-contract): the owner adds the new shape, each consumer moves, then the old shape goes

Milestone: M4.

Test scenarios:
- T-E2-044a (anywhere, automated by `test_agent_e2_scope.py` in contract-checks, to write, as [test_kpi_definitions.py](../../contract-checks/test_kpi_definitions.py) does for C1): the shipped file passes. A fixture flow with no entry fails the check. A fixture entry that names a missing flow fails. A fixture consumer that names a flow with no entry fails. A fixture file with a missing field fails. The test fails if the check accepts any of the four.
- T-E2-044b (anywhere, the same test): two entries for one flow fail the check.

### R-E2-046 Each caller documents how it calls Agent E2

Why: a caller takes Agent E2 as it is, through its service and its export. Its own use, the screens, the flows it passes and what it reads from the export, belongs in its own repository, next to the code that does it. Agent E2's repository documents Agent E2 itself. A caller's file that restates the service drifts from it, so the file links the contracts instead.

Source: DESIGN-38; the author, 2026-12-20: "PCM and Isvara do no 1. It consumes Agent E2 as a whole. 1. in PCM. This should be documented in PCM. 2. in Isvara. This should be documented in Isvara." ([record](../author-input/2026-12-19-embeddable-agent-e2.md#calling-agent-e2-and-copying-agent-e2))

- Given PCM ([private-cloud-manager](https://github.com/e1-rahabok/private-cloud-manager)) and isvara.io ([isvara](https://github.com/e1-rahabok/isvara)), the two callers of Agent E2
- When each documents its use
- Then PCM holds [`pcm/core/design-notes/calling-agent-e2.md`](https://github.com/e1-rahabok/private-cloud-manager/blob/main/pcm/core/design-notes/calling-agent-e2.md): the two processes and the calls between them, moved from agent-e2's ARCHITECTURE.md, section "Agent E2 in PCM", with its drawing, which has one source and lives in PCM; the suggested questions and the flow PCM passes with a question
- And isvara holds [`architecture/calling-agent-e2.md`](https://github.com/e1-rahabok/isvara/blob/main/architecture/calling-agent-e2.md): the Ask screen's calls, and what isvara.io reads from the export: the notes of the Book, the glossary, search and every number. It says that the export brings the notes unchanged at a pinned commit, that Agent E2's copy is for an expert's review and isvara.io's for learning, and that isvara.io edits no note
- And each file links the Agent E2 service contract ([agent-e2-api.md](agent-e2-api.md)) and the scope file, and restates neither
- And agent-e2's ARCHITECTURE.md keeps a one-line pointer to each file where the moved text was
- And the check `agent_e2_scope.py` in contract-checks fails when either file is missing or lacks a link to agent-e2-api.md or to `scope.yaml`

Milestone: M4.

Test scenarios:
- T-E2-046a (anywhere, automated by `test_agent_e2_scope.py` in contract-checks): the two shipped files pass. A fixture caller file with no link to agent-e2-api.md fails, and a missing file fails. The test fails if the check accepts either.

### R-E2-098 The check reads isvara's flow names at isvara's pinned commit

Why: isvara.io takes Agent E2 as a snapshot, an export at one commit named in its `book/export-pin.json`, and moves to a newer commit in one update after the author says that Agent E2 is done. The snapshot's search terms and dashboard files name the flows the snapshot holds. Compared with the newest scope file, they fail as soon as Agent E2 renames or removes a flow, so isvara's own check on `main` went red on 2026-12-27 for two flows that Agent E2 changed in two pull requests, and no change in isvara can clear it without leaving the snapshot.

Source: the author, 2026-12-24: "So we update isvara.io in a single shot" ([record](../author-input/2026-12-24-level-1-boxes-open-level-2.md#isvaraio-is-updated-later-once)); DESIGN-37 (the export at a pinned commit); "Changing a contract" in the [system design](../design/system.md#changing-a-contract) (the consumer moves, then the old shape goes).

- Given isvara's `book/export-pin.json`, which names an agent-e2 commit, and a clone of agent-e2 that holds that commit
- When the check `agent_e2_scope.py` reads the flow names in isvara's files
- Then it compares them with the scope file and the flow files of agent-e2 at the pinned commit, where the pinned export is the source of those names
- And it compares the names in every other repository with the newest scope file, as before
- And the check prints the pinned commit it used for isvara, and the number of flows isvara names that the newest scope file no longer lists, as information that the next pin update has to clear
- And when the pin names a commit the clone does not hold, the check fails with that message, and never falls back to the newest scope file
- And both ways of getting agent-e2 hold that commit: the workflow [cross-repo.yml](../../.github/workflows/cross-repo.yml) fetches it after the shallow checkout, and `run_all.py` fetches it when it clones; the workflow change merges in its own pull request before the check change, so the check never runs on a clone that lacks the commit
- And after the one update, when the pin names the newest commit, the two comparisons are the same

Milestone: M4.

Test scenarios:
- T-E2-098a (anywhere, automated by `test_agent_e2_scope.py` in contract-checks, to write): a fixture isvara file names a flow that the pinned scope file lists and the newest one does not, and the check passes and prints the count. The test fails if the check fails it.
- T-E2-098b (anywhere, the same test): a fixture isvara file names a flow that neither the pinned nor the newest scope file lists, and the check fails.
- T-E2-098c (anywhere, the same test): a pin that names a commit the clone lacks fails the check, and a fixture file in private-cloud-manager that names a flow only the pinned file lists still fails.
- T-E2-098d (anywhere, run on GitHub after the build merges): isvara's `cross-repo / checks` run on `main` is green with the pin unchanged, and the run's log shows the pinned commit and the count of names the next update has to clear. The scenario fails if the run is red or the log lacks either.
