# QA of isvara PR 141: the wrong quote first

Result: FAIL. One CI check is red. Not merged.

## Passed (run by QA on a local build of the PR head, 0fea29c)
- Data: spec/quote-of-the-week.md gives no wrong line to weeks 3, 5, 10 and 11. Week 12 has one. So 16 of 20 weeks show a wrong line. The hand-off lists week 12 instead of 11: its typo. The PR is right.
- T-SITE-012a and T-SITE-012c: `BASE_URL=... node tests/test-quote-week.mjs` passes on all 20 weeks and the home box.
- Order read by eye, week 1 (`/week/2026-w50`) at 375 and 1280, dark and light: struck wrong line, then "WRONG" with the caption "The common belief this quote corrects", then the quote. Week 3 (`/week/2026-w52`): quote alone, no label, no strike.
- Home box at 1280, dark and light: struck line, "WRONG", quote. At 375 the home page's box does not show: its section has the class `desktop-only`, which the PR did not change.
- No sideways scroll at 375 or 1280 on weeks 1 and 3.
- Wording: plain, no slogan, no "X, not Y", no internal ID in the text a visitor reads.
- lint 0 errors, typecheck, build pass.

## Failed
- CI check `checks`, step `test:leaders`, fails on this head. Cause: `website/tests/test-leaders.mjs` lines 56 to 62 scan `/` and `/week/2026-w50` for any struck line of a leaders.json row that is not accepted. The PR now shows those lines there, on the author's ruling, so the check fails for 7 lines.
- The PR did not run `test:leaders`; its list of runs omits it.
- The spec does not say this scan applies to `/` or a week page. R-SITE-014 and T-SITE-014b speak of `/leaders` only. The test goes further than the spec, and R-SITE-012 now conflicts with it.
- QA does not change a test (rule 13), and the architect owns the spec.

## Needed
- Architect: state in R-SITE-014 and T-SITE-014b that the source scan covers `/leaders` only, and that `/` and the week page follow R-SITE-012.
- Builder: change `test-leaders.mjs` to match, on the same branch. Run `test:leaders` and the other checks of checks.yml.
- QA: run again, then merge.

## Not checked
- Figures on week pages: the image is broken on a local build, which has no media store. Not part of this change.

Screenshots: week1-375-dark, week1-375-light, week1-1280-dark, week1-1280-light, week3-375-dark, week3-1280-dark, home-1280-box, home-1280-box-light, in this folder.
