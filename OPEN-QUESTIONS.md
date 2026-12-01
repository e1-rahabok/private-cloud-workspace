# Open questions

Input still needed from the author: a goal, a scope, a requirement, an assumption, a constraint, a reason, or a fact from the field. Design questions are Claude's to decide and never appear here. Each question names the input it needs, and the working assumption Claude follows until the answer comes; the answer is kept word for word in [spec/author-input/](spec/author-input), and its outcome goes into the [brief](spec/brief.md), a requirement or the [system design](spec/design/system.md). IDs are explained in the [glossary](spec/glossary.md).

### Q-WS-140 The per-host columns of the network dashboard and report

The VCF vCommunity Adapter's dashboard "vSphere Network Configuration 2.0" and its report "View - Set 3" show five distributed switch checks (configuration out of sync, teaming mismatch, MTU mismatch, MTU unsupported, VLANs unsupported) for one host only: each column is keyed to that host's instance, and the host was named by a private address from an environment Claude cannot place. isvara.io offers a copy of the dashboard for download. The address is replaced by an example address (R-WS-010), so the columns show no data in any environment, as they did in every environment but the one that host was in.

- Which environment was the host from, and what should the five columns show: each host of the switch, or the switch as a whole?
- **Working assumption:** each host of the switch, one row per host; the adapter's M8 work rebuilds the columns that way.

Answer:

### Q-WS-143 Does Your own vCenter reach customers in release 1.0?

SCOPE-12 puts customers' own deployment, with a licence, signed releases and a software bill of materials, after release 1.0. M9 builds Your own vCenter as a standalone folder of static files that runs on premises (R-VCENTER-009 to R-VCENTER-012), with a version and a zip on GitHub (R-VCENTER-011).

- Do you hand the zip to customers' teams in release 1.0, or does it only exist so that the application could be deployed, with customers after release 1.0?
- **Working assumption:** the second: release 1.0 builds the shape and the zip; nothing is promised to customers, no licence is chosen and nothing is signed (SCOPE-12, CONSTRAINT-4).

Answer:

### Q-WS-144 Where may someone run Your own vCenter before a licence exists?

Without a licence file, GitHub's default gives others no right to run or copy a public repository's code (RISK-2). A zip on a public GitHub release is then visible but not licensed for a customer's use.

- Is the release zip public on GitHub, or kept private until the licence is chosen?
- **Working assumption:** private until the licence is chosen; the hosted copy on isvara.io is the public form.

Answer:
