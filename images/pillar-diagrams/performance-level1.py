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
    ["Level 1 is a relationship diagram, not a flow. Arrow: from the object you look at to the object you look at next; the label says what you look for there.",
     "Cluster and ESXi Performance (%) are scored from the contention of their VMs. That is how they are read, not how they impact.",
     "Performance is contention: a consumer waiting for a resource. A pair has two arrows when each way asks a different question."], B)
box("cluster", 100, 170, 480, 112, "Cluster", ["ClusterComputeResource", "Places the load of its hosts and pools (DRS).", "src: vsphere/object-types/cluster/cluster-vm-contention.md"], G)
box("dvs", 1300, 170, 520, 112, "Distributed switch", ["VmwareDistributedVirtualSwitch. No score, no charts.", "Two sides: port groups (VM), host NICs (ESXi).", "src: catalog/objects.yaml"], T)
box("esxi", 500, 380, 520, 124, "ESXi host", ["HostSystem. Provider: no contention of its own.", "A hot host or bad physical network hurts VMs.", "src: vsphere/architecture/provider-consumer.md"], G)
box("rp", 60, 620, 420, 136, "Resource pool", ["ResourcePool. Spans the hosts of its VMs.", "Limits and shares starve VMs; room is left.", "src: vsphere/object-types/resource-pool/", "resource-pool-design.md"], G)
box("ds", 940, 620, 420, 136, "Datastore", ["Datastore. No performance score yet (gap).", "Disk latency reaches the VM.", "src: vsphere/technology/storage/troubleshooting/", "vm-storage-performance-checks.md"], T)
box("pg", 1400, 620, 420, 136, "Port group", ["DistributedVirtualPortgroup. No score yet (gap).", "Spans the hosts of its VMs. Rx drops: own flow.", "src: vsphere/technology/network/vnic-rx-drops.md", "catalog/objects.yaml (VM to port group: many-to-many)"], T)
box("vm", 560, 900, 520, 122, "VM  (virtual motherboard)", ["VirtualMachine. VM Performance (%).", "Contention of vCPU, memory, disk and network.", "src: vsphere/object-types/vm/vm-performance.md"], G)
box("gos", 560, 1080, 520, 112, "Guest OS", ["Windows or Linux. Guest OS Performance (%).", "Slow inside the OS, or caused by the VM.", "src: guest-os/system/guest-os-performance.md"], G)
box("app", 560, 1240, 520, 112, "Business Application", ["Business application KPI.", "Tier: average of members. Business Application: worst tier.", "src: sp5-framework/performance/business-application-kpi.md"], G)
box("folder", 1160, 1240, 520, 112, "vSphere VM Folder", ["Folder. No performance score of its own.", "Groups VMs: unit, department, application, tier.", "src: vcf-operations/dashboards/business-applications.md"], T)
# arrows: from the object you look at to the object you look at next; the label says what you look for there
import math
def clip(c, d, r, inv=False):
    # parameter t where the line c + t*d leaves (or enters) rectangle r
    x, y, w, h = r
    ts = []
    for k, lo, hi in ((0, x, x+w), (1, y, y+h)):
        if abs(d[k]) > 1e-9:
            ts += [(lo-c[k])/d[k], (hi-c[k])/d[k]]
    ts.sort()
    return ts
