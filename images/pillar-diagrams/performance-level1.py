# Source of performance-level1.svg. Run: python3 performance-level1.py > performance-level1.svg
# Level 1 is a relationship diagram. Arrow: from the object that impacts to the object that is impacted.
from xml.sax.saxutils import escape as e
W, H = 1920, 1400
FONT = "Segoe UI,Arial,sans-serif"
G = ("#e4f2e0", "#2e7d32", "#14331a")   # object with a performance score in the knowledge
T = ("#f1f1f1", "#8a8a8a", "#333333")   # thin: no performance score yet
B = ("#e3edf9", "#2a62b0", "#10264a")   # pillar
RED = "#c62828"
boxes, out = {}, []
def box(k, x, y, w, h, title, lines, c):
    boxes[k] = (x, y, w, h)
    dash = ' stroke-dasharray="7 5"' if c is T else ""
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c[0]}" stroke="{c[1]}" stroke-width="2"{dash}/>')
    out.append(f'<text x="{x+14}" y="{y+28}" font-family="Consolas,monospace" font-size="19" font-weight="bold" fill="{c[2]}">{e(title)}</text>')
    for i, l in enumerate(lines):
        out.append(f'<text x="{x+14}" y="{y+54+i*22}" font-family="{FONT}" font-size="15" fill="{c[2]}">{e(l)}</text>')
