"""Exercise delivery gates without accessing a repository or network."""
from argparse import Namespace
import subprocess
import unittest
from unittest.mock import patch
import finish
import validate


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        self.head = "a" * 40
        self.base = "b" * 40
        self.values = {"branch": "task/example", "remote": "https://github.com/banking-lab/brain.git",
                       "config": ".githooks", "status": "", "merge-base": self.base,
                       "ls-remote": self.head, "fetch": ""}
        self.pr = {"head": {"sha": self.head, "repo": {"full_name": finish.REPO}}, "base": {"sha": self.base},
                   "draft": False, "number": 1, "html_url": "example"}

    def git(self, command, *args):
        if command == "rev-parse":
            return self.head if args[0] == "HEAD" else self.base
        if command == "diff":
            return ""
        return self.values[command]

    def deliver(self, revision=None):
        with patch.object(finish, "git", self.git), patch.object(subprocess, "run") as run, \
                patch.object(finish, "api", side_effect=[[self.pr], {"merged": True, "sha": "c"}]) as api, \
                patch("builtins.print"):
            self.run_command = run
            self.api = api
            finish.finish(Namespace(message=None, merge_reviewed=revision))

    def test_reuse_pr(self):
        self.deliver()
        self.assertEqual(self.api.call_count, 1)
        self.assertEqual(self.run_command.call_args.args[0][1], "push")

    def test_waits_for_the_pushed_revision(self):
        stale = {**self.pr, "head": {**self.pr["head"], "sha": "old"}}
        for replies, passes in (([[stale], [stale], [self.pr]], True), ([[stale]] * 20, False)):
            with self.subTest(passes=passes), patch.object(finish, "git", self.git), \
                    patch.object(subprocess, "run"), patch("builtins.print"), \
                    patch.object(finish.time, "sleep") as sleep, \
                    patch.object(finish, "api", side_effect=replies) as api:
                options = Namespace(message=None, merge_reviewed=None)
                if passes:
                    finish.finish(options)
                    self.assertEqual((api.call_count, sleep.call_count), (3, 2))
                else:
                    with self.assertRaises(SystemExit):
                        finish.finish(options)
                    self.assertLess(api.call_count, 10)
                    self.assertEqual(sleep.call_count, api.call_count - 1)

    def test_wrong_destination_or_dirty_tree(self):
        for key, value in (("branch", "main"), ("remote", "https://example.org"), ("status", " M file")):
            with patch.dict(self.values, {key: value}), self.assertRaises(SystemExit):
                self.deliver()
            self.run_command.assert_not_called()

    def test_merge_guard(self):
        for sha, draft, repo in (("old", False, finish.REPO), (self.head, True, finish.REPO),
                                 (self.head, False, "other/brain")):
            self.pr["draft"] = draft
            self.pr["head"]["repo"]["full_name"] = repo
            with self.assertRaises(SystemExit):
                self.deliver(sha)
            self.assertEqual(self.api.call_count, 1)

    def test_merge_guard_after_a_stale_reply(self):
        stale = {**self.pr, "head": {**self.pr["head"], "sha": "old"}}
        merged = {"merged": True, "sha": "c"}
        for change, passes in (({}, True), ({"draft": True}, False),
                               ({"head": {"sha": self.head, "repo": {"full_name": "other/brain"}}}, False),
                               ({"base": {"sha": "old"}}, False)):
            with self.subTest(change), patch.object(finish, "git", self.git), patch.object(subprocess, "run"), \
                    patch("builtins.print"), patch.object(finish.time, "sleep"), \
                    patch.object(finish, "api", side_effect=[[stale], [{**self.pr, **change}], merged]) as api:
                options = Namespace(message=None, merge_reviewed=self.head)
                if passes:
                    finish.finish(options)
                    self.assertIn("sha=" + self.head, api.call_args.args)
                else:
                    with self.assertRaises(SystemExit):
                        finish.finish(options)
                    self.assertEqual(api.call_count, 2)

    def test_reviewed_merge_pins_revision(self):
        self.deliver(self.head)
        self.assertIn("sha=" + self.head, self.api.call_args.args)

    def test_missing_hook(self):
        with patch.object(finish.os, "access", return_value=False), self.assertRaises(SystemExit):
            self.deliver()
        self.run_command.assert_not_called()

    def test_secret_in_earlier_blob(self):
        blob = b"ghp_" + b"x" * 32
        batch = b"abc blob 36\n" + blob + b"\ndef blob 2\nok\n"
        with patch.object(subprocess, "check_output", side_effect=[b"abc\ndef\n", batch]), self.assertRaises(SystemExit):
            validate.scan_history(self.head)

    def test_credential_pattern(self):
        self.assertTrue(validate.SECRET.search(b"ghp_" + b"x" * 32))
