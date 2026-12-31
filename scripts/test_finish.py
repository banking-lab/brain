"""Exercise delivery gates without accessing a repository or network."""
from argparse import Namespace
from contextlib import redirect_stdout
from datetime import date, timedelta
from io import StringIO
import os
from pathlib import Path
import re
import subprocess
import time
from tempfile import TemporaryDirectory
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

    def test_only_a_push_may_wait_for_the_owner(self):
        for revision, extra in ((None, ["--push"]), (self.head, [])):
            self.deliver(revision)
            checks = [c.args[0] for c in self.run_command.call_args_list if "delivery" in c.args[0]]
            self.assertEqual([c[c.index("delivery"):] for c in checks], [["delivery", self.base, *extra]])
        hosted = (Path(finish.__file__).parent.parent / ".github/workflows/research.yml").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"shift_left.py delivery (.*)", hosted), ['"$BASE"'])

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

    def test_only_a_merge_updates_the_issues(self):
        update = [finish.sys.executable, "-B", "scripts/issues.py", "--apply"]
        for revision, times in ((None, 0), (self.head, 1)):
            with self.subTest(revision=revision):
                self.deliver(revision)
                self.assertEqual([c.args[0] for c in self.run_command.call_args_list].count(update), times)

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
        # Built from parts, so that this file does not look like a leak itself.
        prefix, plain, mixed = b"sk" + b"-", b"x" * 32, b"abcdefgh1" * 4
        # A key that somebody chose can consist of words.
        words = b"my-local-development-key"
        for before in (b"", b"\n", b'"', b"'", b"=", b": ", b"_", b"7", b"/", b"\\n", b"\\r", b"\\t"):
            for key in (plain, mixed, mixed.upper(), words):
                self.assertTrue(validate.SECRET.search(before + prefix + key), before)
        # A letter in front hides no random key, and neither does a chosen one without hyphens or with very many words.
        for key in (plain, mixed, b"ant-api03-" + b"x" * 24, b"proj-" + b"x" * 24 + b"Q", b"x" * 25, b"a-" * 40 + b"a"):
            self.assertTrue(validate.SECRET.search(b"x" + prefix + key), key)
        for text in (b"https://www.ecb.europa.eu/task-force-on-the-instant-payments-regulation.en.pdf",
                     b"risk-management-of-ordinary-payments", b"a desk-based-review-of-the-sources"):
            self.assertIsNone(validate.SECRET.search(text), text)

    def found(self, text):
        return bool(validate.SECRET.search(text))

    def test_a_key_of_words_behind_an_escaped_sign(self):
        key = b"sk" + b"-my-local-development-key"
        for before in (rb"\f", rb"\b", rb"\v", rb"\x0a", rb"\u000a", b"%0A", b"%3D", rb"\u003d", rb"\x1b[0m", b"\x1b[31m"):
            self.assertTrue(self.found(b"token" + before + key), before)

    def test_marked_keys_of_other_services(self):
        """Made-up values, each cut so that this file does not look like a leak itself."""
        word = b"a1B2c3D4e5F6g7H8"
        for mark, rest in ((b"sk_live", b"_" + word), (b"rk_live", b"_" + word), (b"sk_test", b"_" + word), (b"xoxb", b"-1234567890-" + word),
                           (b"xapp", b"-1-" + word), (b"AIza", word * 2 + b"xyz"), (b"glpat", b"-" + word + b"_-ab"), (b"npm", b"_" + word * 2 + b"wxyz"),
                           (b"pypi", b"-AgEI" + word * 3), (b"hf", b"_" + word * 2), (b"SG", b"." + word + b"." + word),
                           (b"eyJ", b"hbGciOiJ9." + b"eyJ" + b"zdWIiOiIx.c2ln"), (b"-----BEGIN PGP PRIVATE", b" KEY BLOCK-----"),
                           (b"whsec", b"_" + word), (b"GOCSPX", b"-" + word), (b"ya29", b"." + word), (b"glrt", b"-" + word + b"_-ab"), (b"gldt", b"-" + word + b"_-ab"),
                           (b"shpat", b"_" + b"a1b2c3d4" * 2), (b"dop_v1", b"_" + b"a1b2c3d4" * 2), (b"AGE-SECRET", b"-KEY-1" + b"A1B2C3D4" * 2),
                           (b"hooks.slack", b".com/services/T1234567"), (b"ASIA", b"A1B2C3D4" * 2), (b"AKIA", b"A1B2C3D4" * 2), (b"xoxp", b"-1234567890-" + word),
                           (b"gho", b"_" + word * 2), (b"github", b"_pat_" + word * 2), (b"Account" + b"Key", b"=" + word),
                           (b"-----BEGIN " + b"LONG LABEL " * 5 + b"PRIVATE", b" KEY-----"), (b"-----BEGIN RSA PRIVATE", b" KEY-----"), (b"-----BEGIN PRIVATE", b" KEY-----")):
            for before in (b"", b"x", b'"', b"=", rb"\n", b"%0A", b"/"):
                self.assertTrue(self.found(before + mark + rest), mark)
        for text in (b"the npm_config_registry_of_a_local_build_and_more", b"pypi-packages", b"glpat-", b"hf_model_name_with_many_words_in_it",
                     b"-----BEGIN PUBLIC KEY-----", b"SG.example", b"sk_live_", b"eyJ is how a token starts"):
            self.assertFalse(self.found(text), text)

    def test_named_values_with_and_without_quotes(self):
        value = b"Tr0ub4dor.3x"
        for name in (b"pass" + b"word", b"PASS" + b"WORD", b"DB_PASS" + b"WORD", b"api" + b"_key", b"api" + b"Key", b"access" + b"_token",
                     b"client" + b"_secret", b"clientS" + b"ecret", b"aws_secret_access" + b"_key", b"pass" + b"wd", b"pass" + b"phrase",
                     b"secret" + b"_key", b"private" + b"-key", b"_auth" + b"Token", b"refresh" + b"_token"):
            for text in (name + b"=" + value, name + b' = "' + value + b'"', name + b": '" + value + b"'", b'{"' + name + b'": "' + value + b'"}',
                         b'{\\"' + name + b'\\":\\"' + value + b'\\"}', b"export " + name + b"=" + value + b"\n", name + b"=" + b"wJalrXUt/K7MDENG+bPx",
                         name + b": " + value, name + b"  = " + value, name + b" " * 30 + b"= '" + value + b"'", name + b" =\n" + b" " * 12 + b'"' + value + b'"',
                         name + b"='only-words'", name + b"=$1$" + b"x" * 300):
                self.assertTrue(self.found(text), text)
        for text in (b"p" + b"wd='" + value + b"'", b"postgres" + b"://bank:" + value + b"@db.local/x", b"https" + b"://bank:" + value + b"@example.org",
                     b"redis" + b"://:" + value + b"@host"):
            self.assertTrue(self.found(text), text)

    def test_more_marked_keys(self):
        word, number = b"a1B2c3D4e5F6g7H8", b"a1b2c3d4" * 4
        for mark, rest in ((b"glptt", b"-" + word + b"_-ab"), (b"doo_v1", b"_" + number), (b"glsa", b"_" + word * 2), (b"glc", b"_" + word * 2),
                           (b"hvs", b"." + word * 2), (b"dapi", number), (b"lin_api", b"_" + word * 2), (b"ntn", b"_" + word * 3), (b"PMAK", b"-" + number),
                           (b"sntrys", b"_" + word * 2), (b"dp.pt", b"." + word * 2), (b"rubygems", b"_" + number), (b"dckr_pat", b"_" + word * 2),
                           (b"figd", b"_" + word * 2), (b"ATATT3", word * 2), (b"sbp", b"_" + number), (b"sq0atp", b"-" + word + b"abcd"), (b"HRKU", b"-" + word * 2),
                           (b"SK", number), (b"key", b"-" + number), (b"123456789", b":AA" + word * 2 + b"x"), (word[:14], b".atlasv1." + word * 2),
                           (b"FlyV1 fm2", b"_" + word * 2), (b"PuTTY-User-Key", b"-File-3: ssh-ed25519"), (b"discord.com/api", b"/webhooks/" + b"1" * 18)):
            for before in (b"", b'"', b"=", b"/", b" "):
                self.assertTrue(self.found(before + mark + rest), mark)
        for text in (b"the key-turn of 2026", b"RISK" + number, b"monkey-" + number, b"dp.example.org", b"https://discord.com/api/webhooks/ID", b"ntn_", b"12:AA"):
            self.assertFalse(self.found(text), text)

    def test_everyday_words_need_a_value_with_a_digit(self):
        value = b"Tr0ub4dor.3x"
        for name in (b"sec" + b"ret", b"TO" + b"KEN", b"DB_TO" + b"KEN", b"SESSION_SEC" + b"RET", b"creden" + b"tial"):
            for text in (name + b"=" + value, name + b": " + value, name + b' = "' + value + b'"', b'{"' + name + b'": "' + value + b'"}', b"export " + name + b"='" + value + b"'"):
                self.assertTrue(self.found(text), text)
            for rest in (b": a word that only the customer knows", b'="only-words"', b"=${TOKEN_1_FROM_VAULT}", b"=changeme", b"=next(tokens)", b": S077 Article 51", b": see BOK-05",
                         b'": "a note with 3 words"', b": 2026-12-31", b": BOK-05/CHK-01", b": page-2-of-3", b"='BOK-05'", b"=row1.value()", b" 12345678"):
                self.assertFalse(self.found(name + rest), name + rest)
        for text in (b"csrfTo" + b"ken='" + value + b"'", b"webhookSec" + b"ret = " + value, b"to" + b"ken := '" + value + b"'", b"to" + b"ken=3f2a9c1e-77b0-4c1d-9a55-0f1e2d3c4b5a"):
            self.assertTrue(self.found(text), text)
        for text in (b"Authori" + b"zation: Bearer " + value + b"y", b'"authori' + b'zation": "Basic ' + value + b'=="', b"-H 'Authori" + b"zation: token " + value + b"'"):
            self.assertTrue(self.found(text), text)
        for text in (b"Authorization: Bearer <your token>", b"Authorization: basic checks of 12 banks", b"Authorization: Bearer $TOKEN", b"the authorization: a token shows 12345678"):
            self.assertFalse(self.found(text), text)

    def test_the_hosted_check_reads_the_history_too(self):
        text = (Path(validate.__file__).parents[1] / ".github/workflows/research.yml").read_text(encoding="utf-8")
        self.assertIn("run: python3 -B scripts/validate.py HEAD\n", text)

    def test_code_and_sentences_about_secrets_pass(self):
        name = b"pass" + b"word"
        for rest in (b"=os.environ[1]", b"=get_password()", b"=settings.password.value()", b"=${PASSWORD_FROM_VAULT}", b"=<your password>", b"=$PASSWORD_VALUE",
                     b" = load_it_from_somewhere()", b": a word that only the customer knows", b"=", b"=short", b" resets need a second device",
                     b"=db_password)", b"=settings.api_key)", b"==other_password", b"=changeme", b"=********", b"=/run/secrets/db_password", b"=opaque-value",
                     b": required", b'": "string"', b"=[REDACTED]", b"=row1.value()"):
            self.assertFalse(self.found(name + rest), rest)
        for text in (b"https://example.org:8080/path@x", b"see http://example.org/a:b@c", b"postgres://user:${SECRET}@db", b"postgres://user:<secret>@db", b"postgres://user:password@localhost/db",
                     b"mailto:person@example.org", b'input("Pass' + b'word: ").strip()', b"PWD=/home/user1/work", b"the access key: keep it in the vault"):
            self.assertFalse(self.found(text), text)

    def test_long_lines_stay_quick(self):
        start = time.perf_counter()
        for text in (b"token=" + b"a-" * 200000, b"token:" + b" " * 300000, b"eyJ" * 100000, b"sk-" + b"a-" * 200000, b"://" * 100000, b"a://b" * 80000, b"SG." * 100000, b"-----BEGIN " * 40000,
                     b"password" * 50000, b"password=" + b"a" * 400000, b"password=aaaaaaaa(" * 20000, b"token=" * 60000, b"secret" * 60000, b"key-" * 100000, b"token" + b" " * 400000, b"1234567890:" * 40000, b"a1B2c3" * 70000,
                      b"x://" + b"a" * 400000):
            self.found(text)
        self.assertLess(time.perf_counter() - start, 10)


