"""Public probes for approvals that a change would undo. Every case uses a real temporary repository."""
from contextlib import redirect_stdout
from datetime import date, timedelta
from io import StringIO
import os
import re
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

import approvals
import shift_left
import test_parallel
import test_research

NOTE = "05-Specifications/Example.md"
STUDY = "01-Research/Study.md"
GOV_SOURCES = "09-Research-Governance/Source-Registry.md"
MATRIX = "09-Research-Governance/Coverage-Matrix.md"


class ApprovalTests(TestCase):
    write, gov = test_research.HarnessTests.write, test_research.HarnessTests.gov
    git, commit = test_parallel.Repository.git, test_parallel.Repository.commit

    def setUp(self):
        test_research.HarnessTests.setUp(self)
        # The hosted run prints one more line for each warning.
        hosted = patch.dict(os.environ, GITHUB_ACTIONS="")
        hosted.start()
        self.addCleanup(hosted.stop)
        self.git("init", "-q", "-b", "main")
        self.commit()
        self.old = approvals.load(self.root, "HEAD").attested("ZZ-02")
        self.approve(self.old)
        self.git("checkout", "-qb", "task")

    def approve(self, revision, mark="- "):
        self.commit((approvals.LOG, f"# Decisions\n\n{mark}Owner approved ZZ-02 {revision}\n"))

    def edit(self, name, old, new):
        text = (self.root / name).read_text(encoding="utf-8")
        self.assertIn(old, text)
        self.commit((name, text.replace(old, new)))

    def found(self, base="main", tree="HEAD"):
        return approvals.warnings(self.root, base, tree)

    def test_unrelated_work_is_quiet(self):
        self.commit(("05-Specifications/Other.md", "ZZ-02 is named here."), ("README.md", "x"),
                    (approvals.LOG, (self.root / approvals.LOG).read_text() + "\nAnother decision."))
        self.assertEqual(self.found(), [])

    def test_each_input_is_named(self):
        changes = [
            (NOTE, "Other", "Changed", "Example.md: defines ZZ-01, defines ZZ-02"),
            ("05-Specifications/Cases.md", "Log refusal", "Refuse", "Cases.md: examples for ZZ-01, examples for ZZ-02"),
            (MATRIX, "| external |", "| mixed |", "Coverage-Matrix.md: row ZZ-01"),
            ("09-Research-Governance/Source-Registry.md", "Section 1", "Section 2", "Source-Registry.md: row S001"),
            (STUDY, "Sample", "Revised", "Study.md: cites S001")]
        for name, old, new, cause in changes:
            with self.subTest(name):
                self.edit(name, old, new)
                (text,) = self.found()
                self.assertIn(f"Changed here: {cause}. Undo", text)
                self.assertNotIn("already stale", text)
                self.git("reset", "-q", "--hard", "main")
        self.commit(("01-Research/New.md", "[Again](https://example.org/document)"))
        self.assertIn("Changed here: New.md: cites S001 (new). Undo", self.found()[0])
        self.git("branch", "-q", "-f", "main", "HEAD")
        self.git("rm", "-q", "01-Research/New.md", STUDY)
        self.git("commit", "-qm", "less")
        self.approve(approvals.load(self.root, "main").attested("ZZ-02"))
        self.assertIn("New.md: cites S001 (removed)", self.found()[-1])

    def test_every_moved_revision_has_a_named_cause(self):
        """The list and the revision use the same inputs, so none can move without a cause."""
        audit = approvals.load(self.root, "HEAD")
        parts = audit.inputs("ZZ-02")
        for i, (name, why, texts) in enumerate(parts):
            other = parts[:i] + [(name, why, [*texts, "x"])] + parts[i + 1:]
            changed = approvals.load(self.root, "HEAD")
            with patch.object(changed, "inputs", return_value=other):
                self.assertNotEqual(changed.attested("ZZ-02"), self.old)
                self.assertTrue(approvals.causes(audit, changed, "ZZ-02"))

    def test_withdrawn_renewed_and_wrong_approvals(self):
        self.edit(NOTE, "Other", "Changed")
        self.approve(self.old, "- Withdrawn 2026-01-01. ")
        self.assertEqual(self.found(), [])
        for revision, renewed in ((approvals.load(self.root, "HEAD").attested("ZZ-02"), True), ("a" * 64, False)):
            self.approve(self.old, f"- Owner approved ZZ-02 {revision}\n- Withdrawn 2026-01-01. ")
            found = self.found()
            self.assertEqual([t for t in found if "does not cover" in t] == [], renewed)
            self.assertEqual(any("This change records the owner's approval of ZZ-02. It does not count yet" in t for t in found), renewed)
        self.assertIn("records the owner approval, so check the revision", found[0])

    def test_earlier_change_is_not_blamed_on_this_one(self):
        self.edit(NOTE, "Other", "Changed")
        self.git("branch", "-q", "-f", "main", "HEAD")
        self.commit(("README.md", "x"))
        (text,) = self.found()
        self.assertIn("already stale before this change", text)
        self.assertNotIn("Changed here", text)
        self.assertNotIn("Undo", text)
        self.edit(NOTE, "Changed", "Other")
        self.assertEqual(self.found(), [])

    def test_removed_rule_and_unreadable_files(self):
        self.edit(MATRIX, "| ZZ-02 |", "| ZZ-03 |")
        self.edit(NOTE, "| ZZ-02 |", "| ZZ-03 |")
        self.edit("05-Specifications/Cases.md", "| ZZ-02 |", "| ZZ-03 |")
        self.assertIn("now removed or undefined", self.found()[0])
        self.git("rm", "-q", MATRIX)
        self.git("commit", "-qm", "broken")
        with redirect_stdout(StringIO()) as out:
            approvals.warn(self.root, "main", False)
        self.assertIn("WARNING: Approvals and reviews were not checked", out.getvalue())
        for error in (RuntimeError("odd"), AttributeError("odd")):
            with patch.object(approvals, "warnings", side_effect=error), redirect_stdout(StringIO()) as out:
                approvals.warn(self.root, "main", False)
            self.assertIn("WARNING: Approvals and reviews were not checked: odd\n", out.getvalue())

    def test_a_failure_in_one_part_keeps_the_other_warnings(self):
        self.edit(NOTE, "Other", "Changed")
        with patch.object(approvals, "moved_rows", side_effect=ValueError("odd")):
            self.edit(MATRIX, "| external |", "| mixed |")
            found = self.found()
        self.assertIn("The owner approval of ZZ-02 does not cover", found[0])
        self.assertIn("was not checked: odd", found[1])
        real = approvals.load
        with patch.object(approvals, "load", side_effect=lambda root, tree: real(root, tree) if tree == "HEAD" else {}["odd"]):
            found = self.found()
        self.assertIn("The owner approval of ZZ-02 does not cover", found[0])
        self.assertIn("The cause is unknown because the earlier files cannot be read", found[0])
        self.assertIn("Whether sets start to count as approved was not checked", found[-1])

    def test_output_cannot_start_a_command(self):
        with patch.object(approvals, "warnings", return_value=["Caf\u00e9\r\n::error::50% off"]), \
                patch.dict(os.environ, GITHUB_ACTIONS="true"), redirect_stdout(StringIO()) as out:
            approvals.warn(self.root, "main", False)
        self.assertEqual(out.getvalue(), "WARNING: Caf\\xe9 ::error::50% off\n"
                         "::warning title=Approval or review::Caf\\xe9 ::error::50%25 off\n")

    def test_delivery_names_it_and_stops(self):
        path = self.root / NOTE
        path.write_text(path.read_text().replace("Other", "Changed"), encoding="utf-8")
        self.git("add", "-A")
        path.write_text(path.read_text().replace("Changed", "Unstaged"), encoding="utf-8")
        for actions in ("true", ""):
            with patch.dict(os.environ, GITHUB_ACTIONS=actions), redirect_stdout(StringIO()) as out, \
                    self.assertRaisesRegex(ValueError, "undoes owner approvals .*ZZ-02"):
                shift_left.check_diff("main", True, self.root)
            self.assertIn("WARNING: The owner approval of ZZ-02 does not cover", out.getvalue())
            self.assertEqual("::warning title=" in out.getvalue(), actions == "true")
        with (self.root / shift_left.FINDINGS).open("w") as log:
            log.write(test_parallel.RECORD.format("Change the example rule").replace("a Disposition: b Evidence: c "
                      "Resume: d", "Undo an approval Disposition: Existing checks suffice. Evidence: [[Example]] "
                      "Resume: None"))
        self.git("add", shift_left.FINDINGS)
        # A finding does not replace the owner's answer.
        with redirect_stdout(StringIO()) as out, self.assertRaisesRegex(ValueError, "undoes owner approvals .*ZZ-02"):
            shift_left.check_diff("main", True, self.root)
        self.assertIn("WARNING", out.getvalue())
        self.log(self.withdrawn())
        self.git("add", approvals.LOG)
        with redirect_stdout(StringIO()):
            shift_left.check_diff("main", True, self.root)

    def log(self, *lines):
        (self.root / approvals.LOG).write_text("# Decisions\n\n" + "".join(f"{x}\n" for x in lines), encoding="utf-8")

    def withdrawn(self, revision="", start="- Withdrawn 2026-01-01, a new limit was needed."):
        return f"{start} Owner approved ZZ-02 {revision or self.old}"

    def kept(self, base="main", staged=False):
        self.assertIsNone(approvals.keep(self.root, base, staged))

    def undone(self, *names, base="main", staged=False):
        with self.assertRaises(ValueError) as caught:
            approvals.keep(self.root, base, staged)
        for name in ("undoes owner approvals that count on main", "End an approval", "Undone: ZZ-02 (", *names):
            self.assertIn(name, str(caught.exception))

    def test_a_remark_about_a_reader_undoes_no_approval_in_silence(self):
        registry = "09-Research-Governance/Source-Registry.md"
        self.edit(registry, "Section 1", "Section 1. Read for [[Other]].")
        self.undone("Source-Registry.md: row S001")
        self.edit(registry, " Read for [[Other]].", "")
        self.edit(registry, "Section 1.", "Section 1")
        self.kept()
        self.commit(("01-Research/Other.md", "S001 was read for this note."))
        self.kept()

    def test_an_approval_ends_only_in_the_open(self):
        self.edit(NOTE, "Other", "Changed")
        now, approved = approvals.load(self.root, "HEAD").attested("ZZ-02"), "- Owner approved ZZ-02 "
        self.assertNotEqual(now, self.old)
        for lines, passes in (
                ([self.withdrawn()], True),
                ([approved + now], True),
                ([self.withdrawn(), approved + now], True),
                ([self.withdrawn(start="- Withdrawn 2026-01-01, REASON.")], False),
                ([self.withdrawn(start="- Withdrawn 2026-01-01, x.")], False),
                ([self.withdrawn(start="- Withdrawn 2026-01-01, two words.")], False),
                ([self.withdrawn(start="- Withdrawn 2026-01-01, a b c.")], False),
                ([self.withdrawn(start="- Withdrawn 2026-01-01, by a mistake.")], False),
                ([self.withdrawn(start="- Withdrawn 2026-01-01, recorded by mistake.")], False),
                ([self.withdrawn(start="- Withdrawn 2026-01-01, recorded for another rule.")], True),
                ([self.withdrawn(start="- Withdrawn 2099-01-01, a new limit was needed.")], False),
                ([], False),
                ([approved + self.old], False),
                ([approved + "a" * 64], False),
                ([self.withdrawn("a" * 64)], False),
                ([self.withdrawn().replace("ZZ-02", "ZZ-01")], False),
                ([self.withdrawn().replace("Owner approved", "Independent review passed")], False),
                ([self.withdrawn(start="- Withdrawn")], False),
                ([self.withdrawn(start="- Withdrawn 2026-01-01.")], False),
                ([self.withdrawn(start="- Withdrawn 2026-01-01,")], False),
                ([self.withdrawn(start="- Withdrawn 2026-01-01, .")], False),
                ([self.withdrawn(start="- Withdrawn 2026-13-01, a new limit was needed.")], False),
                ([f"- Independent review passed ZZ-02 {now}"], False),
                ([self.withdrawn(start="Withdrawn 2026-01-01, a new limit was needed.")], False)):
            for end in ("\n", "\r\n"):
                with self.subTest(lines=lines, end=end):
                    self.log(*lines)
                    path = self.root / approvals.LOG
                    path.write_bytes(path.read_text(encoding="utf-8").replace("\n", end).encode())
                    self.git("add", "-A")
                    self.kept(staged=True) if passes else self.undone(staged=True)

    def test_an_ended_approval_comes_back_only_with_a_new_line(self):
        live, review = "- Owner approved ZZ-02 " + self.old, "- Independent review passed ZZ-02 " + self.old
        mark = "- Withdrawn 2026-01-01, a new limit was needed. "
        self.git("checkout", "-q", "main")
        self.log(mark + live[2:], mark + review[2:])
        self.git("commit", "-qam", "ended")
        self.git("checkout", "-q", "-B", "task")
        for lines, problem in (([live, mark + review[2:]], "owner approval of ZZ-02 at"), ([mark + live[2:], review], "independent review of ZZ-02 at"),
                               ([live, review], "takes the mark off"), ([live, live, mark + review[2:]], "drops or damages"), ([], "drops or damages the withdrawn owner approval"),
                               ([mark + live[2:] + ".", mark + review[2:]], "drops or damages"), ([mark + live[2:]], "withdrawn independent review"),
                               ([mark + "\u2028" + live, mark + "\f" + review], "takes the mark off"),
                               ([mark.replace("new", "low") + live[2:], mark + review[2:]], ""), ([mark + live[2:], mark + review[2:], live, review], ""),
                               ([mark + live[2:], mark + review[2:], live, "- Owner approved ZZ-02 " + "a" * 64], "more than one approval")):
            self.log(*lines)
            self.git("add", "-A")
            with self.subTest(lines):
                if problem:
                    with self.assertRaisesRegex(ValueError, problem) as caught:
                        approvals.keep(self.root, "main", True)
                    self.assertNotIsInstance(caught.exception, approvals.Undone)
                else:
                    self.kept(staged=True)
        # Two live lines that main already holds do not stop other work.
        self.git("checkout", "-qf", "main")
        self.log(live, "- Owner approved ZZ-02 " + "a" * 64)
        self.git("commit", "-qam", "two")
        self.git("checkout", "-q", "-B", "task")
        self.commit(("README.md", "x"))
        self.kept()

    def test_a_push_may_wait_for_the_answer(self):
        self.edit(NOTE, "Other", "Changed")
        with (self.root / shift_left.FINDINGS).open("w") as log:
            log.write(test_parallel.RECORD.format("Change the example rule").replace("a Disposition: b Evidence: c "
                      "Resume: d", "Renew an approval Disposition: Existing checks suffice. Evidence: [[Example]] Resume: None"))
        self.git("add", "-A")
        self.git("commit", "-qm", "record")
        with redirect_stdout(StringIO()) as out:
            shift_left.check_diff("main", root=self.root, push=True)
        self.assertRegex(out.getvalue(), "undoes owner approvals .*cannot be merged before")
        with redirect_stdout(StringIO()), self.assertRaises(approvals.Undone):
            shift_left.check_diff("main", root=self.root)
        # Only this one refusal waits. Every other check still stops the push.
        with patch.object(approvals, "keep", side_effect=ValueError("mark")), redirect_stdout(StringIO()), self.assertRaisesRegex(ValueError, "mark"):
            shift_left.check_diff("main", root=self.root, push=True)
        import reviewed
        with patch.object(reviewed, "check", side_effect=ValueError("early")), redirect_stdout(StringIO()), self.assertRaisesRegex(ValueError, "early"):
            shift_left.check_diff("main", root=self.root, push=True)
        self.commit((approvals.LOG, "# Decisions\n\n" + self.withdrawn().replace("2026-01-01", "2026-02-30") + "\n"))
        with redirect_stdout(StringIO()) as out:
            shift_left.check_diff("main", root=self.root, push=True)
        self.assertIn("cannot be merged before", out.getvalue())

    def test_an_approved_set_that_stops_counting_is_named(self):
        every = "outcome authority logging monitoring audit tracing privacy proof"
        self.git("checkout", "-q", "main")
        cases = (self.root / "05-Specifications/Cases.md").read_text(encoding="utf-8")
        self.commit(("05-Specifications/Cases.md", cases.replace("outcome authority", every)))
        rev = approvals.load(self.root, "HEAD").attested("ZZ-02")
        self.log(f"- Independent review passed ZZ-02 {rev}", f"- Owner approved ZZ-02 {rev}")
        self.git("commit", "-qam", "approved")
        source = (self.root / "09-Research-Governance/Source-Registry.md").read_text(encoding="utf-8")
        self.commit(("09-Research-Governance/Source-Registry.md", source.replace("| 30 |", "| 3650 |")))
        rev = approvals.load(self.root, "HEAD").attested("ZZ-02")
        self.log(f"- Independent review passed ZZ-02 {rev}", f"- Owner approved ZZ-02 {rev}")
        self.git("commit", "-qam", "approved again")
        self.assertEqual(approvals.load(self.root, "HEAD").ready(), ["ZZ-02"])
        self.git("checkout", "-q", "-B", "task")
        self.commit(("README.md", "x"))
        self.assertEqual(self.found(), [])
        self.commit(("09-Research-Governance/Knowledge-Gaps.md", "| G001 | ZZ-01 | Conflict | Check |"))
        self.assertRegex(" ".join(self.found()), "The approved set ZZ-02 stops counting: .*ZZ-01 G001")
        self.kept()
        # A renewal in the same change does not hide it.
        self.edit(NOTE, "Other", "Changed")
        new = approvals.load(self.root, "HEAD").attested("ZZ-02")
        self.log(f"- Independent review passed ZZ-02 {new}", f"- Owner approved ZZ-02 {new}", self.withdrawn(rev))
        self.git("commit", "-qam", "renewed")
        self.kept()
        self.assertRegex(" ".join(self.found()), "The approved set ZZ-02 stops counting: .*ZZ-01 G001")
        # A mark on the wrong line is easy to set, because the log starts with the newest entry.
        self.git("reset", "-q", "--hard", "main")
        for text in ("", "Changed"):
            if text:
                self.edit(NOTE, "Other", text)
            self.log(self.withdrawn(rev))
            self.git("commit", "-qam", "mark", "--allow-empty")
            self.kept()
            self.assertRegex(" ".join(self.found()), "The approved set ZZ-02 stops counting: .*missing owner approved")

    def test_rules_that_wait_only_through_another_are_named(self):
        """About 250 rules came to wait for eight open questions this way before anybody noticed."""
        def held():
            return " ".join(approvals.held_up(self.root, "main", "HEAD"))

        gap = ("09-Research-Governance/Knowledge-Gaps.md", "| G001 | ZZ-01 | Conflict | Check |")
        matrix = (self.root / MATRIX).read_text(encoding="utf-8")
        later = (MATRIX, matrix + "\n| ZZ-03 | [[Example]] | policy | - | ZZ-02 | [[Cases]] |")
        note = (NOTE, (self.root / NOTE).read_text(encoding="utf-8") + "\n| ZZ-03 | Third | Effect |")
        self.commit(("README.md", "x"))
        self.assertEqual(held(), "")
        # A new question names one rule, and the other one waits with it.
        self.commit(gap)
        self.assertRegex(held(), r"^1 more rule now waits .*: ZZ-02\. Most depend on ZZ-01 \(1\)\. In all 1 ")
        with redirect_stdout(StringIO()) as out:
            approvals.warn(self.root, "main", False)
        self.assertIn("WARNING: 1 more rule now waits", out.getvalue())
        # A new rule may depend on it at a distance.
        self.git("branch", "-q", "-f", "main", "HEAD")
        self.commit(later, note)
        self.assertRegex(held(), r"^1 more rule now waits .*: ZZ-03\. Most depend on ZZ-01 \(1\)\. In all 2 ")
        # What waited before is not reported again.
        self.git("branch", "-q", "-f", "main", "HEAD")
        self.edit(NOTE, "Third", "Fourth")
        self.assertEqual(held(), "")
        # A new dependency alone is enough, and a rule that the question names itself is not counted.
        self.commit((MATRIX, later[1].replace("| - | ZZ-01 |", "| - | - |")))
        self.git("branch", "-q", "-f", "main", "HEAD")
        self.assertEqual(approvals.load(self.root, "HEAD", strict=False).waiting(), {})
        self.commit((MATRIX, later[1]))
        self.assertRegex(held(), r"^2 more rules now wait .*: ZZ-02, ZZ-03\. Most depend on ZZ-01 \(2\)")
        self.commit((gap[0], gap[1].replace("ZZ-01 |", "ZZ-01 ZZ-02 |")))
        self.assertRegex(held(), r"^1 more rule now waits .*: ZZ-03\. Most depend on ZZ-01 \(1\), ZZ-02 \(1\)")
        # A rule that was named itself was blocked before, and so was every rule under a gap for all of them.
        for before in ("ZZ-01 ZZ-02 ZZ-03", "*"):
            self.commit((gap[0], gap[1].replace("ZZ-01", before)))
            self.git("branch", "-q", "-f", "main", "HEAD")
            self.commit(gap)
            self.assertEqual(len(approvals.load(self.root, "HEAD", strict=False).waiting()), 2)
            self.assertEqual(held(), "")
        # Only the staged text is read before a commit.
        self.commit((gap[0], "# Empty"))
        self.git("branch", "-q", "-f", "main", "HEAD")
        self.write(*gap)
        for staged, count in ((False, 0), (True, 1)):
            if staged:
                self.git("add", "-A")
            with redirect_stdout(StringIO()) as out:
                approvals.warn(self.root, "main", True)
            self.assertEqual(out.getvalue().count("WARNING: 2 more rules now wait"), count)
        self.commit(gap)
        self.git("rm", "-q", "09-Research-Governance/Knowledge-Gaps.md")
        self.git("commit", "-qm", "unreadable")
        with redirect_stdout(StringIO()) as out:
            approvals.warn(self.root, "main", False)
        self.assertIn("WARNING: Rules that wait through others were not checked", out.getvalue())

    def test_a_rule_that_starts_to_lack_an_example_is_named(self):
        cases = "05-Specifications/Cases.md"
        lacks = lambda: list(approvals.without_example(self.root, "main", "HEAD"))
        self.assertFalse(any(approvals.load(self.root, "HEAD").missing.values()))
        self.commit(("README.md", "x"), (STUDY, (self.root / STUDY).read_text(encoding="utf-8") + "\nMore."))
        self.assertEqual(lacks(), [])
        # A case that goes away.
        self.edit(cases, "outcome authority", "outcome")
        self.assertRegex(lacks()[0], r"this change adds the lack: ZZ-01 \(authority\)")
        with redirect_stdout(StringIO()) as out:
            approvals.warn(self.root, "main", False)
        self.assertIn("WARNING: By their own words", out.getvalue())
        # What main lacks already is not blamed on the next change, but a wording that asks for another kind is.
        self.git("branch", "-q", "-f", "main", "HEAD")
        self.assertEqual(lacks(), [])
        self.edit(NOTE, "Other", "Refuse it after the deadline. Other")
        self.assertRegex(lacks()[0], r"this change adds the lack: ZZ-02 \(deadline\)\. Add")

    def test_a_changed_source_is_not_forgotten(self):
        row = "| S001 2026-01-02 | Reader | {} | " + approvals.load(self.root, "HEAD").source_revision("S001") + " | Section 1 | New edition |"
        self.git("checkout", "-q", "main")
        self.commit((approvals.RECHECKS, row.format("changed")))
        self.git("checkout", "-q", "-B", "task")
        for text, passes in ((row.format("changed") + "\n\nMore", True), (row.format("withdrawn").replace("New edition", "The reader opened another law"), True), (row.format("unchanged"), False),
                             (row.format("changed").replace("01-02", "01-03"), False), ("# Empty", False), (None, False)):
            self.git("reset", "-q", "--hard", "main")
            if text is None:
                self.git("rm", "-q", approvals.RECHECKS)
            else:
                (self.root / approvals.RECHECKS).write_text(text, encoding="utf-8")
                self.git("add", "-A")
            with self.subTest(text):
                if passes:
                    self.kept(staged=True)
                else:
                    with self.assertRaisesRegex(ValueError, "drops the record that a source changed: S001 2026-01-02"):
                        approvals.keep(self.root, "main", True)

    def recheck(self, *rows):
        self.commit((approvals.RECHECKS, "\n".join(rows)))

    def record(self, result, finding="New edition", revision=None, compared="Section 1", day="02"):
        revision = revision or approvals.load(self.root, "HEAD").source_revision("S001")
        return f"| S001 2026-01-{day} | Reader | {result} | {revision} | {compared} | {finding} |"

    def test_taking_back_a_changed_source_needs_a_new_reason(self):
        self.git("checkout", "-q", "main")
        self.recheck(self.record("changed"))
        self.git("checkout", "-q", "-B", "task")
        for finding in ("New edition", "Edition new", "a b c d", "New edition x", "New edition was wrong"):
            with self.subTest(finding), self.assertRaisesRegex(ValueError, "takes back .* without a new reason: S001 2026-01-02"):
                self.recheck(self.record("withdrawn", finding))
                approvals.keep(self.root, "main", False)
        long = "New edition. " + "Every article was compared. " * 30
        self.git("checkout", "-q", "main")
        self.recheck(self.record("changed", long))
        self.git("checkout", "-q", "-B", "task")
        for finding, shown in ((long + "The reader opened another law.", "Reason added: The reader opened another law. Before: New edition"),
                               ("The reader opened another law.", "Finding now: The reader opened another law. Before: New edition")):
            self.recheck(self.record("withdrawn", finding))
            self.kept()
            (text,) = approvals.rechecked(self.root, "main", "HEAD")
            self.assertRegex(text, "no longer says that the source changed.*" + shown + ".*rest on it: ZZ-02")

    def test_the_revision_of_a_changed_source_stays(self):
        self.git("checkout", "-q", "main")
        self.recheck(self.record("changed", day="01"))
        self.assertTrue(approvals.load(self.root, "HEAD").source_issues)
        self.git("checkout", "-q", "-B", "task")
        self.recheck(self.record("changed", revision="f" * 64, day="01"))
        self.assertFalse(approvals.load(self.root, "HEAD").source_issues.get("S001", "").startswith("content"))
        with self.assertRaisesRegex(ValueError, "edits the revision .*S001 2026-01-01"):
            approvals.keep(self.root, "main", False)
        # A wrong one can be corrected.
        self.git("branch", "-q", "-f", "main", "HEAD")
        self.recheck(self.record("changed", day="01"))
        self.kept()

    def test_each_new_source_check_is_shown_to_the_reviewer(self):
        shown = lambda: list(approvals.rechecked(self.root, "main", "HEAD"))
        self.recheck(self.record("unchanged", "x", compared="x"))
        self.assertRegex(shown()[0], "Source check S001 2026-01-02 by Reader is new. Result: unchanged. Compared: x. Finding: x. "
                         "Approved sets that rest on it: ZZ-02. A reviewer opens")
        self.assertEqual(len(shown()), 1)
        with redirect_stdout(StringIO()) as out:
            approvals.warn(self.root, "main", False)
        self.assertIn("WARNING: Source check S001", out.getvalue())
        self.git("branch", "-q", "-f", "main", "HEAD")
        self.assertEqual(shown(), [])
        self.recheck(self.record("unchanged", "x", compared="x"), self.record("unchanged", "Same text", "f" * 64, day="03"))
        self.assertRegex(" ".join(shown()), "^S001 2026-01-03 has no effect, because its revision")
        # On the day of the row's date a wrong revision also leaves a changed source in use.
        self.recheck(self.record("changed", "Other text", "f" * 64, day="01"))
        self.assertRegex(shown()[0], "^S001 2026-01-01 has no effect")
        self.recheck(self.record("changed", "Other text", "f" * 64, day="03"))
        self.assertRegex(shown()[0], "^Source check S001 2026-01-03 .*Result: changed")
        self.recheck(self.record("unchanged", "y" * 900, compared="x"))
        self.assertRegex(shown()[0], "is edited.*" + "y" * 900)

    def test_a_set_that_starts_to_count_is_named(self):
        self.git("checkout", "-q", "main")
        cases = (self.root / "05-Specifications/Cases.md").read_text(encoding="utf-8")
        self.commit(("05-Specifications/Cases.md", cases.replace("outcome authority", "outcome authority logging monitoring audit tracing privacy proof")),
                    (GOV_SOURCES, (self.root / GOV_SOURCES).read_text(encoding="utf-8").replace("| 30 |", "| 3650 |")))
        rev = approvals.load(self.root, "HEAD").attested("ZZ-02")
        lines = [f"- Independent review passed ZZ-02 {rev}", f"- Owner approved ZZ-02 {rev}"]
        self.log("Nothing yet.")
        self.git("commit", "-qam", "open")
        self.git("checkout", "-q", "-B", "task")
        self.log(*lines)
        self.git("commit", "-qam", "approved")
        self.assertRegex(" ".join(self.found()), "The set ZZ-02 with 2 rules now counts as approved. This change records the answer. Check that the owner")
        # The answer was there, and something else held the set back.
        self.git("branch", "-q", "-f", "main", "HEAD")
        self.assertEqual(self.found(), [])
        self.git("checkout", "-q", "main")
        self.recheck(self.record("changed"))
        self.git("checkout", "-q", "-B", "task")
        self.recheck(self.record("withdrawn", "The reader opened another law."))
        self.assertRegex(" ".join(self.found()), "ZZ-02 with 2 rules now counts as approved. Its approval was recorded before, .*S001 content changed")
        # A new text that the owner approved again counts as before and still needs a look.
        self.git("checkout", "-q", "-B", "main")
        self.git("checkout", "-q", "-B", "task")
        self.edit(NOTE, "Other", "Changed")
        new = approvals.load(self.root, "HEAD").attested("ZZ-02")
        self.log(f"- Independent review passed ZZ-02 {new}", f"- Owner approved ZZ-02 {new}", self.withdrawn(rev))
        self.git("commit", "-qam", "renewed")
        self.assertRegex(" ".join(self.found()), "ZZ-02 with 2 rules now counts as approved for a new text. This change records the answer")

    def test_a_new_approval_that_does_not_count_yet_is_named(self):
        self.git("checkout", "-q", "main")
        self.log("Nothing yet.")
        self.commit(("09-Research-Governance/Knowledge-Gaps.md", "| G001 | ZZ-01 | Conflict | Check |"))
        self.git("checkout", "-q", "-B", "task")
        rev = approvals.load(self.root, "HEAD").attested("ZZ-02")
        self.log(f"- Independent review passed ZZ-02 {rev}")
        self.git("commit", "-qam", "review")
        self.assertEqual(self.found(), [])
        self.log(f"- Independent review passed ZZ-02 {rev}", f"- Owner approved ZZ-02 {rev}")
        self.git("commit", "-qam", "approval")
        self.assertRegex(" ".join(self.found()), "records the owner's approval of ZZ-02. It does not count yet, because of: .*G001.*Check now that the owner gave it")
        self.git("branch", "-q", "-f", "main", "HEAD")
        self.assertEqual(self.found(), [])

    def test_easier_checks_do_not_hide_a_set_that_starts_to_count(self):
        audit = approvals.load(self.root, "HEAD")
        counts = patch.object(type(audit), "ready", lambda _: ["ZZ-02"])
        with counts, patch.object(approvals, "on_main", return_value=[]) as base:
            for code, expected in ((True, 1), (False, 0)):
                found = list(approvals.starting(self.root, "main", audit, audit, *[approvals.recorded(approvals.read_log(self.root, "HEAD"))] * 2, code))
                self.assertEqual((len(found), base.call_count), (expected, 1))
                self.assertTrue(not code or "alters what counts" in found[0] or "did not count, because of" in found[0])

    def test_sources_that_come_due_are_named_before_the_approvals_lapse(self):
        text = (self.root / GOV_SOURCES).read_text(encoding="utf-8")
        self.commit((GOV_SOURCES, text.replace("2026-01-01", str(date.today()))))
        cases = (self.root / "05-Specifications/Cases.md").read_text(encoding="utf-8")
        rev = approvals.load(self.root, "HEAD").attested("ZZ-02")
        self.approve(rev)
        # Without a review and its cases it does not count today either.
        self.assertEqual(list(approvals.lapsing(self.root, 30)), [])
        self.commit(("05-Specifications/Cases.md", cases.replace("outcome authority", "outcome authority logging monitoring audit tracing privacy proof")))
        rev = approvals.load(self.root, "HEAD").attested("ZZ-02")
        self.log(f"- Independent review passed ZZ-02 {rev}", f"- Owner approved ZZ-02 {rev}")
        self.git("commit", "-qam", "approved")
        self.assertEqual(list(approvals.lapsing(self.root, 29)), [])
        due = date.today() + timedelta(days=30)
        (found,) = approvals.lapsing(self.root, 30)
        self.assertRegex(found, f"1 approved set does not count on {due} unless .*S001 by {due}.*The sets: ZZ-02")
        # One that a source stopped long ago is still named.
        with patch.object(approvals, "date") as day:
            day.today.return_value = date.today() + timedelta(days=60)
            self.assertRegex(next(approvals.lapsing(self.root, 1)), "1 approved set does not count .*The sets: ZZ-02")
        # What stops it today does not hide the source that it needs later.
        self.commit(("09-Research-Governance/Knowledge-Gaps.md", "| G001 | ZZ-01 | Conflict | Check |"))
        self.assertEqual(approvals.load(self.root, "HEAD").ready(), [])
        self.assertRegex(next(approvals.lapsing(self.root, 30)), "S001 by .*The sets: ZZ-02")
        self.approve("f" * 64)
        self.assertEqual(list(approvals.lapsing(self.root, 30)), [])

    def test_a_dropped_line_and_a_removed_rule_are_refused(self):
        self.commit((approvals.LOG, "# Decisions\n"))
        # The text is the approved one, so only the line is missing.
        self.undone("the approval line of the present revision is missing or damaged")
        with redirect_stdout(StringIO()), self.assertRaisesRegex(ValueError, "undoes owner approvals"):
            shift_left.check_diff("main", False, self.root)
        self.git("reset", "-q", "--hard", "main")
        for name in (MATRIX, NOTE, "05-Specifications/Cases.md"):
            self.edit(name, "| ZZ-02 |", "| ZZ-03 |")
        self.undone("removed or undefined")

    def test_a_lost_review_line_undoes_the_approval_too(self):
        review = "- Independent review passed ZZ-02 "
        self.git("checkout", "-q", "main")
        self.log(review + self.old, "- Owner approved ZZ-02 " + self.old)
        self.git("commit", "-qam", "review")
        self.git("checkout", "-q", "-B", "task")
        for line in ("", review + "a" * 64, f"- Withdrawn 2026-01-01, a mistake. {review[2:]}{self.old}"):
            self.log(line, "- Owner approved ZZ-02 " + self.old)
            self.git("add", "-A")
            self.undone("the review line of the present revision is missing", staged=True)
        self.edit(NOTE, "Other", "Changed")
        now = approvals.load(self.root, "HEAD").attested("ZZ-02")
        for lines, passes in (([f"- Owner approved ZZ-02 {now}"], False), ([review + now], False),
                              ([review + now, f"- Owner approved ZZ-02 {now}"], True), ([self.withdrawn()], True)):
            self.log(*lines)
            self.git("add", "-A")
            self.kept(staged=True) if passes else self.undone(staged=True)
        # With only an outdated review on main, there is no line that a change could lose.
        self.git("reset", "-q", "--hard", "main")
        self.git("checkout", "-q", "main")
        self.log(review + "a" * 64, "- Owner approved ZZ-02 " + self.old)
        self.git("commit", "-qam", "outdated review")
        self.git("checkout", "-q", "-B", "task")
        self.commit(("README.md", "x"))
        self.kept()

    def test_an_older_withdrawal_excuses_nothing(self):
        self.git("checkout", "-q", "main")
        self.log(self.withdrawn(), "- Owner approved ZZ-02 " + self.old)
        self.git("commit", "-qam", "approved again")
        self.git("checkout", "-q", "-B", "task")
        self.edit(NOTE, "Other", "Changed")
        self.undone("Example.md: defines ZZ-01")
        old, live = self.withdrawn(), "- Owner approved ZZ-02 " + self.old
        for lines, passes in (([old.replace("limit", " limit"), live], False), ([old.replace("new", "low"), live], False),
                              ([old, old], True), ([old, self.withdrawn(start="- Withdrawn 2026-02-01, a second limit was needed.")], True)):
            self.log(*lines)
            self.git("add", "-A")
            self.kept(staged=True) if passes else self.undone(staged=True)

    def test_a_base_that_cannot_be_read_stops_the_change(self):
        self.git("checkout", "-q", "main")
        self.commit(("scripts/research.py", "raise SystemExit('broken')"))
        self.git("checkout", "-q", "-B", "task")
        self.kept()
        self.edit(NOTE, "Other", "Changed")
        with self.assertRaisesRegex(ValueError, "the scripts of the base fail on its own files: broken"):
            approvals.keep(self.root, "main", False)
        self.commit(("scripts/research.py", "print('{}')"))
        self.git("checkout", "-q", "main")
        self.commit(("scripts/research.py", "import os; os._exit(3)"))
        self.git("checkout", "-q", "task")
        with self.assertRaisesRegex(ValueError, "no message"):
            approvals.keep(self.root, "main", False)

    def test_every_undone_rule_is_named_once_with_its_cause(self):
        self.git("checkout", "-q", "main")
        first = approvals.load(self.root, "HEAD").attested("ZZ-01")
        self.log(f"- Owner approved ZZ-01 {'0' * 64}", f"- Owner approved ZZ-01 {first}", f"- Owner approved ZZ-01 {'f' * 64}",
                 f"- Owner approved ZZ-77 {'0' * 64}", f"- Owner approved ZZ-02 {self.old}")
        self.git("commit", "-qam", "both")
        self.git("checkout", "-q", "-B", "task")
        self.edit("09-Research-Governance/Source-Registry.md", "Section 1", "Section 2")
        with self.assertRaises(ValueError) as caught:
            approvals.keep(self.root, "main", False)
        self.assertIn("Undone: ZZ-01, ZZ-02 (Source-Registry.md: row S001).", str(caught.exception))

    def test_only_what_counts_on_main_is_kept(self):
        self.edit(NOTE, "Other", "Changed")
        self.git("branch", "-q", "-f", "main", "HEAD")
        self.edit(NOTE, "Changed", "Again")
        self.kept()
        self.approve(approvals.load(self.root, "HEAD").attested("ZZ-02"))
        self.git("branch", "-q", "-f", "main", "HEAD")
        self.edit(NOTE, "Again", "Other")
        self.undone()

    def test_a_change_to_the_count_itself_is_refused(self):
        """The base's own scripts say what counts there. The scripts of this change would call every old approval stale."""
        scripts = Path(approvals.__file__).parent
        self.git("checkout", "-q", "main")
        self.commit(*((f"scripts/{p.name}", p.read_text(encoding="utf-8")) for p in scripts.glob("*.py")))
        self.git("checkout", "-q", "-B", "task")
        self.commit(("README.md", "x"))
        self.kept()
        real = approvals.research.Audit.attested
        with patch.object(approvals.research.Audit, "attested", lambda audit, rule: real(audit, rule)[::-1]):
            self.undone("the way a revision is computed")

    def test_an_unreadable_change_is_refused(self):
        self.git("rm", "-q", MATRIX)
        self.git("commit", "-qm", "broken")
        with self.assertRaisesRegex(ValueError, "cannot be checked, because this change has an error"):
            approvals.keep(self.root, "main", False)

    def test_committed_content_ignores_the_index(self):
        path = self.root / NOTE
        path.write_text(path.read_text().replace("Other", "Changed"), encoding="utf-8")
        self.git("add", "-A")
        for staged in (False, True):
            with redirect_stdout(StringIO()) as out:
                approvals.warn(self.root, "main", staged)
            self.assertEqual("WARNING" in out.getvalue(), staged)

    def test_log_lines(self):
        log = (self.root / approvals.LOG).read_text(encoding="utf-8")
        for text, warning in (
                (log + "- Owner approved the use of a second simulator.\n", None),
                (log.replace("\n", "\r\n"), None),
                (log.replace(self.old, self.old + " (withdrawn)"), "does not count as an owner approval"),
                (log.replace("- Owner", "- Withdrawn 2026-01-01. Owner"), None),
                (log.replace("- Owner approved", "- Withdrawn 2026-01-01. Independent review passed"), "drops the owner"),
                ("# Decisions\n", f"drops the owner approval of ZZ-02 at {self.old}")):
            with self.subTest(text):
                (self.root / approvals.LOG).write_bytes(text.encode())
                self.git("commit", "-qam", "log")
                found = " ".join(self.found())
                self.assertIn(warning, found) if warning else self.assertEqual(found, "")
                self.git("reset", "-q", "--hard", "main")
        # Two approvals of one rule. The current text needs only one of them.
        self.commit((approvals.LOG, log + f"- Owner approved ZZ-02 {'a' * 64}\n"))
        self.assertEqual(self.found(), [])
        self.edit(approvals.LOG, "\n", "\r\n")
        self.edit(NOTE, "Other", "Changed")
        self.assertIn("Example.md", self.found()[0])

    def test_line_in_a_slightly_wrong_form_is_reported(self):
        log = (self.root / approvals.LOG).read_text(encoding="utf-8")
        full = "Independent review passed ZZ-02 " + self.old
        for line in ("* " + full, " - " + full, "-  " + full, full, "- " + full.lower(), "- **Independent review passed** ZZ-02 " + self.old,
                     "- Independent review passed: ZZ-02 " + self.old, "- " + full + ", not yet approved", "- " + full + " Owner approval pending.",
                     "- Independent review passed ZZ-2 " + self.old, "- Independent review passed ZZ02 " + self.old,
                     "- Independent review passed " + self.old, "- Independent review passed the set ZZ-02 " + self.old[:12],
                     "- Independent review passed ZZ-02 " + self.old[:20], "- Independent review passed ZZ-02 " + self.old.upper()):
            with self.subTest(line):
                self.commit((approvals.LOG, log + line + "\n"))
                (text,) = self.found()
                self.assertIn("does not count as an independent review", text)
        # A line that claims neither must not be turned into an approval.
        # A pass in other words with a short revision is one of them.
        self.commit((approvals.LOG, log + "- The third reviewer passed ZZ-02 at 558e477a.\n"))
        self.assertIn("does not count as a review or an approval", self.found()[0])
        self.commit((approvals.LOG, log + f"- Owner approved PR 65 at {self.old[:12]}.\n"))
        self.assertIn("does not count as an owner approval", self.found()[0])
        for line in ("- Owner approved PR 65 at 558e477 for zz-02.", "- Owner approved PR 01 at 558e477."):
            self.commit((approvals.LOG, log + line + "\n"))
            self.assertIn("does not count as an owner approval", self.found()[0])
        for line in ("- Independent review of ZZ-02 passed ", "- Owner aproved ZZ-02 ", "- The owner has not approved ZZ-02 "):
            with self.subTest(line):
                self.commit((approvals.LOG, log + line + self.old + "\n"))
                (text,) = self.found()
                self.assertIn("does not count as a review or an approval", text)
                self.assertNotIn("Write", text)
        for line in ("- " + full, "- Withdrawn 2026-01-01. " + full, "A review of ZZ-02 is planned.", "The reviewer passed the plan.",
                     "- Owner approved the added facade at 12345678 euros.", "- Owner approved PR 65 at 558e477.",
                     "- Owner approved pull request 65 at 558e477.", "- Owner approved pull request-77 at 558e477.", "- Owner approved PR 65 at 558e477 on dec-29.", "- Independent review passed pull-request 77 at 51b49cd.", "PR 65 (558e477) passed its checks. It lists ZZ-02.",
                     "- PR 65 at 558e477 passed its checks. It lists ZZ-02.", "- The third reviewer passed the plan at 558e477."):
            with self.subTest(line):
                self.commit((approvals.LOG, log + line + "\n"))
                self.assertEqual(self.found(), [])

    def test_text_outside_the_revision_that_readers_are_sent_to(self):
        """The approved notes may rely on a rule elsewhere. Its change leaves the revision alone, so it needs its own notice."""
        other, plain, apart = (f"05-Specifications/{n}.md" for n in ("Other", "Plain", "Apart"))
        rows = "| ZZ-03 | One | Two |\n\n| ZZ-04 | Three | Four |\n\n| ZZ-05 | Five | Six |\n"
        for note, change, expected in (
                ("See ZZ-03.", (other, "Two", "2"), "Other.md (changes ZZ-03), from Example"),
                ("See ZZ-03 to ZZ-05.", (other, "Four", "4"), "Other.md (changes ZZ-04), from Example"),
                ("See [[Plain|the note]].", (plain, "text", "words"), "Plain.md, from Example"),
                ("See [the note](Plain.md#part).", (plain, "text", "words"), "Plain.md, from Example"),
                ("See [[Plain]] and ZZ-03.", (apart, "text", "words"), None)):
            with self.subTest(note):
                self.git("checkout", "-q", "main")
                matrix = "\n".join(f"| ZZ-0{n} | [[Other]] | policy | - | - | [[Other-Cases]] |" for n in (3, 4, 5))
                example = "| ZZ-01 | Input | Outcome |\n| ZZ-02 | Other | Effect |\n\n" + note + "\n"
                self.commit((NOTE, example), (other, rows), (plain, "Some text.\n"), (apart, "Some text.\n"),
                            (MATRIX, self.matrix + "\n" + matrix), ("05-Specifications/Other-Cases.md", self.cases.replace(
                                "| outcome authority | ZZ-01 | Authorized input | S001 §1 requires receipt | Resend | Log lost |\n", "")
                             .replace("ZZ-02", "ZZ-03 ZZ-04 ZZ-05")))
                revision = approvals.load(self.root, "HEAD").attested("ZZ-02")
                self.approve(revision)
                self.git("checkout", "-qB", "task")
                self.edit(*change)
                self.assertEqual(approvals.load(self.root, "HEAD").attested("ZZ-02"), revision)
                if expected:
                    (text,) = self.found()
                    named = "changes" in expected
                    self.assertIn("The notes of ZZ-02 send readers to text" if named else "Lower priority: this change", text)
                    self.assertIn(expected + ".", text)
                    self.assertEqual("does not undo" in text, named)
                else:
                    self.assertEqual(self.found(), [])
        # The examples count as notes too. A note that the revision covers already has its own warning.
        for link_in, target, expected in (("05-Specifications/Cases.md", plain, "Plain.md, from Cases"), (NOTE, STUDY, None)):
            with self.subTest(target):
                self.git("checkout", "-q", "main")
                self.commit((link_in, (self.root / link_in).read_text() + f"\n\nSee [[{Path(target).stem}]].\n"))
                self.approve(approvals.load(self.root, "HEAD").attested("ZZ-02"))
                self.git("checkout", "-qB", "task")
                self.commit((target, (self.root / target).read_text() + "\nMore.\n"))
                (text,) = self.found()
                self.assertIn(expected or "does not cover the current text", text)
                self.assertEqual("Lower priority" in text, bool(expected))

    def prepare(self, note, *files):
        """Add this note to the example and start a task from it."""
        self.git("checkout", "-q", "main")
        self.commit((NOTE, "| ZZ-01 | Input | Outcome |\n| ZZ-02 | Other | Effect |\n\n" + note + "\n"), *files)
        self.git("checkout", "-qB", "task")

    def test_rows_that_the_approved_notes_name(self):
        """A shared table is covered row by row, so a named row outside the approval needs its own notice."""
        source = "09-Research-Governance/Source-Registry.md"
        gaps = "09-Research-Governance/Knowledge-Gaps.md"
        registry = (self.root / source).read_text()
        gap = (self.root / gaps).read_text() if (self.root / gaps).exists() else "# Gaps\n"
        row = "| S777 | [Law, 2020](https://example.org/law) | 2026-01-01 | 90 | verified | [[Example]] |"
        rule = "| ZZ-03 | [[Other]] | external | - | - | [[Other-Cases]] |"
        self.prepare("See ZZ-03, S001, S777 and G077.", (source, registry + "\n" + row + "\n"), (MATRIX, self.matrix + "\n" + rule + "\n"),
                     (gaps, gap + "\n| G077 | ZZ-03 | Open point | Proof |\n"))
        for path, old, new, expected in (
                (MATRIX, rule, rule.replace("external", "policy"), "Coverage-Matrix.md (row ZZ-03)"),
                (MATRIX, rule, rule.replace("| - | - |", "| - | ZZ-01 |"), "Coverage-Matrix.md (row ZZ-03)"),
                (source, row, row.replace("2020", "2021"), "Source-Registry.md (row S777)"),
                (source, row, row.replace("verified", "unverified"), "Source-Registry.md (row S777)"),
                (source, row, "", "Source-Registry.md (row S777)"),
                (gaps, "Open point", "Closed point", "Knowledge-Gaps.md (row G077)"),
                (gaps, "| G077", "| G078 | ZZ-01 | New point | Proof |\n| G077", "Knowledge-Gaps.md (row G078)"),
                (gaps, "| G077", "| G080 | * | New point | Proof |\n| G077", "Knowledge-Gaps.md (row G080)"),
                (gaps, "| G077", "| G079 | ZZ-09 | New point | Proof |\n| G077", None),
                (source, row, row.replace("[[Example]]", "[[Example]] Quashed on this point"), "Source-Registry.md (row S777)"),
                (MATRIX, rule, rule.replace("| ZZ-03 | ", "|ZZ-03|").replace("external", "policy"), "Coverage-Matrix.md (row ZZ-03)"),
                (source, row, row.replace("| 90 |", "| 30 |").replace("2026-01-01", "2026-02-02").replace("[[Example]]", "[[Example]], [[Other]] and [[Cases]]"), None),
                (source, row, row + "\n" + row.replace("S777", "S778"), None),
                # A row that the approval covers has its own warning.
                (source, "[Sample", "[Revised", None)):
            with self.subTest(new=new):
                self.edit(path, old, new)
                found = self.notices()
                self.assertEqual(len(found), bool(expected), found)
                if expected:
                    self.assertIn(expected + ".", found[0])
                self.git("reset", "-q", "--hard", "main")

    def notices(self, rule="ZZ-02"):
        logs = [approvals.read_log(self.root, t) for t in ("main", "HEAD")]
        return list(approvals.outside(self.root, "main", "HEAD", self.audit(), [rule], logs))

    def audit(self):
        """The approved rule set as it stands. Rows outside it are only compared, never judged."""
        return approvals.research.Audit(self.root, date.today())

    def test_decisions_that_the_approved_notes_rely_on(self):
        self.prepare("[[Decision-Log]] fixes the banks.")
        log = (self.root / approvals.LOG).read_text()
        decision, record = "\n## Two banks\n\nBE and FR.\n", f"\n## Review\n\nPassed.\n\n- Owner approved ZZ-02 {'a' * 64}\n"
        self.git("checkout", "-q", "main")
        self.commit((approvals.LOG, log + decision + record))
        for text, expected in ((log + decision.replace("FR", "MA") + record, "Two banks"), (log + record, "Two banks"),
                               (log + decision + record + "\n## Three banks\n\nAll.\n", "Three banks"),
                               (log + decision + record.replace("Passed", "Passed in part"), "Review"),
                               (log + decision + record + record.replace("Review", "Again").replace("a" * 64, "b" * 64), None),
                               (log + decision + record.replace("- Owner", "- Withdrawn 2026-01-01. Owner"), None),
                               ("# Decisions\n\nNew rule for all.\n" + log + decision + record, "text above the first decision"),
                               (log + "\n## Two banks\n\nMA.\n" + decision + record, "Two banks"),
                               (log + decision + "\n- Owner approved the use of a simulator.\n" + record, "Two banks"),
                               (log + decision.replace("BE and FR", "BE  and\nFR") + record, None)):
            with self.subTest(text=text):
                self.git("checkout", "-qB", "task", "main")
                self.commit((approvals.LOG, text))
                found = self.notices()
                self.assertEqual(len(found), bool(expected), found)
                if expected:
                    self.assertIn(f"Decision-Log.md ({expected}), from Example.", found[0])
        self.edit(approvals.LOG, "BE", "MA")
        self.assertTrue(self.notices())
        self.edit(NOTE, "[[Decision-Log]] fixes", "This fixes")
        self.assertEqual(self.notices(), [])

    def test_which_edits_deserve_attention(self):
        other = "05-Specifications/Plain.md"
        text = "# Plain\n\nThe bank waits as ZZ-01 says,\nfor S777\nfive days.\n\nNothing else.\n"
        cases = "05-Specifications/Cases.md"
        self.prepare("See [[Plain]] and S777.", (other, text), (cases, (self.root / cases).read_text() + "\nSee S001.\n"))
        for new, expected in ((text.replace("five", "six"), "Plain.md (mentions S777, ZZ-01), from Example"),
                              (text.replace("for S777", "for"), "Plain.md (mentions S777, ZZ-01), from Example"),
                              (text.replace("The bank waits as ZZ-01 says", "It waits"), "Plain.md (mentions S777, ZZ-01), from Example"),
                              # An approved rule, and one that only another approved note names, count as well.
                              (text.replace("else", "for ZZ-02"), "Plain.md (mentions ZZ-02), from Example"),
                              (text.replace("else", "for S001"), "Plain.md (mentions S001), from Example"),
                              (text.replace("else", "more"), "Lower priority"), (text + "\n\n", None),
                              (text.replace("The bank", "The  bank"), None)):
            with self.subTest(new=new):
                self.git("checkout", "-qB", "task", "main")
                self.commit((other, new))
                found = self.notices()
                self.assertEqual(len(found), bool(expected), found)
                if expected:
                    self.assertIn(expected, found[0])

    def test_shared_rules_without_an_id(self):
        """Approved notes also send readers to text that has no ID. Its change must not look unimportant."""
        other = "05-Specifications/Plain.md"
        text = "# Plain\n\n## Common\n\n1. Missing proof decides nothing.\n\n### Detail\n\nStop.\n\n## Rest\n\nNothing else.\n\n| Side | Debit |\n|---|---|\n| In | A |\n\nEnd.\n"
        self.prepare("See [[Plain]].", (other, text))
        with patch.dict(approvals.READS, {"Example": {"Plain": ("# ",)}}):
            self.edit(other, "Nothing else", "Nothing more")
            self.assertIn("Plain.md (changes shared text anywhere in it), from Example", self.notices()[0])
        with patch.dict(approvals.READS, {"Example": {"Plain": ("## Common", "| Side |")}}):
            for old, new, expected in (
                    ("nothing.", "nothing. Never do this.", "'Common'"), ("1. Missing proof decides nothing.\n", "", "'Common'"),
                    ("Stop.", "Go.", "'Common'"), ("## Common", "## Usual", "'Common'"), ("| A |", "| B |", "'Side'"),
                    ("| In | A |\n", "", "'Side'"), ("Nothing else", "Nothing more", None), ("End.", "Close.", None)):
                with self.subTest(new=new):
                    self.git("checkout", "-qB", "task", "main")
                    self.edit(other, old, new)
                    (found,) = self.notices()
                    self.assertIn(f"Plain.md (changes shared text under {expected}), from Example" if expected else
                                  "names no rule, source or gap that they use by its ID: Plain.md, from Example", found)

    def test_rule_sets_with_the_same_reason_share_one_notice(self):
        """Repeating one reason for every rule set hides the notices that differ."""
        other = "05-Specifications/Plain.md"
        self.prepare("See [[Plain]] and S777.", (other, "# Plain\n\nFive days under S777.\n\nNothing else.\n"))
        for old, new, start in (("Five", "Six", "The notes of ZZ-01, ZZ-02 send"), ("else", "more", "Lower priority: this change edits notes that the notes of ZZ-01, ZZ-02 link")):
            with self.subTest(new=new):
                self.git("checkout", "-qB", "task", "main")
                self.edit(other, old, new)
                (found,) = approvals.outside(self.root, "main", "HEAD", self.audit(), ["ZZ-01", "ZZ-02"], ("", ""))
                self.assertTrue(found.startswith(start), found)

    def test_a_listed_passage_counts_only_for_its_reader(self):
        """A note that only mentions the text must not borrow the entry of another note, and each reason keeps its own rules."""
        other = "05-Specifications/Plain.md"
        self.prepare("See [[Plain]] and S777.", (other, "# Plain\n\nFive days.\n\nNothing else.\n"),
                     ("05-Specifications/Other.md", "| ZZ-03 | In | Out |\n\nApply [[Plain]].\n"), ("05-Specifications/Early-Cases.md", "See [[Plain]].\n"),
                     ("05-Specifications/Zero-Cases.md", "See [[Plain]].\n"),
                     (MATRIX, self.matrix + "\n| ZZ-03 | [[Other]] | policy | - | - | [[Early-Cases]] [[Zero-Cases]] |\n"))
        with patch.dict(approvals.READS, {"Other": {"Plain": ("# ",)}}):
            for new, expected in (("else", "Lower priority: this change edits notes that the notes of ZZ-02 link"), ("for S777", "The notes of ZZ-02 send")):
                with self.subTest(new=new):
                    self.git("checkout", "-qB", "task", "main")
                    self.edit(other, "Nothing else", "Something " + new)
                    found = list(approvals.outside(self.root, "main", "HEAD", self.audit(), ["ZZ-02", "ZZ-03"], ("", "")))
                    self.assertEqual(len(found), 2)
                    for start in (expected, "The notes of ZZ-03 send"):
                        self.assertEqual(sum(text.startswith(start) for text in found), 1, found)

    def test_notes_of_the_rules_that_it_builds_on_count(self):
        """ZZ-02 depends on ZZ-01, so a note that only ZZ-01 sends readers to matters as well."""
        base, plain = "05-Specifications/Base.md", "05-Specifications/Plain.md"
        self.prepare("", (plain, "Some text.\n"))
        self.git("checkout", "-q", "main")
        self.commit((NOTE, "| ZZ-02 | Other | Effect |\n"), (base, "| ZZ-01 | Input | Outcome |\n\nSee [[Plain]].\n"),
                    (MATRIX, self.matrix.replace("| ZZ-01 | [[Example]]", "| ZZ-01 | [[Base]]")))
        self.git("checkout", "-qB", "task")
        self.commit((plain, "Other text.\n"))
        self.assertIn("Plain.md, from Base", self.notices()[0])

    def test_review_that_waits_for_an_answer(self):
        self.git("checkout", "-q", "main")
        line = f"- Independent review passed ZZ-02 {self.old}\n"
        self.commit((approvals.LOG, "# Decisions\n\n" + line))
        self.git("checkout", "-qB", "task")
        self.edit(NOTE, "Other", "Changed")
        (text,) = self.found()
        self.assertIn("The independent review of ZZ-02 does not cover", text)
        self.assertIn("Changed here: Example.md", text)
        self.assertIn("replace any question that the owner has not answered", text)
        self.commit((approvals.LOG, "# Decisions\n\n- Withdrawn 2026-01-01. " + line[2:]))
        self.assertEqual(self.found(), [])
        self.commit((approvals.LOG, "# Decisions\n"))
        self.assertIn("drops the independent review of ZZ-02", self.found()[0])
        # With an approval of the same text, one warning is enough.
        self.commit((approvals.LOG, "# Decisions\n\n" + line + line.replace("Independent review passed", "Owner approved")))
        (text,) = self.found()
        self.assertIn("The owner approval of ZZ-02", text)
        # An approval of other text says nothing about the review.
        approved = line.replace("Independent review passed", "Owner approved")
        current = approvals.load(self.root, "HEAD").attested("ZZ-02")
        self.commit((approvals.LOG, "# Decisions\n\n" + line + approved.replace(self.old, current)))
        text, new = self.found()
        self.assertIn("The independent review of ZZ-02", text)
        self.assertIn("This change records the owner's approval of ZZ-02", new)
        self.commit((approvals.LOG, "# Decisions\n\n" + line + approved.replace(self.old, "b" * 64)))
        self.assertEqual([t.split(" of ")[0] for t in self.found()], ["The independent review", "The owner approval"])
        # Lines that share only some revisions are checked on their own.
        self.commit((approvals.LOG, "# Decisions\n\n" + line + approved + approved.replace(self.old, current)))
        self.assertEqual([t.split(" ZZ-02")[0] for t in self.found()
                          if "does not cover" in t], ["The independent review of"])
        self.commit((approvals.LOG, "# Decisions\n\n" + line + line.replace(self.old, "b" * 64) + approved))
        self.assertEqual(sorted(t.split(" ZZ-02")[0] for t in self.found() if "does not cover" in t),
                         ["The independent review of", "The owner approval of"])
        # A new approval at a revision that only a review had is new.
        self.commit((approvals.LOG, "# Decisions\n\n" + line + approved))
        self.assertIn("This change records the owner approval", self.found()[0])
        self.git("reset", "-q", "--hard", "main")
        self.commit((approvals.LOG, "# Decisions\n\n" + line.replace("\n", " by a peer\n")))
        self.assertIn("does not count as an independent review", self.found()[0])

    def test_recorded_revisions_keep_their_meaning(self):
        """A change to how revisions are computed would undo every approval at once."""
        self.assertEqual(self.old, "a71dd3af8f6d95d2646997460aab4a8d8f45394dbc8c2b2267af9593ed5b7fd0")


