"""Planted breaks for tools/roadmap_ledger.py (R-WS-023, T-WS-023a to T-WS-023e). Run: python -m unittest discover -s tools -p "test_*.py"."""
import contextlib
import io
import json
import tempfile
import unittest
import unittest.mock
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

import roadmap_ledger as rl

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FIXTURES = HERE / "fixtures" / "roadmap_ledger"

ROADMAP = """# Roadmap

### M4 The parallel site: in progress

- [x] The five PDF files of the download page planned as converted from the author's Word files. Built in [isvara#82](https://github.com/e1-rahabok/isvara/pull/82). QA: [report](https://github.com/e1-rahabok/isvara/pull/82#issuecomment-1)
- [ ] The courses and the grid of the Book on `/learn`, the CPU course first (R-CONTENT-009)
- [ ] The speed of the Book: three pages inside the limits. Built in [workspace#190](https://github.com/e1-rahabok/private-cloud-workspace/pull/190). QA: [report](https://github.com/e1-rahabok/private-cloud-workspace/pull/190#issuecomment-77)
- [ ] Waiting for the author: the upload of the five Word files to the store, written as a line the architect keeps

### M5 Ask: not started

- [ ] The Ask page answers from the Book with its citations and a refusal outside it

## Other
"""
NOW = datetime(2026, 12, 2, 12, 0, tzinfo=timezone.utc)
SINCE = rl.parse_time(rl.LEDGER_SINCE)


def pr(repo, number, hours_ago, body="", author="e1-rahabok"):
    return rl.Merged(repo, number, NOW - timedelta(hours=hours_ago), author, body)


class BodyChecks(unittest.TestCase):
    """T-WS-023a"""

    def problems(self, body):
        return rl.check_body(body, ROADMAP)

    def test_no_roadmap_line_fails(self):
        self.assertTrue(self.problems("Fixes a thing.\n\nNo line here."))
        self.assertTrue(self.problems(""))
        self.assertTrue(self.problems(None))

    def test_unknown_milestone_fails(self):
        out = self.problems("Roadmap: M9, Zzz")
        self.assertEqual(len(out), 1)
        self.assertIn("M9", out[0])

    def test_line_that_exists_passes(self):
        self.assertEqual(self.problems("Roadmap: M4, The courses and the grid of the Book on /learn"), [])
        # The start may be written with the roadmap's own marks.
        self.assertEqual(self.problems("Roadmap: M4, The courses and the grid of the Book on `/learn`, the CPU"), [])
        # A line of an earlier work item, ticked or not, and after the attribution lines of the pull request body.
        body = "<!-- claude-projects-attribution: {} -->\n_Requested by **E1**_\n\nRoadmap: M5, The Ask page answers from the Book\n\nText."
        self.assertEqual(self.problems(body), [])

    def test_line_that_is_not_there_fails(self):
        out = self.problems("Roadmap: M4, A line that nobody wrote in the roadmap yet")
        self.assertEqual(len(out), 1)
        self.assertIn("no work line", out[0])

    def test_line_of_another_milestone_fails(self):
        self.assertTrue(self.problems("Roadmap: M5, The courses and the grid of the Book on /learn"))

    def test_start_shorter_than_25_characters_fails(self):
        self.assertTrue(self.problems("Roadmap: M4, The courses and the grid"))

    def test_none_needs_a_reason_of_three_words(self):
        self.assertTrue(self.problems("Roadmap: none"))
        self.assertTrue(self.problems("Roadmap: none,"))
        self.assertTrue(self.problems("Roadmap: none, typo fix"))
        self.assertEqual(self.problems("Roadmap: none, typo fix in the README"), [])

    def test_two_lines_or_a_malformed_line_fail(self):
        self.assertTrue(self.problems("Roadmap: none, typo fix in the README\nRoadmap: none, a second line here"))
        self.assertTrue(self.problems("Roadmap: the courses and the grid of the Book on learn"))

    def test_line_must_start_a_line_of_the_body(self):
        self.assertTrue(self.problems("See Roadmap: none, typo fix in the README"))


