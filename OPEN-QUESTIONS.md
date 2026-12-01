# Open questions

Input still needed from the author: a goal, a scope, a requirement, an assumption, a constraint, a reason, or a fact from the field. Design questions are Claude's to decide and never appear here. Each question names the input it needs, and the working assumption Claude follows until the answer comes; the answer is kept word for word in [spec/author-input/](spec/author-input), and its outcome goes into the [brief](spec/brief.md), a requirement or the [system design](spec/design/system.md). IDs are explained in the [glossary](spec/glossary.md).

### Q-WS-140 The per-host columns of the network dashboard and report

The VCF vCommunity Adapter's dashboard "vSphere Network Configuration 2.0" and its report "View - Set 3" show five distributed switch checks (configuration out of sync, teaming mismatch, MTU mismatch, MTU unsupported, VLANs unsupported) for one host only: each column is keyed to that host's instance, and the host was named by a private address from an environment Claude cannot place. isvara.io offers a copy of the dashboard for download. The address is replaced by an example address (R-WS-010), so the columns show no data in any environment, as they did in every environment but the one that host was in.

- Which environment was the host from, and what should the five columns show: each host of the switch, or the switch as a whole?
- **Working assumption:** each host of the switch, one row per host; the adapter's M8 work rebuilds the columns that way.

Answer:

### Q-WS-145 Which licence does the public source of Your own vCenter carry, and may it be published?

VMware administrators are to fork the application's source and run it in their own private cloud (the author, 2026-12-01). Without a licence file, GitHub's terms let others view and fork a public repository on GitHub, but give no permission to run or copy it elsewhere, which is what deploying a fork in a private cloud is (RISK-2, CONSTRAINT-4). The source lives in isvara; a workflow would copy only its [`fleet-console/`](https://github.com/e1-rahabok/isvara/tree/main/fleet-console) folder to a public repository named `your-own-vcenter` (DESIGN-35). Creating a public repository is outward-facing, so it waits for you.

- Which licence do you want on the public source? A permissive one (MIT, Apache-2.0) lets administrators change and keep their forks private; a copyleft one (GPL-3.0) obliges them to share changes.
- May I create the public repository `your-own-vcenter` once the licence file is in place?
- **Working assumption:** none of it is published until you answer; R-VCENTER-014 keeps the repository private, and the build and tests go on. My recommendation: Apache-2.0, because it lets a bank's platform team change the source and keep its own copy private, and it says plainly that the source carries no warranty.

Answer:

### Q-WS-146 Public repositories: Broadcom PDFs, history, upstream licence and the author's email

The audit of 2026-12-01 ([public-readiness.md](spec/design/public-readiness.md)) found four of the five repositories public already. Four things need your input:

- agent-e2 tracks Broadcom's vSphere 9.1 documentation (a 37 MB PDF) and two Performance Best Practices PDFs in [`project/sources/`](https://github.com/e1-rahabok/agent-e2/tree/main/project/sources). Broadcom owns them, and the repository is public. Removing them from the tree is harmless; removing them from history needs a rewrite of agent-e2's history, which breaks every clone and open branch. Which do you want? A. Remove from the tree only, and link Broadcom's pages. B. Also rewrite history. C. Keep them.
- Your public email address is the author of 51 to 59 commits in each repository (about 40 per cent), and each repository is public. The audit read your answer of 2026-11-30 that this address is public. Changing it in history means a rewrite. Do you accept it staying, with new commits made under your GitHub noreply address?
- PCM-Adapter is a fork of vmbro/VCF-Operations-vCommunity. The audit could not read the upstream licence. May I ask you for it, or do you want the fork detached and relicensed by you?
- Q-WS-145 stays open: licence for each repository.
- **Working assumption:** A for the PDFs, the email stays with noreply for new commits, nothing is rewritten, and no repository becomes public that is not public today, until you answer.

Answer:

