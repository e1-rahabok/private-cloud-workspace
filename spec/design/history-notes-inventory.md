# Inventory of history notes

Which text in the five repositories records who ruled what and when, which of it a check or a reader needs, and what the clean-up removes. The author's request is in [round 8](../author-input/interview-round-8.md), section Historical decision notes in documents. IDs are explained in the [glossary](../glossary.md).

## Count

A search of every Markdown file outside the records below, for the names (author, Iwan, E1) beside a verb of ruling, and for a date beside a ruling.

| Repository | Files with a hit | Hits |
|---|---|---|
| private-cloud-workspace | 46 | 268 |
| agent-e2 | 21 | 152 |
| isvara | 32 | 149 |
| private-cloud-manager | 8 | 18 |
| PCM-Adapter | 8 | 14 |

Many hits are not narration: a vendor document's revision date, a blog's author, a QA report's date.

## Classes

- Class a, kept: a check or the method reads it.
  - [spec/author-input/](../author-input): earlier rulings, kept until the author says to delete them (rule 10 of CLAUDE.md writes no new record); [tools/spec_check.py](../../tools/spec_check.py) reads its question IDs.
  - Source lines of requirements and the brief: they name a ruling by its ID, which is the chain of DESIGN-8.
  - The question files with their answers: OPEN-QUESTIONS.md in each repository, agent-e2's resolved questions. Requirements and style baselines cite their IDs.
  - PCM's decisions.md: its IDs are cited about 1,090 times and spec_check reads its index.
  - The QA marks of the roadmap (`QA: waived by the author`) and the fields Approved and Review of a milestone.
  - The tutorial's case study, dated lessons of the method.
  - Agent E2's knowledge files and benchmark questions: a change there needs the retrieval check.
- Class b, kept and kept apart: useful to an administrator who reads the repository.
  - Third-party notices, with the permission the author holds in the author's words: a legal record.
  - A Why line that gives the reason of a requirement, with its incident. The date and the name are removed when the reason stands without them.
- Class c, removed: narration with no reader and no check.
  - "The author decided on <date>", "ordered", "said", "approved on <date>", and a dated quote of a ruling, where the rule is stated beside it or the ID names it.
  - "Written on <date> by the architect" on a design page.

## First clean-up

- Workspace: the roadmap, the method files, the brief, the system design and three design pages. About 45 lines.
- The other repositories: the same class c lines, one pull request for each repository.

## Left for later

- Why lines of requirements: the date and the name are removed from 14 in workspace.md; each keeps its reason.
- The dated working notes of agent-e2's project folder (question audits, pairing plans): they are records of work, kept until a reader needs less.
- The review notes of Agent E2's knowledge files: an open question to the author keeps its date until it is answered, and then the note is deleted.

## Check

- agent-e2's rules check ([`rules_check.py`](https://github.com/e1-rahabok/agent-e2/blob/main/project/tools/rules_check.py), R-E2-061) fails a line that says who ruled something in its rule files, its templates, its plan and the body of its knowledge files, and a date in the rule files and the templates.
- The other repositories have no such check: review finds the line there.
