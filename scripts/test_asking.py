"""Public tests for questions to the owner. Every note is made up."""
from contextlib import redirect_stdout
from io import StringIO

import approvals
import asking
import research
import shift_left
import test_approvals
import test_careful

HEAD = "# Questions\n\n| OQ001 | {} | Approve it? | Yes allows design. No keeps the draft |\n"
READER = "| OQ001 | {} | 1234567 | {} | The rule and its cases | {} | {} |\n"
LIST = "# Choices\n\n## Asked and waiting\n\n| No. or subject | Asked on |\n|---|---|\n{}\n## Open\n\n| 7 | Pay at once? | “Pay at once” | Wait |\n"


class QuestionTests(test_careful.CarefulTests):
    # Only the fixture is wanted here, not the tests of the class it comes from.
    for name in [n for n in dir(test_careful.CarefulTests) if n.startswith("test_")]:
        locals()[name] = None
    del name

    def ask(self, covers, *readers):
        self.write(asking.CHOICES, LIST.format(""))
        self.write(asking.NOTE, HEAD.format(covers))
        audit = self.audit()
        question = asking.tables(HEAD.format(covers))[0]["OQ001"]
        now = asking.revision(asking.covered(question, audit, LIST.format(""))[0])
        self.write(asking.NOTE, HEAD.format(covers) + "".join(READER.format(n, rev or now, result, risks) for n, rev, result, risks in readers))
        with redirect_stdout(StringIO()) as out:
            ready = asking.report("OQ001", self.root, audit)
        return ready, out.getvalue()

    def test_a_question_is_printed_only_when_every_reader_passed_this_text(self):
        good = ("Peer", None, "passed", "A court may decide otherwise")
        for covers in ("ZZ-01", "ZZ-01, ZZ-02", "choice 7", "[[Example]]", "ZZ-02, choice 7"):
            with self.subTest(covers):
                ready, text = self.ask(covers, good, ("Second", None, "passed", "The bank bears the loss"),
                                       ("Third", None, "passed", "none found"))
                self.assertTrue(ready, text)
                self.assertIn("- A court may decide otherwise\n- The bank bears the loss\n", text)
                self.assertNotIn("none found", text)
        for other, reason in ((("Second", "-", "pending", "-"), "Second has not answered yet"),
                              (("Second", "a" * 64, "passed", "none found"), "Second read another text"),
                              (("Second", None, "objected", "none found"), "Second did not pass it"),
                              (("Second", None, "passed", "-"), "Second names no risk"),
                              (("Second", None, "mostly passed", "none found"), "Second did not pass it"),
                              (("Peer", None, "pending", "-"), "Peer has more than one row")):
            with self.subTest(reason):
                ready, text = self.ask("ZZ-01", good, other)
                self.assertFalse(ready)
                self.assertIn(reason, text)
                self.assertNotIn("Approve it?", text)
        for covers in ("ZZ-99", "choice 8", "[[Nothing]]", "ZZ-01 ZZ-02", "-"):
            with self.subTest(covers):
                self.assertIn("can be found", self.ask(covers, good)[1])
        self.assertIn("no reader is named", self.ask("ZZ-01")[1])

    def test_any_change_of_the_text_reopens_the_question(self):
        good = ("Peer", None, "passed", "none found")
        self.assertTrue(self.ask("ZZ-01, choice 7", good)[0])
        digest = self.root / asking.NOTE
        for path, old, new in (("05-Specifications/Example.md", "| ZZ-01 | Input", "| ZZ-01 | Another input"),
                               (asking.CHOICES, "| Wait |", "| Wait a day |")):
            with self.subTest(path):
                before = (self.root / path).read_text()
                self.write(path, before.replace(old, new))
                self.assertIn("read another text", " ".join(asking.problems(
                    "OQ001", digest.read_text(), self.audit(), (self.root / asking.CHOICES).read_text())))
                self.write(path, before)


class AnswerTests(test_approvals.ApprovalTests):
    for name in [n for n in dir(test_approvals.ApprovalTests) if n.startswith("test_")]:
        locals()[name] = None
    del name

    def question(self, result="passed", covers="ZZ-02"):
        text = HEAD.format(covers)
        parts = asking.covered(asking.tables(text)[0]["OQ001"], approvals.load(self.root, "HEAD"), LIST.format(""))[0]
        return text + READER.format("Peer", asking.revision(parts), result, "none found")

    def start(self):
        """Main has the note, and the task has a new text of the rule."""
        self.git("checkout", "-q", "main")
        self.commit((asking.NOTE, "# Questions\n"), (asking.CHOICES, LIST.format("")))
        self.git("checkout", "-q", "-B", "task")
        self.edit(test_approvals.NOTE, "Other", "Changed")
        return approvals.load(self.root, "HEAD").attested("ZZ-02")

    def refused(self, reason="No commit holds a finished question"):
        with self.assertRaisesRegex(ValueError, reason):
            asking.check(self.root, "main", False)

    def test_an_approval_needs_a_finished_question_in_an_earlier_commit(self):
        new = self.start()
        asking.check(self.root, "main", False)
        self.approve(new)
        self.refused("approval of ZZ-02")
        self.git("reset", "-q", "--hard", "HEAD~1")
        self.commit((asking.NOTE, self.question("pending")))
        self.approve(new)
        self.refused()
        self.git("reset", "-q", "--hard", "HEAD~1")
        # The finished question arrives together with the answer.
        self.commit((asking.NOTE, self.question()), (approvals.LOG, f"# Decisions\n\n- Owner approved ZZ-02 {new}\n"))
        self.refused()
        self.git("reset", "-q", "--hard", "HEAD~1")
        self.commit((asking.NOTE, self.question()))
        self.approve(new)
        asking.check(self.root, "main", False)
        # Another revision than the one that was read.
        self.approve("b" * 64)
        self.refused("bbbbbbbb")

    def test_a_question_on_main_supports_a_later_answer(self):
        new = self.start()
        self.commit((asking.NOTE, self.question()))
        self.git("branch", "-qf", "main", "HEAD")
        self.approve(new)
        asking.check(self.root, "main", False)

    def test_an_asked_question_needs_its_id_and_its_readers(self):
        self.start()
        self.commit((asking.CHOICES, LIST.format("| 7 | 31 December 2026 |\n")))
        self.refused("asked question “7”")
        self.git("reset", "-q", "--hard", "HEAD~1")
        self.commit((asking.NOTE, self.question(covers="choice 7")))
        self.commit((asking.CHOICES, LIST.format("| 7, OQ001 | 31 December 2026 |\n")))
        asking.check(self.root, "main", False)

    def test_a_pick_needs_the_question_with_its_exact_words(self):
        self.start()
        pick = (approvals.LOG, f"# Decisions\n\n- Owner picked LR001 for ZZ-02 {'a' * 64}\n")
        row = ("09-Research-Governance/Careful-Results.md", test_careful.ROW)
        self.commit((asking.NOTE, self.question(covers="choice 7")))
        self.git("tag", "ready")
        self.commit(row, pick)
        asking.check(self.root, "main", False)
        self.git("reset", "-q", "--hard", "ready")
        self.commit((row[0], row[1].replace("Pay at once", "Pay later")), pick)
        self.refused("pick of LR001")
        self.git("reset", "-q", "--hard", "ready~1")
        self.commit(row, pick)
        self.refused("pick of LR001")

    def test_the_delivery_check_runs_it(self):
        new = self.start()
        self.approve(new)
        with redirect_stdout(StringIO()), self.assertRaisesRegex(ValueError, "finished question"):
            shift_left.check_diff("main", root=self.root)