class VerifiedRuleTests(TestCase):
    """Rules with a verification model rest on more files. The vault has the only complete example."""
    def test_verification_inputs_move_the_revision_and_are_named(self):
        root = Path(__file__).resolve().parents[1]
        rule = "REC-02"
        old, new = (approvals.research.Audit(root, date.today()) for _ in range(2))
        self.assertEqual(old.attested(rule), new.attested(rule))
        parts = new.verified_inputs(rule)
        self.assertLessEqual({"Verification-Model.md", "Public-Traces.md", "Reviewed-Scope.json", "Rules and cases"},
                             {name for name, *_ in parts})
        for i, (name, why, _) in enumerate(parts):
            other = parts[:i] + [(name, why, "changed")] + parts[i + 1:]
            with self.subTest(name), patch.object(new.verification, "parts", return_value=other):
                self.assertNotEqual(old.attested(rule), new.attested(rule))
                self.assertEqual(approvals.causes(old, new, rule), [f"{name}: {why}"])

    def test_shared_text_is_still_where_the_notice_looks(self):
        """If this fails, a note was reorganised or an entry is gone. Point READS at the text that the recorded note means."""
        notes = approvals.research.Audit(Path(__file__).resolve().parents[1], date.today()).notes
        for reader, parts in approvals.READS.items():
            for note, starts in parts.items():
                self.assertIn(f"[[{note}]]", notes[reader])
                for start in starts:
                    with self.subTest(reader=reader, note=note, start=start):
                        self.assertEqual(sum(line.startswith(start) for line in notes[note].splitlines()), 1)
                        self.assertGreater(len(approvals.passage(notes[note], start)), 20)
        # What each reader needs, in the words of the text, so that nobody can drop an entry unnoticed.
        common = tuple(f"{n}. " for n in range(1, 6))
        for reader, note, words in (
                *((r, "Business-Specifications", common) for r in (
                    "Account-Change-Basics", "Bank-Configuration", "Bank-Day", "Customer-Accounts", "Handed-Over-Cases", "Bank-Start", "Name-Check-Link", "Service-Setup", "Stolen-Key-Stop", "Delayed-Confirmation", "Message-Contracts", "Ordinary-Cases",
                    "Ordinary-Transfers", "Account-Contract", "Bank-Administrators", "First-Customers", "Payment-Notices", "Payment-View", "Signing-Keys", "Payment-Checks", "Payment-Exception-Basics", "Payment-Recovery")),
                *((r, "Ordinary-Transfers", ("B is the first instant", "calendar excluding")) for r in ("Bank-Configuration", "Message-Contracts", "Operational-Evidence", "Ordinary-Cases")),
                ("Account-Change-Basics", "Account-Holder-Events", ("Orders without valid consent",)), ("Account-Change-Basics", "Account-Lifecycle", ("Match a return",)),
                ("Account-Change-Basics", "Joint-Account-Events", ("Objection",)), ("Customer-Accounts", "Account-Holder-Events", ("A sent order that settles",)),
                *((r, "Stopped-Payments", ("How a stop ends",)) for r in ("Account-Change-Basics", "Ordinary-Transfers")), ("Ordinary-Transfers", "Stopped-Payments", ("Before sending",)),
                ("Customer-Accounts", "Account-Lifecycle", ("protected by law",)), ("Customer-Accounts", "Account-Mandates", ("Recording a power",)),
                ("Customer-Accounts", "Correspondent-Operations", ("| BE → MA |",)), ("Customer-Accounts", "Instant-Transfers", ("Investigation and accounting",)), ("Customer-Accounts", "Payment-Recovery", ("Ordinary recovery",)),
                ("Payment-Recovery", "Foreign-Exchange", ("| Into MA |",)), *((r, "Data-Leaks", ("Telling the supervisor", "Telling the person")) for r in ("Bank-Start", "Stolen-Key-Stop")), ("Name-Check-Link", "Data-Leaks", ("Telling the person",)), ("Payment-Notices", "Payment-Checks", ("What the customer is told",)), ("First-Customers", "Lost-Logins", ("risky time", "telephone number")),
                ("Message-Contracts", "Correspondent-Operations", ("| BE → MA |", "COR-05")),
                ("Corridor-Cases", "Correspondent-Operations", ("| BE → MA |",)), ("Corridor-Cases", "Foreign-Exchange", ("| Into MA |",)),
                ("Corridor-Cases", "Moroccan-Exchange-Controls", ("MAD-07", "Independent checks", "restricted EUR suspense")),
                ("Delayed-Confirmation", "Instant-Transfers", ("seven seconds",)), ("Delayed-Confirmation", "Payment-Recovery", ("Reconciliation",)),
                ("Message-Contracts", "Instant-Transfers", ("seven seconds",)), ("Message-Contracts", "Payment-Recovery", ("Ordinary recovery",)),
                ("Message-Trials", "Ledger-Trials", ("| BE → MA, €100 |", "10.80 MAD")), ("Message-Trials", "Bank-Adapter-Contract", ("ADP-07",)),
                ("Payment-Exception-Basics", "Message-Contracts", ("proves no money by itself",))):
            listed = " ".join(" ".join(approvals.passage(notes[note], start)) for start in approvals.READS.get(reader, {}).get(note, ()))
            for word in words:
                with self.subTest(reader=reader, note=note, word=word):
                    self.assertIn(word, listed)

    def test_no_instruction_to_use_other_text_is_left_out(self):
        """If this fails, a recorded note tells readers to use text without an ID. Add that text to READS for this note."""
        root = Path(__file__).resolve().parents[1]
        audit, named = approvals.research.Audit(root, date.today()), re.compile(approvals.research.RULE + r" in \[\[[^\]]*\]\]")
        for rule in {"MSG-09", "OPS-09", *approvals.recorded((root / approvals.LOG).read_text())}:
            scope = approvals.research.closure([rule], audit.dependencies)
            covered = {Path(name).stem for name, *_ in audit.inputs(rule) + audit.verified_inputs(rule)} | {Path(approvals.LOG).stem}
            for reader in {audit.defs[r] for r in scope} | {note for r in scope for note in approvals.example_notes(audit.matrix[r][-1])}:
                for note, sentence in self.instructions(named.sub("", audit.notes[reader])):
                    if note not in covered:
                        with self.subTest(rule=rule, reader=reader, note=note):
                            self.assertIn(note, approvals.READS.get(reader, {}), sentence)
        line = "- Owner approved PR 65 at 558e477 for yy-01."
        self.assertEqual([list(approvals.unclear(prose + line)) for prose in ("", "YY-01 is approved as well.\n")], [[], [line]])
        # Other wording, such as "as in [[Other]]", needs a reader.
        for text in ("Follow [[Other]].", "This follows [[Other]].", "Using [[Other]], count days.", "Applying [[Other]], count days.", "The clock in [[Other]] applies.",
                     "Apply ZZ-01 and the clock in [[Other]].", "Fixtures under [[Other]]."):
            self.assertEqual([n for n, _ in self.instructions(named.sub("", text))], ["Other"], text)
        for text in ("See [[Other]].", "Use ZZ-01 in [[Other]]."):
            self.assertEqual(list(self.instructions(named.sub("", text))), [], text)

    @staticmethod
    def instructions(text):
        """Yield each note that a sentence tells readers to use, with the sentence."""
        for sentence in re.split(r"(?<=[.!?])\s+|\n|\|", text):
            if re.search(r"\b(?:appl(?:y|ies|ied|ying)|follows?|(?:re-?)?us(?:e|es|ing)|comply|observe|governs?)\b|\b(?:under|per) \[\[", sentence, re.I):
                yield from ((note, sentence) for note in sorted(approvals.linked(sentence)))

    def test_only_its_own_checks_move_a_revision(self):
        """Books and Ordinary pin rows that MSG-09 never uses. Their state must not undo its approval, and its own state must."""
        root = Path(__file__).resolve().parents[1]
        old, new = (approvals.research.Audit(root, date.today()) for _ in range(2))
        checks = new.verification
        for table, key, moves in (("bindings", "O", False), ("coverage", "B", False), ("sources", "S321", False), ("bindings", "M", True),
                                  ("coverage", "P", True), ("sources", "S067", True)):
            self.assertIn(key, checks.baseline[table])
            with self.subTest(table=table, key=key), patch.dict(checks.baseline[table], {key: "changed"}):
                self.assertEqual(old.attested("MSG-09") != new.attested("MSG-09"), moves)
        model = checks.notes["Verification-Model"]
        for row, moves in (("| reject | O | SCT-04 |", False), ("| rejection | O | SCT-11 |", False), ("| item-identity | M | PRF-02 |", True),
                           ("Match a unique trigger", True)):
            self.assertEqual(model.count(row), 1)
            with self.subTest(row=row), patch.dict(checks.notes, {"Verification-Model": model.replace(row, row + " changed")}):
                self.assertEqual(old.attested("MSG-09") != new.attested("MSG-09"), moves)
        with patch.dict(checks.pins, O="changed"):
            self.assertEqual(old.attested("MSG-09"), new.attested("MSG-09"))
        with patch.dict(checks.pins, M="changed"):
            self.assertNotEqual(old.attested("MSG-09"), new.attested("MSG-09"))

    def test_every_check_of_a_covered_rule_moves_the_revision(self):
        """If this fails, somebody could weaken or delete a check of an approved rule while the approval stays valid."""
        root = Path(__file__).resolve().parents[1]
        audit = approvals.research.Audit(root, date.today())
        checks, model = audit.verification, audit.verification.notes["Verification-Model"]
        lines = model.splitlines()
        word, paths = re.compile(r"\b[A-Z]{1,4}-?\d+\b"), {}
        # Find each example in the raw note, so that this test does not share a mistake with the code that it checks.
        for key, (_, rule, note, trigger, _) in checks.data["Path"].items():
            (example,) = (line for line in checks.notes[note].splitlines() if line.startswith("|") and trigger in line and rule in word.findall(line))
            paths[key] = {rule, *word.findall(example)}

        def unnoticed(rule):
            """Yield each row that can change or go away without moving the revision, with every rule that it names in any way."""
            groups, scope = audit.verified_groups(rule), approvals.research.closure([rule], audit.dependencies)
            before = checks.fingerprint(groups, scope)
            for n, line in enumerate(lines):
                for other in ([line + " weaker"], []):
                    with patch.dict(checks.notes, {"Verification-Model": "\n".join(lines[:n] + other + lines[n + 1:])}):
                        if line and checks.fingerprint(groups, scope) == before:
                            cells = {cell.strip() for cell in line.split("|")}
                            yield line, set(word.findall(line)).union(*(paths[c] for c in cells & paths.keys())) & scope

        quiet = {rule: list(unnoticed(rule)) for rule in ("MSG-09", "CLR-08", "EXC-01", "SCT-06", "SCT-21")}
        for rule, rows in quiet.items():
            with self.subTest(rule=rule):
                self.assertEqual([line for line, named in rows if named], [])
        # The rows that an outside reviewer found, each with the sets that hold its rule, and rows of rules outside every set.
        for row, moves in (("| unsent | O | SCT-03 |", {"SCT-06", "SCT-21"}), ("| reject | O | SCT-04 |", {"SCT-06", "SCT-21"}),
                           ("| reject-send | O | SCT-11 |", {"SCT-06", "SCT-21"}), ("| cut | O | clearing | reject |", {"SCT-06", "SCT-21"}),
                           ("| original-reference | D | MSG-02 |", quiet.keys()), ("| service-replay | I | CLR-06 |", {"CLR-08", "SCT-06", "SCT-21"}),
                           ("| hold | X | ACC-02 |", {"SCT-06", "SCT-21"}), ("| repair-advice | X | COR-04 |", quiet.keys()),
                           ("| absent-credit | I | payee | unapplied |", {"SCT-06", "SCT-21"}), ("| serial-reject | C | funding |", {"SCT-06", "SCT-21"}), ("| double | O | SCT-20 |", set()), ("| export | X | MAD-04 |", set())):
            self.assertEqual(model.count(row), 1)
            with self.subTest(row=row):
                self.assertEqual({rule for rule, rows in quiet.items() if not any(line.startswith(row) for line, _ in rows)}, set(moves))
        # A check in another group also rests on its example and on its claim about a source.
        scope = approvals.research.closure(["SCT-21"], audit.dependencies)
        before = checks.fingerprint(audit.verified_groups("SCT-21"), scope)
        for table, key in ((checks.observed, "reject"), (checks.baseline["sources"], "S160")):
            with self.subTest(key=key), patch.dict(table, {key: "changed"}):
                self.assertNotEqual(checks.fingerprint(audit.verified_groups("SCT-21"), scope), before)

    def test_changed_checks_are_named_as_a_possible_cause(self):
        root = Path(__file__).resolve().parents[1]
        old, new = (approvals.research.Audit(root, date.today()) for _ in range(2))
        # A change to the checks may be what moved the revision, so an old stale state is not asserted.
        for code in ("", "scripts/spec_checks.py"):
            with self.subTest(code=code), patch.object(approvals, "load", side_effect=[new, old]), \
                    patch.object(approvals, "on_main", return_value=old.ready()), \
                    patch.object(approvals, "git", side_effect=lambda *a: code if a[-1] == "scripts" else ""), \
                    patch.object(approvals, "read_log", return_value="- Owner approved MSG-09 " + "a" * 64 + "\n"):
                (text,) = approvals.warnings(root, "base", "tree")
                self.assertEqual("alters how revisions are computed" in text, bool(code))
                self.assertEqual("It was already stale" in text, not code)
