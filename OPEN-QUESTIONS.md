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

### Q-WS-147 Which licence does each of the five repositories carry?

None of the five repositories has a licence file. Without one, others may view and fork a public repository on GitHub, but have no right to copy or reuse its code elsewhere. You said on 2026-12-01 that you settle this later.

- Options per repository: a permissive licence (MIT, Apache-2.0) lets others reuse and keep their changes private; a copyleft one (GPL-3.0) obliges them to share changes; no licence keeps all rights with you. PCM-Adapter also depends on its upstream licence, which the author settled with the upstream owner (Q-WS-135, 2026-12-01).
- **Working assumption:** no licence file is added to any repository until you answer. The audit rows stay "pending".

Answer:

### Q-WS-149 Is two-factor sign-in on for the accounts the project depends on, and is isvara.io's domain locked?

One stolen password for any of these accounts can take the site, the code or the money. I cannot read these settings from here, so the fact comes from you. The accounts: GitHub (e1-rahabok), Vercel (both teams), the registrar where isvara.io is registered, and the Google mailbox of the bot. The registrar lock stops a transfer of the domain without your confirmation.

- Options: (a) you tell me yes or no for each account and the registrar's name, and I write it in the register; (b) you turn on what is off first, using a passkey or an authenticator app, then tell me.
- **Working assumption:** every account has it, and the register says "not confirmed" until you answer.

Answer (partial, E1, 2026-12-01): "Passkeys have been turned on a few weeks ago". E1 did not say which accounts. Still open: which accounts, the registrar of isvara.io, and whether its transfer lock is on.
