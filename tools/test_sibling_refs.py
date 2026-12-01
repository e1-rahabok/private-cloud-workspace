"""Tests of the sibling ref choice (R-WS-024): T-WS-024a.

  python -m unittest tools/test_sibling_refs.py
"""
import http.server
import io
import json
import os
import threading
import sys
import unittest
from contextlib import redirect_stdout
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sibling_refs as sr  # noqa: E402


def lookup_with(branches, failing=()):
    def lookup(repo, branch):
        if repo in failing:
            return 128, ""
        return (0, f"abc\trefs/heads/{branch}\n") if (repo, branch) in branches else (2, "")
    return lookup


class PickTest(unittest.TestCase):
    def test_a_sibling_with_the_branch_gives_the_branch(self):
        self.assertEqual(sr.pick_ref("agent-e2", "x", lookup_with({("agent-e2", "x")}), lambda r, b: True), "x")

    def test_a_sibling_without_the_branch_gives_main(self):
        self.assertEqual(sr.pick_ref("PCM-Adapter", "x", lookup_with({("agent-e2", "x")}), lambda r, b: True), "main")

    def test_an_empty_branch_gives_main_without_a_lookup(self):
        boom = mock.Mock(side_effect=AssertionError("no lookup"))
        self.assertEqual(sr.pick_ref("agent-e2", "", boom, boom), "main")

    def test_a_lookup_error_fails_and_names_the_repository(self):
        with self.assertRaises(sr.PickError) as cm:
            sr.pick_ref("agent-e2", "x", lookup_with(set(), failing={"agent-e2"}), lambda r, b: True)
        self.assertIn("agent-e2", str(cm.exception))

    def test_a_branch_that_lacks_main_fails_and_names_the_repository(self):
        with self.assertRaises(sr.PickError) as cm:
            sr.pick_ref("agent-e2", "x", lookup_with({("agent-e2", "x")}), lambda r, b: False)
        self.assertIn("agent-e2", str(cm.exception))
        self.assertIn("merge main", str(cm.exception))

    def test_every_failure_is_reported_in_one_run(self):
        with self.assertRaises(sr.PickError) as cm:
            sr.pick_all(["a", "b"], "x", lookup_with(set(), failing={"a", "b"}), lambda r, b: True)
        self.assertIn("a:", str(cm.exception))
        self.assertIn("b:", str(cm.exception))

    def test_the_output_names_the_ref_of_each_repository(self):
        refs = sr.pick_all(["agent-e2", "PCM-Adapter"], "x", lookup_with({("agent-e2", "x")}), lambda r, b: True)
        self.assertEqual(refs, {"agent-e2": "x", "PCM-Adapter": "main"})
        out = io.StringIO()
        with redirect_stdout(out), mock.patch.dict(os.environ, {"GH_TOKEN": "t"}), mock.patch.object(sr, "pick_all", return_value=refs), \
                mock.patch.object(sys, "argv", ["sibling_refs.py", "--branch", "x", "--repos", "agent-e2", "PCM-Adapter"]):
            self.assertEqual(sr.main(), 0)
        self.assertEqual(out.getvalue().splitlines(), ["agent-e2: x", "PCM-Adapter: main"])


class FakeGitHub:
    """A local server that records the headers it receives and answers as GitHub does (T-WS-024c, T-WS-024d)."""

    def __init__(self, answer):
        seen = self.seen = []

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(h):
                seen.append((h.path, h.headers.get("Authorization")))
                status, headers, body = answer(h.path)
                h.send_response(status)
                for k, v in headers.items():
                    h.send_header(k, v)
                h.end_headers()
                h.wfile.write(json.dumps(body).encode())

            def log_message(h, *a):
                pass

        self.server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.server.server_port}"

    def __enter__(self):
        self.patch = mock.patch.object(sr, "API", self.url)
        self.patch.start()
        return self

    def __exit__(self, *a):
        self.patch.stop()
        self.server.shutdown()


def ok(path):
    if "/compare/" in path:
        return 200, {}, {"status": "ahead"}
    return (200, {}, {"name": "x"}) if "/agent-e2/" in path else (404, {}, {"message": "Branch not found"})


class TokenTest(unittest.TestCase):
    def test_t_ws_024c_every_lookup_carries_the_token(self):
        with FakeGitHub(ok) as fake, mock.patch.dict(os.environ, {"GH_TOKEN": "tok-123"}):
            refs = sr.pick_all(["agent-e2", "PCM-Adapter"], "x")
        self.assertEqual(refs, {"agent-e2": "x", "PCM-Adapter": "main"})
        self.assertGreaterEqual(len(fake.seen), 3)
        self.assertTrue(all(auth == "Bearer tok-123" for _, auth in fake.seen))

    def test_t_ws_024c_no_token_fails_and_sends_no_anonymous_request(self):
        env = {k: v for k, v in os.environ.items() if k != "GH_TOKEN"}
        out = io.StringIO()
        with FakeGitHub(ok) as fake, mock.patch.dict(os.environ, env, clear=True), redirect_stdout(out), \
                mock.patch.object(sys, "argv", ["sibling_refs.py", "--branch", "x", "--repos", "agent-e2"]):
            self.assertEqual(sr.main(), 1)
        self.assertIn("GH_TOKEN", out.getvalue())
        self.assertEqual(fake.seen, [])

    def test_t_ws_024d_a_rate_limit_answer_fails_and_names_the_repository(self):
        limited = lambda path: (403, {"X-RateLimit-Remaining": "0"}, {"message": "API rate limit exceeded"})
        with FakeGitHub(limited), mock.patch.dict(os.environ, {"GH_TOKEN": "t"}):
            with self.assertRaises(sr.PickError) as cm:
                sr.pick_all(["agent-e2"], "x")
        self.assertIn("agent-e2", str(cm.exception))
        self.assertIn("403", str(cm.exception))

    def test_a_refused_token_fails_and_is_not_read_as_no_such_branch(self):
        refused = lambda path: (401, {}, {"message": "Bad credentials"})
        with FakeGitHub(refused), mock.patch.dict(os.environ, {"GH_TOKEN": "t"}):
            with self.assertRaises(sr.PickError):
                sr.pick_all(["agent-e2"], "x")

    def test_the_token_is_never_printed(self):
        out = io.StringIO()
        with FakeGitHub(ok), mock.patch.dict(os.environ, {"GH_TOKEN": "secret-tok"}), redirect_stdout(out), \
                mock.patch.object(sys, "argv", ["sibling_refs.py", "--branch", "x", "--repos", "agent-e2"]):
            self.assertEqual(sr.main(), 0)
        self.assertNotIn("secret-tok", out.getvalue())


if __name__ == "__main__":
    unittest.main()
