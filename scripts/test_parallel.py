"""Public probes for work on parallel branches. Every case uses a real temporary repository."""
from contextlib import redirect_stdout
from datetime import date
from io import StringIO
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
from unittest import TestCase

import parallel
import research

ROOT = Path(__file__).resolve().parents[1]
TABLE = parallel.GOV + "/Source-Registry.md"
RECORD = "- Task: {} Counterexample: a Disposition: b Evidence: c Resume: d\n"


class Repository(TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.git("init", "-q", "-b", "main")

    def git(self, *args, fails=False):
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        run = subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@example.org",
                              "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", *args],
                             env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.assertEqual(bool(run.returncode), fails, run.stderr)

    def commit(self, *changes):
        for name, text in changes:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        self.git("add", "-A")
        self.git("commit", "-qm", "change")

    def output(self, call, *args):
        out = StringIO()
        with redirect_stdout(out):
            return call(self.root, *args), out.getvalue()


class IdTests(Repository):
    base = "| S001 | one |\n| ACC-02 | rule |\n"

    def setUp(self):
        super().setUp()
        self.commit((TABLE, self.base), ("Archive.md", "S004 was withdrawn. Case S54728 and [x](https://x.org/S090)."))
        self.git("checkout", "-qb", "other")
        self.commit((TABLE, self.base + "| S007 | theirs |\n| S008 | same |\n"))
        self.git("update-ref", "refs/remotes/origin/other", "HEAD")
        self.git("checkout", "-q", "main")
        self.git("branch", "-qD", "other")
        self.git("update-ref", "refs/remotes/origin/main", "main")

    def test_next_id_counts_other_branches_and_archives(self):
        self.assertEqual(parallel.next_ids(self.root, ["S", "ACC"]), {"S": "S009", "ACC": "ACC-03"})
        self.git("update-ref", "-d", "refs/remotes/origin/other")
        self.assertEqual(parallel.next_ids(self.root, ["S"]), {"S": "S005"})
        (self.root / "Draft.md").write_text("S011 is planned", encoding="utf-8")
        self.assertEqual(parallel.next_ids(self.root, ["S"]), {"S": "S012"})
        with self.assertRaisesRegex(ValueError, "No ID starts with ZZ"):
            parallel.next_ids(self.root, ["S", "ZZ"])

    def test_same_id_with_other_text_is_reported(self):
        clear, text = self.output(parallel.report_ids, ["S"])
        self.assertTrue(clear)
        self.assertIn("Checked 0 new rows", text)
        # An edited row that main already has is not a new ID. The same row on both branches is no clash.
        path = self.root / TABLE
        path.write_text(self.base.replace("one", "edited") + "| S007 | mine |\n| S008 | same |\n", encoding="utf-8")
        clear, text = self.output(parallel.report_ids, ["S"])
        self.assertFalse(clear)
        self.assertIn("S007 in Source-Registry has other text in: remotes/origin/other", text)
        self.assertIn("Checked 2 new rows here against other branches. 1 differ.", text)


class FindingsTests(Repository):
    start = "# Harness findings\n\n| HF01 | a |\n\n## Records\n\n" + RECORD.format("First")

    def merged(self, ours, theirs):
        self.commit((".gitattributes", (ROOT / ".gitattributes").read_text(encoding="utf-8")),
                    (parallel.FINDINGS, self.start))
        self.git("checkout", "-qb", "other")
        self.commit((parallel.FINDINGS, theirs))
        self.git("checkout", "-q", "main")
        self.commit((parallel.FINDINGS, ours))
        self.git("merge", "-q", "--no-edit", "other")
        return (self.root / parallel.FINDINGS).read_text(encoding="utf-8")

    def test_records_from_both_branches_survive(self):
        text = self.merged(self.start + RECORD.format("Ours"), self.start + RECORD.format("Theirs"))
        self.assertEqual(sorted(re.findall("Task: (\\w+)", text)), ["First", "Ours", "Theirs"])
        parallel.check_findings(self.root)

    def test_an_entry_kept_twice_is_refused(self):
        for old, ours, theirs, name in (("Evidence: c", "Evidence: x", "Evidence: y", "first"),
                                        ("| HF01 | a |\n", "| HF01 | a |\n| HF02 | x |\n",
                                         "| HF01 | a |\n| HF02 | y |\n", "HF02")):
            with self.subTest(name):
                self.setUp()
                self.merged(self.start.replace(old, ours), self.start.replace(old, theirs))
                with self.assertRaisesRegex(ValueError, "repeats an entry.*" + name):
                    parallel.check_findings(self.root)

    def test_this_vault(self):
        parallel.check_findings(ROOT)


class ChangeTests(Repository):
    gap = "G014"

    def setUp(self):
        super().setUp()
        for folder in [*research.AREAS, "07-Decisions", "09-Research-Governance", ".agents"]:
            shutil.copytree(ROOT / folder, self.root / folder, dirs_exist_ok=True)
        path = self.root / parallel.CHALLENGES
        audit = research.Audit(self.root, date.today())
        self.assertEqual(audit.errors, [])
        old = audit.blockers.reviews[self.gap][3]
        self.commit((parallel.CHALLENGES, path.read_text(encoding="utf-8").replace(
            old, audit.blockers.revision(self.gap))))

    def edit(self, name, old, new):
        path = next(self.root.rglob(name + ".md"))
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def test_each_kind_of_change_is_named(self):
        current, text = self.output(parallel.report_changes, self.gap)
        self.assertTrue(current, text)
        audit = research.Audit(self.root, date.today())
        source = sorted(audit.evidence["SCT-18"])[0]
        cell = audit.sources[source][-1]
        for name, old, new, expected in (
                # Counting only rule rows, or only the gap's own rules, would miss these three.
                ("Customer-Accounts", "\n\n", "\n\nA new sentence.\n\n", "defining note: Customer-Accounts"),
                ("Dispatch-Evidence", "\n\n", "\n\nSCT-18 may restore a hold.\n\n",
                 "passage sharing its words: Dispatch-Evidence (1)"),
                ("Source-Registry", f"| {cell} |", f"| Narrower. {cell} |", "source: " + source),
                ("Harness-Findings", "# Harness findings", "# Harness findings\n\nMore.", None)):
            with self.subTest(name):
                self.edit(name, old, new)
                current, text = self.output(parallel.report_changes, self.gap)
                self.assertEqual(current, expected is None, text)
                if expected:
                    self.assertIn(expected, text)
                    self.assertIn("Still stale", text)
                self.git("checkout", "-q", ".")

    def test_a_recorded_revision_that_cannot_be_rebuilt_is_inconclusive(self):
        digest = research.Audit(self.root, date.today()).blockers.reviews[self.gap][3]
        self.edit("Independent-Challenges", digest, "0" * 64)
        with self.assertRaisesRegex(ValueError, "No commit here records.*Inconclusive"):
            parallel.report_changes(self.root, self.gap)
        self.commit()
        with self.assertRaisesRegex(ValueError, "no longer give the recorded revision.*\n?.*Inconclusive"):
            parallel.report_changes(self.root, self.gap)
        with self.assertRaisesRegex(ValueError, "no recorded challenge"):
            parallel.report_changes(self.root, "G999")