class DailyChecks(unittest.TestCase):
    """T-WS-023b and T-WS-023c"""

    def test_pull_request_merged_30_hours_ago_with_no_line_is_listed(self):
        out = rl.unlisted([pr("isvara", 90, 30)], ROADMAP, NOW, SINCE)
        self.assertEqual(len(out), 1)
        self.assertIn("isvara#90", out[0])

    def test_pull_request_merged_2_hours_ago_passes(self):
        self.assertEqual(rl.unlisted([pr("isvara", 91, 2)], ROADMAP, NOW, SINCE), [])

    def test_pull_request_named_in_the_roadmap_passes(self):
        self.assertEqual(rl.unlisted([pr("isvara", 82, 30)], ROADMAP, NOW, SINCE), [])
        # Named by the short name of the workspace, and by an address.
        self.assertEqual(rl.unlisted([pr("private-cloud-workspace", 190, 30)], ROADMAP, NOW, SINCE), [])
        self.assertEqual(rl.unlisted([pr("private-cloud-workspace", 190, 30)], "x https://github.com/e1-rahabok/private-cloud-workspace/pull/190", NOW, SINCE), [])

    def test_a_number_that_only_starts_with_the_same_digits_is_not_named(self):
        self.assertEqual(len(rl.unlisted([pr("isvara", 8, 30)], ROADMAP, NOW, SINCE)), 1)
        self.assertEqual(len(rl.unlisted([pr("agent-e2", 82, 30)], ROADMAP, NOW, SINCE)), 1)

    def test_none_with_a_reason_passes_and_without_fails(self):
        self.assertEqual(rl.unlisted([pr("isvara", 92, 30, "Roadmap: none, typo fix in the README")], ROADMAP, NOW, SINCE), [])
        self.assertEqual(len(rl.unlisted([pr("isvara", 93, 30, "Roadmap: none")], ROADMAP, NOW, SINCE)), 1)

    def test_a_milestone_line_does_not_stand_in_for_the_roadmap(self):
        # The pull request says which line it is on, but the roadmap does not name it: the ledger is the roadmap.
        body = "Roadmap: M4, The courses and the grid of the Book on /learn"
        self.assertEqual(len(rl.unlisted([pr("isvara", 94, 30, body)], ROADMAP, NOW, SINCE)), 1)

    def test_older_than_the_ledger_and_dependabot_are_not_listed(self):
        old = rl.Merged("isvara", 5, SINCE - timedelta(days=3), "e1-rahabok", "")
        self.assertEqual(rl.unlisted([old, pr("isvara", 95, 30, author="dependabot[bot]")], ROADMAP, NOW, SINCE), [])

    def test_unticked_line_with_the_qa_report_of_a_merged_pull_request_fails(self):
        out = rl.unticked_with_qa([pr("private-cloud-workspace", 190, 30)], ROADMAP)
        self.assertEqual(len(out), 1)
        self.assertIn("The speed of the Book", out[0])
        self.assertIn("private-cloud-workspace#190", out[0])

    def test_ticked_lines_and_lines_without_a_report_or_a_merge_pass(self):
        self.assertEqual(rl.unticked_with_qa([pr("isvara", 82, 30)], ROADMAP), [])
        self.assertEqual(rl.unticked_with_qa([], ROADMAP), [])
        no_report = "### M4 A: in progress\n\n- [ ] A line that names [isvara#99](https://github.com/e1-rahabok/isvara/pull/99) with no report\n"
        self.assertEqual(rl.unticked_with_qa([pr("isvara", 99, 30)], no_report), [])
        # The report is of another pull request.
        other = "### M4 A: in progress\n\n- [ ] Names isvara#99. QA: [report](https://github.com/e1-rahabok/isvara/pull/98#issuecomment-5)\n"
        self.assertEqual(rl.unticked_with_qa([pr("isvara", 99, 30)], other), [])

    def test_daily_reads_a_github_listing_and_stops_at_the_ledger_start(self):
        class Fake:
            def __init__(self):
                self.paths = []

            def get(self, path):
                self.paths.append(path)
                if path == "/repos/e1-rahabok/isvara":
                    return {"default_branch": "main"}
                return [
                    {"number": 7, "merged_at": "2026-12-01T10:00:00Z", "updated_at": "2026-12-01T10:00:00Z", "base": {"ref": "main"}, "user": {"login": "e1-rahabok"}, "body": "b"},
                    {"number": 6, "merged_at": "2026-12-01T09:00:00Z", "updated_at": "2026-12-01T09:00:00Z", "base": {"ref": "other"}, "user": {"login": "e1-rahabok"}, "body": ""},
                    {"number": 5, "merged_at": None, "updated_at": "2026-12-01T08:00:00Z", "base": {"ref": "main"}, "user": {"login": "e1-rahabok"}, "body": ""},
                    {"number": 4, "merged_at": "2026-10-01T09:00:00Z", "updated_at": "2026-10-01T09:00:00Z", "base": {"ref": "main"}, "user": {"login": "e1-rahabok"}, "body": ""},
                ]

        fake = Fake()
        got = rl.from_github(fake, ["e1-rahabok/isvara"], SINCE)
        self.assertEqual([p.number for p in got], [7])
        self.assertEqual(len([p for p in fake.paths if "/pulls?" in p]), 1)


class Replay(unittest.TestCase):
    """T-WS-023d: the merged pull requests of 2026-12-01, against the roadmap of that morning and the one that names them."""

    def run_daily(self, roadmap_name):
        out = io.StringIO()
        argv = ["--roadmap", str(FIXTURES / roadmap_name), "--merged-json", str(FIXTURES / "merged-2026-12-01.json"), "--now", "2026-12-02T12:00:00Z"]
        args = type("A", (), {})()
        args.roadmap, args.merged_json, args.now, args.since, args.repos = argv[1], argv[3], argv[5], rl.LEDGER_SINCE, []
        with contextlib.redirect_stdout(out):
            code = rl.run_daily(args)
        return code, out.getvalue()

    def test_roadmap_of_that_morning_fails_and_lists_the_nine(self):
        code, text = self.run_daily("roadmap-before-2026-12-01.txt")
        self.assertEqual(code, 1)
        listed = [n for n in ("isvara#81", "isvara#82", "isvara#83", "isvara#84", "isvara#85", "isvara#86",
                              "private-cloud-workspace#171", "private-cloud-workspace#172", "private-cloud-workspace#173") if n in text]
        self.assertGreaterEqual(len(listed), 6)
        self.assertEqual(len(listed), 9)

    def test_roadmap_that_names_them_passes(self):
        code, text = self.run_daily("roadmap-after-2026-12-01.txt")
        self.assertEqual((code, text.count("FAIL")), (0, 0), text)