def label(x, y, t, col="#444"):
    out.append(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="14" fill="{col}" font-style="italic">{e(t)}</text>')
def line(x1, y1, x2, y2, t="", lx=8, ly=0, col="#444", mk="a"):
    out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2.4" marker-end="url(#{mk})"/>')
    if t: label((x1+x2)/2+lx, (y1+y2)/2+ly, t, col)
def B_(k, fx, side="b"):
    x, y, w, h = boxes[k]
    return (x + w*fx, y + (h if side == "b" else 0))
def edge(a, b, t="", fa=0.5, fb=0.5, **kw):
    x1, y1 = B_(a, fa, "b"); x2, y2 = B_(b, fb, "t")
    line(x1, y1, x2, y2 - 2, t, **kw)
box("pillar", 20, 16, 1880, 112, "Performance Management  (pillar: performance), Level 1: object types",
    ["Level 1 is a relationship diagram, not a flow. Arrow rule: from the object that impacts to the object that is impacted.",
     "Cluster and ESXi Performance (%) are scored from the contention of their VMs. That is how they are read, not how they impact.",
     "Performance is contention: a consumer waiting for a resource. Below the VM the arrows are drill-down: Business Application to Guest OS to VM."], B)
box("cluster", 100, 170, 480, 112, "Cluster", ["ClusterComputeResource", "Places the load of its hosts and pools (DRS).", "src: vsphere/object-types/cluster/cluster-vm-contention.md"], G)
box("dvs", 1300, 170, 520, 112, "Distributed switch", ["VmwareDistributedVirtualSwitch. No score, no charts.", "Two sides: port groups (VM), host NICs (ESXi).", "src: catalog/objects.yaml"], T)
box("esxi", 500, 380, 520, 124, "ESXi host", ["HostSystem. Provider: no contention of its own.", "A hot host or bad physical network hurts VMs.", "src: vsphere/architecture/provider-consumer.md"], G)
box("rp", 60, 620, 420, 136, "Resource pool", ["ResourcePool. Spans the hosts of its VMs.", "Limits and shares starve VMs; room is left.", "src: vsphere/object-types/resource-pool/", "resource-pool-design.md"], G)
box("ds", 860, 620, 420, 136, "Datastore", ["Datastore. No performance score yet (gap).", "Disk latency reaches the VM.", "src: vsphere/technology/storage/troubleshooting/", "vm-storage-performance-checks.md"], T)
box("pg", 1400, 620, 420, 136, "Port group", ["DistributedVirtualPortgroup. No score yet (gap).", "Spans the hosts of its VMs. Rx drops: own flow.", "src: vsphere/technology/network/vnic-rx-drops.md", "catalog/objects.yaml (VM to port group: many-to-many)"], T)
box("vm", 560, 900, 520, 122, "VM  (virtual motherboard)", ["VirtualMachine. VM Performance (%).", "Contention of vCPU, memory, disk and network.", "src: vsphere/object-types/vm/vm-performance.md"], G)
box("gos", 560, 1080, 520, 100, "Guest OS", ["Windows or Linux. Guest OS Performance (%).", "Slow inside the OS, or caused by the VM.", "src: guest-os/system/guest-os-performance.md"], G)
box("app", 560, 1240, 520, 100, "Business Application", ["Business application KPI.", "Tier: average of members. Business Application: worst tier.", "src: sp5-framework/performance/business-application-kpi.md"], G)
# impact arrows (black: relation in the knowledge)
edge("cluster", "esxi", "", fa=0.8, fb=0.2)
for i, t in enumerate(["Hosts get unequal load because of:", "DRS balance settings", "VM-host and VM-VM affinity rules", "Resource pools (shares, limits)", "EVC (CPU mode of the cluster)"]):
    label(625, 300 + i*18, t, "#222")
    if i == 0: pass
edge("cluster", "rp", "root of the pool tree", fa=0.3, fb=0.6, lx=-150, ly=10)
edge("esxi", "ds", "latency", fa=0.9, fb=0.45, lx=14, ly=0)
line(923, 620, 890, 506, "IOPS, throughput", lx=-130, ly=0)
edge("esxi", "vm", "shared host", fa=0.45, fb=0.3, lx=14, ly=130)
line(650, 900, 640, 506, "VM demand adds up", lx=-150, ly=0)
line(1020, 392, 1340, 284, "physical NICs (uplinks)", lx=-20, ly=-26)
edge("dvs", "pg", "port groups", fa=0.5, fb=0.75, lx=8)
edge("rp", "vm", "limits, shares", fa=0.6, fb=0.15, lx=-100, ly=50)
edge("ds", "vm", "disk latency", fa=0.4, fb=0.75, lx=10, ly=10)
edge("pg", "vm", "vNIC drops", fa=0.3, fb=0.95, lx=40, ly=40)
line(820, 1080, 820, 1024, "drill down: contention seen as OS wait", lx=10)
line(820, 1240, 820, 1182, "drill down: slow OS", lx=10)
# red: relationship the host knows, not exposed in VCF Operations
line(560, 506, 330, 618, "pools run on the host", lx=-190, ly=-30, col=RED, mk="r")
line(1020, 450, 1540, 618, "port groups run on the host", lx=-20, ly=-30, col=RED, mk="r")
# self loop
x, y, w, h = boxes["vm"]
out.append(f'<path d="M {x} {y+30} C {x-110} {y+10}, {x-110} {y+90}, {x} {y+h-22}" fill="none" stroke="#444" stroke-width="2.4" marker-end="url(#a)"/>')
label(x-300, y+h+2, "noisy neighbour: other VMs")
x, y, w, h = boxes["rp"]
out.append(f'<path d="M {x} {y+30} C {x-40} {y+10}, {x-40} {y+h-30}, {x} {y+h-22}" fill="none" stroke="#444" stroke-width="2.4" marker-end="url(#a)"/>')
label(x, y+h+18, "sibling pools: shares, across hosts")
# legend
out.append(f'<rect x="1400" y="980" width="26" height="18" fill="{G[0]}" stroke="{G[1]}" stroke-width="2"/><text x="1436" y="995" font-family="{FONT}" font-size="15">object with a performance score</text>')
out.append(f'<rect x="1400" y="1015" width="26" height="18" fill="{T[0]}" stroke="{T[1]}" stroke-width="2" stroke-dasharray="5 3"/><text x="1436" y="1030" font-family="{FONT}" font-size="15">object in the model, no score yet</text>')
out.append(f'<line x1="1400" y1="1058" x2="1426" y2="1058" stroke="{RED}" stroke-width="2.6"/><text x="1436" y="1063" font-family="{FONT}" font-size="15">relationship the host knows, not exposed in VCF Operations</text>')
print(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><marker id="a" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0,0 L10,4 L0,8 z" fill="#444"/></marker><marker id="r" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0,0 L10,4 L0,8 z" fill="{RED}"/></marker></defs><rect width="{W}" height="{H}" fill="#fafafa"/>' + "".join(out) + '</svg>')
