# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Check of workflows and dependency updates: least rights, pinned actions, Dependabot, and the branch cleanup.

R-WS-012 (DESIGN-25, DESIGN-26), in the tracked files of every clone:
- every workflow in `.github/workflows/` declares `permissions` at its top level;
- every `uses:` names an action of `actions/` (GitHub's own, by major version), a local path, a workflow of this
  workspace, or any other action by its full 40-character commit hash;
- no workflow names the Vercel AI Gateway key (`AI_GATEWAY_API_KEY`, `VERCEL_OIDC_TOKEN`): a check on a pull request
  never calls a model, so no pull request spends money (DESIGN-31);
- `.github/dependabot.yml` exists and has an update entry for `github-actions`, one for `npm` when a
  `package-lock.json` is tracked, and one for `pip` when a `requirements.txt` is tracked, in that file's folder.
R-WS-014 (DESIGN-28): every repository has a workflow that calls the workspace's branch cleanup; the workspace
runs its own `.github/workflows/branch-cleanup.yml`.
R-WS-023 (T-WS-023g): each child repository has a workflow that calls the workspace's roadmap ledger on `pull_request`
and on a schedule, with `contents: read` and `pull-requests: read` only.

A repository with no clone is reported as not run. tools/test_workflows.py plants a break of each kind.
Exit 0: no problem. Exit 1: a problem. Exit 2: no repository could be read.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

import yaml

REPOS = ["private-cloud-workspace", "agent-e2", "PCM-Adapter", "private-cloud-manager", "isvara"]
OWN = re.compile(r"^(?:actions/[\w.-]+@v\d+|\./.+|e1-rahabok/private-cloud-workspace/\.github/workflows/[\w.-]+@main)$")
PINNED = re.compile(r"^[\w.-]+/[\w./-]+@[0-9a-f]{40}$")
CLEANUP = "e1-rahabok/private-cloud-workspace/.github/workflows/branch-cleanup.yml@main"
LEDGER = "e1-rahabok/private-cloud-workspace/.github/workflows/roadmap-ledger.yml@main"
LEDGER_RIGHTS = {"contents", "pull-requests"}
USES = re.compile(r"^\s*-?\s*uses:\s*['\"]?([^'\"\s#]+)")
GATEWAY_KEY = re.compile(r"\b(AI_GATEWAY_API_KEY|VERCEL_OIDC_TOKEN)\b")


def tracked(clone: Path) -> list[str]:
    return subprocess.run(["git", "-C", str(clone), "ls-files"], capture_output=True, text=True).stdout.split("\n")


def ecosystems(clone: Path) -> dict[tuple[str, str], bool]:
    path = clone / ".github" / "dependabot.yml"
    if not path.exists():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    found = {}
    for u in data.get("updates", []) or []:
        folder = "/" + str(u.get("directory", "/")).strip("/")
        found[(u.get("package-ecosystem"), folder.rstrip("/") or "/")] = True
    return found


def ledger_caller(data: dict) -> bool:
    """The workflow calls the roadmap ledger on pull_request and on a schedule, with read rights on contents and pull requests only."""
    on = data.get("on") or data.get(True) or {}
    jobs = [j for j in (data.get("jobs") or {}).values() if isinstance(j, dict) and j.get("uses") == LEDGER]
    if not jobs or not {"pull_request", "schedule"} <= set(on if isinstance(on, (dict, list)) else [on]):
        return False
    granted = [data.get("permissions")] + [j.get("permissions") for j in jobs]
    return all(isinstance(g, dict) and set(g) <= LEDGER_RIGHTS and set(g.values()) <= {"read"} for g in granted)


def sibling_token_problems(clone: Path) -> list[str]:
    """Each job that runs sibling_refs.py sets GH_TOKEN from the job's token and holds no right beyond contents: read (R-WS-024, T-WS-024e)."""
    problems = []
    for f in sorted((clone / ".github" / "workflows").glob("*.y*ml")):
        data = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        for name, job in (data.get("jobs") or {}).items():
            steps = [st for st in (job.get("steps") or []) if "sibling_refs.py" in str(st.get("run", ""))]
            if not steps:
                continue
            where = f"{f.name}, job {name}"
            for st in steps:
                if str((st.get("env") or {}).get("GH_TOKEN", "")).replace(" ", "") != "${{github.token}}":
                    problems.append(f"{where}: the step that runs sibling_refs.py does not set GH_TOKEN from the job's token (R-WS-024)")
            for rights in (data.get("permissions"), job.get("permissions")):
                if rights is not None and rights != {"contents": "read"}:
                    problems.append(f"{where}: grants {rights}, more than contents: read (R-WS-024)")
    return problems


def scanner_problems(repo: str, clone: Path, files: list[str]) -> list[str]:
    """A repository with Python dependencies runs pip-audit and bandit in a workflow; one with an npm lock file runs npm audit (R-WS-036, T-WS-036b)."""
    text = "\n".join((clone / f).read_text(encoding="utf-8") for f in files
                     if re.match(r"^\.github/workflows/[^/]+\.ya?ml$", f))
    code = [l for l in text.split("\n") if not l.lstrip().startswith("#")]
    code = "\n".join(code)
    problems = []
    names = [f.rsplit("/", 1)[-1] for f in files]
    if any(re.match(r"^requirements.*\.txt$", n) for n in names):
        for tool in ("pip-audit", "bandit"):
            if tool not in code:
                problems.append(f"{repo}: no workflow runs {tool}, though the repository declares Python dependencies (R-WS-036)")
    if "package-lock.json" in names and "npm audit" not in code:
        problems.append(f"{repo}: no workflow runs npm audit, though the repository holds a package-lock.json (R-WS-036)")
    return problems


def problems_in(repo: str, clone: Path) -> list[str]:
    problems = []
    files = tracked(clone)
    ledger = repo == "private-cloud-workspace"
    cleanup = repo == "private-cloud-workspace" and ".github/workflows/branch-cleanup.yml" in files
    for f in files:
        if not re.match(r"^\.github/workflows/[^/]+\.ya?ml$", f):
            continue
        text = (clone / f).read_text(encoding="utf-8")
        data = yaml.safe_load(text) or {}
        if "permissions" not in data:
            problems.append(f"{repo}: {f} declares no top-level permissions (R-WS-012)")
        ledger = ledger or ledger_caller(data)
        for number, line in enumerate(text.split("\n"), 1):
            if line.lstrip().startswith("#"):
                continue
            m = USES.match(line)
            if m and not (OWN.match(m.group(1)) or PINNED.match(m.group(1))):
                problems.append(f"{repo}: {f}:{number} uses '{m.group(1)}', not pinned to a commit hash (R-WS-012)")
            if m and m.group(1) == CLEANUP:
                cleanup = True
            key = GATEWAY_KEY.search(line)
            if key:
                problems.append(f"{repo}: {f}:{number} names {key.group(1)}: a workflow never calls a model (R-WS-012, DESIGN-31)")
    if not cleanup:
        problems.append(f"{repo}: no workflow calls the branch cleanup, {CLEANUP} (R-WS-014)")
    if not ledger:
        problems.append(f"{repo}: no workflow calls the roadmap ledger on pull_request and on a schedule with contents and pull-requests read only, {LEDGER} (R-WS-023)")
    problems += scanner_problems(repo, clone, files)
    found = ecosystems(clone)
    if not (clone / ".github" / "dependabot.yml").exists():
        problems.append(f"{repo}: .github/dependabot.yml is missing (R-WS-012)")
        return problems
    if not any(e == "github-actions" for e, _ in found):
        problems.append(f"{repo}: .github/dependabot.yml has no github-actions entry (R-WS-012)")
    for f in files:
        name = f.rsplit("/", 1)[-1]
        system = {"package-lock.json": "npm", "requirements.txt": "pip"}.get(name)
        if system:
            folder = "/" + (f.rsplit("/", 1)[0] if "/" in f else "")
            folder = folder.rstrip("/") or "/"
            if (system, folder) not in found:
                problems.append(f"{repo}: {f} has no {system} entry for '{folder}' in .github/dependabot.yml (R-WS-012)")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repos", type=Path, default=Path(__file__).resolve().parents[2],
                        help="folder that holds the clones (default: next to this repository)")
    args = parser.parse_args()
    problems, read, not_run = [], 0, []
    for repo in REPOS:
        clone = args.repos / repo
        if not (clone / ".git").exists():
            not_run.append(repo)
            continue
        read += 1
        problems += problems_in(repo, clone)
        if repo == "private-cloud-workspace":
            problems += [f"{repo}: {p}" for p in sibling_token_problems(clone)]
    for repo in not_run:
        print(f"NOT RUN {repo}: no clone")
    for p in problems:
        print(f"FAIL {p}")
    print(f"Workflows: {read} repositories read, {len(problems)} problem(s)")
    if read == 0:
        return 2
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
