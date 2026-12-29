"""Public probes for approvals that a change would undo. Every case uses a real temporary repository."""
from contextlib import redirect_stdout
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
        self.approve(approvals.load(self.root, "HEAD").attested("ZZ-02"))
        self.assertEqual(self.found(), [])
        self.approve("a" * 64)
        self.assertIn("records the approval, so check the revision", self.found()[0])

    def test_earlier_change_is_not_blamed_on_this_one(self):
        self.edit(NOTE, "Other", "Changed")
        self.git("branch", "-q", "-f", "main", "HEAD")
        self.commit(("README.md", "x"))
        (text,) = self.found()
        self.assertIn("already stale before this change", text)
        self.assertNotIn("Changed here", text)
        self.edit(NOTE, "Changed", "Other")
        self.assertEqual(self.found(), [])

    def test_removed_rule_and_unreadable_files(self):
        self.edit(MATRIX, "| ZZ-02 |", "| ZZ-03 |")
        self.edit(NOTE, "| ZZ-02 |", "| ZZ-03 |")
        self.edit("05-Specifications/Cases.md", "| ZZ-02 |", "| ZZ-03 |")
        self.assertIn("removes or leaves undefined", self.found()[0])
        self.git("rm", "-q", MATRIX)
        self.git("commit", "-qm", "broken")
        with redirect_stdout(StringIO()) as out:
            approvals.warn(self.root, "main", "HEAD")
        self.assertIn("WARNING: Approvals were not checked", out.getvalue())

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

    def test_repository_approvals_are_found(self):
        root = Path(__file__).resolve().parents[1]
        log = (root / approvals.LOG).read_text(encoding="utf-8")
        self.assertEqual(len(approvals.APPROVED.findall(log)), log.count("\n- Owner approved "))
