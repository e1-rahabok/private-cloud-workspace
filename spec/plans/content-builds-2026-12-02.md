# Content builds for the side-by-side review (2026-12-02)

Order of E1, 2026-12-02: content and VMware domain knowledge first; security, alerts and availability wait until after release 1.0.
Checklist for the side-by-side: the capability parity list (R-WS-021, spec/design/capability-parity.md).
Rule for every thread: change no infrastructure, no CI gate, no security file. Build only what a visitor reads or uses. Pages are written for people (R-WS-039). Report to the project chat.

## State on isvara-next (read from isvara main, 2026-12-02; not yet opened in a browser)
- Built: Book pages from the five Word files, redirects of old Book addresses, concept page (PR 38 in QA), download page, tutorial pages, six interactive diagrams (in review), first infographic (I/O path) in code, search code, /learn route with 13 course definitions, ten tools, health check, 2am, assess and result, Fleet Console.
- In QA: Ask through Agent E2 (PR 22).
- Missing: courses read end to end and the Guide and map redirects, new edition in one PR, quiz mastery map, exam, daily question, 2am debriefs linked to the Book, tools reading Agent E2 numbers, quote of the week, home page rebuild, What's New, applications page, manual, MCP rebuild, Your own vCenter hosted copy.

## Briefs, one build thread each, QA thread for each pull request
1. Courses and grid on /learn (isvara). R-CONTENT-009 to 012, R-CONTENT-018, T-CONTENT-015a. Build the CPU course first, then the other twelve of book-map.json without waiting, then the redirects of /guide and /map. Open each course in a browser on the preview; every lesson shows its Book sections, notes and a gap where the grid says gap.
2. Search and the infographic (isvara). R-CONTENT-013, R-CONTENT-014. Search over the Book, figures, glossary, misreadings, metric names and notes; the I/O path infographic. Test with words the Book does not use.
3. New edition in one pull request (isvara). R-CONTENT-016, R-CONTENT-017. A changed Word book reaches the site through Agent E2's export with no hand work.
4. Ask to merge (existing PR 22). Then sample answers, history and the admin digest reading the Ask log (R-ASK-009). Spec follow-up from QA round two is mine.
5. Quiz and exam (isvara). R-EXAM-001 to 016, R-PRACTICE-001 to 004. Quiz with mastery map, exam with its ten questions for E1 to review on the preview.
6. Daily question, 2am debriefs and quote of the week (isvara). R-PRACTICE-005, 006, 008, R-SITE-012, R-SITE-013. Debriefs link to the Book.
7. Tools (isvara). Numbers from Agent E2's catalog, dropped tools removed, health check kept (CAP-05, R-TOOL-007, R-TOOL-008).
8. Site pages (isvara). Home page, What's New, applications page (R-SITE-021), the manual, download page text.
9. MCP (isvara). R-MCP-001 to 013; ask_isvara, Book search and reading, citations.
10. Your own vCenter hosted copy (isvara fleet-console). R-VCENTER series; parallel site only.
11. Page writing check (isvara PR 36). Waits for workspace PR 275 and isvara PR 38.

Threads 1 to 3, 5 to 9 start now in parallel; thread 10 already has its own milestone. Thread 8 builds the "applications" page last, because it links to 10.

## Earliest side-by-side
- First pass (Book, courses, search, diagrams, Ask, tools, 2am): after threads 1, 2 and 4 merge.
- Full pass against the parity list: after threads 5 to 9 merge. My belief: about a day if no thread blocks; not checked.
- Needed from E1 for the full pass: the review of exam and quiz questions on the preview, one final Word upload after the comparison, the answer to Q-ISVARA-14, the switch-over word (M7, last).
