"""Pick the ref of each sibling repository for the cross-repo checks (R-WS-024, T-WS-024a).

  python tools/sibling_refs.py --branch <pull request branch> --repos agent-e2 PCM-Adapter [--github-output FILE]

A sibling that has a branch named like the pull request's branch is taken at that branch; one that lacks it is taken at main.
A branch lookup that errors fails and names the repository: a network, permission or rate-limit error is never read as "no such branch".
Every lookup is a call of GitHub's API with the token in GH_TOKEN (`contents: read`, never printed). A missing token fails the run: there is no anonymous call (R-WS-024).
A same-named branch that does not contain its repository's current main fails and says to merge main into it.
Prints one line per repository: `<repo>: <ref>`. With --github-output, also writes `ref_<repo>=<ref>` for the workflow.
Exit 0: every ref picked. Exit 1: a pick could not be made.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

OWNER = "e1-rahabok"
API = "https://api.github.com"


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
        raise PickError(f"{repo}: the lookup of branch {branch} failed (exit code {code}, {out.strip() or 'no answer'}); the run stops rather than read it as 'no such branch'")
    if not contains_main(repo, branch):
        raise PickError(f"{repo}: branch {branch} does not contain the head of main; merge main into it")
    return branch


def token() -> str:
    """The job's read-only token, from GH_TOKEN; a missing one fails the run and never falls back to an anonymous call."""
    value = os.environ.get("GH_TOKEN", "").strip()
    if not value:
        raise PickError("GH_TOKEN is not set: the lookups carry the job's read-only token and never run anonymous (R-WS-024)")
    return value


def api_get(repo: str, path: str) -> tuple[int, dict]:
    """GET <API>/repos/<owner>/<repo>/<path> with the token; returns (HTTP status, JSON body). A network error is raised as PickError."""
    req = urllib.request.Request(f"{API}/repos/{OWNER}/{repo}/{path}",
                                 headers={"Accept": "application/vnd.github+json", "Authorization": f"Bearer {token()}"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, json.load(resp)
    except urllib.error.HTTPError as e:
        try:
            body = json.load(e)
        except ValueError:
            body = {}
        return e.code, body
    except (urllib.error.URLError, ValueError, OSError) as e:
        raise PickError(f"{repo}: the call to GitHub failed ({e})")


def api_lookup(repo: str, branch: str) -> tuple[int, str]:
    """(0, name) when the branch exists, (2, "") when GitHub says 404, (1, reason) for anything else, a rate limit included."""
    status, body = api_get(repo, "branches/" + urllib.parse.quote(branch, safe=""))
    if status == 200:
        return 0, body.get("name", branch)
    if status == 404:
        return 2, ""
    return 1, f"HTTP {status}"


def api_contains_main(repo: str, branch: str) -> bool:
    """GitHub's compare of main...branch: `ahead` or `identical` means the branch holds main's head."""
    status, body = api_get(repo, "compare/main..." + urllib.parse.quote(branch, safe=""))
    if status != 200 or "status" not in body:
        raise PickError(f"{repo}: the comparison of main with branch {branch} failed (HTTP {status})")
    return body["status"] in ("ahead", "identical")


def pick_all(repos, branch, lookup=api_lookup, contains_main=api_contains_main) -> dict[str, str]:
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
        token()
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
