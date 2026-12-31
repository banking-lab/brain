"""Public probes for work on parallel branches. Every case uses a real temporary repository."""
from contextlib import redirect_stdout
from datetime import date, timedelta
from io import StringIO
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import parallel
import research
import shift_left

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

    def test_deleted_rows_and_ranges_stay_used(self):
        self.commit((TABLE, self.base + "| S040 | brief |\n"))
        self.commit((TABLE, self.base))
        self.assertEqual(parallel.next_ids(self.root, ["S"]), {"S": "S041"})
        (self.root / "Draft.md").write_text("Planned S048–52. Case S561–2 is above.", encoding="utf-8")
        self.assertEqual(parallel.next_ids(self.root, ["S"]), {"S": "S563"})
        (self.root / "Draft.md").write_text("Planned S048–52", encoding="utf-8")
        self.assertEqual(parallel.next_ids(self.root, ["S"]), {"S": "S053"})
        for text, free in (("S998–1002", "S1003"), ("S950–1040", "S1041"), ("S990–1100", "S991"), ("S048-52", "S053"),
                           ("S048—52", "S053"), ("S048 – 52", "S053"), ("S048 to 52", "S053"),
                           ("S048–2026", "S049"), ("S048-1", "S049"), ("S048 to\n52", "S049")):
            (self.root / "Draft.md").write_text(text, encoding="utf-8")
            self.assertEqual(parallel.next_ids(self.root, ["S"]), {"S": free}, text)
        # A stash belongs to no branch.
        (self.root / TABLE).write_text(self.base + "| S070 | stashed |\n", encoding="utf-8")
        self.git("stash", "-q")
        self.assertEqual(parallel.next_ids(self.root, ["S"]), {"S": "S071"})

    def test_same_id_in_another_table_or_an_amended_push(self):
        other = parallel.GOV + "/Knowledge-Gaps.md"
        self.commit((other, "| S007 | mine, in another table |\n"))
        clear, text = self.output(parallel.report_ids, ["S"])
        self.assertFalse(clear)
        self.assertIn("S007 in Knowledge-Gaps is used for other text in: remotes/origin/other", text)
        # An ID main already has may gain a row in another table on both branches.
        self.assertNotIn("S001", text)
        self.commit((other, "| S001 | mine |\n"))
        self.assertTrue(self.output(parallel.report_ids, ["S"])[0])
        self.commit((other, "| S007 | mine, in another table |\n"))
        # One record may have rows in two tables. Seeing one of them elsewhere is the same record.
        self.commit((TABLE, self.base + "| S007 | theirs |\n"))
        self.assertTrue(self.output(parallel.report_ids, ["S"])[0])
        self.git("checkout", "-qb", "mine")
        self.commit((other, "| S060 | first |\n"))
        self.git("update-ref", "refs/remotes/origin/mine", "HEAD")
        (self.root / other).write_text("| S060 | amended |\n", encoding="utf-8")
        self.git("commit", "-qa", "--amend", "-m", "amended")
        self.assertTrue(self.output(parallel.report_ids, ["S"])[0])

    def test_same_id_with_other_text_is_reported(self):
        clear, text = self.output(parallel.report_ids, ["S"])
        self.assertTrue(clear)
        self.assertIn("Checked 0 new rows in", text)
        # An edited row that main already has is not a new ID. The same row on both branches is no clash.
        path = self.root / TABLE
        path.write_text(self.base.replace("one", "edited") + "| S007 | mine |\n| S008 | same |\n", encoding="utf-8")
        clear, text = self.output(parallel.report_ids, ["S"])
        self.assertFalse(clear)
        self.assertIn("S007 in Source-Registry is used for other text in: remotes/origin/other", text)
        self.assertIn("Checked 2 new rows in governance tables here against other branches. 1 differ.", text)

    def test_an_earlier_push_of_this_branch_is_no_clash(self):
        self.commit((TABLE, self.base + "| S020 | first wording |\n"))
        self.git("update-ref", "refs/remotes/origin/mine", "HEAD")
        self.commit((TABLE, self.base + "| S020 | second wording |\n"))
        self.assertTrue(self.output(parallel.report_ids, ["S"])[0])
        self.git("update-ref", "-d", "refs/remotes/origin/main")
        with self.assertRaisesRegex(ValueError, "Clashes not checked. Run git fetch"):
            self.output(parallel.report_ids, ["S"])


