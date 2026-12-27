# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Check C6: Agent E2's scope file and its flow files agree, and every flow a caller names is in the scope file.

Agent E2 owns the scope file (contract C6 in spec/design/system.md, R-E2-041, R-E2-044). The check reads agent-e2's
ai-knowledge/catalog/scope.yaml and its knowledge files, and the clones of the callers (private-cloud-manager, isvara, PCM-Adapter).
It fails when:
  - the file does not parse to the four lists answered_with_flow, answered_from_knowledge, thin and outside_scope,
    or an entry lacks a field R-E2-041 requires,
  - a flow file (retriever_guide health-check, troubleshooting or decision-tree) has no entry, or has more than one,
  - an entry names a flow, file or folder that does not exist,
  - a caller names a flow id that is not an entry. A caller names a flow by its file id, in code or in a specification file.
    isvara.io takes Agent E2 as a snapshot, so its names are compared with the scope file and the flow files at the commit of
    isvara's export pin (R-E2-098); the other callers are compared with the newest file. A pin that names a commit the clone does
    not hold fails, and never falls back to the newest file,
  - a caller's note on how it calls Agent E2 (R-E2-046) is missing, or lacks a link to agent-e2-api.md or to scope.yaml.
Exit 0: the contract holds. Exit 1: a difference. Exit 2: a repository could not be read.
It reads local clones and connects to nothing.
"""
from __future__ import annotations

import argparse
import glob
import re
import subprocess
import sys
from pathlib import Path

import yaml

import export_pin
from knowledge_folder import knowledge_folder

HERE = Path(__file__).resolve().parent
CALLERS = ("private-cloud-manager", "isvara", "PCM-Adapter")
FLOW_KINDS = ("health-check", "troubleshooting", "decision-tree")
LISTS = ("answered_with_flow", "answered_from_knowledge", "thin", "outside_scope")
REQUIRED = {
    "answered_with_flow": ("id", "question", "object", "kind", "flow", "entered_from", "hands_off_to", "examples"),
    "answered_from_knowledge": ("id", "question", "examples"),
    "thin": ("id", "what", "holds", "source"),
    "outside_scope": ("id", "what", "examples", "source", "answer"),
}
# A caller names a flow by its file id. These shapes name a flow file even when the file is gone or renamed.
FLOW_SHAPE = re.compile(r"\b(?:vsphere|guest-os|vcf-operations|sp5-framework)/[a-z0-9][a-z0-9/-]*[a-z0-9]")
# Each caller documents how it calls Agent E2 (R-E2-046): its repository and the file. The file links the service contract and the
# scope file instead of restating them.
CALLER_NOTES = {"private-cloud-manager": "pcm/core/design-notes/calling-agent-e2.md", "isvara": "architecture/calling-agent-e2.md"}
NOTE_LINKS = ("agent-e2-api.md", "scope.yaml")
SKIP_PARTS = ("node_modules/", "book/export/", "package-lock.json")
MAX_BYTES = 2_000_000


def metadata(path: Path) -> dict:
    """The yaml block of a knowledge file's last section, '## Metadata'."""
    text = path.read_text(encoding="utf-8")
    m = list(re.finditer(r"\n## Metadata[ \t]*\n\s*```yaml[ \t]*\n", text))
    if not m or not text.rstrip().endswith("```"):
        return {}
    return yaml.safe_load(text[m[-1].end():].rstrip().removesuffix("```")) or {}


def knowledge_files(agent_e2: Path) -> tuple[dict[str, str], set[str]]:
    """({flow id: kind}, every knowledge file id). The id is the path under the knowledge folder, without .md."""
    root = agent_e2 / knowledge_folder(agent_e2)
    flows, ids = {}, set()
    for p in sorted(root.rglob("*.md")):
        fid = p.relative_to(root).with_suffix("").as_posix()
        ids.add(fid)
        kind = metadata(p).get("retriever_guide")
        if kind in FLOW_KINDS:
            flows[fid] = kind
    return flows, ids


def as_list(value) -> list:
    return value if isinstance(value, list) else [] if value is None else [value]