def arrow(a, b, t, off, col="#444", mk="a", dx=0, dy=0, shrink=2):
    ra, rb = boxes[a], boxes[b]
    ca = (ra[0]+ra[2]/2, ra[1]+ra[3]/2); cb = (rb[0]+rb[2]/2, rb[1]+rb[3]/2)
    d = (cb[0]-ca[0], cb[1]-ca[1]); L = math.hypot(*d)
    n = (-d[1]/L, d[0]/L)
    c0 = (ca[0]+n[0]*off, ca[1]+n[1]*off)
    def edge_t(r, c, d, pick):
        x, y, w, h = r
        best = None
        for k, lo, hi in ((0, x, x+w), (1, y, y+h)):
            if abs(d[k]) > 1e-9:
                for v in (lo, hi):
                    t_ = (v-c[k])/d[k]
                    p = (c[0]+t_*d[0], c[1]+t_*d[1])
                    o = 1 - k
                    lo2, hi2 = ((y, y+h) if k == 0 else (x, x+w))
                    if lo2-1e-6 <= p[o] <= hi2+1e-6:
                        best = t_ if best is None else (min(best, t_) if pick == "min" else max(best, t_))
        return best
    t1 = edge_t(ra, c0, d, "max") if False else None
    # leaving A: the largest t among A's edge hits that is <= 0.5; entering B: the smallest t >= 0.5
    def hits(r):
        x, y, w, h = r
        out = []
        for k, lo, hi in ((0, x, x+w), (1, y, y+h)):
            if abs(d[k]) > 1e-9:
                for v in (lo, hi):
                    t_ = (v-c0[k])/d[k]
                    p = (c0[0]+t_*d[0], c0[1]+t_*d[1])
                    lo2, hi2 = ((y, y+h) if k == 0 else (x, x+w))
                    if lo2-1e-6 <= p[1-k] <= hi2+1e-6: out.append(t_)
        return out
    ta = max(t for t in hits(ra) if t <= 0.5)
    tb = min(t for t in hits(rb) if t >= 0.5)
    x1, y1 = c0[0]+ta*d[0], c0[1]+ta*d[1]
    x2, y2 = c0[0]+tb*d[0], c0[1]+tb*d[1]
    ux, uy = d[0]/L, d[1]/L
    out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2-ux*shrink:.1f}" y2="{y2-uy*shrink:.1f}" stroke="{col}" stroke-width="2.4" marker-end="url(#{mk})"/>')
    mx, my = (x1+x2)/2, (y1+y2)/2
    side = 1 if off > 0 else -1
    anchor = "start" if n[0]*side > 0 else "end"
    lx, ly = mx + n[0]*side*10 + dx, my + n[1]*side*10 + dy + 5
    for i, part in enumerate(t.split("|")):
        out.append(f'<text x="{lx:.0f}" y="{ly+i*18:.0f}" text-anchor="{anchor}" font-family="{FONT}" font-size="14" font-style="italic" fill="{col}" stroke="#fafafa" stroke-width="5" paint-order="stroke">{e(part)}</text>')
def pair(a, b, ab, ba, col="#444", mk="a", o=14, d1=(0, 0), d2=(0, 0)):
    arrow(a, b, ab, -o, col, mk, *d1)
    arrow(b, a, ba, -o, col, mk, *d2)
pair("cluster", "esxi", "find the hot host", "Sibling + Rules")
pair("cluster", "rp", "pool tree, shares", "Sibling + Rules")
pair("esxi", "rp", "pools on this host", "limit set: room on hosts?", RED, "r")
pair("esxi", "vm", "find victim VMs,|then villain VMs", "Parent Saturation,|Sibling + Rules")
pair("esxi", "ds", "latency", "IOPS, throughput")
arrow("dvs", "esxi", "host NICs side", -14)
pair("dvs", "pg", "which port groups?", "Sibling + Rules")
pair("esxi", "pg", "port groups on this host", "hosts of its VMs", RED, "r")
pair("rp", "vm", "(victim VMs, villain VMs)", "limits, shares")
pair("ds", "vm", "who drives the IOPS", "disk latency", d1=(60, -40))
pair("pg", "vm", "who drops packets", "Sibling + Rules", d1=(30, 10), d2=(112, -48))
pair("gos", "vm", "Is VM slow?", "VM green: look in the OS")
pair("app", "gos", "Is OS slow?", "which application is hit")
arrow("folder", "gos", "Is OS slow?", -14, dx=40, dy=-26)
for i, t in enumerate(["Cluster to ESXi host. Hosts get unequal load because of:", "DRS balance settings", "VM-host and VM-VM affinity rules", "Resource pools (shares, limits)", "EVC (CPU mode of the cluster)", "Hosts set up differently (BIOS, power policy, drivers, firmware)"]):
    label(610, 196 + i*20, t, "#222")
# self loop
x, y, w, h = boxes["vm"]
out.append(f'<path d="M {x} {y+30} C {x-110} {y+10}, {x-110} {y+90}, {x} {y+h-22}" fill="none" stroke="#444" stroke-width="2.4" marker-end="url(#a)"/>')
label(x-300, y+h+2, "noisy neighbour: other VMs")
x, y, w, h = boxes["rp"]
out.append(f'<path d="M {x} {y+30} C {x-40} {y+10}, {x-40} {y+h-30}, {x} {y+h-22}" fill="none" stroke="#444" stroke-width="2.4" marker-end="url(#a)"/>')
label(x, y+h+18, "sibling pools: shares, across hosts")
x, y, w, h = boxes["pg"]
out.append(f'<path d="M {x+w} {y+30} C {x+w+70} {y+10}, {x+w+70} {y+h-30}, {x+w} {y+h-22}" fill="none" stroke="#444" stroke-width="2.4" marker-end="url(#a)"/>')
out.append(f'<text x="{x+w+90}" y="{y+h+18}" text-anchor="end" font-family="{FONT}" font-size="14" font-style="italic" fill="#444">{e("sibling port groups: same hosts, shared uplinks")}</text>')
x, y, w, h = boxes["gos"]
out.append(f'<path d="M {x+w} {y+30} C {x+w+70} {y+10}, {x+w+70} {y+h-30}, {x+w} {y+h-22}" fill="none" stroke="#444" stroke-width="2.4" marker-end="url(#a)"/>')
for i, t in enumerate(["sibling Guest OS: same Business Application,", "then the same vSphere VM folder"]):
    label(x+w+90, y+h/2-4+i*20, t)
# legend
out.append(f'<rect x="1400" y="980" width="26" height="18" fill="{G[0]}" stroke="{G[1]}" stroke-width="2"/><text x="1436" y="995" font-family="{FONT}" font-size="15">object with a performance score</text>')
out.append(f'<rect x="1400" y="1015" width="26" height="18" fill="{T[0]}" stroke="{T[1]}" stroke-width="2" stroke-dasharray="5 3"/><text x="1436" y="1030" font-family="{FONT}" font-size="15">object in the model, no score yet</text>')
out.append(f'<line x1="1400" y1="1058" x2="1426" y2="1058" stroke="{RED}" stroke-width="2.6"/><text x="1436" y="1063" font-family="{FONT}" font-size="15">relationship the host knows, not exposed in VCF Operations</text>')
print(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><marker id="a" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0,0 L10,4 L0,8 z" fill="#444"/></marker><marker id="r" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0,0 L10,4 L0,8 z" fill="{RED}"/></marker></defs><rect width="{W}" height="{H}" fill="#fafafa"/>' + "".join(out) + '</svg>')