class RenewalTests(TestCase):
    """A changed revision needs changed reasoning. The rows stand in for a real table."""
    challenge = "| G001 | R | 2026-01-01 | passed | {} | {} | {} |"
    attempt = "| {} | G001 | I001 | 2026-01-01 | limited | {} | b | E001 | later | {} |"

    def check(self, path, before, after):
        blank = dict.fromkeys(parallel.RENEWED, "")
        out = StringIO()
        with redirect_stdout(out):
            parallel.check_renewals({**blank, path: before}, {**blank, path: after})
        return out.getvalue()

    def test_a_copied_revision_is_refused(self):
        old = self.challenge.format("a", "objection", "response")
        opinion = "| V001 | G001 | R | 2026-01-01 | challenged | {} | x | y |"
        for path, before, after in (
                (parallel.CHALLENGES, old, self.challenge.format("b", "objection", "response")),
                (parallel.CHALLENGES, old, self.challenge.format("b", "objection", "response").replace("-01 |", "-02 |")),
                (parallel.CHALLENGES, old, self.challenge.format("b", "Objection.", "response ")),
                (parallel.ATTEMPTS, self.attempt.format("A001", "a", "a"), self.attempt.format("A001", "a", "b")),
                (parallel.GOV + "/Opinion-Challenges.md", opinion.format("a"), opinion.format("b"))):
            with self.subTest(after), self.assertRaisesRegex(ValueError, "same reasoning"):
                self.check(path, before, after)

    def test_a_real_renewal_passes(self):
        old = self.challenge.format("a", "objection", "response")
        for after in (old, self.challenge.format("b", "objection", "response to the new rule"),
                      self.challenge.format("b", "other", "response"), old + "\n" + old.replace("G001", "G002")):
            self.assertEqual(self.check(parallel.CHALLENGES, old, after), "")

    def test_a_repeated_attempt_is_named(self):
        old = self.attempt.format("A001", "same", "a")
        self.assertIn("A002", self.check(parallel.ATTEMPTS, old, old + "\n" + self.attempt.format("A002", "same", "b")))
        self.assertEqual(self.check(parallel.ATTEMPTS, old, old + "\n" + self.attempt.format("A002", "new", "b")), "")
        elsewhere = self.attempt.format("A002", "same", "b").replace("G001", "G002")
        self.assertEqual(self.check(parallel.ATTEMPTS, old, old + "\n" + elsewhere), "")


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
                                        ("- Task: First ", "- Task: First, ", "- Task: First. ", "first"),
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


class DecisionTests(TestCase):
    def test_each_decision_that_moves_a_revision_is_named(self):
        """The whole log was one input, so the list could not say which decision moved it."""
        audit = research.Audit(ROOT, date.today())
        old = parallel.inputs(audit, "G002")
        entry = "## Two runs\n\nThe owner permits X001 on build {}.\n\n"
        audit.log = "# Decisions\n\n" + entry.format("one") + "## Colour\n\nBlue.\n\n" + entry.format("two") + audit.log
        moved = lambda a, b: {key for key in a.keys() | b.keys() if a.get(key) != b.get(key)}
        named = ("decision about the question or an experiment", "Two runs")
        new = parallel.inputs(audit, "G002")
        self.assertEqual(moved(old, new), {named})
        # A second entry with the same heading must not hide a change in the first.
        audit.log = audit.log.replace("build one", "build three")
        self.assertEqual(moved(new, parallel.inputs(audit, "G002")), {named})


