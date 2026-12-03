# Proposal to trim the project rules

For the author's review. Nothing in this proposal is in force, and no rule is deleted until the author answers. It answers the author's message of 2026-12-03 about repeated promises of change ([record](../author-input/interview-round-8.md), section Repeated promises of change). Terms: [glossary](../glossary.md).

## Finding

- The author's guess is right: the rule files are too long for a thread to tell mandatory rules from secondary ones.
- No rule carries a rank. About 25 lines use the word "never", and each reads the same as a line about heading style.
- A promise made in a chat reply is not stored. The next thread starts blank and reads only files, so a promise that is not written as a rule or a check is lost.
- The rule that covers this exists: [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md), section Sessions, search "When the author corrects a behaviour". It is one of 27 bullets in that section, and it is written for the project chat and the architect only. A thread that does not find it promises and writes nothing.
- No rule forbids the promise itself.
- Not measured: how many promises were made. This thread cannot read the earlier threads. The record of the author's round 8 holds one case that was repeated three times.

## Sizes now

| File | Lines | Words | Rule lines |
|---|---|---|---|
| [CLAUDE.md](../../CLAUDE.md), the same in six clones | 170 | 2,991 | 118 |
| [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md) of this workspace | 127 | 2,902 | 86 |
| [private-cloud-manager](https://github.com/e1-rahabok/private-cloud-manager/blob/main/CLAUDE-PROJECT.md) | 29 | 409 | 14 |
| [agent-e2](https://github.com/e1-rahabok/agent-e2/blob/main/CLAUDE-PROJECT.md) | 100 | 2,350 | 68 |
| [PCM-Adapter](https://github.com/e1-rahabok/PCM-Adapter/blob/main/CLAUDE-PROJECT.md) | 77 | 806 | 9 |
| [isvara](https://github.com/e1-rahabok/isvara/blob/main/CLAUDE-PROJECT.md) | 673 | 8,747 | 87 |
| isvara-2, a byte-for-byte copy of isvara's file | 673 | 8,747 | 87 |

- Rule lines are the lines that start with a dash. PCM-Adapter writes its rules as paragraphs.
- A thread in this workspace reads 5,893 words before it starts. A thread in isvara reads 11,738.
- The six clones hold 41,907 words of rules in all. The same CLAUDE.md is 17,946 of them.
- 537 of the 673 lines of isvara's file describe the site's architecture. They are documentation, not rules.
- About 320 rule lines in all, with no marker for mandatory or secondary.

## Rules a tool already enforces

A rule that a tool enforces needs no prose in six files. One line names the tool.

| Rule | Tool | Prose to drop |
|---|---|---|
| Pull request names its roadmap line | roadmap ledger | [workspace](../../CLAUDE-PROJECT.md) and five child files |
| Ticked roadmap line holds a QA link | status check | [CLAUDE.md](../../CLAUDE.md), section Tests and checks |
| Requirement has a reason and a test | specification check | [CLAUDE.md](../../CLAUDE.md), section Requirements |
| Only the open milestone changes | milestone gate | explanation in [CLAUDE.md](../../CLAUDE.md), section Order of work |
| Merged branches are deleted | branch cleanup | four bullets in [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md) |
| Every diagram is drawn by the script | diagram check | one bullet in [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md) |
| Checks that run on every pull request | GitHub Actions workflows | lists in isvara, agent-e2 and private-cloud-manager |

Not enforced by any tool, so they stay as rules: QA passes before a merge, no role checks its own work, the specification changes before the code. Merge protection on `main` was not read in this audit.

## Rules that repeat

Each subject is written in several files. Each would be written once, in the file a thread reads for that subject.

- **Spending.** Search "Start a step that spends money only" in [CLAUDE.md](../../CLAUDE.md), "When the step costs under US$10" in [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md), "Start a paid step under US$10 without asking" in [agent-e2](https://github.com/e1-rahabok/agent-e2/blob/main/CLAUDE-PROJECT.md), and "Spending on Vercel AI Gateway" in the isvara, PCM-Adapter and private-cloud-manager files.
- **Read the open milestone first.** Search "No hook runs here" in the isvara and private-cloud-manager files, "No milestone hook runs here" in the agent-e2 and PCM-Adapter files, and "Before each reply on an approved ask" in [CLAUDE.md](../../CLAUDE.md).
- **Merging.** Search "Merge your own pull request" in [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md), "Always land the work on" in agent-e2, "When QA passes the build" in [CLAUDE.md](../../CLAUDE.md), and the row Merging in [settled-answers.md](settled-answers.md).
- **Asking the author.** Search "Before asking the author: search" in [CLAUDE.md](../../CLAUDE.md), "Before asking the author anything" in [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md), "Before asking the author, look up" in agent-e2, and "Rule of asking" in [settled-answers.md](settled-answers.md).
- **Writing.** Search "Text a person reads" in [CLAUDE.md](../../CLAUDE.md), "Writing rules:" in [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md), and "Before writing any text" in agent-e2.
- **Where rules live.** Search "Where rules live" in [CLAUDE.md](../../CLAUDE.md) and "The platform's memory and project instructions hold" in [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md).

## Contradictions and tensions

The first three contradict. The rest are tensions that a thread can read either way.

1. **When a milestone is done.** [CLAUDE.md](../../CLAUDE.md) says "heading only after the author has reviewed it" and also "The author's review of a step is optional". A step and a milestone are not told apart.
2. **Which milestone is open.** [CLAUDE.md](../../CLAUDE.md) says "Work only on the earliest milestone". [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md) says "The open milestone is the first whose heading ends with neither". They differ for a milestone in review.
3. **Where a question goes.** [CLAUDE.md](../../CLAUDE.md) says "add a question that asks for input" to the open questions file. [agent-e2](https://github.com/e1-rahabok/agent-e2/blob/main/CLAUDE-PROJECT.md) says "Questions for the author go in" its own questions file. [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md) says "write it as a requirement with full context".
4. **Spending.** [CLAUDE.md](../../CLAUDE.md) says "A step below the budget still needs the go". [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md) says "start it without asking" under US$10. The standing permission settles it, but the two lines read as opposite.
5. **File links in replies.** [CLAUDE.md](../../CLAUDE.md) says to leave out "file paths" in replies, and "Every file reference a link" under Writing. agent-e2 says "About a file: link it".
6. **Stop or go on without the lab.** [CLAUDE.md](../../CLAUDE.md) says to stop when "a test needs a system that cannot be reached". [PCM-Adapter](https://github.com/e1-rahabok/PCM-Adapter/blob/main/CLAUDE-PROJECT.md) says to report it as not run "and goes on".
7. **Design or scope.** [CLAUDE.md](../../CLAUDE.md) says "Never ask the author to approve a design choice" and also "Wait for the author's answer on any scope question". The line between design and scope is not written.

## Dated quotes inside rules

About ten rule lines carry the author's quoted words and a date. The quote is a record, so it belongs in the interview rounds. The rule keeps one line and a link.

- Search "always give context when you are asking" in [CLAUDE.md](../../CLAUDE.md).
- Search "AI-written pages for people still held" in [CLAUDE.md](../../CLAUDE.md).
- Search "You said that 3x already" in [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md).
- Search "Anything under $10 no need my approval" in [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md).
- Search "you butchered the cadence map" in [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md).

## Proposed structure

- **Mandatory core.** One file, [CLAUDE.md](../../CLAUDE.md), the same in every repository, 21 rules of one line each. Each rule names what checks it. A thread reads it fully before anything else. The existing copy check keeps the clones equal.
- **Task files.** A new folder [`method/`](../../method) in this workspace holds the rest, one file for each subject: roles and hand-offs, quality assurance, replies and questions, writing, spending, merging and pull requests, the project chat, conversions, the lab. The core names the file for each kind of task. A thread reads a file when its task matches.
- **Repository files.** Each [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md) holds only the rules of that repository, at most 40 lines. Runbooks and architecture move to documents named for what they hold.
- **Input from the diagrams builder.** Loaded rules are about 14,000 words and isvara's file is about 8,700 of them, mostly architecture notes. The builder recommends a mandatory block of under 15 lines at the top of each rules file, with one rule such as: decide domain questions from Agent E2 yourself, and ask only for facts no file holds. The draft core merges that rule into rules 6 and 7. It has 21 lines, and the size check would take the limit the author prefers, 15 or 40 lines.
- **Size check.** A new test fails when the core passes 40 lines or 700 words, or when a core rule has no named check. The core cannot grow back without a visible change.
- **Reminder at every prompt.** The hook that already prints the open milestone also prints the core. It costs about 700 tokens a prompt. Child repositories have no hook now and would get the same one.

## Draft of the mandatory core

1. Report only what is done and merged. Write no "from now on", "in future" or "I will make sure". Checked by: flagged phrases in committed text, QA reads each report.
2. When the author corrects a behaviour, open a pull request in the same turn that writes the rule or the check, and give its link. Until it merges, say the correction is not in force. Checked by: QA reads the thread.
3. Work only in the open milestone. Checked by: milestone gate.
4. Read README.md, ROADMAP.md and the files the task touches before acting. Checked by: QA reads the first message.
5. Start as a VMware Certified Design Expert. Read the Agent E2 glossary and only the knowledge files for the task, and list them in the first message. Checked by: QA reads the first message.
6. Take every VMware fact from an Agent E2 file. A fact with no file fails QA. Checked by: QA row for each fact.
7. Search the brief, requirements, glossary and settled answers before asking the author. Ask only for input no file holds. Checked by: QA.
8. Claude decides the design and says why. Never ask the author to approve a design, to choose between designs, to merge or to open a branch. Checked by: the author.
9. A question to the author says what the thing is, why it is asked, what each option changes, and a recommendation. Checked by: the author.
10. Change the specification first, then build from it. Never edit generated code by hand. Checked by: QA reads the whole change.
11. The architect, the builder and QA are separate threads. No role checks its own work. QA passes before a merge. Checked by: QA mark on each ticked roadmap line.
12. QA runs every test scenario itself and shows proof in each row. Checked by: the architect reads the report.
13. Never weaken, skip or delete a test or a check. A failure is a bug or a question. Checked by: QA reads the whole change.
14. One branch and one pull request for each change, with the attribution lines and one roadmap line. Merge when checks pass. Checked by: roadmap ledger, the automatic checks of the pull request.
15. Never commit or print a credential or a private address. Checked by: secret check, address check.
16. Wait for the author before changing the lab or deleting data. Never delete a branch that is ahead of main. Checked by: the author.
17. Spend under US$10 after naming the need. Wait for the author's go at US$10 or more. Report what was spent. Checked by: the author.
18. Use no model Fable 5.2. Opus 5.5 only with the author's word. Checked by: the author.
19. Text a person reads has plain words, no internal ID, code name or undefined abbreviation, no slogan, no "X, not Y". Checked by: style check, QA row.
20. Replies to the author use bullets and short sentences, no thanks or apology, and separate what is known, believed and not checked. Checked by: the author.
21. Platform memory holds only pointers. Every rule lives in a repository file. When work remains, end with the next prompt. Checked by: QA quotes the memory at each run.

The draft is about 530 words.

## Rule against promising a change

- Rule 1 and rule 2 above are the rule. A thread reports what is done and links it.
- What a tool can enforce: the flagged-phrase list gets "from now on", "in future", "going forward" and "I will make sure", so [tools/style.py](../../tools/style.py) fails them in any committed text. The hook of the reminder prints rules 1 and 2 at every prompt.
- What no tool can enforce: the text of chat replies. No tool scans them. QA reads each thread's reports, and the author sees a promise that has no link.
- This proposal makes no claim beyond that.

## Items for review

The author is asked for input only: name any rule not in the core that is mandatory in the field, and any rule in the lists above that must stay. The structure is decided by Claude, with the reasons above.

- Rules to drop because a tool enforces them: the table in section Rules a tool already enforces.
- Rules to merge into one place: section Rules that repeat.
- Rules to fix: section Contradictions and tensions. A decision on each is written into the core or a task file.
- Rules to demote to task files, with search text: "The project chat resolves a thread by itself" and "After any handoff or replacement of the project chat" in [CLAUDE-PROJECT.md](../../CLAUDE-PROJECT.md), section Sessions; the sections Conversions, Vercel and The lab of the same file; the sections Building, Installing on the test instance, Releasing and Screenshots of [PCM-Adapter](https://github.com/e1-rahabok/PCM-Adapter/blob/main/CLAUDE-PROJECT.md).
- Text to move out of rule files: the section Architecture and the section Commands of [isvara](https://github.com/e1-rahabok/isvara/blob/main/CLAUDE-PROJECT.md), to a document named for what it holds.
- isvara-2 holds a copy of isvara's rule file and is not in the copy check. Whether it stays is a question for the author.

## Sizes after

These are estimates from the draft. They are not measured.

| File | Words now | Words after |
|---|---|---|
| CLAUDE.md, each clone | 2,991 | 530 |
| CLAUDE-PROJECT.md, this workspace | 2,902 | 450 |
| CLAUDE-PROJECT.md, isvara | 8,747 | 600 |
| CLAUDE-PROJECT.md, agent-e2 | 2,350 | 500 |
| Task files in [`method/`](../../method), read when the task matches | 0 | 3,500 |

- A thread in isvara reads about 1,130 words first, down from 11,738.
- A thread in this workspace reads about 980 words first, down from 5,893.

## Addition of 2026-12-03

- QA suggested that the architect re-read the author's input before each hand-off; it is part of rule 22.
- The author's rulings kept in chat and lost to the specification are rule 22 of the core, and the core now has 22 rules. The record is in [interview round 8](../author-input/interview-round-8.md), section Rulings kept in chat and lost to the specification.

## Next steps after the author's answer

- The architect adds the work to ROADMAP.md, and a specification-edit thread writes the core, the task files and the size check in one pull request.
- Each clone gets the same core through the copy check. Then QA tests that every dropped rule is either a tool or a line in a task file.
