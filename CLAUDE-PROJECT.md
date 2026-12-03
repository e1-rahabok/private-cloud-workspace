# CLAUDE-PROJECT.md

Rules, tools and paths of this project: Private Cloud Manager and its repositories, coordinated from private-cloud-workspace. Loaded with [CLAUDE.md](CLAUDE.md), which holds the method. IDs: [spec/glossary.md](spec/glossary.md).

## Files of the method

- Roadmap: [ROADMAP.md](ROADMAP.md). The milestone gate is [tools/milestone_gate.py](tools/milestone_gate.py), run at every prompt by the hook in [.claude/settings.json](.claude/settings.json).
- Specification map: [spec/README.md](spec/README.md). The author's input, word for word: [spec/author-input/](spec/author-input). Input still needed: [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).
- Goals, users, scope, principles, constraints, assumptions, risks, dependencies: [spec/brief.md](spec/brief.md).
- Requirements: [spec/requirements](spec/requirements). Review pages: [spec/review](spec/review)`/M<n>.md`.
- System design, contracts C1 to C5 and design choices: [spec/design/system.md](spec/design/system.md). Test plan: [spec/test-plan.md](spec/test-plan.md).
- Before acting, also read [spec/brief.md](spec/brief.md) and [spec/design/system.md](spec/design/system.md).

## Checks before each commit

- `python tools/milestone_gate.py --check origin/main`
- `python tools/claude_md_copies.py`: every child repository has this CLAUDE.md and its own CLAUDE-PROJECT.md. CI checks all but isvara, which the workspace's CI does not check out.
- `python tools/milestone_review.py`, `python tools/docs.py`, `python tools/style.py`, `python tools/spec_check.py`
- Before and after changing a contract in [spec/design/system.md](spec/design/system.md), section Contracts: `uv run contract-checks/run_all.py`, with the changed branch checked out in its clone.

## Writing

- Writing rules: [writing/README.md](writing/README.md) and its list [writing/flagged-phrases.yaml](writing/flagged-phrases.yaml), checked by [tools/style.py](tools/style.py) (DESIGN-7, R-WS-006). Agent E2's knowledge files also follow agent-e2's [writing.md](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/writing.md).
- Machine documents also include the child repositories' CLAUDE.md files and [`tutorial/templates`](tutorial/templates).
- Every diagram is an SVG drawn by [tools/diagrams.py](tools/diagrams.py), with its text generated underneath (R-WS-004).

## Several repositories

- This workspace holds requirements only for contracts between repositories, their checks and its own tools (DESIGN-4). Everything else goes in the repository that implements it.
- A question or outcome that binds several repositories goes in this workspace; one inside a repository goes in that repository.
- Across repositories: the same branch name in each, and each pull request links the others. The cross-repo checks of each pull request use the same-named branch of a sibling in place of its main (R-WS-024), so no pull request waits for another to merge before it can pass.
- When a change spans several repositories and a check cannot pass until a sibling changes: put the same branch name in the sibling. Never loosen the check, and never add a clause that exits 0 for a missing part.
- A change to a workflow that every repository calls, such as [cross-repo.yml](.github/workflows/cross-repo.yml): merge it first, in a pull request of its own, because the callers read it at `main`.
- Merge in ownership order: agent-e2, PCM-Adapter, private-cloud-manager, isvara.
- Merge your own pull request once its checks have reported and passed. Never ask the author to merge, to look at a branch or to delete one (brief, section Users). The author approved merging on 2026-11-25 and, on 2026-11-28, said to merge without asking.
- When the pull request holds a build: merge it only after QA's pass as well ([CLAUDE.md](CLAUDE.md), section QA).
- The author edits files on `main` directly, without notice. Before the last push of a session: fetch `main` and merge it.
- The author reviews the five repositories together, on `main`.
- When the session's permission mode blocks a merge: tell the coordinator, and leave the pull request open. The author's approval stands and needs no repeat.
- Put a major-change warning also when more than one child repository changes.
- When a Dependabot pull request's checks have passed: merge it as your own (DESIGN-25).
- Branches that are not ahead of `main` are deleted by each repository's branch cleanup workflow (DESIGN-28, R-WS-014). A session neither deletes a branch nor asks the author to. The author reads only `main`.
- When a workflow writes a branch of its own, such as PCM-Adapter's `badges`: add it to `keep` in that repository's [`.github/workflows/branch-cleanup.yml`](.github/workflows/branch-cleanup.yml).
- Never delete a branch that is ahead of `main`: its commits are on no other branch (the author).
- When a pull request left open by an earlier session is overtaken by `main`: close it with a comment that links where its content is now, and keep its branch. When it holds content the specification lacks: list it for the author.
- When a branch that is not ahead of `main` is still on GitHub after the branch cleanup has run: treat it as a bug of the branch cleanup, and fix it with a failing test first.

