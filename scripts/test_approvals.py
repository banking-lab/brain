"""Public probes for approvals that a change would undo. Every case uses a real temporary repository."""
from contextlib import redirect_stdout
from datetime import date
from io import StringIO
import os
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

import approvals
import shift_left
import test_parallel
import test_research

NOTE = "05-Specifications/Example.md"
STUDY = "01-Research/Study.md"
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
            self.assertEqual(not found, renewed)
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
            self.assertEqual(out.getvalue(), "WARNING: Approvals and reviews were not checked: odd\n")

    def test_output_cannot_start_a_command(self):
        with patch.object(approvals, "warnings", return_value=["Caf\u00e9\r\n::error::50% off"]), \
                patch.dict(os.environ, GITHUB_ACTIONS="true"), redirect_stdout(StringIO()) as out:
            approvals.warn(self.root, "main", False)
        self.assertEqual(out.getvalue(), "WARNING: Caf\\xe9 ::error::50% off\n"
                         "::warning title=Approval or review::Caf\\xe9 ::error::50%25 off\n")

    def test_delivery_prints_it_and_goes_on(self):
        path = self.root / NOTE
        path.write_text(path.read_text().replace("Other", "Changed"), encoding="utf-8")
        self.git("add", "-A")
        path.write_text(path.read_text().replace("Changed", "Unstaged"), encoding="utf-8")
        for actions in ("true", ""):
            with patch.dict(os.environ, GITHUB_ACTIONS=actions), redirect_stdout(StringIO()) as out, \
                    self.assertRaisesRegex(ValueError, "Add a shift-left record"):
                shift_left.check_diff("main", True, self.root)
            self.assertIn("WARNING: The owner approval of ZZ-02 does not cover", out.getvalue())
            self.assertEqual("::warning title=" in out.getvalue(), actions == "true")
        with (self.root / shift_left.FINDINGS).open("w") as log:
            log.write(test_parallel.RECORD.format("Change the example rule").replace("a Disposition: b Evidence: c "
                      "Resume: d", "Undo an approval Disposition: Existing checks suffice. Evidence: [[Example]] "
                      "Resume: None"))
        self.git("add", shift_left.FINDINGS)
        with redirect_stdout(StringIO()) as out:
            shift_left.check_diff("main", True, self.root)
        self.assertIn("WARNING", out.getvalue())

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
        for line in ("- Independent review of ZZ-02 passed ", "- Owner aproved ZZ-02 ", "- The owner has not approved ZZ-02 "):
            with self.subTest(line):
                self.commit((approvals.LOG, log + line + self.old + "\n"))
                (text,) = self.found()
                self.assertIn("does not count as a review or an approval", text)
                self.assertNotIn("Write", text)
        for line in ("- " + full, "- Withdrawn 2026-01-01. " + full, "A review of ZZ-02 is planned.", "The reviewer passed the plan.",
                     "- Owner approved the added facade at 12345678 euros."):
            with self.subTest(line):
                self.commit((approvals.LOG, log + line + "\n"))
                self.assertEqual(self.found(), [])

    def test_text_outside_the_revision_that_readers_are_sent_to(self):
        """The approved notes may rely on a rule elsewhere. Its change leaves the revision alone, so it needs its own notice."""
        other, plain, apart = (f"05-Specifications/{n}.md" for n in ("Other", "Plain", "Apart"))
        rows = "| ZZ-03 | One | Two |\n\n| ZZ-04 | Three | Four |\n\n| ZZ-05 | Five | Six |\n"
        for note, change, expected in (
                ("See ZZ-03.", (other, "Two", "2"), "Other.md (ZZ-03), from Example"),
                ("See ZZ-03 to ZZ-05.", (other, "Four", "4"), "Other.md (ZZ-04), from Example"),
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
                    self.assertIn("The notes of ZZ-02 send readers to text", text)
                    self.assertIn(expected + ".", text)
                    self.assertIn("does not undo", text)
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
                self.assertEqual("send readers" in text, bool(expected))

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
        (text,) = self.found()
        self.assertIn("The independent review of ZZ-02", text)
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

    def test_state_of_other_checks_is_called_unrelated(self):
        """Books pins rows that MSG-09 never uses, yet one shared file holds the state of every check."""
        root = Path(__file__).resolve().parents[1]
        old, new = (approvals.research.Audit(root, date.today()) for _ in range(2))
        self.assertEqual(approvals.unrelated(old, new, "MSG-09"), [])
        for table, keys, expected in (
                ("bindings", "B", ["Books"]), ("coverage", "BX", ["Books", "Expanded corridor"]),
                ("bindings", "M", []), ("coverage", "BP", []), ("sources", "B", [])):
            baseline = {k: dict(v) if isinstance(v, dict) else v for k, v in old.verification.baseline.items()}
            baseline[table].update(dict.fromkeys(keys, "changed"))
            with self.subTest(table=table, keys=keys), patch.object(new.verification, "baseline", baseline):
                self.assertNotEqual(old.attested("MSG-09"), new.attested("MSG-09"))
                self.assertEqual(approvals.unrelated(old, new, "MSG-09"), expected)
                with patch.dict(new.verification.pins, P="changed"):
                    self.assertEqual(approvals.unrelated(old, new, "MSG-09"), [])
        approved = f"- Owner approved MSG-09 {old.attested('MSG-09')}\n"
        bindings = dict(old.verification.baseline["bindings"], B="changed")
        # A line that was stale before, or names a wrong revision, covers another text.
        # Nor may the checks themselves have changed, because both versions run the ones in this clone.
        for line, code, covered in ((approved, "", True), (approved, "scripts/spec_checks.py", False),
                                    ("- Owner approved MSG-09 " + "a" * 64 + "\n", "", False)):
            with self.subTest(covered=covered, code=code), patch.object(approvals, "load", side_effect=[new, old]), \
                    patch.object(approvals, "git", side_effect=lambda *a: code if a[-1] == "scripts" else ""), \
                    patch.object(approvals, "read_log", return_value=line), \
                    patch.dict(new.verification.baseline, bindings=bindings):
                (text,) = approvals.warnings(root, "base", "tree")
                self.assertEqual("Only the recorded state of other checks moved it (Books)" in text, covered)
                self.assertEqual("but the owner approval no longer counts" in text, covered)
