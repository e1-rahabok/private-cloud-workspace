# QA report: isvara #123 and workspace #317

Result: **fail, send back.** Nothing merged.

Tested: isvara #123 at c6427d2, workspace #317 at ec13d3b, the preview of #123 (every route the check reads, 250), the parallel site on main.

## Rows

| # | Check | Result | Proof |
|---|---|---|---|
| 1 | The check fails on the old lines | pass | `BASE_URL=https://isvara-next.vercel.app node tests/check-page-taglines.mjs` printed 3 failures: `/` "The Book, one guide, three ways in", `/` "Six parts, one body of knowledge", `/practice` "Three incidents, one night." Exit 1. |
| 2 | The check passes on the preview | pass | Same command on the preview: "check:page-taglines: 250 routes read, no tagline". |
| 3 | Fixtures | pass | Run without an address: "fixtures pass". They cover the 3 old lines and 5 passing cases. |
| 4 | Reach of the check | fail (gap) | Probe of 15 lines. Caught: "Two apps, one design", "One Book, four Parts", "Three paths, one Book". Not caught: "Six parts; one body of knowledge", "Many questions, one answer", "One book. Three paths.", "Run it well.", "Score every cluster you run.", "Create → Build → Challenge", "Measure & operate". The check reads only a number word followed by a second number word. |
| 5 | Spec matches code | pass | T-WS-039s and the rule text in #317 match the script: 9 words or fewer, one sentence, skips `/read/` and `/learn/`, follows links, no allowed list. |
| 6 | Names in the PR text | fail | #123 and #317 bodies say `check:page-copy` and `check-page-copy.mjs`. The file and the script are `check-page-taglines`. |
| 7 | The 4 lines named by E1 | pass | None is on the preview home, practice or health check page. "Score every cluster you run." is now "Cluster scores from an RVTools export". |
| 8 | CI of #123 | pass | All checks success, including lint, build, wireframes, and `check:page-taglines` in the workflow. |
| 9 | CI of #317 | pass after re-run | First run failed on `claude_md_copies`: it ran at 14:09:09, and the three child repositories took the new CLAUDE.md at 14:09:29. I re-ran the failed job: success. |
| 10 | Pin and order | pass | `pin.json` names e563848, the newest commit that changed [`tutorial/`](../../tutorial) on the #317 branch. All 37 hashes match that commit. Merge #317 first, with a merge commit. A squash would leave e563848 outside main. |

## Lines left on the preview, read as a CIO

- `/tools`: h1 "Run it well." (slogan). Group names "Measure & operate", "Plan & prove", "Diagnose & prevent" (three paired labels). The PR says the tools list was rewritten. Only the short texts were.
- `/team`: "Create → Build → Challenge", "then repeat, every iteration", "each bringing a different strength to the table", "Even the name has a story behind it -". The PR lists these as not changed.
- `/concept`: "in plain words", "It names no code", node tags n1 to n6, C1 to C5, "scenario 7", "M3.5 (Q-WS-4)", "Articles written by AI from Agent E2", Does/Sends/Reads lists. The PR lists this as not changed. The home page links to it.
- `/practice`: "The page that leads to every way of practising" is a sentence about the page itself.
- Not a defect: `/leaders` headline and the quote of the week are the author's words.

## Not checked

- No code reads the flagged phrases on built pages yet (T-WS-039a is still to write). The new flagged phrase "to the table" is not enforced.
- Pages behind a sign-in or a form state.

## Next

- Builder: fix rows 6 and the lines above, or ask E1 whether `/team` and `/concept` are in this change.
- After the fix: QA again, then merge #317, sync the pin, merge #123.
