# Open questions

Input still needed from the author: a goal, a scope, a requirement, an assumption, a constraint, a reason, or a fact from the field. Design questions are Claude's to decide and never appear here. Each question names the input it needs, and the working assumption Claude follows until the answer comes; the answer is kept word for word in [spec/author-input/](spec/author-input), and its outcome goes into the [brief](spec/brief.md), a requirement or the [system design](spec/design/system.md). IDs are explained in the [glossary](spec/glossary.md).

### Q-WS-140 The per-host columns of the network dashboard and report

The VCF vCommunity Adapter's dashboard "vSphere Network Configuration 2.0" and its report "View - Set 3" show five distributed switch checks (configuration out of sync, teaming mismatch, MTU mismatch, MTU unsupported, VLANs unsupported) for one host only: each column is keyed to that host's instance, and the host was named by a private address from an environment Claude cannot place. isvara.io offers a copy of the dashboard for download. The address is replaced by an example address (R-WS-010), so the columns show no data in any environment, as they did in every environment but the one that host was in.

- Which environment was the host from, and what should the five columns show: each host of the switch, or the switch as a whole?
- **Working assumption:** each host of the switch, one row per host; the adapter's M8 work rebuilds the columns that way.

Answer: defer after Release 1.0 The author, 2026-12-01, "answered in the file itself. Basically, defer as it's low priority". Closed as deferred: the working assumption stands (each host of the switch, one row per host), M8 builds the columns that way with fakes, and no lab check waits on it.

### Q-WS-147 Which licence does each of the five repositories carry?

None of the five repositories has a licence file. Without one, others may view and fork a public repository on GitHub, but have no right to copy or reuse its code elsewhere. This is the correct decision. No issue.

- Options per repository: a permissive licence (MIT, Apache-2.0) lets others reuse and keep their changes private; a copyleft one (GPL-3.0) obliges them to share changes; no licence keeps all rights with you. PCM-Adapter also depends on its upstream licence, which the author settled with the upstream owner (Q-WS-135, 2026-12-01).
- **Working assumption:** no licence file is added to any repository. It is intentionally blank for now. The audit rows stay "closed".

Answer: The author, 2026-12-01: "close Q-WS-147 as I answered directly." Closed. No licence file is added to any repository, and PCM-Adapter's upstream terms stay as recorded in its THIRD-PARTY-NOTICES.md with the author's words (Q-WS-135 and 2026-12-01). The outcome is in R-WS-032 and the audit rows of [public-readiness.md](spec/design/public-readiness.md).

### Q-WS-150 Should the security target for the lab VM rise from ASVS level 1 to level 2?

OWASP ASVS (Application Security Verification Standard) is a list of checks for a web application, in three levels. Level 1 is the baseline for any public site; level 2 adds sign-in, session, logging with identity and verified outbound TLS, and suits applications that hold accounts or sensitive data. DESIGN-24 chose level 1 on 2026-11-28 because isvara.io and PCM's demo hold no accounts. Customers who run PCM on their own lab VM may ask for level 2, and the security review of 2026-12-01 found three gaps that a level 2 review would call failures: PCM accepts a cross-site write (SEC-9), its audit record cannot name who acted (SEC-10), and the adapter's default trusts a vCenter certificate on first sight (SEC-12).

- Options: (a) stay at level 1 and fix SEC-9 only, which is a few lines; (b) level 1 for isvara.io, level 2 for PCM and the adapter on a customer site, which needs sign-in in PCM; (c) level 2 everywhere, which adds an account system isvara.io does not need.
- **Working assumption:** (a), plus SEC-10 and SEC-12 specified as fixes that need no sign-in system (a recorded client address and a stricter default for new Adapter Instances). Sign-in for PCM stays out of release 1.0 (ASSUMPTION-9).

Answer: The author, 2026-12-01: "No need login to PCM as it's just a demo." Level 1 stays; no sign-in for PCM. The outcome is in [security-review.md](spec/design/security-review.md), section Decision of the author.

### Q-WS-151 How does Your own vCenter sign in to a live vCenter?

Your own vCenter, run on premises, will read a live vCenter in M10 ([round 9](spec/author-input/interview-round-9.md)). The application must hold a vCenter login to do it. This decides where the secret lives and who can see it.

- Options: (a) the administrator types a read-only account's user and password into the page for each session, and the page keeps it in memory only; (b) the account is set once in the connector's configuration on the server, so no browser holds it; (c) single sign-on through the vCenter's own identity source, with no password in the application.
- **Working assumption:** (b), a read-only account in the connector's configuration on the customer's server, never in the browser, a log or the repository. No requirement beyond R-VCENTER-016 depends on it.

Answer:

### Q-WS-152 Where does the connector to a live vCenter run?

A page in a browser cannot always reach a vCenter: the vCenter's certificate and cross-origin rules block it, and the browser would hold the login. M10 needs a part that talks to vCenter's API.

- Options: (a) a small service that runs beside the static files on the customer's server and talks to the vCenter, which breaks the "folder of static files, any web server" promise of the application; (b) the browser talks to the vCenter directly, which needs the vCenter's cross-origin setting changed and puts the login in the browser; (c) a separate optional service in its own folder, so the static application stays as it is.
- **Working assumption:** (c).

Answer:

### Q-WS-153 Does the live connection read through the VCF vCommunity Adapter and VCF Operations, or directly from vCenter?

The VCF vCommunity Adapter already collects extra properties and metrics from vCenter and publishes them into VCF Operations. Your own vCenter could read vCenter directly, or read what VCF Operations already holds.

- Options: (a) directly from vCenter's API, so the application needs only a vCenter and a read-only account; (b) from VCF Operations, so the application shows history and the adapter's keys, and needs VCF Operations; (c) both, vCenter for the inventory and VCF Operations for history.
- **Working assumption:** (a). The adapter is not touched.

Answer:

### Q-WS-154 Which of four differences between the VCF vCommunity Adapter and Agent E2 are intended?

Agent E2 is the source of truth, and the adapter implements it (DESIGN-2; [record](spec/author-input/2026-12-23-agent-e2-is-the-source-of-truth.md)). A comparison of the code with Agent E2 on 2026-12-23 found four rules that differ. They concern the scores of business applications and the availability of hosts and clusters.

| Rule | Agent E2 says | The adapter does |
|---|---|---|
| Business application score | [The worst tier](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/performance/business-application-kpi.md) | [The highest of the Kubernetes namespace scores and the worst tier](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/container/business_app_performance.py) |
| Tier score | The average VM Performance of its VMs | The average of VM Performance and Guest OS Performance |
| Host that is powered off | [0% available](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/vsphere/object-types/cluster/metrics/availability.md) | [25 points for each other condition met, up to 75%](https://github.com/e1-rahabok/PCM-Adapter/blob/main/Management%20Pack/app/metrics/host/host_availability.py) |
| Approved planned downtime | Left out of operational availability | Counted: a host in maintenance mode loses 25 points |

- Business application: with the adapter's rule, a good namespace hides a slow tier.
- Tier: Agent E2 has a [second file](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/sp5-framework/performance/performance-kpi-design.md) that reports the average of the two scores to the application team, so its own files need one rule.
- Planned downtime: Agent E2 asks for start and end times from a trusted source.
- Input needed: which of the four does the author want as Agent E2 states them, and which should Agent E2 state differently?
- **Working assumption:** the adapter changes to match Agent E2 on the first three. The fourth stays as it is and its documentation says so, because the adapter has no source for the approved times. No code changes before the answer.

Answer:
