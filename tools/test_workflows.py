"""Planted breaks for tools/workflows.py (R-WS-012, T-WS-012a and T-WS-012c; R-WS-014, T-WS-014b). Run: python -m unittest discover -s tools -p "test_*.py"."""
import subprocess
import tempfile
import unittest
from pathlib import Path

import workflows as wf

GOOD_WORKFLOW = """name: ci
on: [pull_request]
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
      # - uses: someone/commented-out@v1
      - uses: pnpm/action-setup@0123456789abcdef0123456789abcdef01234567
  shared:
    uses: e1-rahabok/private-cloud-workspace/.github/workflows/cross-repo.yml@main
  branch-cleanup:
    uses: e1-rahabok/private-cloud-workspace/.github/workflows/branch-cleanup.yml@main
"""
DEPENDABOT = """version: 2
updates:
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule: {interval: weekly}
"""


LEDGER = """name: Roadmap ledger
on:
  pull_request:
    types: [opened, edited, synchronize, reopened]
  schedule:
    - cron: "20 22 * * *"
permissions:
  contents: read
jobs:
  roadmap-ledger:
    permissions:
      contents: read
      pull-requests: read
    uses: e1-rahabok/private-cloud-workspace/.github/workflows/roadmap-ledger.yml@main
"""


def clone_with(files: dict[str, str], ledger: str | None = LEDGER) -> tempfile.TemporaryDirectory:
    """A clone with the given files, and by default a good roadmap ledger caller (R-WS-023)."""
    if ledger is not None:
        files = {".github/workflows/roadmap-ledger.yml": ledger, **files}
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    for path, text in files.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text, encoding="utf-8")
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    return tmp


class PlantedWorkflows(unittest.TestCase):
    def test_a_good_repository_passes(self):
        with clone_with({".github/workflows/ci.yml": GOOD_WORKFLOW, ".github/dependabot.yml": DEPENDABOT}) as tmp:
            self.assertEqual(wf.problems_in("agent-e2", Path(tmp)), [])

    def test_no_permissions_fails(self):
        text = GOOD_WORKFLOW.replace("permissions:\n  contents: read\n", "")
        with clone_with({".github/workflows/ci.yml": text, ".github/dependabot.yml": DEPENDABOT}) as tmp:
            problems = wf.problems_in("agent-e2", Path(tmp))
        self.assertEqual(len(problems), 1)
        self.assertIn("no top-level permissions", problems[0])

    def test_a_third_party_action_on_a_tag_fails(self):
        text = GOOD_WORKFLOW.replace("  shared:\n", "      - uses: tj-actions/changed-files@v45\n  shared:\n")
        with clone_with({".github/workflows/ci.yml": text, ".github/dependabot.yml": DEPENDABOT}) as tmp:
            problems = wf.problems_in("agent-e2", Path(tmp))
        self.assertEqual(len(problems), 1)
        self.assertIn("tj-actions/changed-files@v45", problems[0])

    def test_a_missing_dependabot_or_ecosystem_fails(self):
        with clone_with({".github/workflows/ci.yml": GOOD_WORKFLOW}) as tmp:
            self.assertIn("dependabot.yml is missing", wf.problems_in("agent-e2", Path(tmp))[0])
        scans = "  scan:\n    runs-on: x\n    steps:\n      - run: pip-audit -r app/requirements.txt && bandit -r . -ll && npm audit\n"
        with clone_with({".github/workflows/ci.yml": GOOD_WORKFLOW + scans, ".github/dependabot.yml": DEPENDABOT,
                         "package-lock.json": "{}", "app/requirements.txt": "requests==2.32.3\n"}) as tmp:
            problems = wf.problems_in("isvara", Path(tmp))
        self.assertEqual(sorted(p.split(" has no ")[1].split(" entry")[0] for p in problems), ["npm", "pip"])

    def test_a_workflow_that_holds_the_gateway_key_fails(self):
        text = GOOD_WORKFLOW.replace("      - uses: actions/setup-node@v4\n",
                                    "      - uses: actions/setup-node@v4\n      - run: python3 benchmark/runner/round_executor.py\n"
                                    "        env:\n          AI_GATEWAY_API_KEY: ${{ secrets.AI_GATEWAY_API_KEY }}\n")
        with clone_with({".github/workflows/ci.yml": text, ".github/dependabot.yml": DEPENDABOT}) as tmp:
            problems = wf.problems_in("agent-e2", Path(tmp))
        self.assertEqual(len(problems), 1, problems)                    # one problem per line that names the key
        self.assertIn("names AI_GATEWAY_API_KEY", problems[0])
        with clone_with({".github/workflows/ci.yml": GOOD_WORKFLOW.replace("# - uses", "# AI_GATEWAY_API_KEY - uses"),
                         ".github/dependabot.yml": DEPENDABOT}) as tmp:
            self.assertEqual(wf.problems_in("agent-e2", Path(tmp)), [])  # a comment is not a key

    def test_a_repository_without_the_branch_cleanup_fails(self):
        text = GOOD_WORKFLOW.split("  branch-cleanup:\n")[0]
        with clone_with({".github/workflows/ci.yml": text, ".github/dependabot.yml": DEPENDABOT}) as tmp:
            problems = wf.problems_in("isvara", Path(tmp))
        self.assertEqual(len(problems), 1)
        self.assertIn("no workflow calls the branch cleanup", problems[0])

    def test_the_workspace_passes_with_its_own_branch_cleanup_and_a_child_does_not(self):
        text = GOOD_WORKFLOW.split("  branch-cleanup:\n")[0]
        files = {".github/workflows/ci.yml": text, ".github/workflows/branch-cleanup.yml": text,
                 ".github/dependabot.yml": DEPENDABOT}
        with clone_with(files) as tmp:
            self.assertEqual(wf.problems_in("private-cloud-workspace", Path(tmp)), [])
            self.assertEqual(len(wf.problems_in("agent-e2", Path(tmp))), 1)


class PlantedLedgerCallers(unittest.TestCase):
    """T-WS-023g"""

    def problems(self, ledger):
        with clone_with({".github/workflows/ci.yml": GOOD_WORKFLOW, ".github/dependabot.yml": DEPENDABOT}, ledger=ledger) as tmp:
            return wf.problems_in("agent-e2", Path(tmp))

    def test_a_good_caller_passes(self):
        self.assertEqual(self.problems(LEDGER), [])

    def test_a_repository_without_the_ledger_caller_fails(self):
        problems = self.problems(None)
        self.assertEqual(len(problems), 1)
        self.assertIn("no workflow calls the roadmap ledger", problems[0])

    def test_a_caller_without_a_schedule_or_a_pull_request_trigger_fails(self):
        self.assertEqual(len(self.problems(LEDGER.replace("  schedule:\n    - cron: \"20 22 * * *\"\n", ""))), 1)
        self.assertEqual(len(self.problems(LEDGER.replace("  pull_request:\n    types: [opened, edited, synchronize, reopened]\n", "  push:\n"))), 1)

    def test_a_caller_with_more_rights_fails(self):
        self.assertEqual(len(self.problems(LEDGER.replace("      pull-requests: read\n", "      pull-requests: write\n"))), 1)
        self.assertEqual(len(self.problems(LEDGER.replace("      pull-requests: read\n", "      pull-requests: read\n      contents: write\n"))), 1)
        self.assertEqual(len(self.problems(LEDGER.replace("permissions:\n  contents: read\njobs", "permissions:\n  contents: read\n  id-token: write\njobs"))), 1)

    def test_a_caller_of_another_workflow_fails(self):
        self.assertEqual(len(self.problems(LEDGER.replace("roadmap-ledger.yml@main", "branch-cleanup.yml@main"))), 1)

    def test_the_workspace_needs_no_caller(self):
        text = GOOD_WORKFLOW.split("  branch-cleanup:\n")[0]
        with clone_with({".github/workflows/ci.yml": text, ".github/workflows/branch-cleanup.yml": text, ".github/dependabot.yml": DEPENDABOT}, ledger=None) as tmp:
            self.assertEqual(wf.problems_in("private-cloud-workspace", Path(tmp)), [])


PICKER = """name: x
on: [pull_request]
permissions:
  contents: read
jobs:
  checks:
    permissions:
      contents: read
    steps:
      - name: Pick
        env:
          GH_TOKEN: ${{ github.token }}
        run: python picker/tools/sibling_refs.py --branch b --repos a
"""


class PlantedSiblingToken(unittest.TestCase):
    """T-WS-024e: the job that runs sibling_refs.py carries the job's token and no more than contents: read."""

    def problems(self, text):
        with clone_with({".github/workflows/cross-repo.yml": text}) as tmp:
            return wf.sibling_token_problems(Path(tmp))

    def test_a_good_job_passes(self):
        self.assertEqual(self.problems(PICKER), [])

    def test_a_job_with_no_token_fails(self):
        self.assertTrue(self.problems(PICKER.replace("GH_TOKEN: ${{ github.token }}", "OTHER: x")))

    def test_a_job_with_a_secret_in_place_of_the_job_token_fails(self):
        self.assertTrue(self.problems(PICKER.replace("github.token", "secrets.PAT")))

    def test_a_job_with_more_rights_fails(self):
        self.assertTrue(self.problems(PICKER.replace("    permissions:\n      contents: read", "    permissions:\n      contents: write")))

    def test_the_real_workflows_pass(self):
        self.assertEqual(wf.sibling_token_problems(Path(__file__).resolve().parents[1]), [])


class PlantedScanners(unittest.TestCase):
    """T-WS-036b: a repository with Python dependencies runs pip-audit and bandit; one with an npm lock runs npm audit."""

    def problems(self, extra, workflow):
        files = {".github/workflows/ci.yml": GOOD_WORKFLOW + workflow, ".github/dependabot.yml": DEPENDABOT + extra[1], **extra[0]}
        with clone_with(files) as tmp:
            return [p for p in wf.problems_in("agent-e2", Path(tmp)) if "R-WS-036" in p]

    PIP = ({"requirements.txt": "pyyaml==6.0.4\n"}, "  - package-ecosystem: pip\n    directory: /\n    schedule: {interval: weekly}\n")
    NPM = ({"build/website/package-lock.json": "{}"}, "  - package-ecosystem: npm\n    directory: /build/website\n    schedule: {interval: weekly}\n")

    def test_python_with_both_scanners_passes(self):
        run = "  scan:\n    runs-on: x\n    steps:\n      - run: pip-audit -r requirements.txt && bandit -r . -ll\n"
        self.assertEqual(self.problems(self.PIP, run), [])

    def test_python_without_scanners_fails_for_each_scanner(self):
        self.assertEqual(len(self.problems(self.PIP, "")), 2)

    def test_a_scanner_named_only_in_a_comment_fails(self):
        run = "  scan:\n    runs-on: x\n    steps:\n      # pip-audit and bandit\n      - run: echo hi\n"
        self.assertEqual(len(self.problems(self.PIP, run)), 2)

    def test_npm_without_audit_fails_and_with_it_passes(self):
        self.assertEqual(len(self.problems(self.NPM, "")), 1)
        run = "  scan:\n    runs-on: x\n    steps:\n      - run: npm audit --omit=dev --audit-level=high\n"
        self.assertEqual(self.problems(self.NPM, run), [])


if __name__ == "__main__":
    unittest.main()