class ChoiceTests(Repository):
    """Two branches gave one number to different questions, and Git joined both without a conflict."""
    base = "# Choices\n\n| No. | Question |\n|---|---|\n| 7 | Pay at once? |\n| 9 to 11 | Answered |\n"

    def setUp(self):
        super().setUp()
        self.commit((parallel.CHOICES, self.base + "| 20 | Dropped? |\n"))
        self.commit((parallel.CHOICES, self.base))
        self.git("update-ref", "refs/remotes/origin/main", "main")
        self.git("checkout", "-qb", "mine")

    def test_the_next_number_counts_dropped_rows_ranges_and_other_branches(self):
        self.assertIn("choice next unused: 21", self.output(parallel.report_ids, ["choice"])[1])
        self.commit((parallel.CHOICES, self.base.replace("9 to 11", "9 to 30")))
        self.assertIn("choice next unused: 31", self.output(parallel.report_ids, ["choice"])[1])
        self.commit((parallel.CHOICES, self.base + "| **40** | Theirs? |\n"))
        self.git("update-ref", "refs/remotes/origin/other", "HEAD")
        self.git("reset", "-q", "--hard", "main")
        self.assertIn("choice next unused: 41", self.output(parallel.report_ids, ["choice"])[1])

    def test_a_number_that_another_branch_gives_to_another_question_is_named(self):
        self.commit((parallel.CHOICES, self.base + "| 21 | Theirs? |\n"))
        self.git("update-ref", "refs/remotes/origin/other", "HEAD")
        self.git("reset", "-q", "--hard", "main")
        self.assertTrue(self.output(parallel.report_ids, ["choice"])[0])
        self.commit((parallel.CHOICES, self.base + "| 21 | Mine? |\n"))
        clear, text = self.output(parallel.report_ids, ["choice"])
        self.assertFalse(clear)
        self.assertIn("21 in Owner-Choices is another question in: remotes/origin/other", text)
        for row in ("| 21 | Theirs? |", "| 22 | Mine? |"):
            self.commit((parallel.CHOICES, self.base + row + "\n"))
            self.assertTrue(self.output(parallel.report_ids, ["choice"])[0])
        # An edited old question and an earlier push of this branch are no second question.
        self.commit((parallel.CHOICES, self.base.replace("at once", "later") + "| 23 | First words |\n"))
        self.git("update-ref", "refs/remotes/origin/mine", "HEAD")
        self.commit((parallel.CHOICES, self.base.replace("at once", "later") + "| 23 | Better words |\n"))
        self.assertTrue(self.output(parallel.report_ids, ["choice"])[0])

    def test_a_new_question_takes_no_number_of_an_old_one(self):
        for row, good in (("| 20 | Another? |", False), ("| **20** | Another? |", False), ("| 20 | Dropped? |", True), ("| 10 | Another? |", False),
                          ("| 21 | Another? |", True), ("| 7 | Reworded? |", True), ("| 8 | Never used? |", True), ("\n## Already answered\n\n| 10 | One of the three |", True), ("\n## Asked and waiting\n\n| 20 | 1 May |", True)):
            with self.subTest(row):
                self.git("reset", "-q", "--hard", "main")
                text = self.base.replace("| 7 | Pay at once? |\n", "") if "| 7 |" in row else self.base
                self.commit((parallel.CHOICES, text + row + "\n"))
                if good:
                    parallel.check_retired(self.root, "main")
                else:
                    with self.assertRaisesRegex(ValueError, "to a new question"):
                        parallel.check_retired(self.root, "main")
                    with self.assertRaisesRegex(ValueError, "to a new question"), redirect_stdout(StringIO()):
                        shift_left.check_diff("main", root=self.root)

    def test_the_vault_check_refuses_a_number_that_stands_twice(self):
        self.commit(("scripts/check_vault.py", (ROOT / "scripts/check_vault.py").read_text(encoding="utf-8")),
                    *((name + ".md", "Text") for name in ("README", "AGENTS", "START")), ("CLAUDE.md", "@AGENTS.md"),
                    ("GEMINI.md", "@AGENTS.md"), (".github/copilot-instructions.md", "[x](../AGENTS.md)"))
        run = lambda: subprocess.run([sys.executable, "-B", str(self.root / "scripts/check_vault.py")], capture_output=True, text=True)
        self.assertEqual(run().returncode, 0, run().stderr)
        for row in ("| 7 | Another? |", "|7| Another? |", "| **7** | Another? |", "\n| No. | Question |\n|---|---|\n| 7 | In a second table? |"):
            with self.subTest(row):
                self.commit((parallel.CHOICES, self.base + row + "\n"))
                self.assertIn("question 7 stands in lines 5 and", run().stderr)
        self.commit((parallel.CHOICES, self.base + "- A1. One?\n- A1. Two?\n"))
        self.assertIn("question A1 stands", run().stderr)
        self.commit((parallel.CHOICES, self.base + "| B | One? |\n| B | Two? |\n"))
        self.assertIn("question B stands", run().stderr)
        asked = "\n## Asked and waiting\n\n| No. or subject | Asked on |\n|---|---|\n| 7 | 1 May |\n\n## Next\n\n"
        self.commit((parallel.CHOICES, self.base + asked))
        self.assertEqual(run().returncode, 0, run().stderr)
        self.assertEqual(parallel.choice_rows(self.base + asked)[7].strip(), "Pay at once? |")
        self.commit((parallel.CHOICES, self.base + asked + "| 7 | Another? |\n"))
        self.assertIn("question 7 stands", run().stderr)
        self.commit((parallel.CHOICES, self.base + "| 9 | Open? |\n| Keys | 7 |\n\n7 days are enough. A1 too.\n"))
        self.assertEqual(run().returncode, 0, run().stderr)


