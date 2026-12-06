# CLAUDE-PROJECT.md

Rules, tools and paths of this project: Private Cloud Manager and its repositories, coordinated from private-cloud-workspace. Loaded with [CLAUDE.md](CLAUDE.md), which holds the mandatory core. The task files of this project, which hold the rest, are in [method/](method). IDs: [spec/glossary.md](spec/glossary.md).

## Files of the method

- Roadmap: [ROADMAP.md](ROADMAP.md). The milestone gate is [tools/milestone_gate.py](tools/milestone_gate.py), run at every prompt by the hook in [.claude/settings.json](.claude/settings.json).
- Specification map: [spec/README.md](spec/README.md). The author's input, word for word: [spec/author-input/](spec/author-input). Input still needed: [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).
- Goals, users, scope, principles, constraints, assumptions, risks, dependencies: [spec/brief.md](spec/brief.md).
- Requirements: [spec/requirements](spec/requirements). Review pages: [spec/review](spec/review)`/M<n>.md`.
- System design, contracts C1 to C5 and design choices: [spec/design/system.md](spec/design/system.md). Test plan: [spec/test-plan.md](spec/test-plan.md).
- Before acting, also read [spec/brief.md](spec/brief.md) and [spec/design/system.md](spec/design/system.md).
- The Book's outline: the author's table-of-contents Word files, five small files with only the headings, in `downloads/toc/` of the media store (`<NEXT_PUBLIC_BOOK_MEDIA_BASE>/downloads/toc/<name>`), are the authority for heading hierarchy and numbering (R-CONTENT-029 in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md)). Any thread that touches a Book heading reads them before any full Word file or PDF. While they cannot be reached, read the Markdown headings in isvara's [`build/website/book/books/`](https://github.com/e1-rahabok/isvara/tree/main/build/website/book/books) on `main`, or the PDF bookmarks, and say so.
- Writing rules: [writing/README.md](writing/README.md), checked by [tools/style.py](tools/style.py).

## Checks before each commit

- `python tools/milestone_gate.py --check origin/main`
- `python tools/claude_md_copies.py`: the core stays short and names its checks (tools/core_rules.py, R-WS-041), and every child repository has this CLAUDE.md and its own CLAUDE-PROJECT.md. CI checks all but isvara, which the workspace's CI does not check out.
- `python tools/core_rules.py`
- `python tools/roadmap_coverage.py --repos agent-e2 PCM-Adapter private-cloud-manager isvara`
- `python tools/milestone_review.py`, `python tools/docs.py`, `python tools/style.py`, `python tools/spec_check.py`
- Before and after changing a contract in [spec/design/system.md](spec/design/system.md), section Contracts: `uv run contract-checks/run_all.py`, with the changed branch checked out in its clone.

## Session end

- Before reporting a session as finished: add its lessons to [tutorial/16-case-study.md](tutorial/16-case-study.md) and the chapter each belongs to.
