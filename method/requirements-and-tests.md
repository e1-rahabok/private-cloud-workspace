# Requirements and tests

Read when the task matches. The mandatory core is in [CLAUDE.md](../CLAUDE.md). Read before writing a requirement, a test or a check.

## Requirements

- Every requirement has a `Why:` line with its reason, and a `Source:` line that names the input or design choice it comes from.
- When an answer arrives: put its outcome once, where it applies: a brief item, a requirement or a design choice, with its reason on the same item.
- Change an item in place when its input changes. Keep no decision log; git keeps the history.
- Write at least one test scenario that would fail if the reason on the `Why:` line were not met. A check that compares the build with its own description proves only that the two agree.
- Before writing a requirement on existing behaviour: read the code that implements it.
- A rule states a limit; a spec states what the thing is. A product with pages has one short page spec for each address: purpose, sections in order, what the visitor can do, where the content comes from. The spec changes before its page. The product's CI fails when a page has no spec. Requirements and a list of pages do not stand in for it.

## Tests and checks

- Never weaken, skip, delete or loosen a test or a check. A failure is a bug to fix or a question for the author.
- Change a contract between two parts in three steps: add the new shape, move each consumer, remove the old shape.
- Give every new contract a check, or a ROADMAP line that adds one. Add a gap to a check's baseline only with a question in OPEN-QUESTIONS.md.
- Before each commit: run and pass the checks listed in CLAUDE-PROJECT.md.

## Best-practice review

- At the start of each milestone, and before a repository or a site is made public or switched over: the architect reads each area of the workspace's [best-practice list](https://github.com/e1-rahabok/private-cloud-workspace/blob/main/spec/design/best-practice-review.md) against the repositories, the platforms and the lab, and writes the gaps, with severity, into that file.
- Name a gap before the author finds it. A gap that costs money or opens access goes to the author in the same session, with its context, options and a recommendation.
- Write each confirmed gap as a requirement or a ROADMAP line before any work on it.
- Add an area to the list when a gap shows one is missing.
