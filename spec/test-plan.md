# Test plan

How release 1.0 is proven: what is tested, at which level, where each test runs, on which data, when a pull request and a milestone may pass, and how each test traces back to the author's input. Claude writes and runs the tests, and a QA session that did not build the change tests each build before it merges; the author sets the acceptance bar and reviews each milestone. The test scenarios themselves are in the [requirements](requirements), one or more under each requirement. IDs are explained in the [glossary](glossary.md).

## Approach

- Every requirement has at least one test scenario, and every scenario names its requirement ([requirements/README.md](requirements/README.md), section Format).
- A scenario says where it runs, anywhere or in the lab, its data and steps, the expected result, and the test or check that automates it, or why it stays manual.
- A scenario that runs anywhere is preferred. A lab scenario is written only for what a fake cannot prove.
- A test is never weakened, skipped or deleted to pass. A failure is a bug to fix or a question for the author.
- A product with pages has a drawing of what its visitor sees: the site map, the menus, a rough mock of each page and the journeys through them. A journey test walks each journey across pages. isvara's is [visitor-experience.md](https://github.com/e1-rahabok/isvara/blob/main/design/visitor-experience.md) with [journeys.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/journeys.md); PCM's are its demo scripts in [demo/README.md](https://github.com/e1-rahabok/private-cloud-manager/blob/main/demo/README.md), walked by [`demo/rehearse.mjs`](https://github.com/e1-rahabok/private-cloud-manager/blob/main/demo/rehearse.mjs).
- A repository with lab tests has its own test plan: the run order, the oracle that gives each expected value, safety, and what decides a pass. The adapter's is its [Live Validation Test Plan](https://github.com/e1-rahabok/PCM-Adapter/blob/main/tools/validate/validate.md); PCM's is its [test plan](https://github.com/e1-rahabok/private-cloud-manager/blob/main/spec/test-plan.md).
- A lab test that checks a value compares it with an oracle that shares no code with the system under test, such as PCM's reference script reading the Suite API itself.
- On 2026-11-28 the specification held 222 requirements and 339 test scenarios, 42 of them in the lab; `python tools/spec_check.py` prints the current totals.

## Test levels

| Level | Proves | Runs | When |
|---|---|---|---|
| Specification checks | Every requirement traced, tested, sourced; links and diagrams; writing rules | [`tools/`](../tools) | Every pull request |
| Unit tests | One part's logic, against fakes | Each repository's tests | Every pull request of that repository |
| Contract checks | Both sides of a contract agree; each planted break fails | [`contract-checks/`](../contract-checks) | Every pull request of every repository; daily |
| Page tests | A page renders and behaves, with stub services | PCM's Playwright page tests; isvara's build | Every pull request of that repository |
| Journey tests | A visitor's path through several pages leads where it should | isvara's journey tests on the Vercel preview, after release 1.0; PCM's demo rehearsals, synthetic and live | Every pull request of isvara after release 1.0; before every PCM demo |
| Speed budget | A page's Core Web Vitals, first-load script and fonts stay inside the limits | isvara's Lighthouse CI and size check on the Vercel preview (R-PERF-001 to R-PERF-003), from M4 | Every pull request of isvara from M4 |
| Model evaluations | Answers are right, cited and safe | Agent E2's graded answer set (after release 1.0); isvara.io's two batteries | A change that needs one by the table below; the author's go from US$10 |
| Lab tests | The system works on real VCF Operations data; PCM's values equal VCF Operations' | The adapter's `validate.ps1`; PCM's `Test-Live.ps1` ([test plan](https://github.com/e1-rahabok/private-cloud-manager/blob/main/spec/test-plan.md)) | M8, in a session with the author |
| QA | A build does what its requirements ask, where its user meets it | A QA session, from its hand-off and the pull request (section QA of each build) | Every build, before it merges |
| Acceptance | A milestone's outcome holds, as the author confirms it in plain words | The milestone's [review page](review), which carries no test counts | When the milestone's work is done |

- **Test debt:** from M5, [tools/test_debt.py](../tools/test_debt.py), lists every scenario that reads "to write" or "to extend" and fails a milestone from M5 on that goes to review with one (R-WS-020).
- **Specification checks:** [spec_check.py](../tools/spec_check.py) (traceability, DESIGN-8), [milestone_review.py](../tools/milestone_review.py) (each requirement in one milestone), [milestone_gate.py](../tools/milestone_gate.py) (changes stay in the open milestone), [docs.py](../tools/docs.py) (links and diagram text), [style.py](../tools/style.py) (writing rules), [claude_md_copies.py](../tools/claude_md_copies.py) (one CLAUDE.md in every repository).
- **Review page:** [milestone_review.py](../tools/milestone_review.py) writes each milestone's page and fails when a page carries a test count, an ID or a path, or lacks a section; [test_milestone_review.py](../tools/test_milestone_review.py) plants each break (T-WS-015a). The author's first read of each page is the manual test (T-WS-015b).
- **Status check:** [status_check.py](../tools/status_check.py) fails when a done milestone or one in review has an unticked line, when a milestone has no box in the roadmap image, or when the image or its description disagrees with the milestone headings; [test_status_check.py](../tools/test_status_check.py) plants each break (T-WS-016a, T-WS-022b, T-WS-022c).
- **Roadmap ledger:** [`tools/roadmap_ledger.py`](../tools/roadmap_ledger.py) fails a pull request whose description names no roadmap line, and, every day, a pull request merged more than 24 hours ago that is on no line (R-WS-023). Its test plants fixture pull requests merged after the start moment, the merge of the pull request that added the tool, against a roadmap that names none of them, which must fail.
- **Roadmap coverage:** [`tools/roadmap_coverage.py`](../tools/roadmap_coverage.py) fails in CI, through [`tools/spec_check.py`](../tools/spec_check.py), a requirement whose Milestone line says after release 1.0 and that the section After release 1.0 of ROADMAP.md does not name (R-WS-046). Its test plants a requirement the fixture roadmap lacks, which must fail.
- **Branch cleanup:** [branch_cleanup.py](../tools/branch_cleanup.py) is tested against a fake GitHub by [test_branch_cleanup.py](../tools/test_branch_cleanup.py) (T-WS-014a). On every pull request its workflow lists what it would delete, and the first real run in each repository is checked by hand (T-WS-014c).
- **Contract checks:** C1, C3 and C5 run today (C5 needs the gateway key); C2 is added in M8 and C4 in M4 ([system design](design/system.md), section Contracts). Each check has a test that plants a break of each kind it compares (R-WS-001).
- **Model evaluations:** Agent E2's free-text answer set, graded by a strong model as judge (DESIGN-19), about US$2 a run; its runs and the author's check of the grader are after release 1.0 and gate no release 1.0 milestone (the author, 2026-12-03); the grader-run scenarios of requirements of finished milestones (T-E2-002b, T-E2-003b, T-E2-012b, T-E2-013b, T-E2-013d, T-E2-015b, T-E2-021a, T-E2-021b) run with the answer set after release 1.0 and gate no milestone; isvara.io's citation eval and injection battery, against a running server (DESIGN-10); Agent E2's full multiple-choice round never runs (the author, 2026-11-28; DESIGN-31). Each run stops when its spending reaches US$100, and an answer or a grade whose inputs have not changed is reused (CONSTRAINT-1, DESIGN-31). All need the Vercel AI Gateway key (DEPENDENCY-2), which no GitHub workflow holds.

## Tests for each kind of change

A test runs only for a need: a requirement it proves, or a change it verifies (PRINCIPLE-9). A test with no need does not run, however cheap. The first column is the need: what changed. Every change gets the smallest test that verifies it: the row of what it changed. A change that fits two rows takes the larger test. A test that spends money names its need first. Under US$10 it then starts without asking, with its spending limit below US$10, and the report gives what it spent; at US$10 or more it is offered to the author with its need, then its cost and its time, and starts only on the author's go (CONSTRAINT-1, DESIGN-31). A change to what the model reads gets its free checks, then a run of the answer set; when the change has a setting that switches it off, the set runs with it off and on, and the two results are compared. M8 runs the set once more on the shipped configuration (DESIGN-19). No row runs a test because a milestone closes.

| What changed | Tests | Cost | Starts |
|---|---|---|---|
| Documents, the specification, the checks, the test runner | Specification checks, unit tests of the changed tools | None | Every pull request |
| Code around the model: Agent E2's service, PCM's and isvara.io's pages | Unit tests, contract checks, page tests; journey tests after release 1.0 | None | Every pull request |
| Your own vCenter application, from M9 | Page tests on the built folder (R-VCENTER-001 to R-VCENTER-014); the author's look | None; no model call | Every pull request; the author's look before the live merge |
| What Agent E2's model reads: knowledge files, prompts, the agent's steps, search | Knowledge rules and retrieval checks (free); then the answer set | About US$2 a run | Free checks with the change; then the answer set, under US$10 without asking |
| Agent E2's model or its settings | The answer set | About US$2 a run | With the change, under US$10 without asking |
| A bad answer the author reports | The screen answer check, before and after the fix | Under US$1 | The author's report (agent-e2's [CLAUDE-PROJECT.md](https://github.com/e1-rahabok/agent-e2/blob/main/CLAUDE-PROJECT.md), section Working with the author) |
| isvara.io's prompt or its guard against hidden instructions, from M5 | The citation eval and the injection battery, 40 questions | Up to about US$4 a run | With the change, under US$10 without asking |
| Anything | Agent E2's full benchmark round | Never run | Refused by the runner (the author, 2026-11-28) |

## QA of each build

QA (quality assurance) is Claude's third role, in a session of its own (DESIGN-36 in the [system design](design/system.md); R-WS-018 in [workspace.md](requirements/workspace.md)). The implementer's own tests show that the build agrees with its builder. QA shows that it agrees with the requirements, and that it works where its user meets it.

- **Start:** the implementer has listed each test scenario with its result and its proof in the pull request, left the pull request unmerged and asked for QA. QA gets the architect's hand-off: the requirement IDs, their test scenarios, the specification commit on main and what the author will open. It reads the pull request, and nothing else from the implementer.
- **No change by QA:** QA changes no code, no test and no specification file. It reports.
- **Rows:** one for each test scenario of the hand-off's requirements, then one for each check of its own:

| QA's own check | What QA does |
|---|---|
| The result where its user meets it | Opens what the author or a visitor will open, the way they will |
| The reason of each requirement | Reads its `Why:` line; judges whether the build serves it |
| The fact the change replaces | Searches every repository for the old fact, in any wording |
| The scope of the change | Reads the whole change: nothing outside the hand-off, no test weakened, no credential |
| The implementer's claims | Checks each claim of the report against the branch |
| The platform's memory | Counts its files; quotes each line that states a rule (R-WS-019) |

- **Proof:** each row gives what was done, the result (pass, fail or not run) and its proof, by the kind of scenario:

| Scenario | What QA does | Proof in the row |
|---|---|---|
| Automated, anywhere | Runs the named test or check itself, on the pull request's branch | The command and its last lines |
| A page | Opens it in a real browser at the pull request's preview address | The address and a screenshot |
| A document or a drawing | Opens it on GitHub, at the branch | The address and what it showed |
| A public address | Requests it with no sign-in | The address, the status and the first lines of the answer |
| A fresh reader | Starts a reader with only what the scenario names; compares its answers with the truth | The reader's answers |
| The lab | Not run before M8, and listed for M8's lab session | The rule: section Environments |
| A paid step | Under US$10: runs it with its limit. From US$10: not run until the author's go | What it spent, or the rule: section Tests for each kind of change |

- **The memory row:** it goes to the architect and leaves the verdict as it is.
- **Verdict:** pass, or back to the implementer. A remark is a failed row, or it is left out. A failed row, a row not run without a rule of this plan, or a claim without proof sends the work back; the implementer fixes it and asks QA again, and QA runs the failed rows and its own checks again.
- **A fault of the specification:** a row that shows a requirement wrong, silent or untestable goes to the architect, who changes the specification before the build goes on ([method/replies-and-questions.md](../method/replies-and-questions.md), section Stop and ask).
- **Report:** a comment on the pull request, and the verdict to the architect and the implementer. On a pass the implementer merges. When the result has an address that people open, QA opens it again after the merge and adds that row.
- **After a pass:** the architect checks that every test scenario of the hand-off has a row with its proof (T-WS-018b), reads the result on main, ticks the roadmap line with a link to the report, and tells the author what QA saw.
- **A defect the author finds after a pass:** the architect first adds or corrects the test scenario that should have caught it, then hands off the fix.
- **Size:** QA runs once for each build hand-off, and its rows follow the hand-off: a small build has few. A change to the specification alone has no build and no QA; a Dependabot update has its checks (DESIGN-25).
- **Work merged before QA existed:** the builds of the open milestone are tested the same way on main, and where their users meet them, before the milestone goes to the author for review.

## Environments

- **Anywhere:** a cloud session or GitHub Actions, with the repositories cloned side by side. Every unit test, contract check, page test and specification check runs here.
- **With the gateway key:** the same, plus the Vercel AI Gateway key in the environment. Model evaluations run here, when a change needs one by the table above: under US$10 without asking, from US$10 on the author's go.
- **The lab:** the author's laptop over the VPN, with PowerShell 7 and the adapter's build, install, restart and validation tools (CONSTRAINT-6). Only M8 runs here.
- **The public PCM demo:** needs no lab. Its scenarios (T-PUBLIC-001a to T-PUBLIC-003b) run anywhere, against a fake Agent E2 and with no gateway key; none spends money (DESIGN-32).
- **Lab tests before M8:** a cloud session runs every test that works with fakes, reports each check that needs the lab as not run, lists it in its pull request for M8's lab session, and goes on. M8's lab session runs every listed check. [milestone_review.py](../tools/milestone_review.py) fails when a lab scenario sits outside a milestone that runs in the lab.

## Test data

| Data | Used by | Kept in |
|---|---|---|
| Fakes of the Suite API and of Agent E2 | Unit and page tests | Each repository's tests |
| ACME, PCM's synthetic bank | PCM's demos 1 to 6 and page tests | PCM's generator |
| Agent E2 in mock mode, no model | Contract check C3 | agent-e2's answer service |
| Planted breaks | Each check's own test: contracts, names, lab addresses, secrets, workflows | `test_<check>.py` beside its check, in [`contract-checks/`](../contract-checks) or [`tools/`](../tools) |
| Free-text answer set, about 15 questions | Agent E2's graded evaluation | agent-e2's benchmark |
| 20 reader questions and an attack battery | isvara.io's two batteries | isvara's evals |
| The lab's VCF Operations and vCenter | Lab tests, read-only | The author's lab |

- No test reads customer data. Lab facts may go to the cloud model (SCOPE-5).
- A test that needs a credential reads it from the files of DESIGN-9 and never prints it.

## Entry and exit criteria

- **A pull request may merge** when every check its repository runs has reported and passed, and its text lists any lab check it could not run. A pull request that holds a build also needs QA's pass (section QA of each build). Claude merges its own pull requests, and Dependabot's (DESIGN-25), once these hold.
- **A build milestone may start** when the milestone before it is reviewed and done, and the repositories it changes run their own tests in CI (section Own tests in CI).
- **A roadmap line is ticked** when QA has passed its build and the line links the report, or when the line is a change of the specification alone and says so (R-WS-018).
- **A milestone is done** when every test scenario of its requirements has passed in a QA report, every listed lab check has run (M8), its review page is current, and the author has reviewed it (DEPENDENCY-1).
- **Release 1.0 is done** when the author has reviewed M8 and the measures of GOAL-4 hold.

## Traceability

The chain from the author's input to the code, and the tool that checks each link (DESIGN-8):

| Link | Written in | Checked by |
|---|---|---|
| Answer to brief item | The brief item's Source | spec_check: every ID it names exists |
| Brief item to requirement | The requirement's Why and Source lines | spec_check: Why present; Source names an existing ID |
| Requirement to design choice | The design choice's Serves line | spec_check: every ID it names exists |
| Requirement to test scenario | Scenario ID `T-<area>-<nnn><letter>` | spec_check: one scenario at least, none orphaned |
| Requirement to milestone | ROADMAP.md, or the requirement's Milestone line | milestone_review: exactly one milestone |
| Scenario to automated test | "automated by" in the scenario | Not checked yet (Known gaps) |
| Contract to its check | The contracts table of the system design | spec_check: the check exists and runs |

## Own tests in CI

Each repository runs its own tests on every pull request and every push to main, beside the cross-repo checks:

| Repository | Workflow | Runs |
|---|---|---|
| agent-e2 | [tests.yml](https://github.com/e1-rahabok/agent-e2/blob/main/.github/workflows/tests.yml) | The rules check, the harness and runner unit tests, the project tools' tests |
| PCM-Adapter | [ci.yml](https://github.com/e1-rahabok/PCM-Adapter/blob/main/.github/workflows/ci.yml) | Unit tests, lint, security scan, dependency audit |
| private-cloud-manager | [tests.yml](https://github.com/e1-rahabok/private-cloud-manager/blob/main/.github/workflows/tests.yml) | Every unit test, then every page test, one after the other |
| isvara | [`.github/workflows/checks.yml`](../.github/workflows/checks.yml), in isvara's own repository | Lint, type check, the RVTools test, the link gate, the build |

- Why: on 2026-11-28 PCM's L2 page test LPG-20 failed on main and nobody saw it, because only sessions ran it (RISK-7 in the [brief](brief.md)).
- A test that needs the lab or the gateway key stays out of CI (section Environments).

## Known gaps

- **Scenario to automated test:** a scenario names its test in prose ("automated by ..."), and no check confirms that the test exists. Every repository runs its own tests in CI since 2026-11-28 (section Own tests in CI), so the next step is that spec_check reads the named path of each scenario in a done milestone and fails when it does not exist.
- **isvara in the workspace's CI:** the workspace's CI does not check out isvara; isvara runs the cross-repo checks in its own CI with the four public repositories checked out (R-WS-002).
- **Contracts without a check:** C2 and C4, planned in M8 and M4.

## Commands per repository

| Repository | Runs anywhere | Needs the lab or a key |
|---|---|---|
| agent-e2 | `python3 project/tools/rules_check.py`; unit tests of the harness and the benchmark runner | The benchmark needs the gateway key |
| PCM-Adapter | `python -m pytest tests`, from `Management Pack` | `pwsh tools/build/build.ps1`, `install.ps1`, `restart.ps1`, `validate.ps1` (the lab) |
| private-cloud-manager | Unit and page tests per workspace ([pcm/README.md](https://github.com/e1-rahabok/private-cloud-manager/blob/main/pcm/README.md)); `node demo/rehearse.mjs` | Install on the lab VM ([deploy/README.md](https://github.com/e1-rahabok/private-cloud-manager/blob/main/deploy/README.md)); `pwsh tools/lab/Test-Live.ps1`, to write ([test plan](https://github.com/e1-rahabok/private-cloud-manager/blob/main/spec/test-plan.md)) |
| isvara | `npm run lint`, `typecheck`, `build`, `test:rvtools`; from M4: Lighthouse; after release 1.0: journey tests | `npm run eval` and `eval:injection` need a server and the key |
| All four together | `uv run contract-checks/run_all.py` (this repository) | |