class RepeatTests(unittest.TestCase):
    """A result may be reused only for the same files on the same day, and never on the hosted run."""
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        self.runs = Path(folder.name) / "runs"
        root = Path(folder.name) / "vault"
        (root / "scripts").mkdir(parents=True)
        os.chdir(root)
        clean = patch.dict(os.environ)
        clean.start()
        self.addCleanup(clean.stop)
        for name in [k for k in os.environ if k == "CI" or k.startswith("GIT_")]:
            del os.environ[name]
        self.git("init", "-q")
        for name in ("check_vault", "research", "shift_left", "release"):
            Path(f"scripts/{name}.py").write_text("")
        self.checks("")
        self.git("add", "-A")

    def git(self, *args):
        subprocess.run(["git", *args], check=True)

    def test_a_failing_count_of_the_first_release_stops_the_check(self):
        Path("scripts/release.py").write_text("raise SystemExit(1)")
        self.git("add", "-A")
        with self.assertRaises(SystemExit):
            validate.validate()

    def checks(self, extra):
        Path("scripts/test_sample.py").write_text(
            f"import unittest\nfrom pathlib import Path\nclass T(unittest.TestCase):\n    def test(self):\n"
            f"        with open({str(self.runs)!r}, 'a') as f: f.write('x')\n        {extra or 'pass'}\n")

    def ran(self):
        before = len(self.runs.read_text()) if self.runs.exists() else 0
        with redirect_stdout(StringIO()) as out:
            validate.validate()
        again = len(self.runs.read_text()) > before
        self.assertEqual("Nothing was run again" in out.getvalue(), not again)
        return again

    def test_personal_git_settings_do_not_reach_the_tests(self):
        home = self.runs.parent / "home"
        for path in (".gitconfig", "git/config"):
            with self.subTest(path):
                (home / path).parent.mkdir(parents=True, exist_ok=True)
                (home / path).write_text("[user]\n\tname = Someone\n")
                self.checks("import subprocess; self.assertNotIn(b'Someone', subprocess.run(['git', 'config', '--list'], stdout=subprocess.PIPE).stdout)"
                            f"  # {path}")
                self.git("add", "-A")
                with patch.dict(os.environ, HOME=str(home), XDG_CONFIG_HOME=str(home)):
                    self.assertTrue(self.ran())
                (home / path).unlink()

    def test_only_the_same_snapshot_is_reused(self):
        self.assertTrue(self.ran())
        self.assertFalse(self.ran())
        Path("note.md").write_text("unstaged")
        self.assertFalse(self.ran())
        self.git("add", "-A")
        self.assertTrue(self.ran())
        self.git("rm", "-qf", "note.md")
        self.assertTrue(self.ran())

    def test_day_and_hosted_run_start_again(self):
        self.assertTrue(self.ran())
        with patch.dict(os.environ, CI="true"):
            self.assertTrue(self.ran())
        self.assertFalse(self.ran())
        with patch.object(validate, "date") as day:
            day.today.return_value = date.today() + timedelta(days=1)
            self.assertTrue(self.ran())
        self.assertTrue(self.ran())
        with patch.object(validate.sys, "version", "2.0 (other)"):
            self.assertTrue(self.ran())

    def test_failures_and_a_moving_index_are_not_remembered(self):
        self.checks("self.fail()")
        self.git("add", "-A")
        for _ in range(2):
            size = len(self.runs.read_text()) if self.runs.exists() else 0
            with patch.object(validate.sys, "stderr"), self.assertRaises(SystemExit):
                validate.validate()
            self.assertEqual(len(self.runs.read_text()), size + 1)
        Path("late.md").write_text("x")
        self.checks(f"import subprocess; subprocess.run(['git', '-C', {os.getcwd()!r}, 'add', 'late.md'], check=True)")
        self.git("add", "scripts")
        self.assertTrue(self.ran())
        self.assertFalse(Path(".git/validated").exists())

    def test_planned_files_midnight_and_an_edited_checker(self):
        Path("planned.md").write_text("x")
        self.git("add", "-N", "planned.md")
        self.assertTrue(self.ran())
        self.git("rm", "-q", "--cached", "planned.md")
        self.assertTrue(self.ran())
        self.assertFalse(self.ran())
        with patch.object(validate, "date") as day:
            tomorrow = date.today() + timedelta(days=1)
            day.today.side_effect = [date.today() + timedelta(days=2), tomorrow, tomorrow, tomorrow]
            self.assertTrue(self.ran())
            self.assertTrue(self.ran())
        self.assertTrue(self.ran())
        edited = Path(self.runs.parent / "validate.py")
        edited.write_text("# weaker")
        with patch.object(validate, "__file__", str(edited)):
            self.assertTrue(self.ran())
        self.assertTrue(self.ran())
        Path(".git/validated").write_bytes(b"\xff\x00")
        self.assertTrue(self.ran())

    def test_history_is_scanned_even_for_a_remembered_snapshot(self):
        """The snapshot cannot show a credential that an earlier commit added and a later one removed."""
        self.assertTrue(self.ran())
        self.git("-c", "user.name=t", "-c", "user.email=t@example.org", "commit", "-qm", "clean")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        for text in ("ghp_" + "x" * 32, "clean"):
            Path("note.md").write_text(text)
            self.git("add", "-A")
            self.git("-c", "user.name=t", "-c", "user.email=t@example.org", "commit", "-qm", "note")
        self.assertTrue(self.ran())
        self.assertFalse(self.ran())
        run = subprocess.run([validate.sys.executable, "-B", validate.__file__, "HEAD"], stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, text=True)
        self.assertEqual(run.returncode, 1)
        self.assertIn("Possible credential in outgoing Git object", run.stderr)
