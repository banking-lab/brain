"""Public tests for questions to the owner. Every note is made up."""
from contextlib import redirect_stdout
from io import StringIO

import approvals
import asking
import parallel
import shift_left
import test_approvals
import test_careful

ROW = "| {} | {} | Approve it? | Yes allows design. No keeps the draft |\n"
READER = "| {} | {} | 1234567 | {} | The rule and its cases | {} | {} |\n"
LIST = ("# Choices\n\n## Already answered\n\n| 2 | Cards? | No |\n\n- A1. Refund first? Yes.\n\n## Asked and waiting\n\n"
        "| No. or subject | Asked on | What waits for it |\n|---|---|---|\n{}\n## Open\n\n"
        "| 7 | Pay at once? | “Pay at once” | Wait | [[Example]] and [[Owner-Rules]] |\n| 8 | Wait? | No | Yes | - |\n")
RULES = "09-Research-Governance/Owner-Rules.md"
CAREFUL = "09-Research-Governance/Careful-Results.md"


def only_fixture(names, cls):
    """Take the fixture of another test class and leave its tests there."""
    names.update({name: None for name in dir(cls) if name.startswith("test_")})


def written(audit, read, covers, *readers, key="OQ001"):
    """Return a question with its readers. No revision means the present one."""
    row = ROW.format(key, covers)
    question = asking.tables(row)[0][key]
    now = asking.revision(question, asking.covered(question, audit, read)[0])
    return row + "".join(READER.format(key, name, rev or now, result, risks) for name, rev, result, risks in readers)


GOOD = ("Peer", None, "passed", "A court may decide otherwise")


class QuestionTests(test_careful.CarefulTests):
    only_fixture(locals(), test_careful.CarefulTests)

    def setUp(self):
        super().setUp()
        self.write(asking.CHOICES, LIST.format(""))
        self.write(RULES, "Careful means slow.")

    def read(self, path):
        return (self.root / path).read_text(encoding="utf-8") if (self.root / path).is_file() else ""

    def report(self, key="OQ001"):
        with redirect_stdout(StringIO()) as out:
            ready = asking.report(key, self.root, self.audit())
        return ready, out.getvalue()

    def ask(self, covers, *readers):
        self.write(asking.NOTE, "# Questions\n\n" + written(self.audit(), self.read, covers, *readers))
        return self.report()

    def test_a_question_is_printed_only_when_every_reader_passed_this_text(self):
        for covers in ("ZZ-01", "ZZ-01, ZZ-02", "choice 7", "choice A1", "[[Example]]", "[[Owner-Rules]]", "ZZ-02, choice 7"):
            with self.subTest(covers):
                ready, text = self.ask(covers, GOOD, ("Second", None, "passed", "The bank bears the loss"),
                                       ("Third", None, "passed", "None found."))
                self.assertTrue(ready, text)
                shown = text.split("----------")[1]
                self.assertIn("- A court may decide otherwise\n- The bank bears the loss\n", shown)
                self.assertIn("This is about: " + covers, shown)
                for word in ("None found", "Peer", "1234567"):
                    self.assertNotIn(word, shown)
        for other, reason in ((("Second", "-", "pending", "-"), "Second has not answered yet"),
                              (("Second", "a" * 64, "passed", "none found"), "Second read another text"),
                              (("Second", None, "objected", "none found"), "Second did not pass it"),
                              (("Second", None, "passed", "-"), "Second names no risk"),
                              (("Second", None, "mostly passed", "none found"), "Second did not pass it"),
                              (("-", None, "passed", "none found"), "needs a name"),
                              (("Peer", None, "pending", "-"), "Peer has more than one row")):
            with self.subTest(reason):
                ready, text = self.ask("ZZ-01", GOOD, other)
                self.assertFalse(ready)
                self.assertIn(reason, text)
                self.assertNotIn("Approve it?", text)
        for covers in ("ZZ-99", "choice 9", "choice 2", "[[Nothing]]", "ZZ-01 ZZ-02", "-"):
            with self.subTest(covers):
                self.assertIn("can be found", self.ask(covers, GOOD)[1])
        self.assertIn("no reader is named", self.ask("ZZ-01")[1])

    def test_no_row_vanishes_without_a_message(self):
        pending = READER.format("OQ001", "Second", "-", "pending", "-")
        self.assertTrue(self.ask("ZZ-01", GOOD)[0])
        good = self.read(asking.NOTE)
        for row, reason in [(row, "a row starts with |") for row in (
                pending.replace("OQ001", ""), pending.replace("OQ001", "**OQ001**"), " " + pending, pending[2:],
                pending.replace("OQ001", "OQ1"), pending.rstrip("| \n") + "\n")] + [
                (pending.replace("| pending", "pending"), "a question has 4 cells"), (ROW.format("OQ001", "ZZ-01"), "stands twice"),
                (ROW.format("OQ002", "[[Example|text]]"), "a question has 4 cells"), (READER.format("OQ003", *"abcd"), "no question")]:
            with self.subTest(row):
                self.write(asking.NOTE, good + row)
                ready, text = self.report()
                self.assertFalse(ready)
                self.assertIn(reason, text)
        for text in ("<!--\n" + good + "\n-->", good + "\n```\n" + pending + "```\n", good + "\n%%\n" + pending + "%%\n"):
            with self.subTest(text[:9]):
                self.write(asking.NOTE, text)
                self.assertIn("would count unseen", self.report()[1])
        self.write(asking.NOTE, good + "\n| Question | Reader |\n|---|---|\n\nPlain words.\n")
        self.assertTrue(self.report()[0])
        self.write(asking.NOTE, good.replace("| 1234567 |", "| soon |"))
        self.assertIn("needs a name, a commit", self.report()[1])
        self.assertIn("OQ009 has no row", self.report("OQ009")[1])

    def test_any_change_of_the_text_or_the_words_reopens_the_question(self):
        self.assertTrue(self.ask("ZZ-01, choice 7", GOOD)[0])
        for path, old, new in (("05-Specifications/Example.md", "| ZZ-01 | Input", "| ZZ-01 | Another input"),
                               (asking.CHOICES, "| Wait |", "| Wait a day |"), (RULES, "slow", "safe"),
                               (asking.NOTE, "Approve it?", "Fine?"), (asking.NOTE, "No keeps the draft", "No is bad")):
            with self.subTest(new):
                before = self.read(path)
                self.assertIn(old, before)
                self.write(path, before.replace(old, new))
                self.assertIn("read another text", self.report()[1])
                self.write(path, before)
        self.write(asking.CHOICES, self.read(asking.CHOICES).replace("| Yes |", "| Never |"))
        self.assertTrue(self.report()[0])


