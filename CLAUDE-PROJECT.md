# CLAUDE-PROJECT.md

Rules and paths of this project: Private Cloud Manager and its repositories, coordinated from private-cloud-workspace. Loaded with [CLAUDE.md](CLAUDE.md). The task files are in [method/](method). IDs: [spec/glossary.md](spec/glossary.md).

## Files of the method

- Roadmap: [ROADMAP.md](ROADMAP.md). The hook in [.claude/settings.json](.claude/settings.json) runs the milestone gate ([tools/milestone_gate.py](tools/milestone_gate.py)) at every prompt.
- Specification: [spec/README.md](spec/README.md) maps it. Records of earlier author input: [spec/author-input/](spec/author-input) (no new record is written). Input still needed: [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).
- Before acting, also read [spec/brief.md](spec/brief.md) and [spec/design/system.md](spec/design/system.md) (contracts C1 to C5). Requirements: [spec/requirements](spec/requirements). Test plan: [spec/test-plan.md](spec/test-plan.md).
- The Book's outline: a task that touches a Book heading reads the author's five table-of-contents Word files at `<NEXT_PUBLIC_BOOK_MEDIA_BASE>/downloads/toc/<name>` first (R-CONTENT-029 in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md)). If unreachable, read the Markdown headings in isvara's [`build/website/book/books/`](https://github.com/e1-rahabok/isvara/tree/main/build/website/book/books), and say so.
- Writing rules: [writing/README.md](writing/README.md), checked by [tools/style.py](tools/style.py).

## Checks before each commit

- `python tools/milestone_gate.py --check origin/main`, `python tools/claude_md_copies.py`, `python tools/core_rules.py`, `python tools/roadmap_coverage.py --repos agent-e2 PCM-Adapter private-cloud-manager isvara`
- `python tools/milestone_review.py`, `python tools/docs.py`, `python tools/style.py`, `python tools/spec_check.py`
- After a contract change in [spec/design/system.md](spec/design/system.md): `uv run contract-checks/run_all.py` before and after.

## Session end

- Add the session's lessons to [tutorial/case-study.md](tutorial/case-study.md) before reporting it finished.
