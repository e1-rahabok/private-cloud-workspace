# /// script
# requires-python = ">=3.10"
# ///
"""Roadmap ledger: every pull request names its roadmap line, and every merged pull request is on the roadmap.

R-WS-023 (DESIGN-33). Two commands, both reading the workspace's ROADMAP.md:

    pr     checks one pull request's description: exactly one `Roadmap:` line, either
           `Roadmap: M<n>, <start of a work line of that milestone, 25 characters or more>` or
           `Roadmap: none, <a reason of three words or more>`. The description is read from the event file
           that GitHub Actions gives a workflow ($GITHUB_EVENT_PATH), never from a workflow expression.
    daily  lists every pull request merged into a default branch more than 24 hours ago that ROADMAP.md does not name
           (by `<repository>#<number>` or by its address) and that carries no valid `Roadmap: none` line, and every
           unticked work line that names a merged pull request and holds that pull request's QA report.

Usage, with the token in GH_TOKEN or GITHUB_TOKEN (never printed):

    python tools/roadmap_ledger.py pr --roadmap ROADMAP.md --event "$GITHUB_EVENT_PATH"
    python tools/roadmap_ledger.py daily --roadmap ROADMAP.md --repos e1-rahabok/isvara e1-rahabok/agent-e2
    python tools/roadmap_ledger.py daily --roadmap ROADMAP.md --merged-json fixture.json --now 2026-12-02T12:00:00Z

`--merged-json` reads a stored list of merged pull requests instead of GitHub (repo, number, merged_at, author, body).
Pull requests merged before `--since` (default LEDGER_SINCE) are not listed: the ledger starts with the first pull request R-WS-023 names, and
an older one was merged before the rule existed. A pull request opened by Dependabot is exempt: its description is
written by GitHub (DESIGN-25).

tools/test_roadmap_ledger.py plants each break (T-WS-023a to T-WS-023d).
Exit 0: no problem. Exit 1: a problem, listed. Exit 2: GitHub refused a call or an input could not be read.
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
from dataclasses import dataclass, field
from typing import Callable
from datetime import datetime, timedelta, timezone
from pathlib import Path

API = "https://api.github.com"
PAGE = 100
MAX_PAGES = 30
# The ledger starts with the first of the nine pull requests that R-WS-023 names (isvara#81, merged 2026-11-30 23:50 UTC):
# an earlier one was merged before the rule existed.
LEDGER_SINCE = "2026-11-30T23:00:00Z"
GRACE = timedelta(hours=24)
START_MIN = 25
REASON_MIN_WORDS = 3
EXEMPT_AUTHORS = {"dependabot[bot]"}
# The names a pull request has in ROADMAP.md: the repository's name, and "workspace" for private-cloud-workspace.
REPOS = ["private-cloud-workspace", "agent-e2", "PCM-Adapter", "private-cloud-manager", "isvara"]
WORDING_REPO = "isvara"
WORDING_FOLDER = "build/website/wording/"
ALIASES = {"private-cloud-workspace": ["private-cloud-workspace", "workspace"]}

HEADING = re.compile(r"^### (M\d+(?:\.\d+)?) (.+?)\s*$", re.M)
WORK_LINE = re.compile(r"^- \[([ xX])\] (.+)$")
ROADMAP_LINE = re.compile(r"^[ \t]*Roadmap:[ \t]*(.*?)[ \t]*$", re.M)
MILESTONE = re.compile(r"^(M\d+(?:\.\d+)?)\s*,\s*(.*)$", re.S)
NONE = re.compile(r"^none\s*,\s*(.*)$", re.I | re.S)
LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")


class GitHubError(Exception):
    def __init__(self, status: int, path: str, message: str):
        super().__init__(f"{status} on {path}")
        self.status, self.path, self.message = status, path, message


class GitHub:
    """The two read-only REST calls the daily check makes."""

    def __init__(self, credential: str):
        self._credential = credential

    def get(self, path: str):
        request = urllib.request.Request(API + path, headers={
            "Authorization": f"Bearer {self._credential}", "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "roadmap-ledger"})
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.loads(response.read() or b"null")
        except urllib.error.HTTPError as e:
            raise GitHubError(e.code, path, e.read().decode("utf-8", "replace")[:300]) from None


@dataclass
class Line:
    milestone: str
    ticked: bool
    text: str


@dataclass
class Merged:
    repo: str      # the repository's name, without its owner
    number: int
    merged_at: datetime
    author: str
    body: str
    files: list[str] | None = None                       # the changed files, when a fixture lists them
    read_files: Callable[[], list[str]] | None = field(default=None, repr=False)  # or a call that reads them from GitHub

    @property
    def label(self) -> str:
        return f"{self.repo}#{self.number}"


def plain(text: str) -> str:
    """A line as a reader sees it: links as their text, no emphasis or code marks, one space between words."""
    text = LINK.sub(r"\1", text)
    return " ".join(re.sub(r"[*`]", "", text).split())


def work_lines(roadmap: str) -> list[Line]:
    """Every `- [ ]` and `- [x]` line under a `### M<n>` heading, with its milestone."""
    heads = list(HEADING.finditer(roadmap))
    out = []
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(roadmap)
        section = roadmap[m.end(): end].split("\n## ", 1)[0]
        for raw in section.splitlines():
            found = WORK_LINE.match(raw)
            if found:
                out.append(Line(m.group(1), found.group(1) != " ", found.group(2)))
    return out


def only_wording(files: list[str]) -> bool:
    """Every changed file sits under the wording folder of isvara (R-WS-045): no other work rides on a wording edit."""
    return bool(files) and all(f.startswith(WORDING_FOLDER) and ".." not in f.split("/") for f in files)


def pull_files(gh: "GitHub", full: str, number: int) -> list[str]:
    """The paths a pull request changes, and the old paths of the files it renames. A read that fails raises: a pull request that could not be judged is never passed."""
    out: list[str] = []
    for page in range(1, MAX_PAGES + 1):
        items = gh.get(f"/repos/{full}/pulls/{number}/files?per_page={PAGE}&page={page}")
        for f in items:
            out.append(f["filename"])
            if f.get("previous_filename"):
                out.append(f["previous_filename"])
        if len(items) < PAGE:
            return out
    raise GitHubError(0, f"/repos/{full}/pulls/{number}/files", f"more than {MAX_PAGES * PAGE} files: not judged")


def milestones(roadmap: str) -> set[str]:
    return {m.group(1) for m in HEADING.finditer(roadmap)}


def check_body(body: str, roadmap: str) -> list[str]:
    """The problems of one pull request description (R-WS-023, T-WS-023a). An empty list is a pass."""
    found = ROADMAP_LINE.findall(body or "")
    if not found:
        return ["the description has no `Roadmap:` line: write `Roadmap: M<n>, <the start of its line in ROADMAP.md>` or `Roadmap: none, <reason>`"]
    if len(found) > 1:
        return [f"the description has {len(found)} `Roadmap:` lines, and it must hold one"]
    value = found[0]
    none = NONE.match(value)
    if none:
        reason = none.group(1).strip()
        if len(reason.split()) < REASON_MIN_WORDS:
            return [f"`Roadmap: none` needs a reason of {REASON_MIN_WORDS} words or more, and has: {reason!r}"]
        return []
    ms = MILESTONE.match(value)
    if not ms:
        return [f"the `Roadmap:` line reads {value!r}: it must start with `M<n>, ` or `none, `"]
    milestone, start = ms.group(1), plain(ms.group(2))
    if milestone not in milestones(roadmap):
        return [f"{milestone} is not a milestone of ROADMAP.md"]
    if len(start) < START_MIN:
        return [f"the start of the line is {len(start)} characters, and it must hold {START_MIN} or more: {start!r}"]
    for line in work_lines(roadmap):
        if line.milestone == milestone and plain(line.text).startswith(start):
            return []
    return [f"{milestone} has no work line that starts with {start!r}: write the line first (ROADMAP.md, Rules of the milestones)"]


def names(roadmap: str, repo: str, number: int) -> bool:
    """ROADMAP.md names the pull request by `<repository>#<number>` or by its address (T-WS-023b)."""
    aliases = "|".join(re.escape(a) for a in ALIASES.get(repo, [repo]))
    short = rf"(?<![\w-])(?:{aliases})#{number}(?!\d)"
    address = rf"github\.com/[\w.-]+/{re.escape(repo)}/pull/{number}(?!\d)"
    return bool(re.search(short, roadmap, re.I) or re.search(address, roadmap, re.I))


def has_none(body: str) -> bool:
    """The description holds one valid `Roadmap: none, <reason>` line."""
    found = ROADMAP_LINE.findall(body or "")
    return len(found) == 1 and bool(NONE.match(found[0])) and not check_body(body, "")


def unlisted(merged: list[Merged], roadmap: str, now: datetime, since: datetime) -> list[str]:
    """Merged pull requests that are on no line and say `Roadmap: none` with no reason (T-WS-023b)."""
    out = []
    for pr in sorted(merged, key=lambda p: (p.repo, p.number)):
        if pr.author in EXEMPT_AUTHORS or pr.merged_at < since or now - pr.merged_at <= GRACE:
            continue
        if names(roadmap, pr.repo, pr.number) or has_none(pr.body):
            continue
        if pr.repo == WORDING_REPO and wording_only(pr):
            continue  # R-WS-045: a pull request of wording alone is no milestone work
        out.append(f"{pr.label} (merged {pr.merged_at:%Y-%m-%d %H:%M} UTC) is on no line of ROADMAP.md and has no `Roadmap: none, <reason>`: "
                   f"name it on the line of its work, or say why it has none")
    return out


def wording_only(pr: Merged) -> bool:
    """The merged pull request changed only wording files. Files that cannot be read raise GitHubError."""
    files = pr.files if pr.files is not None else (pr.read_files() if pr.read_files else None)
    return only_wording(files or [])


def unticked_with_qa(merged: list[Merged], roadmap: str) -> list[str]:
    """Unticked work lines that name a merged pull request and carry its QA report (T-WS-023c)."""
    out = []
    for line in work_lines(roadmap):
        if line.ticked or "Waiting for the author:" in line.text:
            continue
        for pr in merged:
            if not names(line.text, pr.repo, pr.number):
                continue
            report = rf"/{re.escape(pr.repo)}/pull/{pr.number}#issuecomment-\d+"
            if re.search(r"QA:.*" + report, line.text, re.I):
                out.append(f"{line.milestone} line is unticked, but {pr.label} is merged and the line holds its QA report: tick it: {plain(line.text)[:80]}")
                break
    return out


def parse_time(text: str) -> datetime:
    return datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone(timezone.utc)


def from_fixture(path: Path) -> list[Merged]:
    items = json.loads(path.read_text(encoding="utf-8"))
    return [Merged(i["repo"], int(i["number"]), parse_time(i["merged_at"]), i.get("author", ""), i.get("body") or "", i.get("files")) for i in items]


def from_github(gh: GitHub, repos: list[str], since: datetime) -> list[Merged]:
    """Every pull request merged into the default branch of each repository since `since`, newest updates first."""
    out = []
    for full in repos:
        default = gh.get(f"/repos/{full}")["default_branch"]
        for page in range(1, MAX_PAGES + 1):
            query = urllib.parse.urlencode({"state": "closed", "sort": "updated", "direction": "desc", "per_page": PAGE, "page": page})
            items = gh.get(f"/repos/{full}/pulls?{query}")
            for p in items:
                if p.get("merged_at") and p["base"]["ref"] == default and parse_time(p["merged_at"]) >= since:
                    out.append(Merged(full.split("/", 1)[1], p["number"], parse_time(p["merged_at"]), (p.get("user") or {}).get("login", ""), p.get("body") or "",
                                      read_files=(lambda full=full, n=p["number"]: pull_files(gh, full, n)) if full.endswith("/" + WORDING_REPO) else None))
            # A pull request updated before `since` cannot have merged after it, and the list is newest first.
            if len(items) < PAGE or all(parse_time(p["updated_at"]) < since for p in items):
                break
    return out


def full_name(pr: dict) -> str:
    """owner/name of the repository a pull request is made against."""
    return ((pr.get("base") or {}).get("repo") or {}).get("full_name") or os.environ.get("GITHUB_REPOSITORY", "")


def run_pr(args) -> int:
    roadmap = Path(args.roadmap).read_text(encoding="utf-8")
    event = json.loads(Path(args.event).read_text(encoding="utf-8"))
    pr = event.get("pull_request")
    if not pr:
        print("the event file holds no pull request", file=sys.stderr)
        return 2
    if (pr.get("user") or {}).get("login") in EXEMPT_AUTHORS:
        print(f"pull request #{pr.get('number')} is by {pr['user']['login']}: its description is written by GitHub, so it is exempt")
        return 0
    problems = check_body(pr.get("body") or "", roadmap)
    if problems and full_name(pr).endswith("/" + WORDING_REPO):
        # R-WS-045: with no valid line, a pull request that changes only wording files passes; one whose files cannot be read fails.
        try:
            if getattr(args, "files_json", None):
                files = json.loads(Path(args.files_json).read_text(encoding="utf-8"))
            else:
                credential = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
                if not credential:
                    raise GitHubError(0, "files", "no token in GH_TOKEN or GITHUB_TOKEN")
                files = pull_files(GitHub(credential), full_name(pr), pr["number"])
        except (GitHubError, OSError, ValueError, KeyError) as e:
            print(f"could not read the files of pull request #{pr.get('number')}, so it is not judged as wording alone: {e}", file=sys.stderr)
            for p in problems:
                print(f"FAIL pull request #{pr.get('number')}: {p}")
            return 2
        if only_wording(files):
            print(f"ok pull request #{pr.get('number')}: it changes only files of {WORDING_FOLDER}, so it needs no `Roadmap:` line (R-WS-045)")
            return 0
    for p in problems:
        print(f"FAIL pull request #{pr.get('number')}: {p}")
    if not problems:
        print(f"ok pull request #{pr.get('number')}: its `Roadmap:` line names a line that exists")
    return 1 if problems else 0


def run_daily(args) -> int:
    roadmap = Path(args.roadmap).read_text(encoding="utf-8")
    now = parse_time(args.now) if args.now else datetime.now(timezone.utc)
    since = parse_time(args.since)
    try:
        if args.merged_json:
            merged = from_fixture(Path(args.merged_json))
        else:
            credential = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
            if not credential:
                print("no token in GH_TOKEN or GITHUB_TOKEN", file=sys.stderr)
                return 2
            merged = from_github(GitHub(credential), args.repos, since)
    except (GitHubError, OSError, ValueError, KeyError) as e:
        print(f"could not read the merged pull requests: {e}", file=sys.stderr)
        return 2
    try:
        problems = unlisted(merged, roadmap, now, since) + unticked_with_qa(merged, roadmap)
    except (GitHubError, OSError, ValueError, KeyError) as e:
        print(f"could not read the files of a merged pull request: {e}", file=sys.stderr)
        return 2
    for p in problems:
        print(f"FAIL {p}")
    checked = [m for m in merged if m.merged_at >= since and m.author not in EXEMPT_AUTHORS]
    print(f"{len(checked)} merged pull requests since {since:%Y-%m-%d}, {len(problems)} problems")
    return 1 if problems else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    pr = sub.add_parser("pr", help="check one pull request's description")
    pr.add_argument("--roadmap", required=True)
    pr.add_argument("--event", required=True, help="the event file GitHub Actions gives a workflow")
    daily = sub.add_parser("daily", help="list merged pull requests that are on no line")
    daily.add_argument("--roadmap", required=True)
    daily.add_argument("--repos", nargs="+", default=[os.environ.get("GITHUB_REPOSITORY", "e1-rahabok/private-cloud-workspace")], help="owner/name, each")
    daily.add_argument("--merged-json", help="a stored list instead of GitHub")
    daily.add_argument("--now", help="the time to count 24 hours from, ISO 8601")
    daily.add_argument("--since", default=LEDGER_SINCE)
    args = parser.parse_args()
    return run_pr(args) if args.command == "pr" else run_daily(args)


if __name__ == "__main__":
    sys.exit(main())
