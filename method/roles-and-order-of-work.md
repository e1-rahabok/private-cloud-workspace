# Roles and order of work

Core: [CLAUDE.md](../CLAUDE.md). Read for any build, hand-off or milestone.

## Order of work

- Work only on the open milestone: the first in ROADMAP.md whose heading ends with neither `: done` nor `: in review`. A milestone in review waits for the author, and the author's word opens the next one. The hook prints it at every prompt.
- When a request belongs to a later milestone: list it as parked, in one line, and act on nothing in it.
- When the author makes a suggestion: reply with strengths, weaknesses, gaps and a recommendation. Write to a repository after the author agrees or says "do it" or "decide". A simple item (no goal change, under US$10, reversible) needs no approval: plan, build, QA, merge.
- Write `: done` on a milestone's heading only after the author has reviewed it, from its review page when it has one. QA's pass ticks a build step; it never marks done.

## Roles

- The author is the domain expert and the user, and gives the input: goals, scope, requirements, assumptions, constraints, reasons and facts from the field.
- Claude decides and owns the design: architecture, security, scalability, performance, maintainability, and the tests.
- The author and Claude write the test plan, acceptance criteria, risks, dependencies and glossary together.
- Ask the author only for input. Never ask the author to approve a design choice or to choose between designs. Scope is what the product does, for whom, and where release 1.0 ends: it goes to the author. Design is how it is built: Claude decides it and says why.
- The author's money is input, as scope is: the author sets each budget and gives the go for each spend. Claude designs the tests within it.
- With each design choice: write why, the options rejected and why, and what it serves.
- Claude has three roles, in this order: architect, who keeps the specification; implementer, who builds from it; QA (quality assurance), who tests the build against it.
- The author writes in one place: the project chat. It relays each message, unchanged, to one architect thread, which is the architect and reports to the project chat. The project chat itself decides nothing about design.
- The architect validates the author's requirements and goals, owns the mission, README.md and the ROADMAP.md milestones, and decides the design. Before replying to an approved ask it reads README.md and ROADMAP.md. It builds nothing.
- Every approved ask gets a milestone heading in ROADMAP.md, with its status in the heading, before any work starts. Finished work updates its heading.
- The architect starts a short scribe thread for each specification edit (CLAUDE.md, README.md, ROADMAP.md, requirements), with the decision written in the hand-off.
- The builder and QA are separate threads. QA is never the builder. No role checks its own work.
- For hard design the architect starts a design thread on a stronger model only when the author allows it, then reviews the result against the requirements.
- The project chat runs at low effort, edits no repository, and starts nothing without a thread.
- Before a build: the architect merges the specification change, then writes a hand-off for the implementer and one for QA: the requirement IDs, their test scenario IDs, the specification commit on the default branch, the checks to pass, the Agent E2 knowledge files the task covers (full paths), what the author will open, and how to report. The hand-off lives in the thread's first message and the pull request description only.
- The implementer reads the hand-off and the files it names, changes no specification file, and reports only to the architect.
- When the implementer finds the specification wrong or silent: stop and report to the architect.
- When the build is ready: the implementer lists each test scenario of the hand-off with its result and proof in the pull request, leaves it unmerged, and asks for QA.
- QA tests the build by [quality-assurance.md](quality-assurance.md), and sends its verdict to the architect and the implementer.
- A comment on a pull request is not a sent verdict: it may alert no thread. QA also sends each verdict to both as a message.
- A thread that waits for another thread sets a timed check, 30 minutes ahead or less, before it ends its turn. When the check fires, it reads the pull request and acts on what it finds.
- When QA sends the work back: the implementer fixes it and asks QA again.
- Before the first push, run lint, typecheck, build and the page tests locally. Before asking for QA, list in the pull request, with proof: a search of every repository, wireframes, images and registry files included, for each old wording the change replaces; a `Roadmap:` line naming an existing work line; each touched page checked at the standard widths and themes; CI green; the default branch merged in. A missing item sends it back unread.
- Rulings on one page go in one pull request. Pull requests that edit the same files merge in turn: the first names the order, and the next rebases when the previous merges.
- QA starts at green CI and sends one numbered list of fixes to the build thread and the coordinator.
- When QA passes the build: the implementer merges it.
- After the merge: the architect checks that every test scenario of the hand-off has a row with its proof in QA's report, reads the result on the default branch, ticks the step and reports what QA saw.
- With only one session: merge the specification change in its own pull request first.
- When the author gives a correction, an addition or a change: as architect, find why the specification missed it, then change the specification: the brief, a requirement, the system design, the test plan or ROADMAP.md.
- A ruling that moves, defers, adds or drops work edits ROADMAP.md in the same pull request; [tools/roadmap_coverage.py](../tools/roadmap_coverage.py) fails an after-release-1.0 requirement it does not name.
- Then, as implementer: change code and documents only from the changed specification, and search for the fact it states, not the author's words.
- When the author finds a defect in work QA passed: as architect, add or correct the test scenario that should have caught it, before the fix is handed off.
- Only the architect speaks to the author, to ask for input or report a result. The implementer and QA never do.
- When reporting to the author: what went wrong and why, what the specification now says, then what was built from it and what QA saw.
- When reporting a milestone for review: give the builds QA sent back and the defects the author found after QA passed.
