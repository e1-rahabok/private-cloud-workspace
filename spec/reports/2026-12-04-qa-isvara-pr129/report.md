# QA: isvara PR 129, remove the floating Ask button (R-SITE-022)

Result: PASS. Not merged (not asked).

Tested: head 0208742, preview isvara-next-git-claude-project-thread-myhvst-agent-isv.vercel.app, real Chromium (Playwright), 1,280 by 800 and 375 by 667. Baseline: isvara-next.vercel.app (main).

| Row | Proof |
|---|---|
| T-SITE-022a, fixed Ask | Main: a fixed "Ask Ctrl I" button on /, /practice, /learn, /how-its-built, /read/part-3/cpu, /tools, /leaders at both widths. Preview: no fixed element on any of them, after scrolling in steps to the bottom. |
| Home past the Ask box | No fixed element after scrolling 2,500 px and to the bottom. Screenshot after-home-scrolled-1280.png. |
| Ask page, 2am | Both load, no errors; Ask page has its "Ask a question" input; 2am title "The 2am incident game". |
| Header Ask | At 1,280 px the Ask link sits under MENU (as on main); it opens /ask. At 375 px the menu holds Ask and it opens /ask. |
| ⌘I | Ctrl+I on /learn opens /ask. |
| Select-to-ask / Book right column | On /read/part-3/cpu the right column shows "Ctrl I, Ask about this chapter"; it opens /ask. |
| T-SITE-022b | Main: 1 of 20 cards covered. Preview: 0 of 20. Screenshots before-contents-bottom-1280.png and after-contents-bottom-1280.png: the button over the footer is gone. |
| 375 px | No sideways scroll on / and the contents page. No page errors. |
| Code and docs | grep finds no Fab, h-fab, heroOff or "Ask button" in code or CLAUDE-ARCHITECTURE.md. |
| CI | All checks green at 0208742, including the Ask page test and the new test:no-floating-ask step ("no Ask button floats at 1,280 and 375 pixels, and no card is covered"). |

| Footer | 10 pages (/, /practice, /learn, /how-its-built, a Book page, /tools, /leaders, /ask, /manual, /whats-new) at 1,280 and 375 px: footer ends at the window bottom, no link off screen, no sideways scroll. Screenshot foot-375-learn.png. The footer's 96 px room and copyright margin are gone with nothing left to clear. |

Notes (not failures):
- /book and /fleet return 404 on main and on the preview; I guessed these routes. Fleet was not checked.
- Select-to-ask: no popup appeared from a scripted selection. Not verified as a separate control; the right-column action works.
- spec/requirements/site.md still says "to write" for T-SITE-022a and b; the tests now exist. Architect to update.
- Footer now has no right-hand margin for the button; layout looks fine in the screenshots.
