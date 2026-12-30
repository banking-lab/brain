"""Public probes for reviews that are written down before the reviewed text is committed. Every case uses a real temporary repository."""
from contextlib import redirect_stdout
from io import StringIO
from unittest import TestCase
from unittest.mock import patch

import approvals
import reviewed
import shift_left
import test_parallel
import test_research

NOTE = "05-Specifications/Example.md"
FIRST = "| ZZ-01 | Input | Outcome |\n| ZZ-02 | Other | Effect |"
RECORD = "\n- Task: Probe reviews Counterexample: Record one early Disposition: Isolated draft error Evidence: PR 1 Resume: None\n"


class ReviewedTests(TestCase):
    git, commit = test_parallel.Repository.git, test_parallel.Repository.commit

    def setUp(self):
        sample = test_research.HarnessTests()
        sample.setUp()
        self.addCleanup(sample.doCleanups)
        self.root, self.write, self.audit = sample.root, sample.write, sample.audit
        sample.opinion_fixture()
        for path in reviewed.TABLES:
            self.write(path, "# Empty")
        self.git("init", "-q", "-b", "main")
        self.commit()
        self.git("checkout", "-qb", "task")

    def change(self, word):
        self.write(NOTE, FIRST.replace("Outcome", word))

    def record(self, kind):
        """Write the result for the files as they are now, committed or not."""
        audit = self.audit()
        if kind in reviewed.FIND:
            digest = reviewed.FIND[kind](audit, "G001")
            path, row = {"challenge": (reviewed.parallel.CHALLENGES, "| G001 | R | 2026-01-01 | passed | {} | a | b |"),
                         "opinion challenge": (reviewed.OPINIONS, "| V001 | G001 | R | 2026-01-01 | challenged | {} | a | b |")}[kind]
            self.write(path, row.format(digest))
        else:
            word = {v: k for k, v in approvals.KINDS.items()}[kind]
            self.write(approvals.LOG, f"# Decisions\n\n- {word} ZZ-02 {audit.attested('ZZ-02')}\n")

    def refused(self, kind="", staged=False, base="main"):
        if staged:
            self.git("add", "-A")
        with self.assertRaisesRegex(ValueError, f"No compared commit gives the revision.*{kind} of"):
            reviewed.check(self.root, base, staged)

    def accepted(self, staged=False, base="main"):
        if staged:
            self.git("add", "-A")
        with redirect_stdout(StringIO()) as out:
            reviewed.check(self.root, base, staged)
        self.assertEqual(out.getvalue(), "")

    def test_text_and_result_cannot_arrive_together(self):
        for kind in (*reviewed.FIND, *approvals.KINDS.values()):
            with self.subTest(kind):
                self.change("Changed")
                self.record(kind)
                self.refused(kind, staged=True)
                self.git("reset", "-q", "--hard", "main")
                self.change("Changed")
                self.commit()
                self.record(kind)
                self.accepted(staged=True)
                self.git("reset", "-q", "--hard", "main")

    def test_a_later_commit_does_not_cure_it(self):
        self.change("Changed")
        self.record("challenge")
        self.commit()
        self.refused("challenge")
        self.commit(("Other.md", "x"))
        self.refused("challenge")

    def test_a_result_for_another_text_is_refused(self):
        self.change("Changed")
        self.commit()
        self.change("Changed again")
        self.record("challenge")
        self.change("Changed")
        self.refused("challenge", staged=True)

    def test_a_result_taken_back_can_be_recorded_later(self):
        self.change("Changed")
        self.record("challenge")
        self.commit()
        row = (self.root / reviewed.parallel.CHALLENGES).read_text(encoding="utf-8")
        self.commit((reviewed.parallel.CHALLENGES, "# Empty"))
        self.accepted()
        self.commit((reviewed.parallel.CHALLENGES, row))
        self.accepted()

    def test_the_first_commit_of_a_branch_may_be_the_record(self):
        self.record("challenge")
        self.accepted(staged=True)

    def test_a_record_that_main_has_closed_since_is_not_new(self):
        self.git("checkout", "-q", "main")
        self.record("challenge")
        self.commit()
        self.change("Moved")
        self.commit()
        self.git("branch", "-qf", "task", "main")
        self.commit((reviewed.parallel.CHALLENGES, "# Empty"))
        self.git("checkout", "-q", "task")
        self.commit(("Other.md", "x"))
        with patch.object(approvals, "load", side_effect=AssertionError):
            self.accepted()

    def test_main_may_move_after_the_review(self):
        self.record("challenge")
        self.commit()
        self.git("checkout", "-q", "main")
        self.change("Moved")
        self.record("opinion challenge")  # Another branch's record, which main already holds.
        self.commit()
        self.git("checkout", "-q", "task")
        self.git("merge", "-q", "--no-commit", "--no-ff", "main")
        self.accepted(staged=True)
        self.git("commit", "-qm", "merge")
        self.accepted()

    def test_a_merge_of_another_branch_brings_its_commits(self):
        self.git("checkout", "-qb", "other")
        self.change("Changed")
        self.commit()
        self.record("challenge")
        self.commit()
        self.git("checkout", "-q", "task")
        self.commit(("Other.md", "x"))
        self.git("merge", "-q", "--no-commit", "--no-ff", "other")
        self.accepted(staged=True)

    def test_an_unreadable_commit_is_inconclusive(self):
        self.change("Changed")
        self.record("challenge")
        self.commit()
        with patch.object(approvals, "load", side_effect=KeyError("x")), redirect_stdout(StringIO()) as out:
            reviewed.check(self.root, "main", False)
        self.assertIn("KeyError", out.getvalue())
        # A file that a later check asks for may be missing in every commit.
        self.git("reset", "-q", "--hard", "main")
        self.git("rm", "-q", ".agents/skills/research-domain/SKILL.md")
        self.change("Changed")
        self.commit()
        self.record("challenge")
        self.accepted(staged=True)

    def test_a_commit_with_errors_cannot_refute_a_record(self):
        """The revision of a rule set can come out differently when a check behind it could not run."""
        self.git("rm", "-q", ".agents/skills/research-domain/SKILL.md")
        self.change("Changed")
        self.commit()
        self.record("independent review")
        text = (self.root / approvals.LOG).read_text(encoding="utf-8")
        self.commit((approvals.LOG, text[:-5] + ("aaaa" if text[-5:-1] != "aaaa" else "bbbb") + "\n"))
        with redirect_stdout(StringIO()) as out:
            reviewed.check(self.root, "main", False)
        self.assertIn("missing skill research-domain", out.getvalue())
        # A challenge does not rest on those checks, so an error elsewhere is no excuse for it.
        self.commit((approvals.LOG, "# Decisions"))
        self.change("Changed again")
        self.record("challenge")
        self.commit()
        self.refused("challenge")
        self.write(approvals.LOG, text[:-5] + ("aaaa" if text[-5:-1] != "aaaa" else "bbbb") + "\n")
        self.commit()
        self.refused("challenge")

    def test_an_honest_challenge_excuses_no_early_review(self):
        skill = ".agents/skills/research-domain/SKILL.md"
        text = (self.root / skill).read_text(encoding="utf-8")
        self.git("rm", "-q", skill)
        self.change("Changed")
        self.record("independent review")
        self.commit()
        self.record("challenge")
        self.commit()
        self.write(skill, text)
        self.commit()
        self.refused("independent review")

    def test_one_unreadable_commit_keeps_a_challenge_open(self):
        self.git("rm", "-q", ".agents/skills/research-domain/SKILL.md")
        self.commit()
        self.write("Unread.md", "# Unread")
        self.commit()
        self.change("Changed")
        self.record("challenge")
        self.record("independent review")
        self.commit()
        load, calls = approvals.load, []

        def first_fails(*args, **more):
            calls.append(args)
            if len(calls) == 1:
                raise KeyError("x")
            return load(*args, **more)

        with patch.object(approvals, "load", side_effect=first_fails), redirect_stdout(StringIO()) as out:
            reviewed.check(self.root, "main", False)
        self.assertIn("KeyError", out.getvalue())
        self.assertIn("missing skill", out.getvalue())

    def test_a_long_branch_is_inconclusive(self):
        self.change("Changed")
        self.record("challenge")
        self.commit()
        for limit in (0, 1):
            with patch.object(reviewed, "LIMIT", limit), redirect_stdout(StringIO()) as out, \
                    patch.object(approvals, "load", wraps=approvals.load) as load:
                reviewed.check(self.root, "main", False)
            self.assertIn(f"{2 - limit} older ones", out.getvalue())
            self.assertLessEqual(load.call_count, limit)
        self.commit(("Other.md", "x"))
        with patch.object(reviewed, "LIMIT", 3):
            self.refused("challenge")

    def test_the_kind_the_gap_and_the_line_ends_count(self):
        """Compare with revisions that come from the audit and not from the code under test."""
        self.change("Changed")
        self.commit()
        blockers = self.audit().blockers
        framing, opinion = blockers.revision("G001"), blockers.interpretation.revision("G001")
        self.assertNotEqual(framing, opinion)
        row = "| V001 | {} | R | 2026-01-01 | challenged | {} | a | b |"
        self.write(reviewed.OPINIONS, row.format("G001", opinion))
        self.accepted(staged=True)
        for gap, digest in (("G001", framing), ("G002", opinion)):
            with self.subTest(gap):
                self.write(reviewed.OPINIONS, row.format(gap, digest))
                self.refused("opinion challenge", staged=True)
        self.write(reviewed.OPINIONS, "# Empty")
        (self.root / approvals.LOG).write_bytes(b"# Decisions\r\n\r\n- Owner approved ZZ-02 " + b"a" * 64 + b"\r\n")
        self.git("config", "core.autocrlf", "false")
        self.refused("owner approval", staged=True)

    def test_a_new_gap_or_rule_needs_an_earlier_commit_too(self):
        audit = self.audit()
        for path, line in ((reviewed.parallel.CHALLENGES, "| G009 | R | 2026-01-01 | passed | {} | a | b |"),
                           (approvals.LOG, "- Independent review passed ZZ-09 {}")):
            with self.subTest(path):
                self.write(path, line.format(audit.attested("ZZ-02")))
                self.refused("", staged=True)
                self.git("reset", "-q", "--hard", "main")

    def test_only_the_missing_record_is_named(self):
        self.change("Changed")
        self.commit()
        self.record("challenge")
        self.record("independent review")
        text = (self.root / approvals.LOG).read_text(encoding="utf-8")
        self.write(approvals.LOG, text[:-5] + ("aaaa" if text[-5:-1] != "aaaa" else "bbbb") + "\n")
        self.git("add", "-A")
        with self.assertRaises(ValueError) as caught:
            reviewed.check(self.root, "main", True)
        self.assertIn("independent review of ZZ-02", str(caught.exception))
        self.assertNotIn("challenge of", str(caught.exception))

    def test_the_delivery_check_asks(self):
        self.change("Changed")
        self.record("challenge")
        self.write(shift_left.FINDINGS, RECORD)
        self.git("add", "-A")
        for staged in (True, False):
            with self.subTest(staged), redirect_stdout(StringIO()), self.assertRaisesRegex(ValueError, "No compared commit"):
                shift_left.check_diff("main", staged, self.root)
            self.git("commit", "-qm", "both", "--allow-empty")