class AnswerTests(test_approvals.ApprovalTests):
    only_fixture(locals(), test_approvals.ApprovalTests)

    def question(self, *readers, covers="ZZ-02", key="OQ001"):
        read = lambda path: (self.root / path).read_text(encoding="utf-8") if (self.root / path).is_file() else ""
        text = written(approvals.load(self.root, "HEAD"), read, covers, *(readers or [GOOD]), key=key)
        return text.replace("1234567", parallel.git(self.root, "rev-list", "--max-parents=0", "HEAD").split()[0])

    def start(self):
        """Main has the note, and the task has a new text of the rule."""
        self.git("checkout", "-q", "main")
        self.commit((asking.NOTE, "# Questions\n"), (asking.CHOICES, LIST.format("")), (RULES, "Careful means slow."))
        self.git("checkout", "-q", "-B", "task")
        self.edit(test_approvals.NOTE, "Other", "Changed")
        self.git("tag", "-f", "start")
        return approvals.load(self.root, "HEAD").attested("ZZ-02")

    def back(self, name="start"):
        self.git("reset", "-q", "--hard", name)

    def passes(self, staged=False):
        asking.check(self.root, "main", staged)

    def refused(self, reason="No earlier commit holds a finished question", staged=False):
        with self.assertRaisesRegex(ValueError, reason):
            asking.check(self.root, "main", staged)

    def test_an_approval_needs_a_finished_question_in_an_earlier_commit(self):
        new = self.start()
        self.passes()
        self.approve(new)
        self.refused("approval of ZZ-02")
        self.back()
        self.commit((asking.NOTE, self.question(("Peer", "-", "pending", "-"))))
        self.approve(new)
        self.refused()
        self.back()
        # The finished question arrives together with the answer.
        self.commit((asking.NOTE, self.question()), (approvals.LOG, f"# Decisions\n\n- Owner approved ZZ-02 {new}\n"))
        self.refused()
        self.back()
        # A question about a rule that needs this one is another question.
        self.commit((asking.NOTE, self.question(covers="ZZ-01")))
        self.approve(new)
        self.refused()
        self.back()
        self.commit((asking.NOTE, self.question()))
        self.git("tag", "ready")
        self.approve(new)
        self.passes()
        self.approve("b" * 64)
        self.refused("bbbbbbbb")
        self.back("ready")
        self.write(approvals.LOG, f"# Decisions\n\n- Owner approved ZZ-02 {new}\n")
        self.git("add", "-A")
        self.passes(staged=True)
        self.write(asking.NOTE, self.question(("Peer", None, "objected", "none found")))
        self.git("add", "-A")
        self.refused(staged=True)

    def test_a_later_objection_or_risk_stops_the_answer(self):
        new = self.start()
        self.commit((asking.NOTE, self.question()))
        self.git("tag", "ready")
        for readers in ([("Peer", None, "objected", "none found")], [GOOD, ("Second", "-", "pending", "-")],
                        [("Peer", None, "passed", "The bank may lose the money")]):
            with self.subTest(readers):
                self.back("ready")
                self.commit((asking.NOTE, self.question(*readers)), (approvals.LOG, f"# Decisions\n\n- Owner approved ZZ-02 {new}\n"))
                self.refused()
        # A damaged row must not hide the objection.
        for row in (READER.format("", "Second", "-", "pending", "-"), READER.format("OQ1", "Second", "-", "objected", "-"),
                    ROW.format("OQ001", "choice 7")):
            with self.subTest(row):
                self.back("ready")
                self.commit((asking.NOTE, self.question() + row))
                self.refused("damaged rows, so a reader could be overlooked")
                self.approve(new)
                self.refused("damaged rows")
        # Repaired before the answer, it does no harm.
        self.back()
        self.commit((asking.NOTE, self.question() + ROW.format("**OQ002**", "ZZ-01")))
        self.commit((asking.NOTE, self.question() + ROW.format("OQ002", "ZZ-01")))
        self.approve(new)
        self.passes()
        # With the new risk in the question, the next answer counts.
        self.back("ready")
        self.commit((asking.NOTE, self.question(("Peer", None, "passed", "The bank may lose the money"))))
        self.approve(new)
        self.passes()
        # The rows must stay.
        self.commit((asking.NOTE, "# Questions\n"))
        self.refused()

    def test_no_reader_disappears_without_a_pass(self):
        new = self.start()
        lost = "no longer holds these readers: .*Second on OQ001"
        passed = ("Second", None, "passed", "The bank may lose the money")
        alone, both = self.question(), self.question(GOOD, passed)
        # Another name, or another question without the reader, hides nothing.
        others = [alone, alone.replace("| Peer", "| Third"), alone.replace("ZZ-02", "ZZ-01"), alone.replace("OQ001", "OQ002")]
        for text in (self.question(GOOD, ("Second", "-", "pending", "-")), self.question(GOOD, ("Second", None, "objected", "none found")), both):
            with self.subTest(text[-60:]):
                self.back()
                self.commit((asking.NOTE, text))
                self.git("tag", "-f", "both")
                self.passes()
                for other in others:
                    self.back("both")
                    self.commit((asking.NOTE, other))
                    # A question that everybody passed may go as a whole.
                    self.refused(lost) if text != both or other in others[:2] else self.passes()
                # The same reader under a new ID, or in the same row with another cover, is not lost.
                for other in (both.replace("OQ001", "OQ002"), both.replace("ZZ-02", "ZZ-01"), both):
                    self.back("both")
                    self.commit((asking.NOTE, other), ("README.md", other))
                    self.passes()
        self.approve(new)
        self.passes()
        # Main holds the objection, and the branch takes it out.
        self.back()
        self.commit((asking.NOTE, both.replace("passed", "objected")))
        self.git("branch", "-qf", "main", "HEAD")
        self.commit((asking.NOTE, alone))
        self.refused(lost)

    def test_a_damaged_row_hides_no_reader(self):
        new = self.start()
        good = self.question()
        objection = self.question(GOOD, ("Second", None, "objected", "none found"))[len(good):]
        whole = good + objection
        question = good.splitlines()[0]
        for damaged in (whole.replace("| objected | none found", "| objected | none | found"), good + objection.replace("| OQ001", "| OQ1"),
                        good + objection.replace("| OQ001 |", "|"), good + objection.replace("| OQ001 |", "| |"),
                        whole.replace(question, question.replace("Approve it?", "Approve | it?")), good + objection.replace("| objected", "| **OQ001** | objected"),
                        whole.replace(question + "\n", ""), whole.replace("| objected | none found", "| **Objected** again | none | found")):
            with self.subTest(damaged):
                self.assertTrue(asking.tables(damaged)[2])
                self.back()
                self.commit((asking.NOTE, damaged))
                self.commit((asking.NOTE, good))
                self.refused("no longer holds these readers: Second")
                self.commit((asking.NOTE, whole))
                self.passes()
                self.commit((asking.NOTE, whole.replace("objected", "passed")))
                self.passes()
        self.approve(new)
        self.passes()

    def test_an_objection_in_a_damaged_row_counts_for_a_second_question(self):
        new = self.start()
        first = self.question(GOOD, ("Second", None, "objected", "none found"))
        self.commit((asking.NOTE, first.replace("none found", "none | found")))
        # The reader stays, but the repair turns the objection into a pass of another question.
        self.commit((asking.NOTE, self.question(key="OQ002") + self.question(("Second", *GOOD[1:]), covers="ZZ-01", key="OQ003")
                     + self.question(("Second", None, "passed", "none found"), covers="ZZ-01", key="OQ001")))
        self.approve(new)
        self.refused("OQ002 leaves out Second on OQ001 .objected.")

    def test_a_branch_behind_main_loses_nobody(self):
        self.start()
        self.commit((asking.NOTE, self.question()))
        self.git("branch", "-qf", "main", "HEAD")
        rows, more = self.question(), self.question(("Second", "-", "pending", "-"), covers="choice 7", key="OQ009")
        self.git("checkout", "-q", "main")
        self.commit((asking.NOTE, rows + more))
        self.git("checkout", "-q", "task")
        self.commit(("README.md", "Other work"))
        self.passes()
        self.commit((asking.NOTE, rows + self.question(covers="ZZ-01", key="OQ002")))
        self.passes()
        self.git("merge", "-q", "-X", "ours", "-m", "main", "main")
        self.commit((asking.NOTE, rows))
        self.refused("no longer holds these readers: Second on OQ009")

    def test_a_second_question_leaves_nobody_out(self):
        new = self.start()
        objected = ("Second", None, "objected", "none found")
        for covers, passes in (("ZZ-02", False), ("choice 7, ZZ-02", False), ("ZZ-01", True)):
            with self.subTest(covers):
                self.back()
                first = self.question(GOOD, objected, covers=covers)
                self.commit((asking.NOTE, first + self.question(key="OQ002")))
                self.passes()
                self.approve(new)
                self.passes() if passes else self.refused("OQ002 leaves out Second on OQ001 .objected.")
        self.back()
        self.commit((asking.NOTE, self.question(objected) + self.question(GOOD, ("Second", *GOOD[1:]), key="OQ002")))
        self.approve(new)
        self.passes()

    def test_a_reading_names_a_commit_that_exists(self):
        self.start()
        good = self.question()
        commit = asking.tables(good)[1]["OQ001"][0].commit
        for name, reason in (("1234567", "does not hold: 1234567"), (parallel.git(self.root, "rev-parse", "HEAD^{tree}").strip(), "does not hold"), ("soon", "does not hold: soon")):
            with self.subTest(name):
                self.back()
                self.commit((asking.NOTE, good.replace(commit, name)))
                self.refused(reason)
        self.commit((asking.NOTE, good.replace(commit, commit[:7])))
        self.passes()
        # What main holds is not read again, because a merged branch can be gone.
        self.commit((asking.NOTE, good.replace(commit, "1234567")))
        self.git("branch", "-qf", "main", "HEAD")
        self.commit((asking.NOTE, good.replace(commit, "1234567") + self.question(covers="ZZ-01", key="OQ002")))
        self.passes()

    def test_the_rows_may_be_older_or_newer_than_the_text(self):
        new = self.start()
        rows = self.question()
        self.git("reset", "-q", "--hard", "main")
        self.commit((asking.NOTE, rows))
        self.git("tag", "rows")
        self.approve(new)
        self.refused()
        for between in (False, True):
            with self.subTest(between):
                self.back("rows")
                self.edit(test_approvals.NOTE, "Other", "Changed")
                if between:
                    # One text stays and moves on afterwards, so neither the oldest nor the newest commit fits.
                    self.edit(test_approvals.NOTE, "Changed", "Later")
                self.approve(new)
                self.passes()

    def test_work_on_main_causes_no_false_refusal(self):
        new = self.start()
        self.commit((asking.NOTE, self.question() + self.question(covers="choice 7", key="OQ002")))
        self.git("branch", "-qf", "main", "HEAD")
        self.git("tag", "ready")
        self.approve(new)
        self.passes()
        self.back("ready")
        self.commit((asking.CHOICES, LIST.format("| 7, OQ002 | 31 December 2026 | Design |\n")))
        self.passes()
        self.git("checkout", "-q", "main")
        self.commit((RULES, "Careful means slow. Another sentence."))
        self.git("checkout", "-q", "task")
        self.passes()
        self.git("merge", "-q", "-m", "main", "main")
        self.passes()
        self.git("branch", "-qf", "main", "HEAD")
        # An answer that is on main needs nothing, and later questions there do not hide this one.
        for number in range(2):
            self.commit((asking.NOTE, self.question() + self.question(covers="choice 7", key="OQ002") + ROW.format(f"OQ1{number:02}", "ZZ-01")))
        self.git("branch", "-qf", "main", "HEAD")
        self.commit((RULES, "Careful means slow. A third sentence."))
        self.approve(new)
        self.passes()
        # Another cell of the row is no new question.
        self.commit((asking.CHOICES, LIST.format("| 7, OQ002 | 31 December 2026 | Design and tests |\n")))
        self.passes()

    def test_an_asked_question_needs_each_id_and_its_readers(self):
        self.start()
        pending = self.question(("Peer", "-", "pending", "-"), covers="choice 8", key="OQ002")
        self.commit((asking.NOTE, self.question(covers="choice 7") + pending
                     + self.question(covers="ZZ-02, choice 7", key="OQ003")))
        self.git("tag", "ready")
        for cell, good in (("7, OQ001", True), ("Refunds, OQ001", True), ("7", False), ("8, OQ001", False), ("8, OQ002", False),
                           ("7, OQ001 and 8, OQ002", False), ("7, OQ009", False), ("Approval of ZZ-02, OQ003", True), ("ZZ-01, OQ003", False)):
            with self.subTest(cell):
                self.back("ready")
                self.commit((asking.CHOICES, LIST.format(f"| {cell} | 31 December 2026 | Design |\n")))
                self.passes() if good else self.refused("asked question")

    def test_the_first_cell_of_an_asked_question_names_its_choices_and_rules(self):
        for cell, named in (("7, OQ001", "7"), ("**7**, OQ001", "7"), ("No. 7; OQ001", "7"), ("7 (OQ001)", "7"), ("choice 7", "7"),
                            ("Questions 7 and 8, OQ001", "7 8"), ("7 or 8", "7 8"), ("7-8, OQ001", "7 8"), ("A1/B, OQ001", "A1 B"),
                            ("3 rules, OQ001", ""), ("A limit, OQ001", ""), ("Refunds for 30 days", "")):
            with self.subTest(cell):
                self.assertEqual(asking.subjects(cell), {"choice " + n for n in named.split()})
        self.assertEqual(asking.subjects("Approval of ZZ-01 (OQ003) and 7"), {"ZZ-01", "choice 7"})

    def test_an_approval_that_ended_needs_a_new_question(self):
        new = self.start()
        self.commit((asking.NOTE, self.question()))
        self.approve(new)
        self.git("branch", "-qf", "main", "HEAD")
        ended = f"# Decisions\n\n- Withdrawn 2026-01-01, a new risk was found. Owner approved ZZ-02 {new}\n"
        self.commit((approvals.LOG, ended))
        self.passes()
        self.git("branch", "-qf", "main", "HEAD")
        again = ended + f"- Owner approved ZZ-02 {new}\n"
        self.commit((approvals.LOG, again))
        self.refused()
        self.back("main")
        self.commit((asking.NOTE, self.question() + self.question(key="OQ002")))
        self.commit((approvals.LOG, again))
        self.passes()

    def test_a_pick_needs_the_question_with_its_exact_words(self):
        self.start()
        pick = (approvals.LOG, f"# Decisions\n\n- Owner picked LR001 for ZZ-02 {'a' * 64}\n")
        self.commit((asking.NOTE, self.question(covers="choice 7")))
        self.git("tag", "ready")
        self.commit((CAREFUL, test_careful.ROW), pick)
        self.passes()
        self.back("ready")
        self.commit((CAREFUL, test_careful.ROW.replace("Pay at once", "Pay later")), pick)
        self.refused("pick of LR001")
        self.back()
        self.commit((CAREFUL, test_careful.ROW), pick)
        self.refused("pick of LR001")

    def test_the_delivery_check_runs_it(self):
        new = self.start()
        self.approve(new)
        with redirect_stdout(StringIO()), self.assertRaisesRegex(ValueError, "finished question"):
            shift_left.check_diff("main", root=self.root)
