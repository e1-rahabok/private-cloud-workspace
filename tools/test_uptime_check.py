"""Tests of the outside check (R-WS-028): T-WS-028c (the script with stub answers), T-WS-028d (the workflow file) and the
services file. Run: python -m unittest discover -s tools -p "test_*.py"."""
import re
import unittest
from pathlib import Path

import yaml

import uptime_check as up

ROOT = Path(__file__).resolve().parents[1]
GOOD = (200, {"ok": True, "ask": "open", "kill": False})
SERVICES = [{"name": "site", "address": "https://x.example/health", "watch_ask": True}]


class FakeGitHub:
    """A stand-in for GitHub's issues API: keeps the issues and records each call."""
    def __init__(self):
        self.issues, self.calls, self.n = [], [], 0

    def __call__(self, method, path, body):
        self.calls.append((method, path, body))
        if method == "GET":
            return [dict(i) for i in self.issues if i["state"] == "open"]
        if method == "POST" and path == "/issues":
            self.n += 1
            self.issues.append({"number": self.n, "state": "open", "title": body["title"], "assignees": body["assignees"]})
        if method == "PATCH":
            next(i for i in self.issues if path.endswith(f"/{i['number']}"))["state"] = body["state"]
        return None

    def open_titles(self):
        return [i["title"] for i in self.issues if i["state"] == "open"]


def answers(*seq):
    it = iter(seq)
    return lambda address: next(it)


def once(gh, fetch, services=SERVICES, say=lambda *_: None):
    return up.run(services, "e1-rahabok", gh, fetch=fetch, sleep=lambda s: None, say=say)


class Script(unittest.TestCase):
    def test_a_failed_answer_then_a_good_one_opens_no_issue(self):  # T-WS-028c: one failed check opens none
        gh = FakeGitHub()
        once(gh, answers((0, None), GOOD))
        self.assertEqual(gh.issues, [])

    def test_two_failed_checks_in_a_row_open_one_issue_for_the_author_naming_service_and_reason(self):  # T-WS-028c
        gh = FakeGitHub()
        once(gh, answers((0, None), (503, None)))
        self.assertEqual(len(gh.issues), 1)
        i = gh.issues[0]
        self.assertEqual(i["assignees"], ["e1-rahabok"])
        self.assertIn("site", i["title"])
        self.assertIn("answered 503", i["title"])

    def test_a_further_failure_of_the_same_service_opens_no_other_issue(self):  # T-WS-028c
        gh = FakeGitHub()
        for _ in range(3):
            once(gh, answers((500, None), (500, None)))
        self.assertEqual(len(gh.open_titles()), 1)

    def test_ask_closed_opens_an_issue_at_the_first_reading(self):  # T-WS-028c
        gh = FakeGitHub()
        once(gh, answers((200, {"ok": True, "ask": "closed", "kill": False, "spend_usd": 1.7})))
        self.assertEqual(len(gh.issues), 1)
        self.assertIn("Ask closed", gh.issues[0]["title"])

    def test_the_kill_switch_opens_an_issue_at_the_first_reading(self):  # T-WS-028c
        gh = FakeGitHub()
        once(gh, answers((200, {"ok": True, "ask": "closed", "kill": True})))
        self.assertEqual(len(gh.issues), 1)
        self.assertIn("kill switch on", gh.issues[0]["title"])

    def test_the_next_good_answer_closes_the_issue_with_a_comment(self):  # T-WS-028c
        gh = FakeGitHub()
        once(gh, answers((0, None), (0, None)))
        once(gh, answers(GOOD))
        self.assertEqual(gh.open_titles(), [])
        methods = [(m, p) for m, p, _ in gh.calls]
        self.assertIn(("POST", "/issues/1/comments"), methods)
        self.assertLess(methods.index(("POST", "/issues/1/comments")), methods.index(("PATCH", "/issues/1")))

    def test_a_good_answer_with_no_issue_changes_nothing(self):  # T-WS-028c
        gh = FakeGitHub()
        once(gh, answers(GOOD))
        self.assertEqual([m for m, _, _ in gh.calls], ["GET"])

    def test_address_none_prints_not_deployed_and_opens_none_and_does_not_fetch(self):  # T-WS-028c
        gh, said = FakeGitHub(), []
        def boom(address):
            raise AssertionError("fetched a service with no address")
        once(gh, boom, [{"name": "Agent E2 public", "address": "none", "watch_ask": True}], say=said.append)
        self.assertEqual(said, ["Agent E2 public: not deployed"])
        self.assertEqual(gh.issues, [])

    def test_a_service_that_has_never_opened_its_questions_may_read_ask_closed(self):
        gh = FakeGitHub()
        svc = [{"name": "demo", "address": "https://d.example/health", "watch_ask": False}]
        once(gh, answers((200, {"ok": True, "ask": "closed", "kill": False})), svc)
        self.assertEqual(gh.issues, [])
        once(gh, answers((200, {"ok": True, "ask": "closed", "kill": True})), svc)
        self.assertEqual(len(gh.issues), 1)

    def test_each_service_has_its_own_issue(self):
        gh = FakeGitHub()
        two = SERVICES + [{"name": "other", "address": "https://o.example/health", "watch_ask": True}]
        once(gh, answers((0, None), (0, None), (0, None), (0, None)), two)
        self.assertEqual(len(gh.open_titles()), 2)

    def test_a_200_without_ok_is_a_stop(self):
        self.assertEqual(up.reading(200, {"ask": "open"}), "answered 200 without ok")
        self.assertEqual(up.reading(200, None), "answered 200 without ok")

    def test_the_script_reads_only_the_standard_library(self):
        src = (ROOT / "tools" / "uptime_check.py").read_text(encoding="utf-8")
        mods = set(re.findall(r"^(?:import|from) (\w+)", src, re.M))
        self.assertLessEqual(mods, {"argparse", "json", "os", "re", "sys", "time", "urllib", "__future__", "pathlib"})


