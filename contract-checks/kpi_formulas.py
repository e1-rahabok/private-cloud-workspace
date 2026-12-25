# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Check C1, the formulas: the VCF vCommunity Adapter computes what Agent E2 says (R-KPI-009).

kpi_definitions.py compares names and limits. This check runs the adapter's own functions on small worked cases.
Each case quotes the Agent E2 sentence that states the rule. Agent E2 is the source of truth, so a case fails when:
  - the quote is no longer in the Agent E2 file: read the new rule there, then change the case and the adapter,
  - the adapter's result differs from the value that the quoted rule gives.
A difference that waits for the author is a question in OPEN-QUESTIONS.md, and gets its case after the answer.

It reads both repositories from local clones and connects to nothing.
Exit 0: every case agrees. Exit 1: a difference. Exit 2: a repository could not be read.
"""
from __future__ import annotations

import argparse
import importlib
import sys
from pathlib import Path
from typing import Callable, NamedTuple

from knowledge_folder import knowledge_folder
from kpi_definitions import stub_sdk

RISK = "metrics.cluster.cluster_risk_metrics"
RISK_PAGE = "vsphere/object-types/cluster/models/cluster-risk.md"
HOST_AVAILABILITY = "metrics.host.host_availability"
AVAILABILITY_PAGE = "vsphere/object-types/cluster/metrics/availability.md"
VM_PAGE = "vsphere/object-types/vm/vm-performance.md"


class Case(NamedTuple):
    rule: str
    page: str                           # under Agent E2's knowledge folder
    quote: str                          # the sentence that states the rule, word for word
    module: str                         # the adapter module, under "Management Pack/app"
    value: Callable[[object], float]    # runs the adapter's function
    expected: float


def host(module, cores: int, threads: int, vcpus: int = 0, memory_gb: int = 0):
    """A host with one VM, in the adapter's own types."""
    vm = module.VmInfo(id="vm", name="vm", moid="vm-1", host_name="host", powered_on=True, vcpus=vcpus, memory_mb=memory_gb * 1024)
    return module.HostInventory("host", cores, threads, [vm])


CASES = [
    Case("Monster VM, CPU: 64 vCPUs on 64 cores with 128 threads", RISK_PAGE,
         "50% of the host's threads divided by the threads per core (2 with Hyper-Threading).", RISK,
         lambda m: m.cpu_monster_ratio(host(m, 64, 128, vcpus=64)), 2.0),
    Case("Monster VM, memory: 512 GB on 768 GB of DRAM", RISK_PAGE,
         "40% of the host's DRAM, or 256 GB, whichever is smaller.", RISK,
         lambda m: m.memory_monster_ratio({m.MEM_DRAM_CAPACITY: 768 * 1024 * 1024}, host(m, 64, 128, memory_gb=512)), 2.0),
    Case("ESXi CPU imbalance: 50% of 128 threads, 80% of 64 cores", "vsphere/technology/cpu/metrics/host/imbalance.md",
         "ESXi CPU Imbalance = count of running threads / count of running cores", RISK,
         lambda m: m.cpu_imbalance({m.CPU_THREAD_UTIL: 50, m.CPU_CORE_UTIL: 80}, host(m, 64, 128)), 1.25),
    Case("ESXi availability: powered off, the other three conditions met", AVAILABILITY_PAGE,
         "0% when the host is not powered on.", HOST_AVAILABILITY,
         lambda m: m.host_availability(0, m.HOST_CONDITIONS), 0.0),
    Case("ESXi availability: powered on, in maintenance mode", AVAILABILITY_PAGE,
         "Otherwise 25% × the number of conditions met, 1 to 4.", HOST_AVAILABILITY,
         lambda m: m.host_availability(1, {**m.HOST_CONDITIONS, "runtime|maintenanceState": "inMaintenance"}), 75.0),
    Case("Cluster availability: 4 hosts, N+1, one host at 0%", AVAILABILITY_PAGE,
         "N+1 reports 100% with 1 host unavailable (ignore the worst host, average the rest)",
         "metrics.cluster.cluster_availability",
         lambda m: m.cluster_availability([100, 100, 100, 0], 4, 1), 100.0),
    Case("VM Guest OS KPI: VM 80, Guest OS 60", VM_PAGE,
         "the average of VM Performance (%) and Guest OS Performance (%)", "metrics.vm.vm_guest_os_kpi",
         lambda m: m.vm_guest_os_kpi(80.0, 60.0), 70.0),
    Case("VM Guest OS KPI without VMware Tools: VM 80", VM_PAGE,
         "its VM Guest OS KPI is its VM Performance alone", "metrics.vm.vm_guest_os_kpi",
         lambda m: m.vm_guest_os_kpi(80.0, None), 80.0),
]


def compare(cases: list[Case], knowledge: Path) -> list[str]:
    """The cases whose quote is gone or whose result differs."""
    problems: list[str] = []
    for case in cases:
        page = knowledge / case.page
        if not page.is_file() or case.quote not in page.read_text(encoding="utf-8"):
            problems.append(f"{case.rule}: {case.page} no longer says '{case.quote}'. Read the new rule in Agent E2, "
                            f"then change this case and the adapter")
            continue
        got = case.value(importlib.import_module(case.module))
        if got is None or abs(got - case.expected) > 0.005:
            problems.append(f"{case.rule}: Agent E2's rule gives {case.expected}, the adapter ({case.module}) gives {got}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repos", type=Path, default=Path(__file__).resolve().parents[2],
                        help="folder that holds the clones agent-e2 and PCM-Adapter (default: next to this repository)")
    args = parser.parse_args()
    agent_e2, adapter = args.repos / "agent-e2", args.repos / "PCM-Adapter"
    for repo in (agent_e2, adapter):
        if not repo.is_dir():
            print(f"ERROR: {repo} not found. Clone it, or pass --repos.")
            return 2
    sys.path.insert(0, str(adapter / "Management Pack" / "app"))
    stub_sdk()
    problems = compare(CASES, agent_e2 / knowledge_folder(agent_e2))
    for p in problems:
        print(f"FAIL {p}")
    print(f"C1 KPI formulas: {len(CASES)} worked case(s), {len(problems)} difference(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
