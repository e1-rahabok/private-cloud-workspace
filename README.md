# Private Cloud Workspace

This repository is the parent repository of four repositories that are designed, built and tested as one integrated set. It holds what no single repository can: the specification of the whole product, how the parts fit, the contracts between them, the roadmap, and the code that checks the contracts.

## The children repositories

| Repository | What it is | Owns |
|---|---|---|
| [agent-e2](https://github.com/e1-rahabok/agent-e2) | The knowledge service. No UI. Answers like a VMware expert, over HTTP. | All domain knowledge: KPI definitions, thresholds, flows, explanations |
| [PCM-Adapter](https://github.com/e1-rahabok/PCM-Adapter) | The VCF vCommunity Adapter, a VCF Operations management pack. Computes the KPIs inside VCF Operations. | The KPIs Agent E2 defines; the objects and metrics it needs |
| [private-cloud-manager](https://github.com/e1-rahabok/private-cloud-manager) | Private Cloud Manager (PCM), a private web app for operations roles. Runs in the lab.    | Screens, roles, data connections, actions |
| [isvara](https://github.com/e1-rahabok/isvara) | isvara.io, a public web app for learning the domain. Public repository. | Articles from Agent E2, Ask, practice, tools, contributions, the Book to download |

PCM, Your vCenter and isvara.io are three web apps. All get their knowledge from Agent E2. The [system design](spec/design/system.md) has the whole picture.

## The parts

The Book, the workshop, isvara.io, PCM, Agent E2 and the adapter carry the same knowledge, for the same audience, in different forms. The Book is for people to read. The workshop, Operationalize Your World, is a 1-day program that teaches it to VMware IT practitioners, on the SP5 Framework, the IT business strategy supported by five components: Policy, Pillars, Process, People, Platform. Agent E2 holds the knowledge for AI. isvara.io teaches it, PCM applies it to a live private cloud, and the adapter computes its KPIs inside VCF Operations.

![The six parts and what flows between them: the Book to isvara.io and Agent E2; Agent E2 to isvara.io, PCM and the adapter; the adapter to PCM; the Book, isvara.io and PCM to the workshop, which comes last](images/parts.svg)

<details>
<summary>Text of the diagram, for readers that cannot see it</summary>

Colour key: green = By people, for people; blue = For AI to read; purple = For people, built with AI; white = No AI.

Boxes, nested as drawn:
- **The Book** (By people, for people): Private Cloud Management, 5th edition Executive Summary and 4 parts, with spreadsheets, slides, diagrams.
- **The Site** (For people, built with AI): isvara.io Public website for learning: the Book to read and download, tools, practice and Ask.
- **The AI Brain** (For AI to read): Agent E2 Holds the knowledge, for AI to read. Answers questions; defines every KPI, threshold and metric name.
- **The Data** (No AI): VCF vCommunity Adapter Management pack for VCF Operations. Calculates the Agent E2 KPIs; adds features. No AI.
- **The Demo** (For people, built with AI): Private Cloud Manager (PCM) Web app for operations teams. Shows the KPIs; Agent E2 explains them. A demo in release 1.0.
- **The Workshop** (By people, for people): Operationalize Your World A 1-day workshop for VMware IT practitioners, on the SP5 Framework.

Arrows (from, to, label):
- The Book --> The Site: the Book to read and download
- The Book --> The AI Brain: extracted; kept in agreement
- The AI Brain --> The Site: Book text; Ask Agent E2
- The AI Brain --> The Data: KPI definitions, names
- The AI Brain --> The Demo: explains the KPIs
- The Data --> The Demo: KPIs, read from VCF Operations
- The Book --> The Workshop: teaches the Book
- The Demo --> The Workshop: uses the Demo
- The Site --> The Workshop: uses the Site

Arrows: `-->` solid, `..>` dashed.

</details>

## The files here

| File | Holds |
|---|---|
| [ROADMAP.md](ROADMAP.md) | The plan on one page: milestones in order, and what each needs |
| [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md) | The input still needed from the author |
| [spec/README.md](spec/README.md) | How the specification works: the chain, who writes what, the IDs |
| [spec/brief.md](spec/brief.md) | Goals, users, scope, principles, constraints, assumptions, risks, dependencies |
| [spec/requirements/](spec/requirements) | Requirements on the contracts; each repository keeps its own |
| [spec/design/system.md](spec/design/system.md) | Parts, the contracts between repositories, quality attributes, design choices |
| [spec/test-plan.md](spec/test-plan.md) | Test levels, environments, data, criteria, traceability |
| [spec/author-input/](spec/author-input) | Earlier records of the author's answers; no new record is written |
| [`contract-checks/`](contract-checks) | The contract checks, and `run_all.py`, which runs every cross-repo check |
| [`tools/`](tools) | Checks of the specification, documents and file names; the diagram and review tools |
| [`writing/`](writing) | The writing rules every repository follows, and their flagged phrases |
| [CLAUDE.md](CLAUDE.md) | Claude's method, the same file in every repository |
| [CLAUDE-PROJECT.md](CLAUDE-PROJECT.md) | This project's rules, tools and paths, loaded by CLAUDE.md |
| [`tutorial/`](tutorial) | How this workspace is built with AI, written to teach the method to others |

## Run the checks

Clone the repositories next to this one, or let the script clone what is missing:

```powershell
uv run contract-checks/run_all.py
```

Without uv: `pip install pyyaml requests`, then `python contract-checks/run_all.py`. Add `--pull` to update the clones first. To test a branch of a child repository before merging it, check that branch out in its clone and run without `--pull`.

GitHub Actions runs the same checks on every push and pull request here, every day, and on demand ([checks workflow](.github/workflows/checks.yml)).