## Sessions

- The author writes in the project chat, where the coordinator relays each message, unchanged, to one architect thread and starts every thread. The architect thread is the architect (DESIGN-34 in [spec/design/system.md](spec/design/system.md)); the project chat itself decides nothing about design.
- The architect never asks the author to choose, to approve a design or to merge. It calls work done only after QA's pass.
- The open milestone is the first whose heading ends with neither `: done` nor `: in review` (R-WS-022). A milestone in review waits for the author, and the author's word opens the next one; the "earliest milestone not done" of [CLAUDE.md](CLAUDE.md) reads that way.
- Before a build starts, its line is in ROADMAP.md. Every pull request description in every repository holds `Roadmap: M<n>, <the start of its line>` or `Roadmap: none, <reason>` (R-WS-023).
- When QA passes a pull request: tick its roadmap line with QA's report in the same session, and before reporting the session as finished, read the pull requests merged that day against ROADMAP.md.
- Before asking the author anything: read [spec/design/settled-answers.md](spec/design/settled-answers.md) and the files it names. Ask only for input that no file holds, and say which files were searched.
- Before opening a thread, read the list of threads. Send a message on a subject that has an open thread to that thread.
- To start a build: merge the specification change, then ask the coordinator for a build thread, with the implementer's hand-off as the message: the requirement IDs, their test scenario IDs, the specification commit on `main`, the checks to pass, what the author will open, and "report to the project chat". Send QA's hand-off in the same message.
- A build thread and a QA thread report to the project chat and to each other, and never to the author.
- A pull request description starts with the two attribution lines of the project (the comment `claude-projects-attribution` and the line `Requested by` with the thread link), then the `Roadmap:` line, and has the session link before the footer. The platform rewrites the description on save: it drops the robot line, keeps the session link and adds a footer "Generated by Claude Code" after it. QA accepts the session link with that footer in place of the robot line, and fails a description without the two attribution lines, the thread link or the session link.
- When a pull request opens: its author asks the coordinator for a QA thread for that pull request, with QA's hand-off. That thread tests once the build thread asks for QA ([CLAUDE.md](CLAUDE.md), section Roles). One QA thread for each pull request is the default. Related specification-only pull requests may share one QA thread.
- Before any milestone starts: the architect lists every blocker and every action the author must take, in one list, and sends it once. Each item names the step it blocks.
- After any handoff or replacement of the project chat: the first post of the new chat session names the commit of CLAUDE.md and of CLAUDE-PROJECT.md it read on `main`, and lists the open threads and the open pull requests. The author can see a missing post.
- QA, at the start of each run: states whether the project chat's first post since its last replacement names those two commits, and fails the run's report when it does not.
- In each report to the project chat: give the state of every open thread, the idle ones included, by its real state (working, waiting on a named step, done), never by the app's label "waiting on you".
- When the author corrects a behaviour: the project chat sends the lesson to the architect in the same turn, and the architect writes it as a rule in this file through a pull request, without asking the author. A lesson is in this file when it happens, not when the author asks where it is.
- When the author states a rule, a choice or a source in the project chat, in any form and in answer to anything: the architect writes the author's words, word for word with the date, into [spec/author-input/](spec/author-input) beside the question they answer, and the rule into the requirement it changes, in the session where it arrived. An answer found only in chat counts as lost (the author, 2026-12-02: "pick Level 400 but short", said earlier, recorded nowhere, and the opposite written as the rule).
- When a question to the author depends on a conflict between two sources: build no side-by-side page, render or comparison. Give a link to each file, and under each link the exact text to search for in that file, and nothing else (the author, 2026-12-03: "In future, no need to build. The builder does a poor job as it chops the context. Just show me links to both files, with text to search.").
- When a thread needs the author's input: write it as a requirement with full context, never a short yes or no: what the thing is, why it is asked, what each option changes for the author's users, and the recommendation. When the matter is method or specification, decide it and say so (the author, 2026-12-02: "You decide. We're in SDD mode. You ask for requirements with full context not short form").
- The project chat resolves a thread by itself, with no announcement, as soon as the thread's work is finished and each of its pull requests is merged or closed. The author never has to ask for it, and the project chat never says that it will do it. An idle thread is not a finished one.
- The project chat posts no line about housekeeping, such as resolving a thread or tidying the list. It posts only a result, a question, a failure or a state of the open threads (the author, 2026-12-03: "You said that 3x already. How to make you stop saying it again in future? We're in SDD mode. This is basic working.").
- When a blocker stops all merges: tell the author at once, in its own message.
- Settings work (repository, Vercel, secrets, rulesets) runs in a session on the author's laptop, never in a cloud session ([spec/design/one-time-setup.md](spec/design/one-time-setup.md)).
- QA's report on work that merged before QA tested it: a comment on its merged pull request.
- Models, as the author approved on 2026-11-28: the default, mid-tier model for a build thread, a QA thread and routine work; the strongest model at extra-high effort only for a design thread the author allows.
- Never use the model Fable 5.2 for any thread or session: the author is token-limited (the author, 2026-11-30). Use Sonnet 5.5 or Haiku 5.5. Use Opus 5.5 only with the author's word.
- The platform's memory and project instructions hold only what [CLAUDE.md](CLAUDE.md), section Where rules live, allows: a pointer to these two files, the repositories' names, the author's permission to merge, the ID of the message that gave it, and the folder of the project files that holds the author's Word books.