def check_scope(scope, flows: dict[str, str], ids: set[str], kb: Path) -> list[str]:
    """Problems of the scope file against the flow files and knowledge files; an empty list means it holds."""
    if not isinstance(scope, dict):
        return ["scope.yaml does not parse to four lists"]
    out = [f"scope.yaml has the key {k}; it holds the four lists only" for k in scope if k not in LISTS]
    out += [f"scope.yaml has no list {n}" for n in LISTS if not isinstance(scope.get(n), list)]
    entry_ids: dict[str, str] = {}
    for name in LISTS:
        for n, e in enumerate(scope.get(name) or [], 1):
            if not isinstance(e, dict):
                out.append(f"scope.yaml {name} entry {n} is not a mapping")
                continue
            who = f"{name} entry {e.get('id', n)}"
            out += [f"scope.yaml {who} has no {k}" for k in REQUIRED[name]
                    if not e.get(k) and not (k in ("entered_from", "hands_off_to") and isinstance(e.get(k), list))]
            if name == "answered_from_knowledge" and not (e.get("folders") or e.get("files")):
                out.append(f"scope.yaml {who} names no folders or files")
            if e.get("id"):
                if e["id"] in entry_ids:
                    out.append(f"scope.yaml id {e['id']} is used twice")
                entry_ids[e["id"]] = name
            out += [f"scope.yaml {who} names folder {f}, which does not exist" for f in as_list(e.get("folders"))
                    if not (kb / f).is_dir()]
            out += [f"scope.yaml {who} names file {f}, which does not exist" for f in as_list(e.get("files"))
                    if f not in ids and not glob.glob(str(kb / (f + ".md")))]
            if name == "answered_with_flow" and e.get("flow") and e["flow"] not in flows:
                out.append(f"scope.yaml {who} names flow {e['flow']}, which is not a flow file")
    entries = [e for e in scope.get("answered_with_flow") or [] if isinstance(e, dict)]
    for flow in sorted(flows):
        n = sum(1 for e in entries if e.get("flow") == flow)
        if n != 1:
            out.append(f"flow file {flow} has {n} entries in scope.yaml; it needs exactly one" if n else
                       f"flow file {flow} has no entry in scope.yaml")
    return out


def named_flows(text: str, flows: dict[str, str], entry_flows: set[str]) -> set[str]:
    """Flow ids a caller's text names: an existing flow file id, or a path of a flow's shape that is not an entry."""
    found = set()
    for token in FLOW_SHAPE.findall(text):
        token = token.rstrip("/-")
        if token in flows or token in entry_flows:
            found.add(token)
        elif re.search(r"/(troubleshooting|decision-tree)/[^/]{3,}$|-health-check$", token):  # x and y are placeholders
            found.add(token)
    return found


def note_problems(repo: Path) -> list[str]:
    """The caller's note on how it calls Agent E2 exists and links agent-e2-api.md and scope.yaml. Empty for a repository with no note named."""
    rel = CALLER_NOTES.get(repo.name)
    if rel is None:
        return []
    path = repo / rel
    if not path.is_file():
        return [f"{repo.name}/{rel} is missing: each caller documents how it calls Agent E2"]
    text = path.read_text(encoding="utf-8")
    return [f"{repo.name}/{rel} has no link to {n}" for n in NOTE_LINKS if not re.search(r"\]\([^)\s]*" + re.escape(n) + r"[^)]*\)", text)]


def caller_names(repo: Path, flows: dict[str, str], entry_flows: set[str]):
    """(file, flow ids it names) for each tracked text file of a caller, or None when its files cannot be listed."""
    tracked = subprocess.run(["git", "-C", str(repo), "ls-files"], capture_output=True, text=True)
    if tracked.returncode != 0:
        return None
    found = []
    for rel in tracked.stdout.splitlines():
        p = repo / rel
        if any(s in rel for s in SKIP_PARTS) or not p.is_file() or p.stat().st_size > MAX_BYTES:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        names = named_flows(text, flows, entry_flows)
        if names:
            found.append((rel, names))
    return found


def caller_problems(repo: Path, flows: dict[str, str], entry_flows: set[str]) -> list[str]:
    found = caller_names(repo, flows, entry_flows)
    if found is None:
        return [f"{repo.name}: cannot list its files"]
    return [f"{repo.name}/{rel} names flow {name}, which has no entry in scope.yaml"
            for rel, names in found for name in sorted(names - entry_flows)]


