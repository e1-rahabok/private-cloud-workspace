# QA: workspace pull requests 298 and 296

Run on 2026-12-04 from the heads named in the hand-off (298: df5a902, 296: f496339). No file changed.
Rules read first: CLAUDE.md, CLAUDE-PROJECT.md and method/quality-assurance.md of the workspace. Platform memory quoted: "Rules, plan and facts are in GitHub"; "E1's permission to merge without asking" (pointer); "Write no other rule and no fact here". It holds no rule, so no conflict.

## Verdict
- Pull request 298: pass.
- Pull request 296: back to the implementer, 4 failed rows (R1 to R4 below).

## Pull request 298 (specification only)
| # | Row | Result | Proof |
|---|---|---|---|
| 1 | The unproven "67" is gone from the description and the diff | pass | `git diff origin/main...pr298 \| grep '^+' \| grep 67` prints nothing. The description has no "67". |
| 2 | Why line and criteria no longer claim the 2026-12-01 pull requests are listed | pass | Why line now says they merged before the daily check existed. Criterion starts the list at the merge commit that first adds [`tools/roadmap_ledger.py`](../../tools/roadmap_ledger.py), by first parent. |
| 3 | That start commit exists and is checkable | pass | `git log --first-parent --diff-filter=A -- tools/roadmap_ledger.py` gives cd17d3c, pull request 254. |
| 4 | No old date or commit left | pass | grep of spec, tools, .github for "2026-11-30 23:00", "2026-12-01 23:00", "05bdef2": no hit. |
| 5 | T-WS-023d, f, h, i are consistent with the criteria | pass | h and i are marked "to write"; tool and tests are untouched, as the description says. |
| 6 | Nothing else changed | pass | 3 files: workspace.md, review/M4.md, test-plan.md. M4.md matches the requirement's new Why line. |
| 7 | Local checks | pass, with 2 failures equal to main | gate 0 problems; core 0; docs 0; style 0; spec_check 333 requirements, 768 scenarios, 0. claude_md_copies fails on isvara and milestone_review fails on M4.md (R-TOOL-005); both fail the same way on origin/main (2c1d0c8). 209 unit tests: 3 scanner tests fail, the same 3 on main (scanners not installed here). |
- Page rows (the changed pages are specification text, not pages for readers): no internal ID, slogan or "X, not Y" was added by the change.

## Pull request 296 (abbreviations on tutorial, concept and README pages)
| # | Row | Result | Proof |
|---|---|---|---|
| 1 | Each claimed definition is in the diff: PCM, QA, CI, SDD, VMUG, VKS, OWASP | pass | Read the full diff of 28 files. Each term is written out before its short form. |
| 2 | First use defines each term on each changed page | pass, except R1 and R2 | Script over README, concept, tutorial/*.md, templates: QA, CI, PCM, SDD, VMUG, VKS, OWASP defined before first use everywhere except the template CLAUDE.md (R1). |
| 3 | SP5 wording equals `page_abbreviations` | pass | README, concept, tutorial 08 and 16 hold "the SP5 Framework, the IT business strategy supported by five components: Policy, Pillars, Process, People, Platform"; later uses "SP5 Framework". |
| 4 | Words replaced: TODO, PASS/FAIL/NOT RUN, XML, LLM, ACME, vCPU | pass | No hit in the changed pages. "ACME" stays only in the specification files outside this change (brief, glossary, review pages, test plan, roadmap), which are not reader pages. |
| 5 | README and ROADMAP carry `.md` | fail (R2) | One bare "READMEs" remains, tutorial/16-case-study.md line 177: "The READMEs of PCM and the adapter". The page does not define README, and R-WS-039 counts a bare README as an abbreviation. |
| 6 | Template placeholders lowercase and ROADMAP template names files with extensions | pass | R-<area>-001, design IDs, constraint ID; template ROADMAP has .md names. |
| 7 | Drawing regenerated | pass | `python3 tools/diagrams.py` and [`tools/docs.py`](../../tools/docs.py) leave the work tree clean; images/system.svg and the text under it read "synthetic Acme Corp data or live data". |
| 8 | Author's quotes unchanged | pass | Quote text identical; definitions sit in the sentence before. "NEVER RUN THE FULL RUN AT ALL" stays, as the description states. |
| 9 | tutorial/templates/CLAUDE.md after the conflict | pass for the merge, fail for abbreviations (R1) | The file in 296 is byte-identical to origin/main (no diff). It is the mandatory core "for any project" and differs from the workspace root CLAUDE.md in line 3 only; that difference is on main already. It uses QA (rule 1, 11, 12) and CI (rule 9) with no definition. R-WS-039 lists CI and QA as terms defined on each page that uses them. |
| 10 | README page: internal IDs | fail (R3) | README.md line 58: "Parts, contracts C1 to C5, quality attributes, design choices". C1 to C5 are internal contract IDs. The checker's pattern misses the plural "contracts C1". Not in this diff, but README is a changed page. |
| 11 | Checks | pass | gate 0; core 0; docs 0; style 0; spec_check 333 requirements, 766 scenarios, 0; tutorial_check 0. claude_md_copies and milestone_review fail as on main. Same 3 scanner test failures as main. |
| 12 | Isvara tutorial pin | not run | No isvara checkout or tutorial sync was run here. Believed, not checked: merging 296 changes the pinned tutorial text, so isvara's pin check goes red until isvara runs its tutorial sync. |

### Failed rows
- R1: template CLAUDE.md uses QA and CI undefined. The root CLAUDE.md has the same text, so a fix there may break the copy rule: architect decision (define on first use in the template only, or exempt the template).
- R2: tutorial/16-case-study.md line 177, "READMEs": write "README.md files" or define README.
- R3: README.md line 58, "contracts C1 to C5": name the contracts in words, or the architect rules that the README table is out of scope.
- R4: the checker pattern `\b(milestone|contract|scenario) (M|C)?\d+\b` misses the plural. Architect: widen it to "contracts".