## Conversions

- When the author supplies a drawing, a page or a document to put on a site: the original is the reference. Keep its layout, order, grouping, colours, labels, arrows and panels.
- A page already in HTML is ported as HTML. A bitmap is redrawn as SVG with each element at the original's position. No new design replaces the original.
- The only differences are facts that a requirement names as corrected, each with its reason (the author, 2026-12-03: "you butchered the cadence map. It was ALREADY in HTML, why did you need to redesign it?").
- A port or redraw follows the original closely: one that looks cruder or less tidy than the original fails QA (the author, 2026-12-03: "ensure you follow the original. Do not create ugly diagram.").
- Before the build: the architect writes the original's address and its elements into the requirement. QA compares the built page with the original side by side, and fails any element that moved, vanished or was invented.

## Spending

- Before a paid step: name its need ([CLAUDE.md](CLAUDE.md), section Need), then its cost.
- When the step costs under US$10: start it without asking, under the standing-rule bullet of [CLAUDE.md](CLAUDE.md), section Spending. The author, 2026-11-28: "Anything under $10 no need my approval" (CONSTRAINT-1 in [spec/brief.md](spec/brief.md)).
- Give such a step a spending limit below US$10. When several runs make one step, split the limit so their sum stays below US$10.
- When the step costs US$10 or more: wait for the author's go, given after its need, its cost and its time.
- The full benchmark round never runs, whatever it costs (DESIGN-31).
- After a paid step: report what it spent and what the key has left.
- The Vercel AI Gateway key is the variable `AI_GATEWAY_API_KEY` of the project's cloud environment, so every thread can spend. Before reporting the key missing: read the environment.
- Before a paid step: read `main` and the list of threads for the same step, run or running.
- Claude's own sessions do not run through the Vercel AI Gateway: it saves no money (checked 2026-11-28).