class ChangeTests(Repository):
    gap = "G014"
    ready = None

    def setUp(self):
        super().setUp()
        cls = type(self)
        if cls.ready:
            shutil.copytree(cls.ready.name, self.root, dirs_exist_ok=True)
            return
        for folder in [*research.AREAS, "07-Decisions", "09-Research-Governance", ".agents"]:
            shutil.copytree(ROOT / folder, self.root / folder, dirs_exist_ok=True)
        audit = research.Audit(self.root, date.today())
        self.assertEqual(audit.errors, [])
        attempts = self.root / parallel.ATTEMPTS
        text = attempts.read_text(encoding="utf-8")
        # Recorded dates would age, and these tests would start to fail 90 days after the last renewal.
        for row in audit.blockers.attempts[self.gap].values():
            old = next(line for line in text.splitlines() if line.startswith("| A") and row[0] in line
                       and row[2] in line and row[-1] in line)
            text = text.replace(old, old.replace(f"| {row[0]} |", f"| {date.today()} |", 1).replace(
                row[-1], audit.blockers.work_revision(self.gap)))
        attempts.write_text(text, encoding="utf-8")
        # Any passed challenge of this gap by someone else will do, whatever the vault records today.
        lead = next(k for k, d in audit.blockers.discovery.entries[self.gap].items()
                    if d.stage == "reframe" and d.state == "assessed")
        self.renew(reviewer="Fixture reader", checked=date.today().isoformat(), result="passed", objection=lead)
        self.commit()
        cls.ready = TemporaryDirectory()
        cls.addClassCleanup(cls.ready.cleanup)
        shutil.copytree(self.root, cls.ready.name, dirs_exist_ok=True)

    def edit(self, name, old, new):
        path = next(self.root.rglob(name + ".md"))
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def renew(self, **cells):
        """Write the current revision, and other cells, into the challenge row."""
        path = self.root / parallel.CHALLENGES
        text = path.read_text(encoding="utf-8")
        row = next(line for line in text.splitlines() if line.startswith(f"| {self.gap} "))
        parts = [c.strip() for c in row.strip("|").split("|")]
        for name, value in cells.items():
            parts[("gap", "reviewer", "checked", "result", "revision", "objection").index(name)] = value
        parts[4] = research.Audit(self.root, date.today()).blockers.revision(self.gap)
        path.write_text(text.replace(row, "| " + " | ".join(parts) + " |"), encoding="utf-8")

    def test_a_current_revision_does_not_hide_other_objections(self):
        author = research.Audit(self.root, date.today()).blockers.register[self.gap][-1]
        for cells, reason in (({"result": "objected"}, "result objected: independent challenge outstanding"),
                              ({"checked": "2026-01-01"}, "challenge predates resolution attempt"),
                              ({"objection": "No reframe named"}, "must test a recorded reframe"),
                              ({"reviewer": author}, "author cannot independently challenge"),
                              ({"reviewer": author + " (agent)."}, "author cannot independently challenge")):
            with self.subTest(reason):
                self.renew(**cells)
                clear, text = self.output(parallel.report_changes, self.gap)
                self.assertFalse(clear)
                self.assertIn(reason, text)
                self.assertNotIn("Nothing the challenge depends on", text)
                self.git("checkout", "-q", ".")

    def test_attempts_left_behind_by_a_renewed_challenge_are_explained(self):
        first = next(iter(research.Audit(self.root, date.today()).blockers.attempts[self.gap]))
        self.edit("Customer-Accounts", "\n\n", "\n\nA new sentence.\n\n")
        self.renew()
        clear, text = self.output(parallel.report_changes, self.gap)
        self.assertFalse(clear)
        self.assertIn("result passed: current\nStale attempts: " + first, text)
        self.assertRegex(text, r"changed since attempts .*\ndefining note: Customer-Accounts")
        # Once the challenge is stale too, each has its own list.
        self.commit()
        self.edit("Dispatch-Evidence", "\n\n", "\n\nSCT-18 may restore a hold.\n\n")
        text = self.output(parallel.report_changes, self.gap)[1]
        self.assertRegex(text, r"changed since its challenge .*\npassage sharing its words: Dispatch-Evidence")
        self.assertRegex(text, r"changed since attempts .*\ndefining note: Customer-Accounts")

    def test_one_commit_with_two_states_is_not_merged_into_one_list(self):
        """Attempts and a challenge recorded in one commit, with an edit between them."""
        digest = research.Audit(self.root, date.today()).blockers.work_revision(self.gap)
        self.edit("Customer-Accounts", "\n\n", "\n\nA new sentence.\n\n")
        path = self.root / parallel.ATTEMPTS
        middle = research.Audit(self.root, date.today()).blockers.work_revision(self.gap)
        path.write_text(path.read_text(encoding="utf-8").replace(digest, middle), encoding="utf-8")
        self.edit("Dispatch-Evidence", "\n\n", "\n\nSCT-18 may restore a hold.\n\n")
        self.renew()
        self.commit()
        self.edit("Customer-Accounts", "\n\n", "\n\nAnother sentence.\n\n")
        with self.assertRaisesRegex(ValueError, "do not give the revision recorded for attempts"):
            self.output(parallel.report_changes, self.gap)

    def test_age_and_other_work_are_visible(self):
        later = date.today() + timedelta(days=95)
        with patch.object(parallel, "date") as day:
            day.today.return_value = later
            text = self.output(parallel.report_changes, self.gap)[1]
        self.assertIn("At least 90 days old: ", text)
        with patch.object(parallel, "date") as day:
            day.today.return_value = date.today() + timedelta(days=80)
            clear, text = self.output(parallel.report_changes, self.gap)
        self.assertTrue(clear)
        self.assertIn("Other work remains", text)

    def test_each_kind_of_change_is_named(self):
        current, text = self.output(parallel.report_changes, self.gap)
        self.assertTrue(current, text)
        self.assertIn("result passed: current", text)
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
                    self.assertIn("Not usable for a conclusion", text)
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
            self.output(parallel.report_changes, self.gap)
        self.commit()
        with self.assertRaisesRegex(ValueError, "do not give the revision recorded for its challenge.*Inconclusive"):
            self.output(parallel.report_changes, self.gap)
        with self.assertRaisesRegex(ValueError, "no recorded challenge"):
            parallel.report_changes(self.root, "G999")
        shallow = self.root / "shallow"
        self.git("clone", "-q", "--depth", "1", f"file://{self.root}", str(shallow))
        with self.assertRaisesRegex(ValueError, "lacks the full history.*Inconclusive"):
            parallel.report_changes(shallow, self.gap)


