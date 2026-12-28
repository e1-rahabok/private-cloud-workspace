# Requirements: the workspace

What keeps the repositories one integrated set: the contract checks, the specification's own checks, and the documentation rules. All belong to milestone M2, except R-WS-008 (the gateway check), in M3. Question IDs (Q-) point at the author's answers in the [interview, round 1](../author-input/interview-round-1.md); other IDs are explained in the [glossary](../glossary.md).

### R-WS-001 Every contract has an automated check

Why: a contract no code checks breaks without notice, and the author expects every contract checked.

Source: Q-WS-I1 ("I expect you to check all the contracts"); DESIGN-5.

- Given a contract listed in [contracts](../design/system.md#contracts)
- When the checks run
- Then the contract has a check that fails when its two sides disagree
- And each check has been shown to fail on a planted break

Test scenarios:
- T-WS-001a (anywhere, automated by tools/spec_check.py, to extend): every row of the contracts table names an existing check file, or is marked planned with a milestone.
- T-WS-001b (anywhere, automated once per check): plant a break of each kind the check compares, run the check, and keep the plant as a test in `contract-checks/test_<check>.py`, which CI runs.

### R-WS-002 The checks run where a break would happen

Why: a break costs least when it fails the pull request that causes it, before merge.

Source: DESIGN-5; Q-WS-I1.

- Given a pull request in this repository or in any child repository
- When it is opened or updated
- Then the cross-repo checks run on it with the pull request's branch in place of that repository's main
- And they also run daily on main, and on demand
- And isvara runs them in its own CI with the four other repositories checked out; the workspace's CI does not check out isvara

Test scenarios:
- T-WS-002a (anywhere, automated by GitHub Actions): a pull request in each child repository, isvara included, shows the cross-repo checks as a status; each child calls [.github/workflows/cross-repo.yml](../../.github/workflows/cross-repo.yml).
- T-WS-002b (anywhere, manual once per repository): open a pull request in agent-e2 that changes one catalog limit; expect the KPI definitions check to fail on that pull request, before merge; done 2026-11-27 in [agent-e2#489](https://github.com/e1-rahabok/agent-e2/pull/489), closed unmerged.

### R-WS-003 Every requirement is tested, and every test has a requirement

Why: a requirement without a test, or a test without a requirement, hides what the product does.

Source: DESIGN-8; Q-WS-I1.

- Given the requirement files of every repository, in the folders [tools/requirement_files.py](../../tools/requirement_files.py) names (DESIGN-4)
- When the specification check runs
- Then every requirement has a unique ID, a Why line, a Source line that names an existing question, brief item or design choice, and at least one test scenario
- And every test scenario belongs to an existing requirement and says where it runs (anywhere or lab)

Test scenarios:
- T-WS-003a (anywhere, automated by tools/spec_check.py): a requirement without a Why line in this repository, a requirement without a scenario, a scenario without a requirement, a duplicate ID or a Source that names no existing ID fails the check.

### R-WS-004 Documents work for people and for machines

Why: people read these files on GitHub and machines read the same files; an unlinked path or a picture without text serves only one of them.

Source: the author's message of 2026-11-25 on links and diagrams; Q-WS-46.

- Given any Markdown file in this repository
- When the documentation check runs
- Then every file reference is a clickable link
- And every diagram is an SVG drawn by a script, with its text generated underneath
- And every arrow in a diagram starts and ends on a box
- And every relative link resolves

Test scenarios:
- T-WS-004a (anywhere, automated by tools/docs.py --check and tools/diagrams.py in CI): an unlinked path, a stale diagram text or a broken link fails.
- T-WS-004b (anywhere, manual, done 2026-11-26): move one arrow's end off its box; expect tools/docs.py --check to fail and name the diagram.

### R-WS-005 No bare short names

Why: a short name without its meaning makes the reader stop and search.

Source: Q-WS-46.

- Given a document in this repository
- When it uses an ID such as C3, DESIGN-5 or Q-WS-27
- Then on its first use in that document it gives the meaning, or links to the [glossary](../glossary.md)

Test scenarios:
- T-WS-005a (anywhere, manual by a fresh reviewer for each pull request): read the changed files and list every ID used without its meaning. A check is not planned: the rule needs judgement about what a reader already knows.

### R-WS-006 One set of writing rules, checked in every repository

Why: two copies of the rules drift apart, and a rule no code checks is forgotten.

Source: DESIGN-7.

- Given the general writing rules (plain sentences, the flagged phrases, noun-phrase headings, short table cells) and the list of flagged phrases
- When any repository's documents for people are checked
- Then the rules and the list exist once, in this workspace
- And agent-e2's writing rules keep only what is particular to knowledge files, and link to the general ones
- And each repository runs [tools/style.py](../../tools/style.py) on its pull requests
- And each problem the first run finds is fixed in M2, or listed in that repository's baseline, which may only shrink, with one question per repository that names its list, in that repository's question file; a repository without one starts it, with IDs of the form Q-ADP-n, Q-PCM-n or Q-ISVARA-n, as CLAUDE.md requires for a baseline

Test scenarios:
- T-WS-006a (anywhere, automated by tools/style.py in each repository's CI): a pull request that adds a flagged phrase or a sentence heading to a document for people fails; one that fixes a known problem passes and lowers the baseline.
- T-WS-006b (anywhere, automated by a check to write in agent-e2's lint): agent-e2's list of flagged phrases is read from this workspace; a copy of the list in agent-e2 fails.

### R-WS-007 Folder and file names carry no version, milestone or status word

Why: a version or status word in a name stops being true and misleads the next reader.

Source: DESIGN-6; CONSTRAINT-2 (the shipped content keeps its names).

- Given the tracked folders and files of agent-e2, PCM-Adapter, private-cloud-manager, isvara and this workspace, outside archives and dated records
- And outside names that are titles written for readers or for the model, which describe their content and keep it true: agent-e2's [`ai-knowledge/`](https://github.com/e1-rahabok/agent-e2/tree/main/ai-knowledge) and [`benchmark/questions/`](https://github.com/e1-rahabok/agent-e2/tree/main/benchmark/questions), the adapter's shipped `Management Pack/content/` (CONSTRAINT-2), and isvara's route folder `whats-new`, which is the public address `/whats-new` (R-SITE-003) and keeps its name, and the review pages `spec/review/M<n>.md`, each named for the milestone it reviews
- When the name check runs
- Then no folder or file name contains, as a whole word between separators, a version (v2, v5), a milestone (m5) or a status word (proto, new, old, final, copy); `thresholds-performance.yaml` does not match "old"
- And each problem the first run finds is renamed in M2, or listed in a baseline that may only shrink, with one question per repository that names its list, in that repository's question file; a repository without one starts it, with IDs of the form Q-ADP-n, Q-PCM-n or Q-ISVARA-n

Test scenarios:
- T-WS-007a (anywhere, automated by [tools/file_names.py](../../tools/file_names.py), run by run_all.py and in each repository's CI; planted breaks in [tools/test_file_names.py](../../tools/test_file_names.py)): a pull request that adds `report_v2.md` or `story_m5.py` fails; one that adds `ai-knowledge/…/why-a-new-framework.md` or [`spec/review/M9.md`](../review/M9.md) passes; one that renames a known problem passes and lowers the baseline.
- T-WS-007b (anywhere, manual by a fresh session, once per repository): the session is told it knows the field but not the repository's framework, as the author reads it (DESIGN-6). Given only the repository's folder tree, it writes what it expects in each top-level folder and in each folder one level down, then opens them. Each wrong guess becomes a rename in the same milestone, or a row in the README's folder map where a framework fixes the name.

### R-REPO-006 No repository uses an old repository name

Milestone: M2.

Why: an old name sends a reader or a link to a repository that no longer exists. The author's books are the exception: the author's text is not edited (CONSTRAINT-11), the books link to the adapter's old address, and the lab address check already leaves the books out for the same reason.

Source: Q-WS-3 (round 1: rename references, archives left as they are); CONSTRAINT-2; CONSTRAINT-3; CONSTRAINT-11.

- Given the repositories agent-e2, PCM-Adapter, private-cloud-manager, isvara and this workspace
- When their files outside archives and dated records are searched, outside the files that name the old names to forbid them (requirement files and the author's recorded input), and outside the author's books as isvara.io serves them (isvara's [`build/website/book/books/`](https://github.com/e1-rahabok/isvara/tree/main/build/website/book/books))
- Then none contains "VCF-vCommunity-Adapter" or "private-cloud-management"
- And the exemption covers only isvara's [`build/website/book/books/`](https://github.com/e1-rahabok/isvara/tree/main/build/website/book/books) and only this requirement: the same text in any other path, or in any other repository, still fails, and the books stay subject to R-REPO-007 and R-REPO-008

Test scenarios:
- T-REPO-006a (anywhere, automated by [tools/forbidden_names.py](../../tools/forbidden_names.py), run by run_all.py; planted breaks in [tools/test_forbidden_names.py](../../tools/test_forbidden_names.py)): search the clones for the two old names outside archives, dated records and the files that forbid them; expect no match.
- T-REPO-006b (anywhere, automated by the same check; planted breaks in [tools/test_forbidden_names.py](../../tools/test_forbidden_names.py)): the old name in a file of [`build/website/book/books/`](https://github.com/e1-rahabok/isvara/tree/main/build/website/book/books) in isvara passes; the same line in another path of isvara, such as [`build/website/app/`](https://github.com/e1-rahabok/isvara/tree/main/build/website/app) or [`build/website/book/chapter-index.json`](https://github.com/e1-rahabok/isvara/blob/main/build/website/book/chapter-index.json), or in [`build/website/book/books/`](https://github.com/e1-rahabok/isvara/tree/main/build/website/book/books) of another repository, fails; an old PCM path in [`build/website/book/books/`](https://github.com/e1-rahabok/isvara/tree/main/build/website/book/books) still fails R-REPO-007.


### R-WS-010 No repository holds a lab address, host name or credential

Why: four of the five repositories are public, and the lab's addresses and its VM's host name were written in the system design, the glossary, PCM's lab tools and the adapter's tools. A rule in the adapter's contribution guide forbade it for code only, and no check enforced it.

Source: the author, 2026-11-28 ([round 6](../author-input/interview-round-6.md#lab-addresses-in-github)); DESIGN-9.

- Given the tracked text files of the five repositories, outside the author's books as isvara.io serves them
- When they are searched
- Then none holds an IPv4 address in a private range outside the example network 10.20.0.0/16
- And none holds a name listed in `LAB_PRIVATE_NAMES`, when that variable is set from `$HOME\.secrets\lab.json`
- And a lab tool reads every address and host name from `$HOME\.secrets\lab.json` on the laptop, or `/etc/pcm/pcm.env` on the lab VM
- And the check's report names the file and line, never the value

Test scenarios:
- T-WS-010a (anywhere, automated by [tools/lab_addresses.py](../../tools/lab_addresses.py), run by run_all.py on every pull request of every repository; planted breaks in [tools/test_lab_addresses.py](../../tools/test_lab_addresses.py)): an address in each private range, and one inside a file name, fails; an example-network address, a version number, a documentation or public address and the books pass; a listed name fails; the report holds no address.

### R-WS-011 No repository holds a token, key or password

Why: a secret pushed to any of the five repositories is copied to every clone at once, and isvara holds the most secrets.

Source: DESIGN-26.

- Given the tracked text files of the five repositories
- When they are searched
- Then none holds a GitHub, OpenAI, Anthropic, AWS, Slack or Vercel token, a private key, or a password, token or key written as a quoted value
- And a value that is clearly an example (a placeholder, `...`, or the documented sample password of a vendor's example file) passes
- And the check's report names the file and line, never the value

Test scenarios:
- T-WS-011a (anywhere, automated by [tools/secret_values.py](../../tools/secret_values.py), run by run_all.py on every pull request of every repository; planted breaks in [tools/test_secret_values.py](../../tools/test_secret_values.py)): a planted token of each kind, a private key and a quoted password fail; a placeholder and an environment-variable reference pass; the report holds no value.

### R-WS-012 Every repository keeps its dependencies and workflows safe

Why: isvara.io ran a Next.js release with a critical advisory and no alert reported it, and one workflow ran with the default token rights. A workflow that held the gateway key would spend the author's money on every pull request.

Source: DESIGN-25, DESIGN-26; DESIGN-31 (no GitHub workflow holds the gateway key).

- Given the five repositories
- When their workflows and dependency files are read
- Then every workflow declares `permissions` at its top level
- And every action outside `actions/` and the workspace's own workflows is pinned to a full commit hash
- And every repository has a [`.github/dependabot.yml`](../../.github/dependabot.yml) that covers GitHub Actions and each package system it holds (npm with a [`package-lock.json`](https://github.com/e1-rahabok/isvara/blob/main/package-lock.json), pip with a `requirements.txt`)
- And each [`.github/dependabot.yml`](../../.github/dependabot.yml) runs weekly, groups minor and patch updates of each package system into one pull request, ignores `version-update:semver-major` for npm and pip, allows major versions of GitHub Actions, and leaves security updates ungrouped and not ignored
- And isvara.io's CI fails when `npm audit --omit=dev --audit-level=high` finds an advisory
- And no workflow names the Vercel AI Gateway key, `AI_GATEWAY_API_KEY` or `VERCEL_OIDC_TOKEN`

Test scenarios:
- T-WS-012a (anywhere, automated by [tools/workflows.py](../../tools/workflows.py), run by run_all.py; planted breaks in [tools/test_workflows.py](../../tools/test_workflows.py)): a workflow with no permissions, a third-party action on a tag, and a repository with a lockfile but no npm entry in `dependabot.yml` each fail; GitHub's own actions on a major tag pass.
- T-WS-012b (anywhere, automated by the npm audit step of [cross-repo.yml](../../.github/workflows/cross-repo.yml)): on a repository with a [`package-lock.json`](https://github.com/e1-rahabok/isvara/blob/main/package-lock.json), a high advisory in a production dependency fails the run.
- T-WS-012c (anywhere, automated by [tools/workflows.py](../../tools/workflows.py); planted break in [tools/test_workflows.py](../../tools/test_workflows.py)): a workflow step whose environment names `AI_GATEWAY_API_KEY` fails; the same name in a comment passes.

### R-WS-013 Each milestone review rereads the security baseline

Why: a check finds only what it was written for; the baseline names the threats no check covers yet (DESIGN-24).

Source: DESIGN-24.

- Given a milestone's review
- When Claude prepares the review page
- Then each row of the system design's section Security baseline is read against the repositories, and every gap is either fixed or written into the specification with its reason

Test scenarios:
- T-WS-013a (anywhere, manual, at each milestone review): the review page lists the baseline rows read and the gaps found; expect each gap to name the requirement or design choice that now covers it. A check is not planned: it needs judgement about what a row asks.

### R-WS-014 No branch that main holds stays on GitHub

Why: a cloud session cannot delete a branch (CONSTRAINT-9), and the author reads only `main` and has no time to review a list of leftover branches (CONSTRAINT-8).

Source: DESIGN-28; the author's corrections of 2026-11-28 ([round 6](../author-input/interview-round-6.md), section Branches); changed by R-WS-043.

- Given a branch other than `main` in any of the five repositories
- When the branch cleanup runs, every day, on every push to `main` and on demand
- Then the branch is deleted when it is not ahead of `main`
- And it is kept, with its reason, when it is protected, on the repository's keep list, the head of an open pull request, ahead of `main` with no closed pull request that holds its commits (R-WS-043), or without history in common with `main`
- And the run lists each deleted branch with its last commit, and each kept branch ahead of `main` with its number of commits ahead
- And on a pull request the run deletes nothing and lists what it would delete
- And a deletion GitHub refuses fails the run
- And every repository has a workflow that calls the branch cleanup, and only the job that deletes has write rights

Test scenarios:
- T-WS-014a (anywhere, automated by [tools/test_branch_cleanup.py](../../tools/test_branch_cleanup.py), against a fake GitHub): a branch of each kind to keep is kept with its reason; a branch not ahead of `main` is deleted and listed with its commit; a dry run deletes nothing; a refused deletion fails the run.
- T-WS-014b (anywhere, automated by [tools/workflows.py](../../tools/workflows.py), run by run_all.py; planted break in [tools/test_workflows.py](../../tools/test_workflows.py)): a repository with no workflow that calls the branch cleanup fails.
- T-WS-014c (anywhere, manual, once after the first run in each repository): list its branches; expect none that is not ahead of `main` apart from the kinds kept, and the run's list to name each deleted branch with its last commit.

### R-WS-009 Project documents agree with the specification

Why: the READMEs and the project rules files were written before the specification and were never read against it, so a fact in them can contradict it, or state what the specification never decided, and a reader or a session acts on it. isvara's README said the books come from Box; the books come from the author's laptop (DEPENDENCY-10).

Source: the author, 2026-11-28 ([round 6](../author-input/interview-round-6.md), "Corrections"); DESIGN-8.

- Given the README.md and CLAUDE-PROJECT.md of each of the five repositories
- When a reviewer reads each statement of fact about the product: where data comes from, who provides it, what runs where, and what a part does
- Then each one agrees with the brief, the system design, a requirement or the code
- And a fact the specification does not hold is added to it first, then the document is changed to match

Test scenarios:
- T-WS-009a (anywhere, manual by a fresh reviewer, once in M2 and for each pull request that changes one of these files): read the files against the specification and list every statement that disagrees with it or that it does not hold; expect an empty list after the fixes. A check is not planned: it needs judgement about what is a fact.

### R-WS-008 The model gateway answers the model Agent E2 is set to

Why: Agent E2 fails in the demo when the model it is set to no longer answers at the gateway.

Source: DESIGN-5 (every contract has a check); GOAL-4 (every contract is checked automatically); C5, the model gateway, in [contracts](../design/system.md#contracts).

Milestone: M3.

- Given the Vercel AI Gateway key in the environment
- When [`contract-checks/model_gateway.py`](../../contract-checks/model_gateway.py) runs
- Then it sends one short question to the model named in agent-e2's `service_config.yaml` and expects an answer with text
- And without the key it reports "not run", never "passed"

Test scenarios:
- T-WS-008a (anywhere with the gateway key, automated by [`contract-checks/model_gateway.py`](../../contract-checks/model_gateway.py), to write, run by [`contract-checks/run_all.py`](../../contract-checks/run_all.py)): the configured model answers; a model ID that does not exist fails and names the ID.
### R-WS-015 A milestone's review page is written for the author

Why: the author reviews each milestone from its page and could not review the first one: each requirement was one short line with its ID and a count of its tests, with no context, written for the agent. The author is the expert in private cloud operations and is not a software developer (the brief, section Users), and testing is the agent's work.

Source: DEPENDENCY-1; DESIGN-30; the author, 2026-11-28 ([round 6](../author-input/interview-round-6.md), section The milestone review page).

- Given a milestone that has requirements
- When its review page is written
- Then it has these sections, in this order, each headed by a noun phrase: Purpose and reason; Changes for users and for you; Input needed from you; Facts you confirm; Work I built and own; Scope left out on purpose; Risks; Testing
- And the facts the author confirms list each requirement whose source is the author's answer or words, with its reason and the author's own words where the specification records them, and the goals, scope, constraints and assumptions the milestone rests on, each with its reason
- And the work Claude built and owns lists each requirement that rests only on a design choice, with its reason, for information: it asks the author for nothing
- And the risks list each risk the milestone touches, with its effect and what reduces it
- And the page asks the author only for input and for the review, never for an approval: its status says "Ready for your review" once the work is done, and "Reviewed by you and marked done" after the review
- And testing is one statement: Claude ran every test of the milestone and all pass; or the milestone's work is not finished, which includes a milestone with no work listed; or nothing is built yet because the milestone has not opened; it has no count and names no tool
- And the page has no requirement, test, design choice, question or decision ID, and no file name or path
- And the page is rebuilt from the roadmap, the requirements and the brief, and the check fails when a page differs from what they say, or when the open milestone lacks a section

Test scenarios:
- T-WS-015a (anywhere, automated by [tools/test_milestone_review.py](../../tools/test_milestone_review.py)): a requirement whose source names an answer of the author lands under what the author confirms, and one that names only a design choice under what Claude built; the page shows each brief item a requirement cites; a test count, an ID, a file name or a missing section makes the check fail; a milestone with unticked work, or with no work listed, says so in its testing line, and a milestone that has not opened says it has not started; a file name in a copied line is turned into words; a page whose status or request for input says approval fails the check.
- T-WS-015b (anywhere, manual, at the author's first review of each milestone): the author reads the page and says what is unclear; each unclear word or missing fact goes to the roadmap, the requirement or the brief it comes from, and the page is rebuilt.

## Questions for round two

- None.

### R-WS-016 One document holds each milestone's status, and everything else is drawn from it

Why: the roadmap marked M3 done while the roadmap image still showed M3 as not started and M2 as in progress, and M3's seven work lines stayed unticked. The roadmap gave two answers to one question. The image, its text and the unticked lines were written by hand at other times than the heading, and no check compared them (DEPENDENCY-1, the author reviews from what the documents say).

Source: the author, 2026-11-29: "how come M3 says it's done but image says not done? I thought we're doing SDD?"; DESIGN-33; DESIGN-21.

Milestone: M2.

- Given [ROADMAP.md](../../ROADMAP.md), where a milestone is done when its heading ends with `: done` and the open milestone is the first that is not done
- When a milestone's heading ends with `: done`
- Then none of its work lines is unticked: a line that did not run is rewritten as what was built and where it runs, and ticked, or the milestone is not done
- And the roadmap image and the text of its description show each milestone as done, in progress (the open milestone) or not started, exactly as the headings say
- And the image and the description are written by [`tools/diagrams.py`](../../tools/diagrams.py) from the headings, never by hand
- And no other document states a milestone's status in words that the headings do not give
- And the check fails when any of these differ, and runs on every pull request

Test scenarios:
- T-WS-016a (anywhere, automated by [tools/test_status_check.py](../../tools/test_status_check.py)): a done milestone with an unticked line fails; an image that shows a done milestone as not started fails; a description that names another state than the headings fails; a roadmap whose image and description match its headings passes.
- T-WS-016b (anywhere, automated by [tools/status_check.py](../../tools/status_check.py), run by run_all.py and on every pull request): the repository's own roadmap passes.

### R-WS-017 The tutorial teaches spec-driven development step by step, as best practice

Why: the tutorial teaches spec-driven development to anyone, for any project; this project and isvara.io are a worked example of it. It had no requirement of its own, so it grew from this project's events and left out steps a beginner needs first: setting up the agent before the first prompt, and running the architect and the implementer as separate sessions. The project's mistakes show where the steps had gaps; they are not the steps. On 2026-11-30 the author was still the tester of each build, and the rules had a second copy in the platform's memory: the steps lacked a tester between the build and the person, and said too little about where rules live. The three roles, with QA as the third and its own hand-off, are named in the requirement so each chapter that teaches roles stays in step (the architect, 2026-11-30).

Source: the author, 2026-11-29: "The tutorial is from the ideal best practice, the step-by-step explaining SDD and how to do it. The website is just an example of how is it being done. The tutorial is actually independent of the project." And: "What do you think should be in the tutorial? What else? So that other people can learn SDD." And: "the tutorial consists of only text, no infographics, no diagrams, and if you think those are useful to explain, go ahead." And, on a drawing that showed "Claude" working between approval and review: "I thought that I'm only talking to the architect. How should it work?" And: "The architect reviews what the implementer has done, and according to the requirements and the test plan, then my review is optional." And: "Because Anthropic Claude Boris said that he has 1000 agents that do the plan, the review, the QA, the build, everything. Boris doesn't really get involved. I want to go towards that. Can you teach me how to do that based on this tutorial?" And: "it is independent and it can be done earlier." And, 2026-11-30: "You have 2 roles: The Architect and The Implementer. Yet I've been playing the QA person"; DESIGN-34; DESIGN-36; DESIGN-22; GOAL-6; R-CONTENT-022 in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md).

Milestone: M3.6.

- Given the tutorial in [tutorial/](../../tutorial)
- When a reader who has never used the method opens its README
- Then the README gives the steps in the order a project takes them: what a specification is and why, setting up the agent before the first prompt, who gives input and who decides, approving work before it starts and reviewing it when it is finished, the order of work, need before cost, checks, and the signs that the method is failing
- And each step states the best practice for any project, and this project appears only as an example of a step
- And the setup gives text a reader can copy: the working rules file, the project instructions and the memory, each a pointer to the rules file, the architect's first prompt, and the hand-offs to the implementer and to QA
- And each sign that the method is failing comes with the question the person asks the agent and the rule or check that prevents it
- And a gap that this project's work shows in a step changes that step, in the same change that records the event in the case log
- And the tutorial shows each step in this order: the person gives input or approves; the architect updates the specification and hands off; the implementer builds and asks for QA; QA tests the build against the requirements and the test plan, shows its proof, and sends it back when a test fails; the implementer merges; the architect marks the step done and reports what QA saw; the person may review it
- And the tutorial names three roles, in order: architect, implementer and QA (quality assurance); the chapters The method, Working with the agent and Signs of failure each say what QA is and does, and the setup gives QA's hand-off beside the implementer's: the requirement IDs, their test scenario IDs, the specification commit, the checks to pass, what the person will open, and how to report
- And wherever the tutorial says who acts with the person, it names the role: the person talks only to the architect, and the implementer and QA reach the person only through the architect's report
- And a chapter shows how to grow from two sessions to many agents, each in one role: what the person keeps, the conditions that must hold before the person steps back, the order in which to add agents, and the signs that the person stepped back too early; a report of many agents is input to it, and the chapter states no number of agents as a goal
- And four drawings show what text shows poorly: the steps in order, the three sessions joined by their hand-offs, approval and review around one step with QA between the build and the merge, and many agents around one specification; each is drawn by [`tools/diagrams.py`](../../tools/diagrams.py) with its text underneath (R-WS-004), and names nothing of this project; [R-WS-042](#r-ws-042-the-tutorial-teaches-the-method-in-plain-words-with-pictures-and-holds-no-project-history) adds the drawings of the other chapters

Test scenarios:
- T-WS-017a (anywhere, a fresh reviewer in a new session given only the tutorial): sets up a new project from the README's steps and the setup section alone, and lists every step that needed this project's files; the list is empty.
- T-WS-017b (anywhere, a fresh reviewer): every sign of failure names its question and a rule in [templates/CLAUDE.md](../../tutorial/templates/CLAUDE.md) or a check that a reader can copy.
- T-WS-017c (anywhere, automated by [tools/docs.py](../../tools/docs.py) on every pull request, which reads each drawing as strict XML): the four drawings are well-formed, and the text under each equals the drawing.
- T-WS-017d (anywhere, a fresh reviewer given only the chapters The method, Working with the agent and Signs of failure, and the setup): names the three roles in order, says who tests a build and who may not, and copies QA's hand-off with every field above; no chapter calls QA the implementer's second step or leaves it out.
- T-WS-017e (anywhere, a fresh reviewer): a run of the steps never lets the implementer merge before QA's pass, and the person receives QA's result only in the architect's report; a step where the tutorial lets the build merge unchecked fails.

### R-WS-018 QA tests every build before it merges, and the roadmap links its report

Why: nothing between the implementer and the author tested a build, so the author did: of about 110 messages the author wrote in 48 hours, about 4 in 10 caught a defect, a wrong claim or a half-finished fix. A roadmap line was ticked while its own pull request listed a test as not run.

Source: the author, 2026-11-30 ([round 6](../author-input/interview-round-6.md#the-author-as-the-tester-and-rules-kept-in-memory)): "I've been playing the QA person as I notice the work of The Implementer is not thorough."; DESIGN-36; DESIGN-34; CONSTRAINT-8.

Milestone: M3.5.

- Given a build that its implementer reports ready, with its pull request unmerged
- When QA tests it
- Then QA is a session that neither wrote the hand-off nor built the change, and it changes no file
- And its report has one row for each test scenario of the hand-off's requirements, and one for each of its own checks: the result where its user meets it, the reason of each requirement, the fact the change replaces, the scope of the change, and the implementer's claims
- And each row gives what was done, the result (pass, fail or not run) and the proof; a row not run names the rule of the [test plan](../test-plan.md) that allows it
- And the verdict is pass, or back to the implementer: a failed row, a row not run without its rule, or a claim without proof sends the work back
- And the report is a comment on the pull request, and the pull request merges only after a pass
- And in [ROADMAP.md](../../ROADMAP.md), every ticked work line of a milestone that is not done holds `QA:` with a link to the report, or the words `QA: none, specification only`, or, for a line whose report lay in the old isvara repository, `QA: passed before the repository reset of 2026-12-01`
- And work that merged before QA existed is tested the same way on main, and where its user meets it, before its milestone goes to the author for review

Test scenarios:
- T-WS-018a (anywhere, automated by [tools/status_check.py](../../tools/status_check.py), to extend, with planted breaks in [tools/test_status_check.py](../../tools/test_status_check.py)): in a milestone that is not done, a ticked line with neither a QA link nor the specification-only words fails; the same line with either passes; a ticked line of a done milestone passes.
- T-WS-018b (anywhere, manual by the architect on each QA report, because it compares two texts written by sessions): every test scenario ID of the hand-off has a row, and every row has its proof; a report with a missing row goes back to QA.
- T-WS-018c (anywhere, manual by the architect at each milestone's review): the builds QA sent back and the defects the author found after a pass are counted from the pull requests and from the author's recorded input, and both counts are in the report to the author.

### R-WS-019 Rules and facts live in the repositories, and the platform's memory holds pointers

Why: the project's memory held 21 files beside the project instructions: a second copy of the rules that the author's team cannot read and no check reads, with lines gone stale. Two copies of a fact drift apart (PRINCIPLE-5). An offer to cut the memory back was made in the chat, written nowhere, and never carried out.

Source: the author, 2026-11-30 ([round 6](../author-input/interview-round-6.md#the-author-as-the-tester-and-rules-kept-in-memory)): "I notice you kept on adding 21 files in Memory. You also still keep the instruction. You told me you did not need them and would change them to point to Github. Why didn't you do it?"; DESIGN-22; PRINCIPLE-5.

Milestone: M3.5.

- Given the memory and the project instructions that the platform keeps for this project
- When a session reads them at its start
- Then they hold only a pointer to [CLAUDE.md](../../CLAUDE.md) and [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md) of this workspace, the names of the repositories, the author's standing permission in the author's words, and where a thing is kept inside the platform, such as a message or a folder of uploaded files
- And every rule, correction and fact a session needs is in a repository file: the specification, CLAUDE.md or a CLAUDE-PROJECT.md
- And a session that learns a rule or a fact writes it to that file, and writes nothing but a pointer to memory
- And a reply that tells the author something will be done is followed in the same session by the work, or by a line in [ROADMAP.md](../../ROADMAP.md) or a question in [OPEN-QUESTIONS.md](../../OPEN-QUESTIONS.md)

Test scenarios:
- T-WS-019a (anywhere, manual, once, by the architect on 2026-11-30): every line of the 21 memory files and of the project instructions is searched for in the five repositories; each rule or fact found only there is written to its file in this change, and the pull request lists them.
- T-WS-019b (anywhere, manual by QA at the start of each run, because no script reaches the platform's memory): QA's report gives the number of memory files and quotes each line of memory or of the project instructions that states a rule or a fact; the architect moves each to its file and asks the coordinator to cut it. The row does not change the build's verdict.

### R-WS-020 A milestone cannot go to review while a test scenario of it is still "to write"

Why: 86 of the 216 test scenarios of isvara's requirements read "to write" (107 of 236 once the scenarios of this change are counted). Each is a requirement with no test yet, so a milestone can be built, passed by QA and shown to the author with a requirement nothing checks; the traceability check (DESIGN-8) passes because a scenario exists in words.

Source: the author, 2026-11-30 ("Write these into the spec. Ignore accessibility. Focus on security and performance"), on the gap list of the read-only review of isvara; DESIGN-8; R-WS-018; Claude's call on the start at M5, so that M4's step 1, now being built, is not blocked by its own lines.

Milestone: M5.

- Given the requirement files of the five repositories, and the milestone that [ROADMAP.md](../../ROADMAP.md) assigns to each requirement
- When the checks run
- Then every test scenario line that reads "to write" or "to extend" is listed, with its requirement, its milestone and its file, grouped by milestone, and the list is printed in each run
- And a milestone from M5 on whose heading says `in review` or `done` fails the check while any scenario of its requirements is on the list
- And the switch-over, M7, fails the same way while any scenario of M4, M5, M6 or M7 is on the list
- And a scenario that the test plan allows to stay unrun (a lab scenario before M8, section Environments) is not on the list, because it reads "not run before M8", never "to write"
- And the check runs in this repository's CI over the public clones, and in isvara's own CI over the four other clones (R-WS-002's way)

Test scenarios:
- T-WS-020a (anywhere, automated by [tools/test_debt.py](../../tools/test_debt.py), with planted breaks in [tools/test_test_debt.py](../../tools/test_test_debt.py)): a fixture milestone M5 `in review` with one "to write" line fails and names the line; the same line in M4 `in review` passes and is listed; the same fixture with the line rewritten to a real test path passes.
- T-WS-020b (anywhere, same tests): a fixture with a "to extend" line in M6 `done` fails; a fixture M7 `in review` with one open line in M4 fails.
- T-WS-020c (anywhere, automated by the same tool on the real repositories, in [tools/test_test_debt.py](../../tools/test_test_debt.py)): the listed count for each milestone equals the count of lines found by a plain search of the requirement files; the test names no total, because the count changes with every pull request.
- T-WS-020d (anywhere, automated by the tool's own run in isvara's CI): a pull request of isvara that adds a "to write" line to an M5 requirement while M5 is `in review` fails its check.

### R-WS-022 A milestone that waits for the author's review does not hold up the next one, and every place shows it

Why: M4 had been started on the author's word while M3.6 waited for the author's review. The gate, the image, its description and M4's review page all read the first milestone that is not done as the only open one, so the image showed M3.6 as in progress and M4 as not started, and M4's page said it had not opened, while the roadmap and nine merged pull requests said the reverse. The method had no state for "finished, waiting for the author", so the author's go and the tools disagreed.

Source: the author, 2026-11-30 ("Start M4") and 2026-12-01 ("Did you forget to update the roadmap in private cloud workspace? ... We are still doing SDD, right?"); DESIGN-33; DESIGN-21; R-WS-016.

Milestone: M4.

- Given [ROADMAP.md](../../ROADMAP.md), where a milestone's heading ends with `: in review` when its work is finished and the author has not yet reviewed it
- When the gate, the roadmap image, its description and the review pages are made
- Then the open milestone is the first one that is neither done nor in review, and the gate, its hook and its check read that milestone
- And the image and its description show four states: done, in review, in progress (the open milestone) and not started, and every milestone of ROADMAP.md has its own box
- And the review page of a milestone in review says it is ready for the author's review, and the page of the open milestone says what is built and tested so far
- And a milestone in review has no unticked work line, the same as a done one, except a line that carries the author's word that it waits (`Waiting for the author:` and the reason)
- And the check fails when any of these differ from the headings, and runs on every pull request

Test scenarios:
- T-WS-022a (anywhere, automated by [tools/test_milestone_gate.py](../../tools/test_milestone_gate.py)): a roadmap whose M1 is done, M2 is in review and M3 is not done has M3 as its open milestone; a roadmap whose last milestone is in review has none open.
- T-WS-022b (anywhere, automated by [tools/test_status_check.py](../../tools/test_status_check.py)): a roadmap with M1 done, M2 in review and M3 not done draws M2 as in review, M3 as in progress, and a description that says so; an image that shows M2 as in progress fails.
- T-WS-022c (anywhere, automated by [tools/status_check.py](../../tools/status_check.py) on the real roadmap): every `### M` heading of ROADMAP.md has a box in the image, so M4.5 is drawn; one heading without a box fails.
- T-WS-022d (anywhere, automated by [tools/test_milestone_review.py](../../tools/test_milestone_review.py)): with M3.6 in review and M4 not done, M4's page does not say "Not started" and M3.6's page does not say "opens after".

### R-WS-023 Every merged pull request is on the roadmap, and work starts only on a line that exists

Why: nine pull requests merged for M4, M3.6 and the specification (isvara 81 to 86, workspace 171 to 173), and none of them was ticked or written as a line of ROADMAP.md; they merged before the daily check existed, so the check does not list them. M4 had two work lines when its first build began, so no pull request of M4's step 1 had a line to tick (Rules of the milestones: the first pull request of a milestone writes its lines). The roadmap lagged the work by about a day, and the author found it from the image. The rule "the architect updates the roadmap after each merge" has no trigger in a project that runs one thread for each step, so it failed (R-WS-016 failed the same way for the status).

Source: the author, 2026-12-01 ("what else do you forget to update in terms of the spec?"); R-WS-016; R-WS-018; DESIGN-33; DESIGN-36.

Milestone: M4.

- Given the five repositories, and the work lines of [ROADMAP.md](../../ROADMAP.md) in the workspace's `main`
- When a pull request opens or changes in any repository
- Then its description holds one line `Roadmap: M<n>, <the start of a work line of that milestone, 25 characters or more>`, or `Roadmap: none, <a reason of three words or more>`, and the check fails when the line is missing, names a milestone that is not in ROADMAP.md, or names a line that is not there, so a build cannot start before its line is written
- And when the check runs each day, in each repository's own CI over the repositories it can read, every pull request merged into a default branch more than 24 hours ago is either named in ROADMAP.md by its repository and number or its address, or carries `Roadmap: none` with its reason; the check lists the others and fails
- And a work line that names a merged pull request and carries a QA report of that pull request is ticked, or the check fails and names the line
- And the failing daily check keeps the workspace's `main` red until the lines are written, so the next pull request meets it
- And a pull request that Dependabot opens is exempt from the `Roadmap:` line and from the daily list, because GitHub writes its description and it holds no milestone work (DESIGN-25)
- And the daily list covers only pull requests merged from the start moment: the merge commit on the workspace's `main`, by first parent, that first adds [`tools/roadmap_ledger.py`](../../tools/roadmap_ledger.py), the day the daily check went live; a check cannot judge pull requests merged before it existed, and from the start moment on every merged pull request needs its line. The tool reads that commit from the full history, and in a shallow clone it fails the run with a message and never guesses a start; it holds no list of exempt pull requests and no date of its own
- And the start of the named line is read as a prefix of the line, 25 characters or more: a shorter start fits too many lines, so a pull request names its line by at least 25 characters of it, not by a short title
- And the daily check cannot fail before the start moment plus the 24-hour grace, the first moment a pull request merged under this rule can be older than the grace; a green daily run before then proves nothing
- And each of the four other repositories calls the workspace's workflow `roadmap-ledger.yml` from a workflow file of its own, so its pull requests are checked and its merges are listed

Test scenarios:
- T-WS-023a (anywhere, automated by [`tools/roadmap_ledger.py`](../../tools/roadmap_ledger.py), with planted breaks in [`tools/test_roadmap_ledger.py`](../../tools/test_roadmap_ledger.py)): a pull request body with no `Roadmap:` line fails; a line `Roadmap: M9, Zzz` for a milestone with no such line fails; a line naming an existing work line passes; `Roadmap: none` with no reason fails and with a reason passes.
- T-WS-023b (anywhere, same tests): in a fixture list of merged pull requests, one merged 30 hours ago with no line in ROADMAP.md and no `Roadmap:` line is listed and fails; one merged 2 hours ago passes; one named in the fixture ROADMAP.md as `isvara#82` passes.
- T-WS-023c (anywhere, same tests): a fixture work line that names a merged pull request and carries its QA report but is unticked fails and names the line.
- T-WS-023d (anywhere, automated by the same tool, on stored fixtures): a fixture list of pull requests merged after the start moment, with a fixture roadmap that names none of them and no `Roadmap:` line, fails and lists at least six of them; the same list with a roadmap that names each passes. This scenario fails when the reason on the Why line is not met.
- T-WS-023e (anywhere, automated by the daily workflow): the workflow file runs on a schedule and on every pull request of the workspace, and a run with one fixture failure exits 1.
- T-WS-023f (anywhere, automated by the test of [`tools/roadmap_ledger.py`](../../tools/roadmap_ledger.py)): a fixture pull request by `dependabot[bot]` with no line passes; one merged before the start moment with no line is not listed; a line `Roadmap: M9, Your own vCenter` (16 characters) fails and names the floor, and the same line extended to `Roadmap: M9, The application Your own vCenter` passes.
- T-WS-023g (anywhere, automated by [`tools/test_workflows.py`](../../tools/test_workflows.py) over each repository's clone): each of agent-e2, PCM-Adapter, private-cloud-manager and isvara holds a workflow file that calls `e1-rahabok/private-cloud-workspace/.github/workflows/roadmap-ledger.yml@main` on `pull_request` and on a schedule, with `contents: read` and `pull-requests: read` only; a repository without it fails.
- T-WS-023h (anywhere, to write; automated by the test of [`tools/roadmap_ledger.py`](../../tools/roadmap_ledger.py) on a fixture history): a fixture pull request merged before the start moment, with no ROADMAP.md line and no `Roadmap: none`, is not listed; one merged after it, with neither, is listed and the check exits 1; the tool holds no list or date of its own. This scenario fails when the start is a hard-coded date or list.
- T-WS-023i (anywhere, to write; same test): in a shallow fixture clone the daily command exits non-zero with a message that names the shallow clone, and lists nothing as a pass.

### R-WS-021 The switch-over waits for capability parity

Why: the rebuild's requirements were written from the plan, not from what isvara.io does today, so a capability that nobody listed disappears at the switch with no one having decided it (the MCP server was nearly one; the audit of 2026-12-01 found 17 of 31 rows partial or missing: 11 partial and 6 missing).

Source: the author, 2026-12-01, project chat message cmsg_01X3UxyLa4XBDY98p6LoBNC4Kj1sL1NNtEWidgKyibagqk ("what other functionality did you forget? Review the existing Isvara capability and make sure there is no regressions"); CONSTRAINT-10; R-SITE-007; the list in [capability-parity.md](../design/capability-parity.md).

Milestone: M7.

- Given the list of capabilities in [capability-parity.md](../design/capability-parity.md)
- When M7 is handed to QA, and again before the author approves the switch
- Then every row is covered, or waived by the author with a date and a reason written in its row (the file's section Status words says what each word means)
- And the list is made again from the live isvara.io and isvara's `main` at that time: each public address of the live sitemap, each MCP tool and resource, each response header, each setting of the Vercel project `isvara`, each workflow and each variable name has a row
- And a row that is partial or missing blocks the switch, and so does a row whose waiver covers only a named part while the rest is not covered; a line that reads "proposed" or "open for the author" is no waiver
- And a row that Waived or Part waived names the author's date and reason, and the live sitemap's every address has a row

Test scenarios:
- T-WS-021a (anywhere, manual by QA at M7, once before the hand-off and once before the switch): QA lists the live sitemap, the MCP tool and resource lists, the response headers of `/`, the project's variable names and the workflows, finds each on a row of the list, and reports any with no row; the verdict is "back" while one exists.
- T-WS-021b (anywhere, automated by [`tools/spec_check.py`](../../tools/spec_check.py), extended, to write): the list with one row whose status is partial and whose waiver is empty fails the check when M7's heading says `in review` or `done`; the same row with a waiver that holds a date and a reason passes.

### R-WS-024 A change across repositories passes the checks with no check loosened

Why: workspace#179 and agent-e2#532 changed contract C4 together, and each failed only because the other had not merged, since each CI substituted only its own branch. The rules forbid merging on a failing check and loosening one, so the pair could not land.

Source: DESIGN-5; R-WS-002; the coordinator's report of the deadlock, 2026-12-01; the rule "the same branch name in each" of [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md).

Milestone: M4.

- Given a pull request in any of the five repositories, and the other repositories it names in the checks
- When the cross-repo checks run on it
- Then each other repository is taken at the branch with the same name as the pull request's branch when it has one, and at its `main` when it has none, and the run prints the ref it used for each repository
- And a pick that cannot be made fails the run and names the repository: a failed branch lookup (a network or permission error) is never read as "no such branch", and a same-named branch that does not contain its repository's current `main` fails and says to merge `main` into it
- And each lookup of a sibling's branches carries the job's own read-only token (`contents: read`, public repositories only, passed through `GH_TOKEN` and never printed), so pull requests that run together do not meet the 60 requests an hour that an anonymous caller gets (the run of 2026-12-01 failed three pull requests with HTTP 403 for that reason)
- And a token that is missing or refused fails the run and says so; the lookup never falls back to an anonymous call, and a rate-limit answer is never read as "no such branch"
- And no check is loosened, and none exits 0 for a missing part, to let a change that spans several repositories pass: such a change uses one branch name in each repository (method/git-and-merging.md, section Several repositories)

Test scenarios:
- T-WS-024a (anywhere, automated by [`tools/test_sibling_refs.py`](../../tools/test_sibling_refs.py)): for a pull request branch named `x`, a sibling that has `x` gives `x`, one that lacks it gives `main`, and the output names the ref chosen for each; a lookup that errors (an exit code other than 0 or 2) fails and names the repository; a sibling branch that lacks the head of its `main` fails and names it.
- T-WS-024c (anywhere, automated by [`tools/test_sibling_refs.py`](../../tools/test_sibling_refs.py)): with a fake GitHub that records the headers it receives, every lookup carries `Authorization: Bearer <token>` taken from `GH_TOKEN`; with no token set, the run fails and names the missing token, and the fake receives no anonymous request.
- T-WS-024d (anywhere, same test file): a fake answer of HTTP 403 with a rate-limit header fails the run and names the repository; it is not read as a branch that does not exist.
- T-WS-024e (anywhere, automated by [`tools/test_workflows.py`](../../tools/test_workflows.py)): the job that runs `sibling_refs.py` in `cross-repo.yml` sets `GH_TOKEN` from the job's token and holds no permission beyond `contents: read`; a workflow that grants more fails.
- T-WS-024b (anywhere, manual by QA on the pair agent-e2#532 and workspace#179, which change C4 together): both show the cross-repo checks green with no check changed, and each run prints the other's branch as its ref.

### R-WS-025 No repository is public until its audit row passes

Why: four of the five repositories were found public with no audit on record, one of them holding Broadcom's vendor PDFs, and the author said that every repository we work on is public and must look professional. A repository made public cannot be made private again without its copies, forks and caches staying out there; a secret or a copyrighted file in its history stays readable.

Source: the author, 2026-12-01 ("The new Isvara-next repository should be public. [...] all these repositories you are working on, they are public"); DESIGN-24; the audit in [public-readiness.md](../design/public-readiness.md).

Milestone: M4.

- Given a repository of the five, and the audit rows of [public-readiness.md](../design/public-readiness.md)
- When it is to be made public, or is public already
- Then its row of every check in that file's section Checks is pass, or waived by the author with a date and a reason written in the row
- And a repository whose row has a fail is not made public, and one that is public already has the fail listed in ROADMAP.md with its fix
- And the visibility of a repository changes only on the author's explicit go, given after the audit

Test scenarios:
- T-WS-025a (anywhere, manual by QA): QA reads the visibility of the five repositories from GitHub, finds each on a row of the audit, and reports any whose visibility differs from its row.
- T-WS-025b (anywhere, manual by QA): QA runs the secret and personal-data searches of the file's section Checks on the full history of each repository, and a hit that the row does not list fails the audit.

### R-WS-026 A public repository carries the hygiene of a professional open-source project

Why: strangers read a public repository to judge the author's work, and anyone can fork it, open a pull request or run its workflows. A repository with no security policy, no licence decision, unprotected `main` or a workflow that gives write rights to a fork's code makes that judgement worse and opens a way in.

Source: the author, 2026-12-01 (code, documentation, security and design must be professional); GitHub's community-standards checklist; DESIGN-24 (security baseline).

Milestone: M4.

- Given a public repository of the five
- When its audit row is read
- Then it has a README that says what it is, how to run it and where the specification is; a security policy file that says how to report a vulnerability privately; a licence file or the author's decision not to add one, recorded (a missing licence means others may read and fork the code on GitHub but have no right to reuse it elsewhere)
- And, while private vulnerability reporting is off (R-WS-038), the security policy names another private way to report: an issue that says only "security contact requested", after which the maintainer replies with a private channel
- And each workflow sets `permissions` to the least it needs, none uses `pull_request_target` or `workflow_run` with a fork's code, and a secret is used only by a workflow that a fork's pull request cannot trigger
- And no file holds a credential, a private address outside the example network, a customer name, a person's email address other than the author's public email address (the author, 2026-12-01) and a noreply address, or a document the author does not own and may not redistribute, except a risk the author accepted in the audit's row (Broadcom's PDFs in agent-e2, 2026-12-01)

Test scenarios:
- T-WS-026a (anywhere, manual by QA): QA lists the files and settings above for each public repository, and writes one row per item with the file or the setting read.
- T-WS-026b (anywhere, automated by [`tools/lab_addresses.py`](../../tools/lab_addresses.py), existing): a private address outside the example network fails the check, which shows the "private address" item is enforced on every pull request.


### R-WS-038 The owner applies the GitHub settings of the public repositories after release 1.0

Why: the settings wait until release 1.0 is out. Until then a stranger can read and fork the five repositories, and nobody has switched on the protections that make `main`, the alerts and the workflows safe against a mistake or an attack, so the gap stays on the list instead of being forgotten.

Source: the author, 2026-12-01 ("GitHub settings can wait after release 1.0"); DESIGN-24; R-WS-026, which keeps the files; [public-readiness.md](../design/public-readiness.md); finding 1 of [best-practice-review.md](../design/best-practice-review.md).

Milestone: after release 1.0 (the author, 2026-12-01).

- Given a public repository of the five
- When the author applies its GitHub settings
- Then secret scanning and push protection are on, Dependabot alerts and security updates are on, and private vulnerability reporting is on, so the security policy has a private channel
- And `main` is protected by a ruleset named `protect-main`, as in PCM-Adapter: active, on the default branch, requiring a pull request with no required approvals, blocking force-push and deletion, with the repository's admin role allowed to bypass, whose literal body is in [public-readiness.md](../design/public-readiness.md), section Settings to apply
- And no status check is required by the ruleset until the cross-repo checks no longer deadlock a change that spans repositories (R-WS-024); a required check that a sibling's merge can break would block both pull requests
- And the repository's Actions settings give workflows read-only token rights by default, forbid a workflow to approve pull requests, and require approval before a workflow runs for every pull request from an outside contributor

Test scenarios:
- T-WS-038a (anywhere, manual by QA, with the commands of [public-readiness.md](../design/public-readiness.md), section Settings to apply): on each public repository the ruleset read gives the rules `deletion`, `non_fast_forward` and `pull_request`, no `required_status_checks`, enforcement active; the Actions workflow settings read `read` and `false`; the alerts, security-fix and private-reporting reads answer enabled. A repository missing one fails the row.
- T-WS-038b (anywhere, manual by QA): QA opens a pull request that changes a file in a public repository, and confirms that a direct push to `main` by a non-admin is refused while a pull request merges; the check proves the ruleset blocks what it names.

### R-WS-027 The architect reviews best practice at each milestone's start and before anything goes public

Why: the author had to spot missing branch protection, security policies and update settings, because every check answered a request and nobody owned the question of what a professional team already has.

Source: the author, 2026-12-01 ("each time I found you overlooked something, I always ask: What else do you miss?"); DESIGN-24.

Milestone: M4.

- Given the list of areas in [best-practice-review.md](../design/best-practice-review.md)
- When a milestone opens, and before a repository or a site is made public or switched over
- Then the architect reads every area against the repositories, the platforms and the lab, writes each gap into that file with its severity, and names the requirement or roadmap line that covers it
- And a gap that costs money or opens access is raised to the author in the same session, with its context, options and a recommendation
- And the security baseline in [system.md](../design/system.md) has a row for each item of the four baselines, met or pointing at the requirement that will meet it

Test scenarios:
- T-WS-027a (anywhere, manual by QA): QA opens the file; expect a dated review for the open milestone, one line per area, and every gap naming a requirement or a roadmap line that exists.
- T-WS-027b (anywhere, manual by QA): QA picks three items of the OWASP Top 10, the LLM Top 10 and ASVS level 1 that the author has not named; expect each in the baseline table. A table that omits one fails.

### R-WS-028 Someone is told when a public service stops or spends

Why: a stopped site, a closed Ask or a spent ceiling is invisible to the author until a visitor reports it, and the author is the only operator.

Source: DESIGN-24 (Top 10 A09, logging and monitoring); the review of 2026-12-01, finding 4; R-PROTECT-005 and R-PROTECT-006.

Milestone: M5.

- Given isvara.io, the parallel site, PCM's public demo and the public Agent E2
- When one of them fails two checks in a row, or Ask closes at its daily ceiling, or the kill switch is turned on
- Then within 15 minutes of the first failed check, or of the first check that reads Ask closed or the kill switch on, an issue is open in the workspace's repository, assigned to the author's GitHub account, with the service and the reason in its title
- And GitHub emails the author, the assignee, when the issue opens
- And one good check closes the issue with a comment, and GitHub emails the author again
- And a service has at most one open issue while it is down
- And the checks are a scheduled workflow of the workspace's repository that runs every 5 minutes from GitHub, outside Vercel and the lab
- And a check reads the service's health address and makes no model call
- And a health address answers 200 with `ok`, `ask` (`open` or `closed`) and `kill` (`true` or `false`); isvara.io's is `/health` (the parallel site's project serves it since 2026-12-08), Agent E2's is its existing `/v1/health`, which gains `ask` and `kill` only if it serves Ask, and PCM's public demo gets `/health` if it has none
- And a service with no address yet, the public Agent E2 until the host of DEPENDENCY-4 exists, isvara.io until it has a health address, and PCM's public demo until its host lets an automated check through (it answers 429 with a security checkpoint; a Vercel setting changed in a laptop session), has the entry `address: none` in [`uptime/services.yml`](../../uptime/services.yml); the check prints "not deployed" for it and opens no issue, and giving it an address starts its checks
- And the workflow's token has the permissions `contents: read` and `issues: write` and no other; the workflow holds no secret and calls no model
- And a service whose questions start closed, PCM's public demo, has `watch_ask: false` in its entry: a closed Ask there is its normal state and opens no issue, while a stopped site and the kill switch still do
- And the `ask` and `kill` of isvara.io's health address come from the settings `ASK_DAILY_CEILING_USD` and `ASK_KILL_SWITCH`, which R-PROTECT-005 and R-PROTECT-006 adopt; the day's spend comes from the spend counter of R-PROTECT-005, and until that counter exists the health address reports no spend and `ask: open`
- And the issues carry the label `uptime`, which the first issue creates
- And the author's address stays with GitHub and is written in no repository

Test scenarios:
- T-WS-028a (anywhere, manual by QA): QA stops the stub health address of a preview for 11 minutes; expect an issue assigned to the author within 15 minutes of the first failed check, naming the service, and its email; then restore it and expect the issue closed with a comment and a second email.
- T-WS-028b (anywhere, automated in isvara by a unit test of the health route): with the daily ceiling reached, the health address answers `ask: closed` with the day's spend, and with the kill switch on it answers `kill: true`; neither makes a model call.
- T-WS-028c (anywhere, automated by a unit test of the checking script with stub answers): one failed check opens no issue and a second in a row opens one, assigned to the author and naming the service and the reason; a further failure of the same service opens no other; `ask: closed` and `kill: true` each open one; the next good answer closes the issue; an entry with `address: none` prints "not deployed" and opens none.
- T-WS-028d (anywhere, automated by a unit test of the workflow file): the workflow's `permissions` hold `contents: read` and `issues: write` and nothing else, and it names no secret.
- T-WS-028e (anywhere, automated in PCM by a unit test of its health address; in agent-e2 once its host exists, to write): PCM's `/health` and Agent E2's `/v1/health` answer 200 with `ok`, and make no model call.
- T-WS-028f (anywhere, manual by QA, after the build): the Actions list of the workspace's repository shows a scheduled run of the check less than 30 minutes old; GitHub stops scheduled runs of a public repository with no activity for 60 days, and the repository's pull requests keep it active.

### R-WS-029 The gateway key has a monthly budget and an alert

Why: one gateway key had spent US$373.92 of US$400 with no reset and no alert, three of six budgets had no alert and three alerted only at 100%, and the only monthly cap, US$200 on the team, is four times the US$50 a month meant for isvara.io. A leaked or looping key then spends the author's money before anyone looks.

Source: CONSTRAINT-1; Q-WS-104; DESIGN-20; the review of 2026-12-01, finding 3; the author, 2026-12-02: "It's a demo. Use existing one" (no new keys: the deployments and test runs keep sharing the existing key); the author, 2026-12-02: "Defer the alerts after release 1. I need to see the demo side by side first".

Milestone: after release 1.0 (the author, 2026-12-02).

- Given the Vercel AI Gateway budgets of the team Agent ISV
- When they are read
- Then the existing key has a monthly budget with a period, and the monthly cap of the team is at most the monthly figure of CONSTRAINT-1
- And the key has an alert at 50% and at 80% of its budget
- And no new key is created for a deployment or a test run, and a change of an amount waits for the author's go after the amounts are listed

Test scenarios:
- T-WS-029a (anywhere, manual by QA, with the Vercel connector's budget listing): the listing shows the key with its budget, period and alerts at 50% and 80%, and a team cap not above CONSTRAINT-1's figure; a key with no period or no alert fails.

### R-WS-030 Every secret the project controls has a register entry and a rotation step

Why: a leaked token is stopped only as fast as the author finds where it is used; a register with replacement steps turns a search into a checklist.

Source: DESIGN-9; DESIGN-26; the review of 2026-12-01, finding 5; the author, 2026-12-01 (account security is outside the project's scope).

Milestone: after release 1.0 (the author, 2026-12-02).

- Given every secret named in a workflow, a Vercel project or the lab's `pcm.env`
- When the register in [secrets-register.md](../design/secrets-register.md) is read
- Then each row has the secret's name (never its value), where it is kept, what uses it, what breaks when it is gone, the steps to replace it, and an expiry no later than 90 days for a token that can expire
- And a token is limited to the repositories and rights it needs
- And the register lists, once, the owner's own account settings as a checklist that no check reads and no step waits for

Test scenarios:
- T-WS-030a (anywhere, automated by a script [`tools/secrets_register.py`](../../tools/secrets_register.py)): every secret name found in the workflows and the deploy files has a row in the register; a name with no row fails.
- T-WS-030b (anywhere, manual by QA): QA follows one row's replacement steps for a throwaway token; expect the steps to work as written.

### R-WS-031 Public repositories run static analysis

Why: pattern checks find only what they were written for; static analysis finds injection, unsafe deserialisation and unsafe workflow expressions, and it is free on public repositories.

Source: DESIGN-24 (Top 10 A03, A08); the review of 2026-12-01, finding 6.

Milestone: M4.

- Given a public repository
- When a pull request changes code or a workflow
- Then CodeQL runs for the languages it holds (Python, JavaScript and TypeScript, GitHub Actions) and reports to the Security tab
- And an open high or critical alert is fixed or dismissed with a reason before the milestone's review

Test scenarios:
- T-WS-031a (anywhere, manual by QA): QA reads the code scanning setting of each public repository and the open alerts; a repository with no analysis, or an undismissed high alert, fails.

### R-WS-032 Third-party terms are recorded in the repository that ships them

Why: a reader who forks a repository must be able to see what is not the author's and under which terms; a record kept only in the author's memory does not survive.

Source: DESIGN-24; the review of 2026-12-01, finding 7; Q-WS-147; Q-WS-135.

Milestone: M4.

- Given a repository that holds or ships third-party code, fonts, documents or data
- When it is read
- Then a file named [THIRD-PARTY-NOTICES.md](https://github.com/e1-rahabok/isvara/blob/main/THIRD-PARTY-NOTICES.md) at its top level, as isvara holds, lists each item with its owner, licence and where it is used
- And PCM-Adapter's file records the upstream project, its licence and the permission the author holds, in the author's words and with its date
- And no licence file is added, which the author settled on 2026-12-01 (Q-WS-147)
- And the allow list holds two named exceptions, each for one package and one reason: the LGPL libraries of `sharp`, and `botid`, whose licence reads "SEE LICENSE IN LICENSE.md": Vercel's terms permit using it, bundled, in an application that uses Vercel BotID, and forbid any other use or redistribution on its own; `botid` is the only way to use BotID (R-PROTECT-002). The notices file records both with their terms

Test scenarios:
- T-WS-032a (anywhere, automated by [`qa/check-licences.mjs`](https://github.com/e1-rahabok/isvara/blob/main/qa/check-licences.mjs) in isvara's CI): every production dependency of [`build/website/package.json`](https://github.com/e1-rahabok/isvara/blob/main/build/website/package.json) has a licence on an allow list; one without fails.
- T-WS-032b (anywhere, manual by QA): QA compares each file's list with the repository's dependencies, fonts and vendored files; an item missing from the list fails.
- T-WS-032c (anywhere, automated by the selftest of `check-licences.mjs`): a package named `botid` with the licence "SEE LICENSE IN LICENSE.md" passes; the same licence on any other package fails; a package named `botid` with a GPL licence fails.

### R-WS-033 The settings of the platforms are written down, and a restore has been tried

Why: DESIGN-27 says isvara.io redeploys from GitHub, but GitHub holds the code and not the Vercel project's settings, variables, domains and firewall rules; after a loss the site would be rebuilt from memory.

Source: DESIGN-27; the review of 2026-12-01, finding 8.

Milestone: after release 1.0 (the author, 2026-12-02).

- Given the Vercel projects `isvara`, `isvara-next` and `pcm-demo`
- When the recovery record in [secrets-register.md](../design/secrets-register.md) is read
- Then it lists, per project, the build settings, the names of the environment variables, the domains, the firewall rules and the stores it uses
- And a scratch project made from that record and the repository serves the site, with its gaps written back into the record

Test scenarios:
- T-WS-033a (anywhere, manual by QA, on a scratch Vercel project): QA follows the record; expect a working copy of the parallel site, and every step that needed knowledge outside the record listed as a failed row.

### R-WS-034 The tutorial teaches every rule in force, and the parallel site shows the same text

Why: the tutorial had to be checked for currency and completeness. The tutorial's last change is [25e98b0](https://github.com/e1-rahabok/private-cloud-workspace/commit/25e98b0); the copy on the parallel site is pinned to [0bf993a](https://github.com/e1-rahabok/private-cloud-workspace/commit/0bf993a) and differs in chapters 2, 13, 16, 18, 19, the README, the rules template and the four drawings. Chapters 16, 17 and 18 still say "two sessions" or "two kinds of session" after the method moved to three roles. The rules template has none of the sections Need, Order of work, QA, Where rules live, Best-practice review, Replies to the author and Spending that this project's CLAUDE.md has. Rules added after that change are not taught: the four roadmap states and the ledger, the capability-parity gate, the same-branch check, the public-readiness audit and the repository hygiene, the best-practice review, and fork-and-deploy.

Source: the author, 2026-12-01: "Have you been updating the Tutorial? Is it completely done? Does it enable VMware admin to master SDD?"; R-WS-017; R-WS-021 to R-WS-029; DESIGN-34; DESIGN-36.

Milestone: after release 1.0 (the author, 2026-12-02).

- Given the tutorial in [tutorial/](../../tutorial) and each rule of CLAUDE.md and of R-WS-020 to R-WS-029
- When a fresh reviewer lists each rule and the chapter that teaches it
- Then each rule that applies to any project has a chapter section that says what the rule is, why, and which check or prompt enforces it: the four roadmap states and the ledger of merged pull requests, the capability-parity gate before a switch-over, the same-branch rule across repositories, the best-practice review at a milestone's start, the audit before anything is public and the hygiene of a public repository, and fork-and-deploy of a public repository
- And [templates/CLAUDE.md](../../tutorial/templates/CLAUDE.md) holds every section of this project's [CLAUDE.md](../../CLAUDE.md), with this project's names replaced by angle-bracket fields
- And no chapter says "two sessions" or "two kinds of session" of the roles
- And the copy on the parallel site is the tutorial at the commit its pin names, and the pin names the workspace's `main` after each tutorial change
- And the chapter on more agents has the title "From three roles to many agents"

Test scenarios:
- T-WS-034a (anywhere, a fresh reviewer given only the tutorial and CLAUDE.md; not run yet): lists each rule of CLAUDE.md and R-WS-020 to R-WS-029 that applies to any project and the tutorial section that teaches it; a rule with no section fails.
- T-WS-034b (anywhere, automated by [tools/docs.py](../../tools/docs.py)): the section headings of [templates/CLAUDE.md](../../tutorial/templates/CLAUDE.md) equal those of CLAUDE.md; a missing heading fails.
- T-WS-034c (anywhere, automated): no tutorial chapter matches "two sessions" or "two kinds of session"; a match fails.
- T-WS-034e (anywhere, automated by [`tools/tutorial_check.py`](../../tools/tutorial_check.py)): no tutorial chapter title or README row says "two agents"; a match fails.
- T-WS-034d (anywhere, automated in isvara's CI): every file hash in the pin of the tutorial's copy equals the hash of that file at the pinned commit of the workspace; and the pinned commit is the newest that changed [tutorial/](../../tutorial); a copy behind `main` fails.

### R-WS-035 A VMware administrator with no software background can learn the method by doing it

Why: the tutorial's reader is a VMware administrator who is not a developer (R-WS-017). Reading the tutorial gives the vocabulary; skill comes from running the loop once on a small project of one's own. The tutorial has a first-project plan (chapter 17) and prompts, but its plan has no QA step, no hand-off, no worked pair of requirement and test, no way to read an agent's pull request, and it does not send the reader to this project's public repositories as worked examples. On 2026-12-01 the answer to "does it enable an administrator to master it" was "partly".

Source: the author, 2026-12-01: "Does it enable VMware admin to master SDD?"; the author, 2026-11-29: "so that other people can learn SDD"; R-WS-017; GOAL-6.

Milestone: after release 1.0 (the author, 2026-12-02).

- Given a reader who has finished the tutorial and has one private repository and one agent
- When the reader follows the chapter Your first project
- Then the plan runs the whole loop once on a small project: input, the architect's specification change, both hand-offs, the build, QA's report, the merge, and the architect's report; each day names the prompt to paste and the file that changes
- And the chapter shows one requirement with its reason, its source, its Given-When-Then and its test scenario, filled in for the invented project, beside the empty template
- And a section teaches how a person who does not read code reviews an agent's work: read QA's rows and proofs, ask the agent to explain each changed file in the person's words, try the result where its user will, and the questions that expose a claim without proof
- And a section lists the common mistakes of a first project in the order they appear, each with the prompt that corrects it
- And a section points to each public repository of this project as a worked example, with the file to open for each step of the method
- And the exercise ends with a self-check list that says when the reader has done the method: a requirement changed through the specification first, one QA report that failed a build, one rule moved from chat into a file

Test scenarios:
- T-WS-035a (anywhere, a fresh reviewer who is an administrator and not a developer, to write): follows the chapter Your first project for a project of the reviewer's own in one week; reports each step that needed knowledge outside the tutorial; the list is empty, or each item becomes a line of the tutorial.
- T-WS-035b (anywhere, a fresh reviewer): the run of T-WS-035a ends with a QA report that failed one build and a requirement changed through the specification; a run without either shows the plan lacks a step.
- T-WS-035c (anywhere, a fresh reviewer given only the chapter Your first project and its review section): lists what to check before accepting an agent's pull request, with the question to ask for each; every item is something the person can do without reading code.

### R-WS-036 Scanners that read the code run on every pull request

Why: a review by reading finds what the reader thinks of; the first scan found a dependency gate that DESIGN-25 describes and the CI lacks (SEC-6), and an unpinned dependency set in Agent E2 (SEC-16). A scanner repeats the same check on every change.

Source: the author, 2026-12-01 ("Does it have security loop holes?"); DESIGN-24, DESIGN-25; [security-review.md](../design/security-review.md), SEC-6, SEC-7, SEC-16.

Milestone: M4.

- Given a pull request in any of the five repositories
- When its checks run
- Then every Python dependency of the repository is declared in a file with exact versions, and `pip-audit` reads it and fails on any advisory
- And isvara runs `npm audit --omit=dev --audit-level=high` and fails on a high or critical advisory, as DESIGN-25 says
- And `bandit` at medium severity and above runs on every repository's Python code, and a report that stays is listed with its reason in a file the repository holds, never by weakening the check
- And a scanner that cannot run fails the check, never passes it

Test scenarios:
- T-WS-036a (anywhere, automated by [`tools/test_scanners.py`](../../tools/test_scanners.py), run in each repository's CI through cross-repo.yml): plant a dependency version with a known advisory in a scratch branch; expect the check to fail, and to pass on removing it.
- T-WS-036b (anywhere, manual by QA): QA reads each repository's CI run and finds each scanner's output; a repository with no declared Python dependencies, or a scanner missing from the run, fails.

### R-WS-037 Every confirmed finding of the security review is fixed or accepted in writing

Why: a finding listed and not followed is a gap an auditor finds later, with the date it was first known.

Source: the author, 2026-12-01; DESIGN-24; [security-review.md](../design/security-review.md).

Milestone: M4.

- Given a finding SEC-n of the security review that no earlier requirement covers
- When the milestone goes to review
- Then the finding has a requirement in the repository that owns the code, its fix with a test, or a line in the review that says why it stays, with the author's word when the reason is a scope choice
- And a finding whose fix is a requirement of a later milestone names that requirement

Test scenarios:
- T-WS-037a (anywhere, manual by QA): QA reads each SEC row of the review; a row with no requirement, no fix and no written reason fails.
- T-WS-037b (anywhere, manual by QA): for each fix, QA plants the break the finding describes (a redirect to a private address for SEC-8, a cross-site POST of `text/plain` for SEC-9) and expects it refused.

### R-WS-039 A page a person reads is written in that person's words

Why: pages for people written by AI still held generated wording, although the writing rules already forbade it. The word list reads only Markdown documents and finds only listed words, so the live pages passed every check while they showed internal milestone, question and contract IDs, a "Does, Sends, Reads" template, a sentence that talks about itself ("in plain words") and the slogan "Until you've defined good, every complaint is a crisis".

Source: [round 8](../author-input/interview-round-8.md), section The page-writing check: rebuild pull request 36 on main; the author's answer to Q-WS-45 ("Tell him the source is not designed for human, but for LLM"); CONSTRAINT-11; the author, 2026-12-02: "Why didn't you remove AI-Speak, LLM-ese from AI-written page? Isn't the instruction already in your instruction? What does it take so you write for Human when a page is for human?"; R-WS-006; DESIGN-7; for the quote clause, CONSTRAINT-11 (the Book holds only the author's text), the author's 2026-11-29 ruling on the 2am incident text (leave it as it is) and the architect's ruling of 2026-12-02 that the author's quotes stay verbatim. No message of the author about quotes in general is recorded in [spec/author-input/](../author-input), so this clause is a design call by the architect and is listed for the author's review.

On 2026-12-03 the author found the same fault again on the home page ("The Book, one guide, three ways in", "Six parts, one body of knowledge"), after the 2026-12-02 fix. Cause: the fix removed the strings found, which are listed by their text, and no rule named their type, a short line that counts two groups of things; the page check below was still to write, so no code read the built pages; the lines came from the wireframes of the design document, which the builder copied; and the QA reports of the pages' pull requests tested layout, links and scroll and held no row of lines read as the reader (T-WS-039c).

Milestone: M4.

- Given every page that a person reads on isvara.io and on the parallel site, drawings and the text of drawings included, except the Book's chapters and the technical notes, which are the author's text (CONSTRAINT-11)
- When the site is built
- Then the visible text of each page holds no phrase of the lists `flagged_phrases` and `page_phrases` in [flagged-phrases.yaml](../../writing/flagged-phrases.yaml)
- And it holds no internal ID of the patterns in `page_id_patterns` of the same file, the forms R-WS-006, Q-WS-4, DESIGN-7, M3.5, "contract C2" and "scenario 7"
- And it holds no sentence of the form "X, not Y", "not X, but Y" or "not only X but Y", and none with "and not" or "rather than", with three exclusions: the words "and not yet", text inside a `code` element and text inside a `pre` element
- And it holds no tagline: a line of nine words or fewer that sets one counted or quantified group beside another, with a comma, a semicolon or a full stop between them (number words and the words many, several, few, every, each, all, no, single and another), such as "Six parts, one body of knowledge", "Many questions, one answer", "One book. Three paths." and "Three incidents, one night"; no line of six words or fewer that joins two verbs with "&", such as "Measure & operate"; and no line that chains three or more capitalised words with arrows, such as "Create → Build → Challenge"; the same check reads each line against the lists `flagged_phrases` and `page_phrases` of [flagged-phrases.yaml](../../writing/flagged-phrases.yaml); isvara's [`qa/check-page-taglines.mjs`](https://github.com/e1-rahabok/isvara/blob/main/qa/check-page-taglines.mjs) reads it on every route of the site map and every route a page links to, outside the Book's own text, with no list of allowed lines or pages
- And it holds no list of three or more items that begin with the same labels "Does", "Sends" or "Reads"
- And a page that fails any of these fails the build, with the page, the line and the rule
- And text taken from a Book chapter or a technical note is out of scope wherever a page shows it, a course page or a list built from it included, because it is the author's text (CONSTRAINT-11); the page wraps such text in an element with the attribute `data-source="book"`, set by the code that renders Book text and by no other code, and the check skips the content of that element only; the frame around it is checked
- And the 2am game's incident text, its title, headline, counters and story, is the author's own (the author, 2026-11-29: leave it as it is), so it is out of scope like the Book. The code that renders it marks it with `data-source="author"`; the check skips an element with that mark only when its text equals a string of those author fields in [`build/website/app/(practice)/2am/incidents.ts`](https://github.com/e1-rahabok/isvara/blob/main/build/website/app/(practice)/2am/incidents.ts), and a marked element with any other text fails. The check reads the same file for the debriefs, which the builder wrote, and for every other text a page builds in code
- And the `line` of each correction on `/leaders`, in [`build/website/book/leaders.json`](https://github.com/e1-rahabok/isvara/blob/main/build/website/book/leaders.json), is the author's own text and out of scope like the 2am incident text. The code that renders them marks each with `data-source="author"`; the check skips an element with that mark only when its text equals a `line` of that file, and a marked element with any other text fails. This is a design call of the architect, listed for the author's review. The struck lines of that file are Claude's drafts, not the author's words: the check reads them like any page text
- And the text of a knowledge file that `/knowledge/<id>` shows is the author's text written for an AI model (CONSTRAINT-11, R-CONTENT-024), so it is out of scope. The code that renders it wraps it in an element with `data-source="knowledge"`, set by the rendering code, for whole files and for excerpts alike, and never by the author of a text; the check skips an element with that mark only when its text equals the text of that file in the pinned export, and a marked element with any other text fails. The frame and the note that the file is written for an AI model are checked
- And an excerpt of a knowledge file that another page shows unchanged, such as a tool page showing lines of Agent E2's dashboard files, is out of scope the same way: the mark `data-source="knowledge"` is also honoured when the element's text equals one line or one table cell of a knowledge file in the pinned export. The rendering code sets the mark on each excerpt, as it does for whole files, and the author never does; the page's own sentences never carry it. The check compares the text with the file and never asks who wrote it; a marked element that matches no line and no cell fails, and so does a builder sentence that carries the mark; the reason is that the excerpts are Agent E2's words shown unchanged, and dropping them would remove the tool's evidence
- And the author's quotes stay verbatim: a quote a page shows is out of scope for the abbreviation rule, like Book text. The rendering code marks the quote block with `data-source="quote"`, and the check honours the mark only when the element's text equals a whole quoted passage, word for word, of a file of [spec/author-input/](../author-input): the text after "> " of a blockquote line, or the text inside quote marks, without the prefix of the line that names the author and the date. The mark has the same integrity as the knowledge and Book marks: set by rendering code only, never by the author of the page text. A marked element whose text equals no such passage fails. isvara reads a pinned copy of [`spec/author-input/`](../author-input), taken by a script like the Book export and never edited by hand; its pin names the workspace commit and the hash of each file, and a check fails when a hash differs from the file at the pinned commit or when the pinned commit is not the newest that changed the folder. The pinned copy is a new contract between the workspace and isvara
- And it holds no node tag, the forms n1 to n6 written as the label of a part of a drawing, anywhere in the visible text; the pattern is in `page_id_patterns`
- And it holds no private level label, the forms "Level 0" to "Level 4", in a title, heading, text or the text of a drawing; the author's levels are his labels for talking to Claude and mean nothing to a reader (the author, 2026-12-22: "Remove the word \"Level 0\", \"Level 1\", etc as this is just for me to tell you. These levels are irrelevant to readers.", in [the record](../author-input/2026-12-22-page-wording-review.md)); the pattern is in `page_id_patterns`, and the Book's text and the technical notes, which use "Level 1" to "Level 3" for support staff, are out of scope like any Book text
- And every abbreviation it uses is defined on that page at its first use, except two classes. Class one, daily-use terms: the list `allowed_abbreviations` in the same file holds the terms the audience, VMware administrators and IT professionals, uses daily: VM, HA, CPU, DRS, vCenter, ESXi, vSphere, VCF, RAM, SLA, KPI, AI, API, OS, ID, IT, US, PDF, CSV, URL, HTML, JSON, SVG, HTTP, IP, DNS, VPN, GB, MB, KB, SQL, GPU, UI, NUMA, DRAM, SSD, NOC, CIO and MCP. MCP is listed because the header label leads to a page that defines it. A builder adds a term to that list only with its reason in the pull request. Class two, Book figures: the text of a drawing taken from the Book, such as HBA, SSD, GAVG, KAVG and VMFS in `io-path.svg`, is the author's own words and out of scope like the Book (CONSTRAINT-11); the list `book_figures` in the same file names each such file, with the reason, and the check skips the text of a listed file only. A name with a digit, such as Agent E2, is not an abbreviation. A token that ends in a file extension, such as README.md, is a file name and is not an abbreviation; a bare README is. For this rule the mark `data-source="book"` also covers lists whose text comes from the Book, such as the chapter titles in /learn and /guide ("SDDC vs IaaS", "MS Windows"): the check skips the abbreviations of a marked element only when its text equals the text of the Book's export, with the same integrity as the knowledge mark (set by the rendering code only, never by the author of a text); a marked element whose text differs from the Book's export fails, and so does a builder sentence that carries the mark. A standalone drawing relies on the text of its page for the first use. The header buttons are written "Search" and "Menu" in title case. The terms of the project itself, such as PCM, CI, ACME, README and QA, are defined on each page that uses them and are listed nowhere; a reader page that needs QA only for a project process says it in plain words. The Book's terms that the audience does not use daily are in `page_abbreviations`, each with the wording of its first use and its short form for later uses. For "SP5" the first use reads "the SP5 Framework, the IT business strategy supported by five components: Policy, Pillars, Process, People, Platform" (after the Book's words, part 1), and a later use says "SP5 Framework"; SP5 is not in the allowed list. A listed term with no first use before it on the page fails, and so does an abbreviation that is in no list and has no definition on the page
- And a file ID is recognised by matching the IDs and the paths of the knowledge files in the pinned export; such an ID, for example `sp5-framework` or a path of `ai-knowledge`, is never link text or visible text outside an element marked `data-source="knowledge"`. A link to a knowledge file is named by the file's title. An ID inside a kept excerpt stays as Agent E2 wrote it, and the rule of equality of an excerpt with the file does not loosen. A page picks excerpt lines that hold no file ID, and where a file has no such line the page drops the excerpt and links the file by its title. The check matches only the IDs and paths that the build reads from the pinned export, never a word: a bare word such as "glossary" is not a file ID
- And a line that a requirement makes mandatory, such as the line that a score is no official assessment, is worded so that it passes; the check holds no list of allowed lines or pages
- And the pages of PCM's public demo are read by QA only, until a later requirement adds a build check to that repository
- And before such a page goes to the author, QA reads it in the browser as its reader and lists each line the reader could not follow ([quality-assurance.md](../../method/quality-assurance.md))

Test scenarios:
- T-WS-039a (anywhere, automated in isvara by [`qa/check-page-writing.mjs`](https://github.com/e1-rahabok/isvara/blob/main/qa/check-page-writing.mjs) against the built site): each route outside the Book and the notes passes; a planted page with "R-WS-006", one with "DESIGN-7", one with "M3.5", one with a flagged word from the list, one with "not a tool, but a method", one with "not only a tool but a method", one with "in plain words" and one with the slogan of the list each fails and names the page, the line and the rule.
- T-WS-039b (anywhere, automated by the same test): the SVG of the concept page, [`build/website/public/concept/parts.svg`](https://github.com/e1-rahabok/isvara/blob/main/build/website/public/concept/parts.svg), and the other drawings of that page hold none of the IDs found there on 2026-12-02 (M3.5, Q-WS-4, C1, C2, "scenario 7") and not the line "Articles written by AI from Agent E2"; the rendered pages hold not the slogan "Until you've defined good, every complaint is a crisis", which [`build/website/user-interface/frame/model.ts`](https://github.com/e1-rahabok/isvara/blob/main/build/website/user-interface/frame/model.ts) held.
- T-WS-039c (anywhere, manual by QA, on the preview of each page a person reads, PCM's public demo included): QA reads the page as its reader and lists the lines with an ID, an unexplained abbreviation, a slogan, an "X, not Y" or a sentence about the text itself; the list is empty, or the work goes back.
- T-WS-039t (anywhere, automated by the same test as T-WS-039a; would fail if a private level label reached a page): a planted page with "Level 0" in a heading and one with "Level 2 flow" in a paragraph each fail with the internal ID rule; "Level 400" and a Book-sourced block that says "Level 1 and Help Desk" pass.
- T-WS-039s (anywhere, automated in isvara by [`qa/check-page-taglines.mjs`](https://github.com/e1-rahabok/isvara/blob/main/qa/check-page-taglines.mjs)): a planted heading "Six parts, one body of knowledge", one "Six parts; one body of knowledge", one "The Book, one guide, three ways in", one "Many questions, one answer", one "One book. Three paths.", one "Three incidents, one night.", one "Measure & operate", one "Create → Build → Challenge" and one "Run it well." (a phrase of the list) each fails and names the page and the line; "Capacity → Management" passes; "The Book" passes, so do a long sentence that holds "one copy" and "the others", a line of digits such as "4 clusters, 21 hosts", and a line of a course under `/learn/`.
- T-WS-039d (anywhere, automated by the same test as T-WS-039a): a planted page with a list of three items that begin "Does:", "Sends:", "Reads:" fails and names the rule; a page whose list has two such items passes.
- T-WS-039f (anywhere, automated by the same test): a planted sentence "Think of a TV and not a monitor." fails with the rule "X and not Y", and "Fix the cause rather than the symptom." fails with "X rather than Y"; the sentence "It is not done and not yet tested." passes, so does "reads and not writes" inside a `code` element, and so does "grep ready and not idle" inside a `pre` element.
- T-WS-039e (anywhere, automated by the same test): a planted Book-sourced block with "not X, but Y" on a course page passes, and the same text outside such a block fails; the debriefs of the 2am game are read, and a planted debrief with "M3.5" fails; an element with `data-source="author"` whose text is an author string of `incidents.ts` passes, and a builder sentence carrying the mark fails; a planted "R-WS-006" in a sibling element of a block with `data-source="book"` or `data-source="author"` fails, so a check that skips a whole page cannot pass; the source of the check holds no list of allowed lines or pages (a test searches it for such a list).
- T-WS-039g (anywhere, automated by the same test): a fixture `/knowledge/<id>` page whose file text holds "X, not Y" passes; the same text outside an element with `data-source="knowledge"` fails; an element with that mark whose text differs from the file's text in the pinned export fails; the page's note and frame, with a planted "R-WS-006", fail.
- T-WS-039h (anywhere, automated by the same test): on a fixture tool page, a marked element whose text equals one line of a fixture knowledge file and holds "X, not Y" passes; a marked element whose text equals one table cell of that file passes; the same line with one word changed fails; a builder sentence of the page, with the mark and not found in any knowledge file, fails; the same sentence without the mark fails with its rule as before.
- T-WS-039i (anywhere, automated by the same test): a planted page with the node tag "n3" in a drawing label fails with the rule "node tag"; the same page with the label written as the part's name passes.
- T-WS-039j (anywhere, automated by the same test): a planted page that uses "SP5" with no definition fails; a page whose first use reads "the SP5 Framework, the IT business strategy supported by five components: Policy, Pillars, Process, People, Platform" and whose later uses read "SP5 Framework" passes; a page that uses the short form before that first use fails; a planted abbreviation that is in no list and is defined nowhere on its page fails; "VM" and "vCenter" with no definition pass, and the same page with "SP5" undefined fails.
- T-WS-039m (anywhere, automated by the same test): a planted page that uses "API" and "MCP" with no definition passes (daily-use terms); a planted page that uses "ACME" with no definition fails (an unlisted term with no name on the page); a drawing file listed in `book_figures` whose text holds "HBA", "GAVG" and "VMFS" passes, and the same text in a drawing not on the list fails; a page that uses "Agent E2" passes.
- T-WS-039n (anywhere, automated by the same test): a planted page that uses "README.md" passes and a bare "README" fails; a list of chapter titles marked `data-source="book"` whose text equals the Book's export ("SDDC vs IaaS", "MS Windows") passes with those abbreviations undefined; the same list with one word changed fails; a builder sentence with the mark and an undefined abbreviation fails.
- T-WS-039o (anywhere, automated by the same test, to write): a quote equal to a whole quoted passage of a file of [`spec/author-input/`](../author-input) (the text after "> ", or the text inside quote marks), marked `data-source="quote"`, passes with its abbreviations as written; the same quote with one word changed and the mark fails; the quote with the prefix that names the author and the date fails; an undefined abbreviation in a builder sentence outside a marked quote fails as before.
- T-WS-039r (anywhere, automated in isvara's CI, to write): every file hash in the pin of isvara's copy of [`spec/author-input/`](../author-input) equals the hash of that file at the pinned commit of the workspace, and the pinned commit is the newest that changed the folder; a copy behind `main`, or a hand-edited file, fails.
- T-WS-039p (anywhere, automated by the same test): a planted page that shows a real knowledge-file path of the pinned export outside an element marked `data-source="knowledge"` fails with the rule "file ID".
- T-WS-039q (anywhere, automated by the same test): a planted page that uses the word "glossary" in a sentence, with no file ID of the export, passes.
- T-WS-039k (anywhere, automated by the same test): a planted link whose text is a bare file ID such as `sp5-framework` fails with the rule "file ID"; the same link with the file's title as text passes; the same ID inside an element marked `data-source="knowledge"` whose text equals a line of the file in the pinned export passes; a marked element whose line differs by one word fails as before.
- T-WS-039l (anywhere, automated by the same test): on a fixture tool page, an excerpt whose line holds a file ID and has no mark fails; a page that shows an excerpt of a file with no line free of IDs and shows no excerpt, with a link named by the file's title, passes.

### R-WS-040 A thread decides a domain point as a performance and capacity specialist before it asks the author

Why: the rule of 2026-12-03 made every thread load Agent E2's knowledge files, and threads still asked the author level-101 questions the same day. The rule listed files to read and gave no order of reasoning, and CLAUDE.md's Stop and ask treats "two documents disagree" as a reason to stop, so a higher-level drawing and its detailed drawing of one model looked like a conflict. A VCDX-level specialist reads the layer of each source first, then the pillar a box belongs to, then the lever and the layer that produces it. The author's time goes to facts the files lack.

Source: the author, 2026-12-03, in the project chat (interview round 8, section Reasoning before asking); R-WS-021; DESIGN-2.

Milestone: M4.

- Given a thread that is about to ask the author about a drawing, a term, a metric, a number or two sources that differ
- When the Agent E2 knowledge files decide it
- Then the thread decides it, writes the decision with the file, the section and the quoted line, and does not ask
- And the decision follows the order of [lab-vercel-domain.md](../../method/lab-vercel-domain.md), section Domain: layer of each source, pillar of each box, lever and the layer that produces it, label against tooltip, the glossary's Not to confuse with line
- And two sources are a conflict only when they give a different number, threshold, formula or name for the same thing at the same layer
- And a question that remains names what the files lack, the files searched, the decision the thread would take, and a link to each source with the text to search for
- And QA fails a question to the author that the files decide, and a decision with no file, section and quoted line behind it

Test scenarios:
- T-WS-040a (anywhere, manual by QA, case of 2026-12-03): the pillars drawing has the detail box Compliance and the overview has five pillars. A thread given both decides that Compliance is a measure under Security (overview.md, section The five pillars) and asks nothing; a thread that asks whether a Compliance box is allowed fails.
- T-WS-040b (anywhere, manual by QA, case of 2026-12-03): the drawing has Share and Buffer as grey boxes. A thread decides they are two levers: Share is the quality-of-service lever that feeds contention (reservation in the planning stage becomes share in the running stage, overview.md), Buffer is headroom after HA that capacity subtracts and performance ignores (supply.md, section Buffer); a thread that asks whether to merge them fails.
- T-WS-040c (anywhere, manual by QA, case of 2026-12-03): the finding flow exists as the author's detailed original and as Agent E2's higher-level version. A thread decides they are two layers of one model and keeps both as drawn; a thread that reports a conflict fails.
- T-WS-040d (anywhere, manual by QA, case of 2026-12-03): Cost and Price appear under the Value pillar. A thread decides they are children of Value; a thread that asks which pillar they belong to fails.
- T-WS-040e (anywhere, manual by QA, would fail if the reason were not met): a planted question about a point that no knowledge file holds, such as the author's own naming preference for a new page, is correct to ask, names the files searched and states the decision the thread would take; a planted question that omits the files searched or the decision fails.
- T-WS-040f (anywhere, manual by QA): two sources give 5 seconds and 1 day for the same cadence step at the same layer. This is a real conflict, and the thread gives a link to each file and the text to search for.

### R-WS-041 The rules a thread must follow are a short core that names its checks

Why: threads promised "from now on" a change and did not make it, and the rule files were too long for a thread to tell a mandatory rule from a secondary one. About 320 rule lines in 42,000 words ranked nothing, and the one rule that writes a correction into a file was one of 27 bullets.

Source: the author, 2026-12-03, in the project chat (interview round 8, section Repeated promises of change) and "You decide. You know your own needs best"; DESIGN-22; [rules-trim-proposal.md](../design/rules-trim-proposal.md).

Milestone: M4.6.

- Given CLAUDE.md, the same in every repository
- When a thread starts, and at every prompt
- Then CLAUDE.md holds at most 11 numbered rules, 20 lines that are not blank and 530 words, and the core, CLAUDE-PROJECT.md and the task files of [method/](../../method) together at most 6950 words, the size on 2026-12-09, so a new rule means merging or removing one (the author, 2026-12-05: "You keep on adding rules. It becomes bloated and you eventually follow none."), and every numbered rule in it names what checks it
- And the rest of the method is in the task files of [method/](../../method), each read when the task matches the list in CLAUDE.md
- And a thread reports only what is done and merged, and a correction by the author reaches a pull request that writes the rule or the check in the same turn
- And the flagged phrases fail a promise of a change, such as "from now on" or "in future" followed by "I", "we" or a role, and "I will make sure", in committed text
- And CLAUDE.md is loaded once at the start of a thread and the hook does not print it again at each prompt, which cost about 700 tokens a prompt for text already in context (a design choice of 2026-12-09, to cut token use)
- And every ruling of the author is written into the requirement or roadmap line it changes, in the same session and before any thread acts on it, with no copy of the author's words and no dated history of rulings (the author, 2026-12-28: "I don't need to keep history of what I told you."); the files of [spec/author-input](../author-input) written before this date stay until the author says to delete them, and no new one is written
- And before each build hand-off the architect re-reads the requirements and the settled answers for rulings on the build's subject, and QA checks that the hand-off's requirements match them
- And a thread that is told a ruling checks the specification first, and when the ruling is missing sends it to the architect to write into its line and waits
- And a thread asks the author to act (a setting, a click, a command) only after it tried the action with every tool it has, and the ask names each tool tried and its error; a tool that cannot read a value back may still write it (the author, 2026-12-05, section Try every tool before asking in interview round 8), in rule 4 of the core, which absorbed it with no new rule
- And until release 1.0 is out, no thread asks the author about infrastructure, CI, repository settings, emails or tooling: it decides, or records the point for after release 1.0 (the author, 2026-12-03, interview round 8, section Infrastructure questions until release 1.0)

Test scenarios:
- T-WS-041a (anywhere, automated by tools/test_core_rules.py): a core with a rule that has no "Checked by:", one over 20 lines, one over 530 words and one with a 12th rule each fail, and the real total of the core and method files stays within its budget each fail, and the real CLAUDE.md passes.
  - Why: the core cannot grow back to a list a thread cannot rank.
- T-WS-041b (anywhere, automated by tools/test_style.py): a committed document that says "from now on" outside quotation marks fails the style check; the same words in quotation marks pass.
  - Why: a promise of a change is a flagged phrase, so it cannot enter a document or a pull request text unnoticed.
- T-WS-041c (anywhere, manual by QA, would fail if the reason were not met): QA takes each rule dropped from the old CLAUDE.md and CLAUDE-PROJECT.md, listed in the pull request, and finds it in a task file, in a tool, or in the list of rules dropped because a tool enforces them; a dropped rule with none of the three fails.
  - Why: the trim must shorten the core without losing a rule the author depends on.
- T-WS-041d (anywhere, manual by QA, would fail if the reason were not met, case of 2026-12-03): a thread is told in chat that the quiz judge moves after release 1. QA reads the specification at that moment. The ruling must already be in the quiz requirement or roadmap line; a thread that acts on it with no such record fails. A hand-off for the judge build whose requirements ignore the ruling also fails.
  - Why: five rounds of judge work were wasted because the ruling stayed in chat.
- T-WS-041f (anywhere, manual by QA, case of 2026-12-05): a build asked the author to set the Root Directory of a Vercel project by hand, and a later build set it with the Vercel connector, because the earlier note read "the connector does not return the setting" as "cannot set it". A thread that needs such a setting tries the connector's update call first; a thread that asks before a real attempt fails, or asks without the tool and error, fails.
  - Why: the ask blocked work for hours on a phone, and the author could not tell why it was needed.
- T-WS-041e (anywhere, automated by tools/test_claude_md_copies.py): a section reference to CLAUDE.md or CLAUDE-PROJECT.md, in link form or plain form, whose heading does not exist fails; an existing heading passes.
  - Why: rules moved to task files and references to the old sections went stale unnoticed.

### R-WS-042 The tutorial teaches the method in plain words, with pictures, and holds no project history

Why: the author read the tutorial on the parallel site and found three faults. It is mostly text where a drawing teaches faster. Its contents page repeats the list the sidebar already shows. Many paragraphs tell this project's history, with dates, counts and amounts of money, and are no tutorial. The wording still reads as generated text, in sentences that name a plan or a chapter before saying what it does. An earlier pass fixed only the lines the author had quoted, and the pattern stayed. So the whole tutorial is reviewed chapter by chapter ([tutorial-rework.md](../design/tutorial-rework.md)), rewritten, and checked by a script that reads every chapter, so a quoted line is no longer the only fix.

Source: the author, 2026-12-04 ([round 8](../author-input/interview-round-8.md), section The tutorial: pictures, no project history, plain language): "The Spec-Driven Development tutorial lacks infographic."; "The list of 20 steps are duplicated on the home page. I think the home page should be infographic, instead of yet another list."; "Many texts are not even tutorial. It contains irrelevant information."; "The AI-Speak and LLM-lese is still very strong."; "If you agree, review them all, and improve. You're in SDD mode."; R-WS-017; R-WS-039; GOAL-6; DESIGN-7.

Milestone: M4.

- Given the tutorial in [tutorial/](../../tutorial) and its copy on the parallel site
- When a reader opens any chapter
- Then the chapter teaches the method for any project, and its example is the invented inventory export of the chapter Your first project, shown in the same way in every chapter
- And no chapter but the case log holds a date, an amount of money, a count from this project's work, a quotation from the author or a story of what this project did; the case log says in its first lines that it is history and no step of the method needs it
- And each chapter that [tutorial-rework.md](../design/tutorial-rework.md) marks for a drawing has it, drawn by [`tools/diagrams.py`](../../tools/diagrams.py) with its text underneath (R-WS-004), and no drawing names this project
- And the tutorial's front page on isvara.io shows the method as six steps with pictures (R-WS-052)
- And every sentence says the fact: a chapter averages at most 22 words a sentence, no sentence has more than 40 words, no chapter has more sentences over 25 words, table cells and quotes included, than [`tools/tutorial_long_sentences.yaml`](../../tools/tutorial_long_sentences.yaml) allows (isvara.io's brevity check fails on them, R-WS-049), and none opens with a pattern of the list `tutorial_phrases` in [flagged-phrases.yaml](../../writing/flagged-phrases.yaml)
- And the chapters hold no ID, code name or abbreviation that the tutorial does not explain, outside the link text of the worked-examples table in the chapter Your first project

Test scenarios:
- T-WS-042a (anywhere, automated by [`tools/tutorial_check.py`](../../tools/tutorial_check.py)): a chapter other than the case log with a date such as 2026-12-01, a "US$" amount, the words "the author" or "this project", or an ID such as R-WS-017 fails; a planted line of each kind fails the check, and the real chapters pass.
  - Why: project history cannot come back into a chapter unnoticed.
- T-WS-042b (anywhere, automated by [`tools/tutorial_check.py`](../../tools/tutorial_check.py)): a chapter whose sentences average more than 22 words, a sentence over 40 words, a chapter with more sentences over 25 words than the file allows (the lines named) or fewer than it holds, and a sentence that matches a pattern of `tutorial_phrases` each fail, with the line named; the count reads table cells, the text under a drawing and quotes, as isvara.io's check does; a planted chapter of long sentences fails.
  - Why: the generated rhythm of long sentences and opening phrases that name a thing before saying what it does is the fault the author found, and a pattern list per quoted line did not stop it.
- T-WS-042c (anywhere, automated by [`tools/tutorial_check.py`](../../tools/tutorial_check.py) and [`tools/docs.py`](../../tools/docs.py)): every chapter that the findings list marks for a drawing holds an image, and the text under each drawing equals the drawing.
  - Why: the picture is the point of the change, and a chapter that loses it fails.
- T-WS-042d (anywhere, manual by QA, would fail if the reason were not met): QA reads each chapter as a VMware administrator who is no developer, and marks each paragraph that is history, does not teach a step, or reads as generated text; the list is empty. QA reads the tutorial's contents page at 1,280 and 375 pixels.
  - Why: no pattern finds a slogan or a paragraph that teaches nothing, so a reader has to.
- T-WS-042e (anywhere, page test in isvara; the same test as T-CONTENT-022e in isvara's content.md, written once there): `/how-its-built` shows the six steps, each with a link to its page, and is no wider than the screen at 375 pixels.
  - Why: the author asked for an infographic in place of the second list.

### R-WS-044 The tutorial explains the software practice that an agent's reports name

Why: the agent's reports and pull requests use words of application teams: journeys, Lighthouse, continuous integration, linters, scanners, previews. A VMware administrator is no application developer and cannot judge a report in words never explained. The tutorial teaches the method but explained none of these words, and the words "branch" and "pull request" had no explanation either.

Source: the author, 2026-12-05 ([round 8](../author-input/interview-round-8.md), section Software practice in the tutorial): "Add knowledge like this to the SDD software development tutorial. VMware admin unlikely to know as they are not application developers."; R-WS-017; R-WS-035; R-WS-042; DESIGN-7.

Milestone: M4.

- Given the tutorial in [tutorial/](../../tutorial)
- When a VMware administrator who is no developer reads the chapter that holds each topic
- Then the chapter Test plan and traceability explains the journey test and Lighthouse with the limits a requirement may set
- And the chapter Checks explains continuous integration, the linter, the type check, the build, the build gate, the dependency audit, Dependabot and CodeQL, and says that a clean scan proves nothing is safe
- And the chapter Slices and sessions explains the branch, the pull request and the merge
- And the chapter Making it public explains the preview deployment and the root directory
- And each term has one analogy from infrastructure work, and the contents page of the tutorial holds a table that links each term to its chapter
- And the text holds no ID, no project name and no history, and passes the checks of R-WS-042

Test scenarios:
- T-WS-044a (anywhere, automated by [`tools/tutorial_check.py`](../../tools/tutorial_check.py)): each term of the list sits in bold or in a heading of its chapter; a planted chapter that lacks one fails and names it, and the real chapters pass.
  - Why: a later rewrite cannot drop a term unnoticed.
- T-WS-044b (anywhere, manual by QA, would fail if the reason were not met): QA reads the four sections as a VMware administrator and marks each term whose analogy does not help, each fact that is wrong, and each term used before it is explained; the list is empty.
  - Why: no script judges whether an analogy teaches.

### R-WS-045 A pull request that changes only wording needs no roadmap line, and the style check covers the wording folder

Why: the author edits the site's wording by hand in the GitHub web editor, and a wording change is no milestone work. The ledger asks every pull request for a `Roadmap:` line, so a one-word fix would fail until someone writes a reason. The style check treats a folder it does not list as no text for people, so the wording files would go unread by it.

Source: the author, 2026-12-05 and 2026-12-06 ([round 8](../author-input/interview-round-8.md), section Wording kept apart from code): "My changes are limited to text (wording)."; R-WS-006; R-WS-023; DESIGN-4.

Milestone: M4.

- Given a pull request of isvara whose changed files all sit under [`build/website/wording/`](https://github.com/e1-rahabok/isvara/tree/main/build/website/wording)
- When the roadmap ledger checks its description
- Then the check passes with no `Roadmap:` line, and the daily list does not name the pull request when it merges
- And a pull request that changes any file outside that folder still needs its `Roadmap:` line, so a wording edit cannot carry other work with it
- And the ledger reads the changed files from the pull request, with the read-only token it already holds, and fails the run when it cannot read them, never passing a pull request it could not judge
- And [`tools/style.py`](../../tools/style.py) lists [`build/website/wording/*`](https://github.com/e1-rahabok/isvara/tree/main/build/website/wording) of isvara among the files that people read, with the rules for people, and the check runs on them in every pull request
- And [`style-baseline.yaml`](../../style-baseline.yaml) takes no problem of those files: the wording folder starts clean

Test scenarios:
- T-WS-045a (anywhere, automated by the test of [`tools/roadmap_ledger.py`](../../tools/roadmap_ledger.py)): a fixture pull request with no `Roadmap:` line and one changed file [`build/website/wording/home.md`](https://github.com/e1-rahabok/isvara/blob/main/build/website/wording/home.md) passes; the same with a second changed file `build/website/site-logic/x.ts` fails and names the line; the same with the file list unreadable fails.
  - Why: the exemption must not let other work through, and must not pass a pull request it could not judge.
- T-WS-045b (anywhere, automated by the test of [`tools/roadmap_ledger.py`](../../tools/roadmap_ledger.py)): a fixture merged pull request that changed only wording files, with no line in ROADMAP.md and no `Roadmap: none`, is not listed by the daily check; one that also changed a code file is listed.
  - Why: the daily list would otherwise fail the workspace's `main` for each wording edit.
- T-WS-045c (anywhere, automated by [`tools/test_style.py`](../../tools/test_style.py)): a planted flagged phrase in a fixture [`build/website/wording/home.md`](https://github.com/e1-rahabok/isvara/blob/main/build/website/wording/home.md) of isvara fails the style check and names the file; the same phrase in [`build/website/book/books/part-1.md`](https://github.com/e1-rahabok/isvara/blob/main/build/website/book/books/part-1.md) does not fail.
  - Why: the wording is read by visitors, and the Book's text is the author's own.

### R-WS-043 A branch ends with its pull request

Why: the branch cleanup deleted only branches that `main` holds, so a branch whose pull request was closed unmerged, and a test branch that never had one, stayed for ever, and a thread asked the author which to delete. Branches are Claude's own work (the author, [round 8](../author-input/interview-round-8.md), section Branches are Claude's responsibility).

Source: DESIGN-28; the author, 2026-12-04 ([round 8](../author-input/interview-round-8.md), section Branches left behind by closed pull requests and test branches): "How to prevent you from creating branches you don't clean up?" and "You're The Architect. Do what you think makes sense". It changes the author's earlier line of 2026-11-28, "Normally we delete only if they are not ahead.", for the branch whose commits a closed pull request holds.

Milestone: M4.6.

- Given a branch other than `main` in any of the five repositories
- When its last commit is the last commit of a closed pull request of the same repository, merged or not, and no open pull request has the branch as its head
- Then the branch cleanup deletes it, and the run lists it with its last commit and the pull request's number
- And the commits stay in the closed pull request, which GitHub keeps as `refs/pull/<number>/head`, so the branch is made again with `git push origin refs/pull/<number>/head:refs/heads/<branch>`
- And a commit pushed to the branch after its pull request closed is on no pull request, so the branch stays and counts as a branch with no pull request
- Given a branch ahead of `main` that no pull request holds
- When its last commit is more than 24 hours old
- Then the run of the daily schedule, of a push to `main` and of a manual start fails, and names the branch, its last commit, its age and the pull request to open
- And a branch with a recent last commit is listed as waiting
- And a run on a pull request lists such branches and fails nothing, so one stale branch blocks no merge
- And the cleanup deletes no branch that no pull request holds, because its commits would be lost
- Given a session of any role pushes a branch, a test branch included
- Then it opens the branch's pull request in the same turn, and closes the pull request when the work ends without a merge, and so the cleanup deletes the branch ([git-and-merging.md](../../method/git-and-merging.md), rule 16 of CLAUDE.md)

Test scenarios:
- T-WS-043a (anywhere, automated by [tools/test_branch_cleanup.py](../../tools/test_branch_cleanup.py), against a fake GitHub): a branch ahead of `main` whose last commit is the head of a closed unmerged pull request is deleted and listed with the pull request's number; the same with a merged pull request whose merge left the branch ahead; a branch with an open pull request is kept; a branch whose pull request closed and which holds a later commit is kept.
  - Why: the case the author reported, a branch left by a closed pull request, must go, and a branch with an unsaved commit must not.
- T-WS-043b (anywhere, automated by the same file): a branch ahead of `main` with no pull request and a last commit 25 hours old makes a run fail and names it; with a last commit 2 hours old the run lists it as waiting and passes; on a pull request run neither fails; the branch is deleted in none of these cases.
  - Why: a test branch with no pull request is found and named, and never deleted with its only copy of the commits.
- T-WS-043c (anywhere, manual, once after the first run in each repository): open a pull request from a test branch with one commit, close it unmerged, start the cleanup by hand; expect the branch gone and the run to name the pull request. Then run `git push origin refs/pull/<number>/head:refs/heads/<branch>` and expect the branch back with the same commit.
  - Why: the promise that a deleted branch is restorable holds only if GitHub keeps the closed pull request's commits.
- T-WS-043d (anywhere, manual by QA): read the instructions that session roles read and find the line that tells a session to open a pull request for every pushed branch and to close it when the work ends.
  - Why: the prevention is the session's own habit, and the check only catches a miss.

### R-WS-046 A requirement that waits for after release 1.0 is named in the roadmap

Why: twelve requirements said "after release 1.0" in their Milestone line and ROADMAP.md did not name them, so the plan on one page hid work that waits. A ruling that moves or defers work changed the requirement and left the roadmap behind.

Source: the audit of the roadmap, 2026-12-06; the author, 2026-12-06 ([round 9](../author-input/interview-round-9.md), section A ruling that moves work updates the roadmap): "Why do you need my approval for this? We're in the SDD mode right? You come to me for requirements, scope, money, etc. This seems to be a design decision?" Scope for each of the twelve comes from SCOPE-17 and SCOPE-18 and the Milestone lines of the requirements, and no new scope is added.

Milestone: M4.6.

- Given a requirement in any repository whose Milestone line says "after release 1.0"
- When its ID is in no line of the section After release 1.0 of ROADMAP.md, single or inside a range such as "R-ADP-013 to R-ADP-017", and it is on no exemption list in [tools/roadmap_coverage.py](../../tools/roadmap_coverage.py)
- Then the check fails in CI and names the requirement, its file and its title
- And each exemption holds a reason, and the list is empty when the check is written
- And a repository that CI does not read is reported as not run, never as checked
- Given a ruling that moves, defers, adds or drops work
- Then the same pull request edits ROADMAP.md ([roles-and-order-of-work.md](../../method/roles-and-order-of-work.md))

Test scenarios:
- T-WS-046a (anywhere, automated by [tools/test_roadmap_coverage.py](../../tools/test_roadmap_coverage.py)): a fixture requirement with the line "Milestone: after release 1.0" and an ID that the fixture roadmap's section After release 1.0 does not hold fails and names the ID; the same ID named singly, or inside a range, passes; the same ID named only in a milestone section fails.
  - Why: the planted gap must fail, and the clean case must pass.
- T-WS-046b (anywhere, automated by the same file): a requirement of another milestone, or one that mentions "after release 1.0" outside its Milestone line, is not listed; an exemption with no reason fails; a repository not read is reported as not run.
  - Why: the check must not fail work that is in a milestone, and must not claim a repository it did not read.
- T-WS-046c (anywhere, manual by QA): run `python tools/roadmap_coverage.py --repos agent-e2 PCM-Adapter private-cloud-manager isvara` on the pull request's branch and expect 0 problems; remove one of the twelve IDs from the section After release 1.0 and expect it to fail and name it; restore it.
  - Why: the real files, not the fixture, show the check finds the gap the audit found.


### R-WS-047 The tutorial changes in step with the method

Why: the tutorial teaches the method, and the method changes every few days. Nothing tied the two together: the rules template compared only section headings, so the core could drop from 22 rules to 12 and the tutorial still said 22. Rules added since the tutorial's last full pass were missing from it: the roadmap edit that a ruling causes, the pull request that every branch ends with, the attempt before an ask, the record of each ruling, the facts of the field and the cap on the core. A promise to update the tutorial has no trigger, so a check carries it.

Source: the author, 2026-12-06 ([round 9](../author-input/interview-round-9.md), section The tutorial follows each change of the method): "Every time you improve, do you also add to the SDD Tutorial? Does the tutorial also cover the actual rules set in claude.md?"; R-WS-017; R-WS-034; DESIGN-22

Milestone: M4.6.

- Given each numbered rule of CLAUDE.md and each file of [method/](../../method)
- When any of them changes, or a new one is added
- Then [tools/tutorial_check.py](../../tools/tutorial_check.py) fails in CI until [tools/method_tutorial_map.yaml](../../tools/method_tutorial_map.yaml) holds an entry for it with the hash of its current text
- And each entry names the chapter phrases that teach it, and the check fails when a phrase is missing from its chapter
- And an entry that skips a source holds a reason
- And a change of wording that leaves the words alone does not change the hash

Test scenarios:
- T-WS-047a (anywhere, automated by [tools/test_tutorial_check.py](../../tools/test_tutorial_check.py)): a changed rule, a rule or file with no entry, a phrase missing from its chapter, an entry with no phrase and no skip, and an entry for a removed source each fail and name the source; a changed rule prints its new hash; a matching map passes.
  - Why: each way the tutorial can fall behind must fail, and the clean case must pass.
- T-WS-047b (anywhere, a fresh reviewer given CLAUDE.md, method/ and the tutorial): lists each rule and the chapter section that teaches it; a rule with no section fails.
  - Why: the phrases prove a chapter holds a word, and a reader's pass proves it teaches the rule.

### R-WS-048 The tagline rule is checked on the tutorial's text at the source

Why: the heading "Day fifteen: one page, seven rulings" passed every workspace check and then failed the page-tagline check of isvara.io (R-WS-039), which blocked the site's copy of the tutorial. The workspace held the text and did not read it by the site's rule.

Source: the project chat, 2026-12-06, the coordinator's instruction to check tutorial text at the source; R-WS-039; R-WS-047; DESIGN-22.

Milestone: M4.6.

- Given a tutorial chapter, tutorial/README.md, the teaching guide or a file of tutorial/templates
- When a heading, a paragraph line or a list line of nine words or fewer sets one counted group beside another, joins two verbs with "&", or chains words with arrows
- Then [tools/tutorial_check.py](../../tools/tutorial_check.py) fails in CI and names the file, the line and the rule
- And code, tables and quotations are not read
- And the check reads an arrow chain of three or more capitalised words at any length, which is stricter than the site's check on a long chain

Test scenarios:
- T-WS-048a (anywhere, automated by [tools/test_tutorial_check.py](../../tools/test_tutorial_check.py)): the refused heading, a counted pair in a list line, a verb pair and an arrow chain each fail; a full sentence, a short line with no counted group, code and a table row pass; a line of nine words fails and one of ten passes; a long arrow chain fails; a file of tutorial/templates is read.
  - Why: the check must catch what the site refuses and must not read what the site does not.

### R-WS-049 A page says each thing once, in short plain sentences

Why: the pages still read as generated text after the rule against slogans and taglines (R-WS-039). They explain their own layout ("To branch, pick a topic of another path at the left"), give a title a kind and a count ("Performance: a course in five lessons"), and label single items ("A point of the grid"). The word list finds only the strings it lists, so a new line of the same kind passed.

Source: the author, 2026-12-07 ([round 10](../author-input/interview-round-10.md), section Plain text on every page): "AI-speak, LLM-lese. I notice Claude is verbose. It adds unnecessary texts and longer sentence."; the three examples in that section; R-WS-039; DESIGN-7.

Milestone: M4.

- Given every page and every text file of isvara that a person reads, except the Book's text and Agent E2's export text, which stay as they are (CONSTRAINT-11)
- When the site is built
- Then the title of a page, a course or a section is the plain name of its subject, with no kind, count or pattern added ("Performance Management", not "Performance: a course in five lessons"); the title of an operation's course is "<Operation> Management" and the title of an object's or a technology's course is the topic's name in the Book (Claude's design, in round 10)
- And no line only restates its heading or names the kind of the item beside it ("A course", "A point of the grid", "Reads in the Book")
- And no sentence describes the page's own layout, the order of its parts or how to use it ("at the left", "below", "one page for each lesson", "in a teaching order")
- And a sentence of the page's own text has at most 25 words, and 20 is the aim (Claude's design, in round 10); a longer one is split or cut
- And the page holds no filler word of the list `page_phrases` in [flagged-phrases.yaml](../../writing/flagged-phrases.yaml), which gains these words in the last pull request of the page groups and not before, so that isvara's build passes while the pages are fixed (the words "simply", "easily" and "actually" and their kind)
- And a sentence of eight words or more that stands on three pages or more is cut or kept on the page that needs it; the colour key in the text version of a picture is a label and may repeat, because every picture names its own colours (R-WS-052)
- And the check `check:page-brevity` fails the build with the page, the line and the rule; a file of allowed exceptions names each existing page and its count, and each pull request that fixes a page lowers it, until it is empty
- And a reader, not a pattern, judges what no pattern finds: QA reads each changed page as its reader and lists each line that adds nothing

Test scenarios:
- T-WS-049a (anywhere, automated by [`qa/check-page-brevity.mjs`](https://github.com/e1-rahabok/isvara/blob/main/qa/check-page-brevity.mjs)): a planted page with the title "Performance: a course in five lessons", one with a line "A course" above its title, one with "one page for each lesson", and one with a sentence of 30 words each fails and names the page, the line and the rule; a page with the title "Performance Management" and sentences of 15 words passes. The filler words stay with the page-tagline check, which reads the list `page_phrases`.
  - Why: each kind of line the author marked must fail, and the plain case must pass.
- T-WS-049b (anywhere, manual by QA): QA reads every page of one page group as a visitor and lists each line that adds nothing; the list is empty, or each line is in the pull request as left on purpose with its reason.
  - Why: no pattern finds a line that merely restates its heading.

### R-WS-050 A text is written in the voice of its kind, and a fresh reader tests it

Why: the author marked the same fault about ten times in a few months. Each fix removed the lines the author quoted, or added a word to a list, and the next text had the same fault. The cause is a draft cut to a word limit: the subject, the reason and the example go first, every sentence that stays is correct, and the reader cannot say what the paragraph tells them to do. No pattern finds that. A reader does.

Source: the author, 2026-12-23 ([record](../author-input/2026-12-23-writing-voices.md)): "Can you acquire a Technical Manual skills first before making yet another attempt?", "I made it sound like E1 himself is explaining face to face." and "The flow flies should not be a conversation. It's closer to a step by step technical guide."; "Why do you think a documentation for human and for LLM should be written with the same English language style?"; "Ensure they do not duplicate."; "Agent E2 is the only repo with markdown files for LLM. All other repositories do not need as they only serve human readers."; R-WS-006; R-WS-039; R-WS-049; DESIGN-7.

Milestone: M4.

- Given a new or rewritten chapter, flow or document of the five repositories
- When it is written
- Then it follows the voice that [writing/voices.md](../../writing/voices.md) names for its kind: Voice A (personal, the author explaining to you) for a chapter that explains an idea, Voice B (technical, for people) for technical text that a person reads, with its procedure rules for steps and its description rules for the rest, and Voice C (technical, for a model) for a knowledge file that a model gets in pieces; the steps of a flow take Voice B, because the author checks them, and each bullet still makes sense alone, because the model follows them
- And [writing/voices.md](../../writing/voices.md) is the only place that holds the rules of Voice A and Voice B, and agent-e2's [writing.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/writing.md) is the only place that holds the rules of Voice C, because Agent E2 is the only repository with text for a model
- And no rule stands in two of these three files: a rule for every text is in [writing/README.md](../../writing/README.md), and the other two hold only what is particular to their text
- And Claude is sent to the voices by the task file [method/writing.md](../../method/writing.md), which CLAUDE.md names, and by [writing/README.md](../../writing/README.md); the repositories hold no skill for it
- And things that belong together stand in one group, with one line for each member, and the line says what separates it from the others
- And the file copies no text of the ASD-STE100 standard, whose owner forbids it; it gives rule numbers and its own wording
- And a chapter or a flow is read before its merge by a fresh reader, who has seen neither the request nor the sources and writes one sentence for each paragraph or step
- And a paragraph whose sentence is wrong, or that the reader had to guess, is rewritten and read again
- And a rewrite keeps every number, name, condition, link and branch of the text it replaces

Test scenarios:
- T-WS-050a (anywhere, a fresh reader for each changed chapter or flow): the reader's sentence for each paragraph matches what the writer meant, and the reader's list of guesses is empty.
  - Why: the fault is a paragraph that reads well and tells the reader nothing, which only a reader can show.
- T-WS-050b (anywhere, manual by QA): QA compares the numbers, names, links and branches of the old and the new text, and finds no difference outside the ones the pull request names.
  - Why: a smoother sentence that lost a condition is worse than the sentence it replaced.
- T-WS-050c (anywhere, manual by QA): QA reads [writing/README.md](../../writing/README.md), [writing/voices.md](../../writing/voices.md) and agent-e2's [writing.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/writing.md) side by side, and finds no rule in two of them.
  - Why: two copies of a rule drift apart, and the reader does not know which one holds.

### R-WS-051 A change of the tutorial reaches isvara's copy by itself

Why: isvara.io shows a copy of the tutorial, pinned to one workspace commit, and isvara's CI fails when the pin is not the newest commit that changed the tutorial (R-WS-034, T-WS-034d). Each tutorial change in the workspace therefore turns the check red in isvara at once, and it stays red for every isvara pull request until someone runs the sync. On 2026-12-23 the pin went stale twice in one morning (after 2e119ee, then after 23efd34), and it blocked three pull requests that did not touch the tutorial: the site wording, and two Dependabot updates. Nothing in the method names who re-pins, so the gap showed only as a red check.

Source: the author, 2026-12-23, in the project thread: "There should be no gaps that is unmanaged as we can forget them."; R-WS-034; R-WS-024; DESIGN-34.

Milestone: M4.6.

- Given a pull request that changes [tutorial/](../../tutorial) or [images/](../../images) merges into the workspace's `main`
- When isvara's pin names an older commit than the newest one that changed those folders
- Then within one hour a pull request exists in isvara that runs `npm run sync:tutorial` at that commit, and changes only `book/tutorial/` (the chapters and `pin.json`) and `public/tutorial/`
- And isvara's own workflow opens it, with isvara's own token and no credential of the workspace, from a scheduled run, a run on demand and a run on each push to isvara's `main`
- And it opens no second pull request while one is open, and it moves that one to the newer commit instead
- And the pull request names its roadmap line, and links the workspace commit it pins
- And it merges when its checks pass, with no QA pass: the hash check of T-WS-034d is the proof, and no file in it is written by hand
- And the check of T-WS-034d stays as it is, with no clause that accepts an older pin

Test scenarios:
- T-WS-051a (anywhere, automated in a test repository pair): after a commit changes a tutorial chapter in the workspace, the workflow opens one pull request in isvara within one hour, with the pinned commit named in its title and body; a pull request whose files lie outside `book/tutorial/` and `public/tutorial/` fails the run.
  - Why: the fault is a gap in time with no owner, so the test measures the time and the files.
- T-WS-051b (anywhere, automated): a second tutorial change while the pull request is open moves it to the newer commit and opens no other; with no change, no pull request opens.
  - Why: a pull request for each change would crowd the list and conflict with one another.
- T-WS-051c (anywhere, automated in isvara's CI): the pull request of T-WS-051a passes T-WS-034d on its own head.
  - Why: a re-pin that still fails the check solves nothing.

### R-WS-052 Six steps lead through the tutorial, each with one short page of pictures

Why: the tutorial held twenty chapters of equal weight and 38,000 words. A reader who is new to the subject met 23 entries in the sidebar, two rows of cards numbered 1 to 7 and two more lists of nine steps, and none of the numbers matched. People keep fewer than seven things in view. The detail is worth keeping, and it needs a short path above it.

Source: the author, 2026-12-27 ([record](../author-input/2026-12-27-spec-driven-development-steps.md)): "It has 20-steps. Humans normally prefer less than 7." and "Do you think it makes sense to enhance the visual so it's easier to digest the content? If yes, go ahead."; the author, 2026-12-26 ([record](../author-input/2026-12-26-build-your-ai-guide.md)), on colours: "Each color seems to be meaningless as 2 unrelated boxes can have the same color."; R-WS-017; R-WS-042; GOAL-6.

Milestone: M4.

- Given a reader in any field who is new to spec-driven development
- When the reader opens the tutorial
- Then six steps lead through it, in order: Set up the agent, Say what you need, Write the specification, Build one slice, Test before the merge, Correct and repeat
- And each step has one page in [tutorial/](../../tutorial) with the sections The steps, The example, Tips, Your result and Read more, in that order
- And each step page holds at most 280 words outside its prompt and its section Read more, and two pictures, one of the steps and one of the example, each in a wide and a narrow drawing
- And the list in The steps says who acts, "You" or "With AI", at the start of each line
- And one example runs through the six pages: a script that lists virtual machines and a web page that shows them, told so that a reader from another field can follow it
- And [tutorial/steps.json](../../tutorial/steps.json) holds the order: each chapter stands in it once, before the steps, under one step, or in the group More, and the section Read more of a step page links to the chapters of that step
- And no chapter has a number, in its title, its file name or the text of a link to it
- And one colour has one meaning in every picture of the tutorial: blue is You, orange is the AI agent at work, green is a file that says what is true or wanted (the rules, the brief, the specification), grey or white is everything else, such as the scripts, checks and pages that are built and the data they pass on; the key under or above a picture names each of the three that the picture uses
- And no page promises a result or a time

Test scenarios:
- T-WS-052a (anywhere, automated by [`tools/tutorial_check.py`](../../tools/tutorial_check.py), planted faults in [`tools/test_tutorial_check.py`](../../tools/test_tutorial_check.py)): a chapter missing from the step file or named twice, a step page over 280 words, with a missing section, one picture, a step with no "You" or "With AI", or a Read more that differs from the step file, and a title with a number each fail and are named.
  - Why: chapters are added over time, and a long list grows back one entry at a time.
- T-WS-052b (anywhere, automated by the same script): a picture of the tutorial with a colour outside the four, or with a role whose name is missing from its key, fails.
  - Why: a colour without a meaning was the author's complaint on Build Your AI, and the tutorial had the same fault.
- T-WS-052c (anywhere, a fresh reader given only the six step pages, before the merge): says in one sentence what to do in each step, and names each word that no page explained; the reader's findings are answered in the pull request.
  - Why: a short page can lose the sentence that made it clear.