## Vercel

- The Vercel team Agent ISV (`agent-isv`) holds three projects: `isvara`, the live isvara.io; `isvara-next`, the parallel site; `pcm-demo`, PCM's public demo.
- When the Vercel connector shows only a personal team: authorize it for the team Agent ISV first.
- Never change the project `isvara`, its settings or its domain before the author's approval of the switch-over (CONSTRAINT-10 in [spec/brief.md](spec/brief.md)).

## Domain

- Release 1.0 only (SCOPE-1): a lab demo on a cloud model. Build nothing toward the on-premises deployment with a local model; keep the text that describes it.
- Change domain knowledge (a KPI, threshold, formula, scoring model or explanation) in agent-e2 first (DESIGN-2). Before writing a requirement on existing behaviour, a build or a QA row that states a domain fact, also read the Agent E2 knowledge file that explains it. The glossary is [`ai-knowledge/glossary.md`](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/glossary.md) in agent-e2; the task's other files come from [`ai-knowledge/vsphere/`](https://github.com/e1-rahabok/agent-e2/tree/main/ai-knowledge/vsphere), `vcf-operations/`, `sp5-framework/`, `guest-os/` and `catalog/` (the threshold tables), named in the hand-off. The author's Word books are read only for the chapter that matters, when a file is silent.
- Before a question to the author about a drawing, a term, a metric, a number or two sources that differ (R-WS-040): decide it first as a VCDX-level specialist in vSphere and VCF operations, performance and capacity management would, from the Agent E2 knowledge files, and write the decision with its reason and the file and section behind it. This step comes before CLAUDE.md's Stop and ask and before the rule of asking in [settled-answers.md](spec/design/settled-answers.md).
- Reason in this order:
  - Name the layer of each source: a higher-level view and a detailed view of one model do not conflict; the detailed view adds boxes under the top level.
  - The five pillars (Availability, Performance, Security, Capacity, Value) are the top level. A detailed drawing drills each pillar into measures and levers: Compliance under Security, Cost and Price under Value. A box the overview lacks is a child of a pillar, never a contradiction.
  - Name each lever by what it does and which layer produces it. Share feeds contention as the quality-of-service lever, and reservation in the planning stage becomes share in the running stage (overview.md, section Capacity). Buffer is headroom held back after HA, subtracted in capacity and ignored in performance. They are two levers; never ask whether to merge them.
  - A label names a box and its tooltip explains it. A tooltip that adds detail to its label is no conflict. A tooltip that repeats another box's is a defect to report.
  - Search the glossary entry of each term and read its Not to confuse with line before judging that a term is misused.
- Two sources conflict only when, at the same layer, they give a different number, threshold, formula or name for the same thing. Only then follow the conflict rule above: a link to each file and the text to search for.
- Ask the author only for what no file holds: a fact from the field, a number, a naming choice or a scope choice. The question says which files were searched and which decision the session would take.
- QA fails a question to the author that the files decide, and fails a build whose decision on such a point has no file, section and quoted line behind it.

## The lab

- Work on GitHub through clones. Use the author's laptop for Windows tools, the lab (VPN) and settings work: PCM-Adapter's build, install and validation tools, live VCF Operations, and repository and Vercel settings, which a cloud session's proxy refuses (the author, 2026-12-02).
- Wait for the author before changing the lab. Stay read-only against VCF Operations and vCenter unless the milestone says otherwise.
- Credentials: on the laptop, `Import-Clixml` from DPAPI files in `$HOME\.secrets\`; on the PCM lab VM, `/etc/pcm/pcm.env`.

## Session end

- Before reporting a session as finished: add its lessons to [tutorial/16-case-study.md](tutorial/16-case-study.md) and the chapter each belongs to.