def git_show(agent_e2: Path, commit: str, rel: str) -> str | None:
    r = subprocess.run(["git", "-C", str(agent_e2), "show", f"{commit}:{rel}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def scope_at(agent_e2: Path, commit: str) -> tuple[dict[str, str], set[str]] | None:
    """({flow id: kind}, flow ids of the entries) of the knowledge folder at a commit; None when the scope file is not there."""
    folder = knowledge_folder(agent_e2)
    text = git_show(agent_e2, commit, f"{folder}/catalog/scope.yaml")
    if text is None:
        return None
    scope = yaml.safe_load(text)
    entry_flows = {e.get("flow") for e in (scope or {}).get("answered_with_flow") or [] if isinstance(e, dict)}
    grep = subprocess.run(["git", "-C", str(agent_e2), "grep", "-l", "retriever_guide:", commit, "--", folder],
                          capture_output=True, text=True)
    flows = {}
    for line in grep.stdout.splitlines():
        rel = line.split(":", 1)[1]
        if not rel.endswith(".md"):
            continue
        body = git_show(agent_e2, commit, rel) or ""
        m = list(re.finditer(r"\n## Metadata[ \t]*\n\s*```yaml[ \t]*\n", body))
        if not m or not body.rstrip().endswith("```"):
            continue
        kind = (yaml.safe_load(body[m[-1].end():].rstrip().removesuffix("```")) or {}).get("retriever_guide")
        if kind in FLOW_KINDS:
            flows[Path(rel).relative_to(folder).with_suffix("").as_posix()] = kind
    return flows, entry_flows


def isvara_problems(isvara: Path, agent_e2: Path, entry_flows: set[str]) -> tuple[list[str], str | None, set[str]]:
    """(problems, the pinned commit, flows isvara names that the newest scope file no longer lists), R-E2-098.
    isvara's names are compared with the scope file at the commit of its export pin. A pin that cannot be read, or a commit the
    clone lacks, is a problem; the newest file is never the fallback."""
    try:
        commit = export_pin.read_pin(isvara)
    except ValueError as e:
        return [str(e)], None, set()
    pinned = scope_at(agent_e2, commit) if export_pin.holds(agent_e2, commit) else None
    if pinned is None:
        return [f"isvara's export pin names agent-e2 commit {commit}, which the agent-e2 clone does not hold or which has no scope file; "
                f"the check does not fall back to the newest scope file"], commit, set()
    flows, pinned_entries = pinned
    found = caller_names(isvara, flows, pinned_entries)
    if found is None:
        return [f"{isvara.name}: cannot list its files"], commit, set()
    problems, behind = [], set()
    for rel, names in found:
        problems += [f"{isvara.name}/{rel} names flow {n}, which has no entry in scope.yaml at pinned commit {commit[:12]}"
                     for n in sorted(names - pinned_entries)]
        behind |= (names & pinned_entries) - entry_flows
    return problems, commit, behind


def main_with(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repos", type=Path, default=HERE.parents[1], help="the folder that holds the clones")
    args = ap.parse_args(argv)
    agent_e2 = args.repos / "agent-e2"
    path = agent_e2 / knowledge_folder(agent_e2) / "catalog" / "scope.yaml"
    print("C6 scope file")
    if not path.is_file():
        print(f"ERROR: {path} not found")
        return 2
    flows, ids = knowledge_files(agent_e2)
    scope = yaml.safe_load(path.read_text(encoding="utf-8"))
    problems = check_scope(scope, flows, ids, agent_e2 / knowledge_folder(agent_e2))
    entry_flows = {e.get("flow") for e in (scope or {}).get("answered_with_flow") or [] if isinstance(e, dict)}
    for caller in CALLERS:
        if caller == "isvara" and (args.repos / caller).is_dir():
            found, commit, behind = isvara_problems(args.repos / caller, agent_e2, entry_flows)
            problems += found + note_problems(args.repos / caller)
            if commit:
                print(f"isvara is compared with agent-e2 commit {commit} (its export pin)")
                print(f"{len(behind)} flow(s) isvara names that the newest scope file no longer lists; the next pin update has to clear them")
        elif (args.repos / caller).is_dir():
            problems += caller_problems(args.repos / caller, flows, entry_flows) + note_problems(args.repos / caller)
        else:
            print(f"{caller} clone not found: its flow names are not checked (not run)")
    entries = sum(len(scope[n]) for n in LISTS if isinstance(scope, dict) and isinstance(scope.get(n), list))
    print(f"{entries} entries, {len(flows)} flow files")
    for p in problems:
        print("FAIL", p)
    print(f"Scope file: {len(problems)} problem(s)")
    return 1 if problems else 0


def main() -> int:
    return main_with()


if __name__ == "__main__":
    sys.exit(main())
