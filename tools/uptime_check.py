"""The outside check of the public services (R-WS-028). Standard library only; no secret and no model call.

Run by .github/workflows/uptime.yml every 5 minutes. It reads each service's health address from uptime/services.yml:
- a service is down after two failed checks in a row (the second a few seconds after the first), or when it answers with
  anything other than 200 and a body with ok true;
- Ask closed (`ask: closed`) and the kill switch on (`kill: true`) each count as a stop at the first reading;
- a stop opens one issue in this repository, assigned to the author, with the service and the reason in its title; a service
  has at most one open issue while it is down;
- the first good check closes the issue with a comment; GitHub emails the assignee for both;
- an entry with `address: none` prints "not deployed" and opens no issue.

    GITHUB_TOKEN=... GITHUB_REPOSITORY=owner/repo python tools/uptime_check.py
    python tools/uptime_check.py --dry-run        # reads the addresses, prints what it would do, calls no GitHub address
Exit 0 whatever the services answer: a stopped service is reported by its issue, not by a red run. Exit 2: the file is unreadable.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "[uptime] "
LABEL = "uptime"
RETRY_AFTER_SECONDS = 20
TIMEOUT_SECONDS = 15  # the check's own time bound for one answer


def parse_services(text: str) -> tuple[str, list[dict]]:
    """The small YAML subset of uptime/services.yml: `assignee: x`, then `services:` with `- name:` blocks of `key: value` lines."""
    assignee, services = "", []
    for raw in text.splitlines():
        line = raw.split(" #")[0].rstrip() if not raw.lstrip().startswith("#") else ""
        if not line.strip():
            continue
        m = re.match(r"^assignee:\s*(\S+)$", line)
        if m:
            assignee = m.group(1)
            continue
        m = re.match(r"^\s*-\s+(\w+):\s*(.+)$", line)
        if m:
            services.append({m.group(1): m.group(2).strip()})
            continue
        m = re.match(r"^\s+(\w+):\s*(.+)$", line)
        if m and services:
            services[-1][m.group(1)] = m.group(2).strip()
    for s in services:
        s["watch_ask"] = str(s.get("watch_ask", "true")).lower() != "false"
    return assignee, services


def fetch_health(address: str) -> tuple[int, dict | None]:
    """One GET of a health address. Returns the status and the JSON body (None when it is not JSON); status 0: no answer."""
    req = urllib.request.Request(address, headers={"User-Agent": "uptime-check", "Cache-Control": "no-cache"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as r:  # nosec B310 (an https address from uptime/services.yml)
            body = r.read(65536)
            status = r.status
    except urllib.error.HTTPError as e:
        return e.code, None
    except (urllib.error.URLError, TimeoutError, OSError):
        return 0, None
    try:
        data = json.loads(body)
        return status, data if isinstance(data, dict) else None
    except ValueError:
        return status, None


def reading(status: int, body: dict | None, watch_ask: bool = True) -> str | None:
    """None for a good answer; else the reason, in words."""
    if status == 0:
        return "no answer"
    if status != 200:
        return f"answered {status}"
    if not body or body.get("ok") is not True:
        return "answered 200 without ok"
    if body.get("kill") is True:
        return "kill switch on"
    if watch_ask and body.get("ask") == "closed":
        return "Ask closed" + (f" at US${body['spend_usd']} spent" if "spend_usd" in body else "")
    return None


def check_service(service: dict, fetch=fetch_health, sleep=time.sleep) -> tuple[str, str | None]:
    """Returns ('not deployed' | 'good' | 'down', reason). A failed answer is tried once more; Ask closed and the kill switch count at once."""
    address = service.get("address", "none")
    if address == "none":
        return "not deployed", None
    reason = None
    for attempt in range(2):
        status, body = fetch(address)
        reason = reading(status, body, service["watch_ask"])
        if reason is None:
            return "good", None
        if status == 200 and body and body.get("ok") is True:  # a clear reading of the switch, not a failed answer
            return "down", reason
        if attempt == 0:
            sleep(RETRY_AFTER_SECONDS)
    return "down", reason


def open_issue_for(issues: list[dict], name: str) -> dict | None:
    start = f"{PREFIX}{name}:"
    return next((i for i in issues if "pull_request" not in i and i["title"].startswith(start)), None)


def run(services: list[dict], assignee: str, api, fetch=fetch_health, sleep=time.sleep, say=print) -> list[tuple[str, str]]:
    """Checks every service and keeps its issue in step. `api(method, path, body)` calls GitHub's REST API for this repository."""
    issues = api("GET", f"/issues?state=open&labels={LABEL}&per_page=100", None) if api else []
    done = []
    for s in services:
        name = s["name"]
        state, reason = check_service(s, fetch, sleep)
        existing = open_issue_for(issues, name)
        if state == "not deployed":
            say(f"{name}: not deployed")
        elif state == "good":
            say(f"{name}: good")
            if existing and api:
                api("POST", f"/issues/{existing['number']}/comments", {"body": f"{name} answered a good check, so this issue is closed."})
                api("PATCH", f"/issues/{existing['number']}", {"state": "closed", "state_reason": "completed"})
                say(f"{name}: closed issue #{existing['number']}")
        else:
            say(f"{name}: down, {reason}")
            if not existing and api:
                api("POST", "/issues", {"title": f"{PREFIX}{name}: {reason}", "assignees": [assignee], "labels": [LABEL],
                                        "body": f"The outside check found {name} stopped: {reason}.\n\nThe check runs every 5 minutes "
                                                f"(R-WS-028). This issue closes itself, with a comment, on the first good check."})
                say(f"{name}: opened an issue")
        done.append((name, state))
    return done


def github_api(token: str, repo: str):
    def call(method: str, path: str, body: dict | None):
        req = urllib.request.Request(f"https://api.github.com/repos/{repo}{path}", method=method,
                                     data=json.dumps(body).encode() if body is not None else None,
                                     headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
                                              "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "uptime-check"})
        with urllib.request.urlopen(req, timeout=30) as r:  # nosec B310 (api.github.com)
            raw = r.read()
        return json.loads(raw) if raw else None
    return call


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--services", default=str(ROOT / "uptime" / "services.yml"))
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    try:
        assignee, services = parse_services(Path(a.services).read_text(encoding="utf-8"))
    except OSError as e:
        print(f"uptime_check: {e}", file=sys.stderr)
        return 2
    token, repo = os.environ.get("GITHUB_TOKEN", ""), os.environ.get("GITHUB_REPOSITORY", "")
    api = None if a.dry_run or not (token and repo) else github_api(token, repo)
    if api is None and not a.dry_run:
        print("uptime_check: no GITHUB_TOKEN or GITHUB_REPOSITORY, so no issue is opened or closed", file=sys.stderr)
    run(services, assignee, api)
    return 0


if __name__ == "__main__":
    sys.exit(main())