class Services(unittest.TestCase):
    def test_the_file_lists_the_four_services_and_the_undeployed_one_has_no_address(self):
        assignee, services = up.parse_services((ROOT / "uptime" / "services.yml").read_text(encoding="utf-8"))
        self.assertEqual(assignee, "e1-rahabok")
        by = {s["name"]: s for s in services}
        self.assertEqual(len(services), 4)
        self.assertEqual(by["Agent E2 public"]["address"], "none")
        for n in ("Agent E2 public", "isvara.io", "PCM public demo"):
            self.assertEqual(by[n]["address"], "none", n)  # R-WS-028: no address until the service can be checked
        self.assertTrue(by["isvara-next"]["address"].startswith("https://") and by["isvara-next"]["address"].endswith("/health"))
        self.assertFalse(by["PCM public demo"]["watch_ask"])

    def test_every_entry_without_an_address_has_a_reason_in_a_comment_above_it(self):
        lines = (ROOT / "uptime" / "services.yml").read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            if line.strip() == "address: none":
                name = lines[i - 1]
                above = [x for x in lines[:i - 1] if x.strip()][-1] if i > 1 else ""
                self.assertTrue(name.strip().startswith("- name:"), line)
                self.assertTrue(above.lstrip().startswith("#"), "no reason above: " + name)

    def test_the_file_is_valid_yaml(self):
        yaml.safe_load((ROOT / "uptime" / "services.yml").read_text(encoding="utf-8"))


class Workflow(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / ".github" / "workflows" / "uptime.yml").read_text(encoding="utf-8")
        self.data = yaml.safe_load(self.text)

    def test_permissions_are_contents_read_and_issues_write_and_nothing_else(self):  # T-WS-028d
        self.assertEqual(self.data["permissions"], {"contents": "read", "issues": "write"})
        for job in self.data["jobs"].values():
            self.assertIn(job.get("permissions", self.data["permissions"]), [{"contents": "read", "issues": "write"}])

    def test_it_names_no_secret_and_no_model(self):  # T-WS-028d
        code = "\n".join(l for l in self.text.splitlines() if not l.lstrip().startswith("#"))
        self.assertNotIn("secrets.", code)
        self.assertNotRegex(code, r"AI_GATEWAY|OIDC|API_KEY")

    def test_it_runs_every_5_minutes_from_a_schedule(self):
        on = self.data.get("on") or self.data.get(True)
        self.assertEqual(on["schedule"], [{"cron": "*/5 * * * *"}])


if __name__ == "__main__":
    unittest.main()
