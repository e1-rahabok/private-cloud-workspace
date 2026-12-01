"""Pick the ref of each sibling repository for the cross-repo checks (R-WS-024, T-WS-024a).

  python tools/sibling_refs.py --branch <pull request branch> --repos agent-e2 PCM-Adapter [--github-output FILE]

A sibling that has a branch named like the pull request's branch is taken at that branch; one that lacks it is taken at main.
A branch lookup that errors fails and names the repository: a network or permission error is never read as "no such branch".
A same-named branch that does not contain its repository's current main fails and says to merge main into it.
Prints one line per repository: `<repo>: <ref>`. With --github-output, also writes `ref_<repo>=<ref>` for the workflow.
Exit 0: every ref picked. Exit 1: a pick could not be made.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request

OWNER = "e1-rahabok"


class PickError(Exception):
    """A ref that cannot be picked; the message names the repository."""


def pick_ref(repo: str, branch: str, lookup, contains_main) -> str:
    """lookup(repo, branch) -> (exit code of `git ls-remote --exit-code --heads`, its output);
    contains_main(repo, branch) -> True when the branch holds the head of the repository's main."""
    if not branch or branch == "main":
        return "main"
    code, out = lookup(repo, branch)
    if code == 2:
        return "main"
    if code != 0 or not out.strip():
        raise PickError(f"{repo}: the lookup of branch {branch} failed (exit code {code}); the run stops rather than read it as 'no such branch'")
    if not contains_main(repo, branch):
        raise PickError(f"{repo}: branch {branch} does not contain the head of main; merge main into it")
    return branch


def git_lookup(repo: str, branch: str) -> tuple[int, str]:
    r = subprocess.run(["git", "ls-remote", "--exit-code", "--heads", f"https://github.com/{OWNER}/{repo}.git", branch],
                       capture_output=True, text=True)
    return r.returncode, r.stdout


def api_contains_main(repo: str, branch: str) -> bool:
    """GitHub's compare of main...branch: `ahead` or `identical` means the branch holds main's head."""
    req = urllib.request.Request(f"https://api.github.com/repos/{OWNER}/{repo}/compare/main...{branch}",
                                 headers={"Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN_SIBLINGS") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp)["status"] in ("ahead", "identical")
    except (urllib.error.URLError, KeyError, ValueError) as e:
        raise PickError(f"{repo}: the comparison of main with branch {branch} failed ({e})")


def pick_all(repos, branch, lookup=git_lookup, contains_main=api_contains_main) -> dict[str, str]:
    refs, errors = {}, []
    for repo in repos:
        try:
            refs[repo] = pick_ref(repo, branch, lookup, contains_main)
        except PickError as e:
            errors.append(str(e))
    if errors:
        raise PickError("\n".join(errors))
    return refs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--branch", default="")
    ap.add_argument("--repos", nargs="+", required=True)
    ap.add_argument("--github-output")
    args = ap.parse_args()
    try:
        refs = pick_all(args.repos, args.branch)
    except PickError as e:
        print("FAIL", e)
        return 1
    for repo, ref in refs.items():
        print(f"{repo}: {ref}")
    if args.github_output:
        with open(args.github_output, "a", encoding="utf-8") as f:
            for repo, ref in refs.items():
                f.write(f"ref_{re.sub(r'[^A-Za-z0-9]', '_', repo)}={ref}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
