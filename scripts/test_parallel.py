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
    base = "| S001 | one |\n| ACC-02 | rule |\n| R1 | short |\n"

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
        self.assertEqual(parallel.next_ids(self.root, ["S", "ACC", "R"]), {"S": "S009", "ACC": "ACC-03", "R": "R2"})
        # Work committed on a detached HEAD belongs to no branch.
        self.git("checkout", "-q", "--detach")
        self.commit((TABLE, self.base + "| S030 | detached |\n"))
        (self.root / TABLE).write_text(self.base, encoding="utf-8")
        self.assertEqual(parallel.next_ids(self.root, ["S"]), {"S": "S031"})
        self.git("checkout", "-qf", "main")
        self.git("update-ref", "-d", "refs/remotes/origin/other")
        self.assertEqual(parallel.next_ids(self.root, ["S"]), {"S": "S005"})
        (self.root / "Draft.md").write_text("S011 is planned", encoding="utf-8")
        self.assertEqual(parallel.next_ids(self.root, ["S"]), {"S": "S012"})
        # Other notations with the same letters and width are not IDs.
        (self.root / "Draft.md").write_text("S-561 ACC44 S99 ACC-444", encoding="utf-8")
        self.assertEqual(parallel.next_ids(self.root, ["S", "ACC"]), {"S": "S005", "ACC": "ACC-03"})
        with self.assertRaisesRegex(ValueError, "No ID starts with ZZ"):
            parallel.next_ids(self.root, ["S", "ZZ"])

    def test_same_id_with_other_text_is_reported(self):
        clear, text = self.output(parallel.report_ids, ["S"])
        self.assertTrue(clear)
        self.assertIn("Checked 0 new rows in", text)
        # An edited row that main already has is not a new ID. The same row on both branches is no clash.
        path = self.root / TABLE
        path.write_text(self.base.replace("one", "edited") + "| S007 | mine |\n| S008 | same |\n", encoding="utf-8")
        clear, text = self.output(parallel.report_ids, ["S"])
        self.assertFalse(clear)
        self.assertIn("S007 in Source-Registry has other text in: remotes/origin/other", text)
        self.assertIn("Checked 2 new rows in governance tables here against other branches. 1 differ.", text)

    def test_an_earlier_push_of_this_branch_is_no_clash(self):
        self.commit((TABLE, self.base + "| S020 | first wording |\n"))
        self.git("update-ref", "refs/remotes/origin/mine", "HEAD")
        self.commit((TABLE, self.base + "| S020 | second wording |\n"))
        self.assertTrue(self.output(parallel.report_ids, ["S"])[0])
        self.git("update-ref", "-d", "refs/remotes/origin/main")
        with self.assertRaisesRegex(ValueError, "Clashes not checked. Run git fetch"):
            self.output(parallel.report_ids, ["S"])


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

    def test_a_repeated_heading_is_refused(self):
        self.commit((parallel.FINDINGS, self.start + "\n## Records\n"))
        with self.assertRaisesRegex(ValueError, "repeats an entry.*## Records"):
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
        attempts = self.root / parallel.GOV / "Resolution-Attempts.md"
        text = attempts.read_text(encoding="utf-8")
        for row in audit.blockers.attempts[self.gap].values():
            text = text.replace(row[-1], audit.blockers.work_revision(self.gap))
        attempts.write_text(text, encoding="utf-8")
        audit = research.Audit(self.root, date.today())
        old = audit.blockers.reviews[self.gap][3]
        self.commit((parallel.CHALLENGES, path.read_text(encoding="utf-8").replace(
            old, audit.blockers.revision(self.gap))))

    def edit(self, name, old, new):
        path = next(self.root.rglob(name + ".md"))
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def test_stale_attempts_are_not_cleared_by_a_current_challenge(self):
        blockers = research.Audit(self.root, date.today()).blockers
        digest = next(iter(blockers.attempts[self.gap].values()))[-1]
        path = self.root / parallel.GOV / "Resolution-Attempts.md"
        path.write_text(path.read_text(encoding="utf-8").replace(digest, "0" * 64), encoding="utf-8")
        current = research.Audit(self.root, date.today()).blockers.revision(self.gap)
        self.edit("Independent-Challenges", blockers.revision(self.gap), current)
        clear, text = self.output(parallel.report_changes, self.gap)
        self.assertFalse(clear)
        self.assertIn("reassess stale attempt", text)

    def test_each_kind_of_change_is_named(self):
        current, text = self.output(parallel.report_changes, self.gap)
        self.assertTrue(current, text)
        self.assertIn("its result is passed", text)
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

    def test_every_group_of_inputs_is_listed(self):
        """Compare with the audit's own tables, so a dropped group cannot pass unnoticed."""
        audit = research.Audit(self.root, date.today())
        b = audit.blockers
        named = {gap: parallel.inputs(audit, gap) for gap in b.reviews}
        for kind, rows in (("evidence record", audit.decisions.records), ("alternative", b.options),
                           ("study", b.implementations), ("experiment", b.plans), ("attempt", b.attempts),
                           ("question", b.investigations.questions), ("counterexample", b.investigations.checks),
                           ("passage cited by a lead", b.discovery.entries)):
            self.assertTrue(any(rows[gap] for gap in named), kind)
            for gap in named:
                self.assertLessEqual({(kind, key) for key in rows[gap]}, named[gap].keys())
        kinds = {kind for listed in named.values() for kind, _ in listed}
        self.assertLessEqual({"own rule", "prerequisite rule", "defining note", "example note", "source",
                              "note citing the same source", "question", "assessment", "classification",
                              "legal review", "configuration", "survey", "simulation", "discovery leads",
                              "text around tables", "whole note", "passage sharing its words"}, kinds)
        for gap, listed in named.items():
            for key, lead in b.discovery.entries[gap].items():
                self.assertIn(lead.anchor, "\n".join(listed["passage cited by a lead", key]))
        gap = next(gap for gap in named if b.plans[gap])
        plan = sorted(b.plans[gap])[0]
        b.plans[gap][plan] = b.plans[gap][plan]._replace(record="[[Dispatch-Evidence]]")
        self.assertIn(("run record", plan), parallel.inputs(audit, gap))

    def test_a_recorded_revision_that_cannot_be_rebuilt_is_inconclusive(self):
        digest = research.Audit(self.root, date.today()).blockers.reviews[self.gap][3]
        self.edit("Independent-Challenges", digest, "0" * 64)
        with self.assertRaisesRegex(ValueError, "No commit here records.*Inconclusive"):
            parallel.report_changes(self.root, self.gap)
        self.commit()
        with self.assertRaisesRegex(ValueError, "do not give the recorded revision.*\n?.*Inconclusive"):
            parallel.report_changes(self.root, self.gap)
        with self.assertRaisesRegex(ValueError, "no recorded challenge"):
            parallel.report_changes(self.root, "G999")
        shallow = self.root / "shallow"
        self.git("clone", "-q", "--depth", "1", f"file://{self.root}", str(shallow))
        with self.assertRaisesRegex(ValueError, "lacks the full history.*Inconclusive"):
            parallel.report_changes(shallow, self.gap)