class UpdateTests(Repository):
    note, other = "05-Specifications/One.md", "05-Specifications/Two.md"

    def setUp(self):
        super().setUp()
        self.commit((self.note, "a\n"), (self.other, "b\n"), (parallel.FINDINGS, "# Log\n"),
                    (".gitattributes", parallel.FINDINGS + " merge=union\n"))
        self.git("checkout", "-qb", "task")
        self.commit((self.note, "a\nACC-01 uses S001 and [[Two]].\n"), (parallel.FINDINGS, "# Log\nmine\n"))
        self.git("tag", "reviewed")

    def main(self, *changes):
        self.git("checkout", "-q", "main")
        self.commit(*changes)
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.git("checkout", "-q", "task")

    def update(self, *args):
        self.git("merge", "-q", "--no-edit", *args, "main")

    def test_automatic_update_names_where_the_sides_meet(self):
        self.main(("Else.md", "S999"), (parallel.FINDINGS, "# Log\ntheirs ACC-01\n"))
        self.update()
        clear, text = self.output(parallel.report_update, "reviewed")
        self.assertTrue(clear)
        for label in ("Same files", "Same IDs", "Linked notes"):
            self.assertIn(label + ": none", text)
        # A second update still counts everything since the review.
        self.main((self.other, "b\nS001 changed. See [x](https://x.org/ACC-01).\n"))
        self.update()
        clear, text = self.output(parallel.report_update, "reviewed")
        self.assertTrue(clear)
        self.assertIn("Same IDs: S001\n", text)
        self.assertIn("Linked notes: Two\n", text)
        self.main((self.note, "first\na\n"))
        self.update()
        self.assertIn("Same files: " + self.note, self.output(parallel.report_update, "reviewed")[1])

    def test_ranges_name_every_rule_in_them(self):
        for text in ("MSG-01 to MSG-09", "MSG-01 through MSG-09", "MSG-01–09", "MSG-01-MSG-09", "MSG-01 … MSG-09", "MSG-01\nto 09",
                     "**MSG-01** to `MSG-09`", "_MSG-04_ ends", "__MSG-04__", "MSG-01 to _MSG-09_"):
            self.assertIn("MSG-04", parallel.named_ids(text), text)
        self.assertEqual(parallel.named_ids("A424–26"), {"A424", "A425", "A426"})
        self.assertEqual(parallel.named_ids("L133-8 and R211-22, A424-26"), {"L133", "R211", "A424", "A425", "A426"})
        self.assertEqual(parallel.named_ids("MSG-01 and MSG-09"), {"MSG-01", "MSG-09"})
        self.assertEqual(parallel.named_ids("A100–2026 and MSG-09 to MSG-01"), {"A100", "MSG-09", "MSG-01"})
        self.main((self.other, "b\nMSG-01 to MSG-09 changed.\n"))
        self.commit(("Mine.md", "MSG-04 waits.\n"))
        self.git("tag", "-f", "reviewed")
        self.update()
        found = self.output(parallel.report_update, "reviewed")[1]
        self.assertIn("Same IDs: MSG-04\n", found)
        self.assertEqual(found.count("MSG-04"), 1)
        # Bytes that are not text do not stop the check.
        self.git("checkout", "-q", "main")
        (self.root / "Odd.md").write_bytes(b"MSG-04 \xff\n")
        self.main()
        self.update()
        self.assertIn("Same IDs: MSG-04\n", self.output(parallel.report_update, "reviewed")[1])

    def test_rules_on_unchanged_lines_are_named(self):
        """Either side may name the rule only on a line that it did not touch."""
        self.git("checkout", "-q", "main")
        self.commit((self.note, "Uses MSG-04.\n\nOld end.\n"),
                    (self.other, "# Rule MSG-04\n\nThe bank waits\nfive days.\n\n| SCT-01 | x |\n| SCT-02 | y |\n"))
        self.git("checkout", "-q", "-B", "task")
        self.commit((self.note, "Uses MSG-04.\n\nNew end.\n"))
        self.git("tag", "-f", "reviewed")
        text = (self.root / self.other).read_text()
        self.main((self.other, text.replace("five", "six")))
        self.update()
        label = "Changed by main and named in a file changed here: One.md: MSG-04\n"
        self.assertIn(label, self.output(parallel.report_update, "reviewed")[1])
        # The same meeting with the two sides exchanged.
        self.git("checkout", "-q", "-B", "task", "main")
        self.commit((self.other, text.replace("five", "seven")))
        self.git("tag", "-f", "reviewed")
        self.main((self.note, "Uses MSG-04.\n\nOther end.\n"))
        self.update()
        found = self.output(parallel.report_update, "reviewed")[1]
        self.assertIn("Changed here and named in a file changed by main: One.md: MSG-04\n", found)
        # A changed table row is about its own rule, not its neighbours.
        self.git("checkout", "-q", "-B", "task", "main")
        self.commit((self.other, (self.root / self.other).read_text().replace("| y |", "| z |")))
        self.git("tag", "-f", "reviewed")
        self.main((self.note, "Uses MSG-04 and SCT-01 and SCT-02.\n"))
        self.update()
        self.assertIn("Same IDs: SCT-02\n", self.output(parallel.report_update, "reviewed")[1])

    def test_the_list_says_what_it_leaves_out(self):
        self.main(("Else.md", "x"))
        self.update()
        text = self.output(parallel.report_update, "reviewed")[1]
        self.assertIn("Not compared: names in code, links on unchanged lines and the findings log.", text)
        self.assertNotIn("Both sides added", text)
        self.main((parallel.FINDINGS, "# Log\ntheirs\n"))
        self.update()
        self.assertIn("Both sides added to Harness-Findings.md", self.output(parallel.report_update, "reviewed")[1])

    def test_manual_content_needs_a_review(self):
        self.main(("Else.md", "x"))
        self.git("merge", "-q", "--no-commit", "main")
        self.commit((self.other, "slipped in\n"))
        clear, text = self.output(parallel.report_update, "reviewed")
        self.assertFalse(clear)
        self.assertIn("resolved by hand", text)
        self.git("reset", "-q", "--hard", "reviewed")
        self.update()
        self.commit((self.other, "later edit\n"))
        self.main(("More.md", "x"))
        self.update()
        self.assertFalse(self.output(parallel.report_update, "reviewed")[0])

    def test_committed_conflict_and_links_in_both_directions(self):
        self.main((self.note, "other\n"))
        self.git("merge", "-q", "--no-edit", "main", fails=True)
        self.git("add", "-A")
        self.git("commit", "-qm", "conflict markers")
        self.assertIn("resolved by hand", self.output(parallel.report_update, "reviewed")[1])
        self.git("reset", "-q", "--hard", "reviewed")
        self.git("config", "color.ui", "always")
        self.git("checkout", "-q", "main")
        self.git("reset", "-q", "--hard", "HEAD^")
        self.main(("README.md", "Read [the note](05-Specifications/One.md#part) and ACC-01.\n"))
        self.update()
        text = self.output(parallel.report_update, "reviewed")[1]
        self.assertIn("Linked notes: One\n", text)
        self.assertIn("Same IDs: ACC-01\n", text)

    def test_another_branch_is_not_main(self):
        self.git("update-ref", "refs/remotes/origin/main", "main")
        self.git("checkout", "-qb", "side", "main")
        self.commit(("Else.md", "x"))
        self.git("checkout", "-q", "task")
        self.git("merge", "-q", "--no-edit", "side")
        self.assertIn("not a merge of main", self.output(parallel.report_update, "reviewed")[1])

    def test_wrong_starting_point(self):
        self.main(("Else.md", "x"))
        self.assertTrue(self.output(parallel.report_update, "reviewed")[0])
        for start, message in (("main", "does not build on"), ("missing", "")):
            with self.assertRaisesRegex(ValueError, message):
                parallel.report_update(self.root, start)
        (self.root / self.note).write_text("edited")
        with self.assertRaisesRegex(ValueError, "Uncommitted"):
            parallel.report_update(self.root, "reviewed")
