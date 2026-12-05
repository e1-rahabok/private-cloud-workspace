# Domain knowledge in PCM-Adapter documents

Date: 2026-11-30. Rule: PCM-Adapter documents the adapter. VMware domain knowledge belongs to Agent E2.
Method: each page read; the E2 file it links was checked for the same fact (topic and key facts; not every sentence).

| PCM-Adapter page | Domain knowledge | Agent E2 file | Result |
|---|---|---|---|
| KPI Scoring Models | Why a weighted average, rare metrics skipped | sp5-framework/concepts/modelling.md; performance/performance-kpi-design.md | Covered. Page keeps the adapter's calculation. |
| Capacity Management Model | The capacity model | sp5-framework/capacity/*; vsphere/.../can-cluster-take-more-vms.md | Covered. Page lists what the adapter publishes. |
| Cluster Performance | Meaning, limits, 90th percentile | vsphere/object-types/cluster/cluster-performance.md | Covered, incl. 90th percentile (nearest rank, fewer than 10 VMs) |
| Cluster Risk | Meaning, limits, worse sub-metric can lower the score | vsphere/object-types/cluster/models/cluster-risk.md | Covered. Worked numbers stay as adapter behaviour. |
| Cluster Consumption | Meaning, limits, tiering | vsphere/object-types/cluster/models/cluster-consumption.md | Covered |
| ESXi Performance | Meaning, limits | vsphere/object-types/esxi/esxi-performance.md | Covered |
| VM Performance | Meaning, limits | vsphere/object-types/vm/vm-performance.md | Covered |
| Guest OS Performance | Meaning, limits | guest-os/system/guest-os-performance.md | Covered |
| Memory Wait | Why NVMe wait is added | vm-performance.md; cluster-performance.md | Covered |
| Operational Availability | Meaning, HA rule | vsphere/object-types/cluster/metrics/availability.md | Covered |
| Periodic Cluster Check | Close for Business rule, worst end of window | vsphere/object-types/cluster/models/close-for-business.md | Covered. Percentile in code is adapter design. |
| Business Application Performance | Tier average, worst tier | sp5-framework/performance/business-application-kpi.md | Covered. Namespace rule is adapter design. |
| VM Shares | How shares act, defaults 500/1000/2000 | vsphere/architecture/resource-controls.md | Covered |
| Network Speed Degradation | Why negotiated speed matters | esxi/configuration/esxi-configuration-review.md | Covered |
| vSphere World Cluster Metrics | Summarise by the bad end of cluster scores | (none) | Gap. Added to sp5-framework/observability/aggregation.md, section on depth and breadth. |
| Templates and Content Libraries | Two kinds of template, content library types, relations | (none) | Gap. New file vsphere/architecture/templates-and-content-libraries.md. The PCM page now holds only the three object types the adapter adds. |

Pages that stay as they are (adapter only): installation, configuration, development, troubleshooting, user guide, list of metric keys, Text Display Widget.

Result: 14 of 16 already linked to Agent E2 before this change. 2 gaps closed in this change.
Not checked: sentence-level equality of every figure between the two repositories.