class Workflow(unittest.TestCase):
    """T-WS-023e: the workflow runs on a schedule and on every pull request of the workspace, and one failure exits 1."""

    def setUp(self):
        self.workflow = yaml.safe_load((ROOT / ".github" / "workflows" / "roadmap-ledger.yml").read_text(encoding="utf-8"))

    def triggers(self):
        # PyYAML reads the key `on` as the boolean True.
        return self.workflow.get("on") or self.workflow.get(True)

    def test_runs_on_a_schedule_and_on_every_pull_request(self):
        on = self.triggers()
        self.assertTrue(on["schedule"][0]["cron"])
        types = on["pull_request"]["types"]
        # The description is the check's input, so an edit of it runs the check again.
        for t in ("opened", "edited", "synchronize", "reopened"):
            self.assertIn(t, types)
        self.assertIn("workflow_call", on)

    def test_least_rights_and_no_fork_code_with_secrets(self):
        text = (ROOT / ".github" / "workflows" / "roadmap-ledger.yml").read_text(encoding="utf-8")
        self.assertEqual(sorted(self.triggers()), ["pull_request", "schedule", "workflow_call", "workflow_dispatch"])
        self.assertNotIn("secrets.", text)
        self.assertEqual(self.workflow["permissions"], {"contents": "read"})
        for job in self.workflow["jobs"].values():
            self.assertNotIn("write", " ".join(str(v) for v in job.get("permissions", {}).values()))

    def test_the_description_is_not_interpolated_into_a_command(self):
        text = (ROOT / ".github" / "workflows" / "roadmap-ledger.yml").read_text(encoding="utf-8")
        self.assertNotIn("pull_request.body", text)
        self.assertIn("GITHUB_EVENT_PATH", text)

    def test_a_run_with_one_fixture_failure_exits_1(self):
        with tempfile.TemporaryDirectory() as d:
            roadmap = Path(d) / "ROADMAP.md"
            roadmap.write_text(ROADMAP, encoding="utf-8")
            merged = Path(d) / "merged.json"
            merged.write_text(json.dumps([{"repo": "isvara", "number": 90, "merged_at": "2026-12-01T00:00:00Z", "author": "e1-rahabok", "body": ""}]), encoding="utf-8")
            args = type("A", (), {})()
            args.roadmap, args.merged_json, args.now, args.since, args.repos = str(roadmap), str(merged), "2026-12-02T12:00:00Z", rl.LEDGER_SINCE, []
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(rl.run_daily(args), 1)
            merged.write_text("[]", encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(rl.run_daily(args), 0)

    @unittest.mock.patch.dict("os.environ", {"GITHUB_REPOSITORY": "e1-rahabok/private-cloud-workspace"})
    def test_pr_command_exits_1_on_a_missing_line_and_exempts_dependabot(self):
        with tempfile.TemporaryDirectory() as d:
            roadmap = Path(d) / "ROADMAP.md"
            roadmap.write_text(ROADMAP, encoding="utf-8")
            event = Path(d) / "event.json"
            args = type("A", (), {})()
            args.roadmap, args.event = str(roadmap), str(event)
            cases = [({"number": 1, "body": "no line", "user": {"login": "e1-rahabok"}}, 1),
                     ({"number": 2, "body": "Roadmap: none, typo fix in the README", "user": {"login": "e1-rahabok"}}, 0),
                     ({"number": 3, "body": None, "user": {"login": "dependabot[bot]"}}, 0)]
            for pull, code in cases:
                event.write_text(json.dumps({"pull_request": pull}), encoding="utf-8")
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(rl.run_pr(args), code, pull)
            event.write_text("{}", encoding="utf-8")
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(rl.run_pr(args), 2)


class WordingOnly(unittest.TestCase):
    """T-WS-045a and T-WS-045b (R-WS-045): a pull request of isvara that changes only the wording folder needs no Roadmap line."""

    WORDING = ["build/website/wording/home.md"]
    PULL = {"number": 5, "body": "Changes a word.", "user": {"login": "e1-rahabok"}, "base": {"repo": {"full_name": "e1-rahabok/isvara"}}}

    def run_pr(self, pull, files=None):
        with tempfile.TemporaryDirectory() as d:
            roadmap = Path(d) / "ROADMAP.md"
            roadmap.write_text(ROADMAP, encoding="utf-8")
            event = Path(d) / "event.json"
            event.write_text(json.dumps({"pull_request": pull}), encoding="utf-8")
            args = type("A", (), {})()
            args.roadmap, args.event, args.files_json = str(roadmap), str(event), None
            if files is not None:
                listing = Path(d) / "files.json"
                listing.write_text(json.dumps(files), encoding="utf-8")
                args.files_json = str(listing)
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                return rl.run_pr(args)

    def test_wording_alone_passes_with_no_line(self):
        self.assertEqual(self.run_pr(self.PULL, self.WORDING), 0)

    def test_one_code_file_beside_the_wording_fails(self):
        self.assertEqual(self.run_pr(self.PULL, self.WORDING + ["build/website/site-logic/x.ts"]), 1)

    def test_a_rename_out_of_the_folder_fails(self):
        self.assertFalse(rl.only_wording(["build/website/wording/home.md", "build/website/wording/../x.ts"]))

    def test_a_pull_request_of_another_repository_still_needs_its_line(self):
        pull = dict(self.PULL, base={"repo": {"full_name": "e1-rahabok/agent-e2"}})
        self.assertEqual(self.run_pr(pull, self.WORDING), 1)

    def test_files_that_cannot_be_read_fail_the_run(self):
        with unittest.mock.patch.dict("os.environ", {"GH_TOKEN": "", "GITHUB_TOKEN": ""}):
            self.assertEqual(self.run_pr(self.PULL), 2)

    def test_a_valid_line_passes_whatever_the_files(self):
        pull = dict(self.PULL, body="Roadmap: none, typo fix in the README")
        self.assertEqual(self.run_pr(pull, ["build/website/site-logic/x.ts"]), 0)

    def test_daily_does_not_list_a_wording_only_merge_and_lists_one_with_code(self):
        wording = rl.Merged("isvara", 70, NOW - timedelta(hours=30), "e1-rahabok", "", self.WORDING)
        mixed = rl.Merged("isvara", 71, NOW - timedelta(hours=30), "e1-rahabok", "", self.WORDING + ["build/website/app/page.tsx"])
        self.assertEqual(rl.unlisted([wording], ROADMAP, NOW, SINCE), [])
        self.assertEqual(len(rl.unlisted([mixed], ROADMAP, NOW, SINCE)), 1)

    def test_daily_fails_the_run_when_a_merged_pull_request_files_cannot_be_read(self):
        def unreadable():
            raise rl.GitHubError(403, "files", "refused")
        pull = rl.Merged("isvara", 72, NOW - timedelta(hours=30), "e1-rahabok", "", None, unreadable)
        with self.assertRaises(rl.GitHubError):
            rl.unlisted([pull], ROADMAP, NOW, SINCE)

    def test_the_file_listing_pages_and_keeps_the_old_name_of_a_rename(self):
        class Fake:
            def get(self, path):
                return [{"filename": "build/website/wording/b.md", "previous_filename": "build/website/x/a.md"}]
        self.assertEqual(rl.pull_files(Fake(), "e1-rahabok/isvara", 1), ["build/website/wording/b.md", "build/website/x/a.md"])


class RealRoadmap(unittest.TestCase):
    def test_the_real_roadmap_has_work_lines_for_every_milestone_it_can_be_named_by(self):
        roadmap = (ROOT / "ROADMAP.md").read_text(encoding="utf-8")
        self.assertIn("M4", rl.milestones(roadmap))
        self.assertTrue([l for l in rl.work_lines(roadmap) if l.milestone == "M4"])


if __name__ == "__main__":
    unittest.main()
