"""Public tests for the count of approved rules in the first release."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

import release
import research
import test_research


class ReleaseTests(TestCase):
    write, gov = test_research.HarnessTests.write, test_research.HarnessTests.gov

    def setUp(self):
        test_research.HarnessTests.setUp(self)
        self.listing("| One | ZZ-01 | ZZ-02 |")

    def listing(self, *rows):
        self.write(release.NOTE, "\n".join(["# List", "", release.HEADER, "|---|---|---|", *rows, "", "ZZ-01 in prose"]))

    def run_release(self, *args, reasons=()):
        out, err = StringIO(), StringIO()
        check = lambda audit, rule: ("0" * 64, list(reasons))
        with redirect_stdout(out), redirect_stderr(err), patch.object(research.Audit, "readiness", check):
            code = release.main(list(args), self.root)
        return code, out.getvalue() + err.getvalue()

    def approve(self, rule="ZZ-02", mark="- "):
        self.write(release.LOG, f"# Decisions\n\n{mark}Owner approved {rule} {'0' * 64}\n")

    def test_without_an_approval_nothing_counts(self):
        code, text = self.run_release()
        self.assertEqual(code, 0)
        self.assertIn("needed in full: 0 of 1 rules approved, 0%. Open for review 1, held up 0.", text)

    def test_an_approval_covers_its_prerequisites(self):
        self.approve()
        text = self.run_release("--rules")[1]
        self.assertIn("needed in full: 1 of 1 rules approved, 100%", text)
        self.assertIn("ZZ-01 approved\n", text)
        self.assertIn("ZZ-02 approved (recognised)", text)

    def test_an_approval_does_not_cover_what_builds_on_it(self):
        self.approve("ZZ-01")
        self.assertIn("ZZ-02 open for review", self.run_release("--rules")[1])

    def test_an_approval_that_no_longer_passes_does_not_count(self):
        self.approve()
        self.assertIn("0 of 1 rules approved", self.run_release(reasons=["missing owner approved for this revision"])[1])

    def test_a_withdrawn_approval_does_not_count(self):
        self.approve(mark="- Withdrawn: ")
        self.assertIn("0 of 1 rules approved", self.run_release()[1])

    def test_the_real_check_refuses_a_line_with_a_wrong_revision(self):
        self.approve()
        out = StringIO()
        with redirect_stdout(out):
            self.assertEqual(release.main([], self.root), 0)
        self.assertIn("0 of 1 rules approved", out.getvalue())

    def test_a_rule_waits_for_a_gap_of_its_prerequisite(self):
        self.gov("Knowledge-Gaps", "| G001 | ZZ-01 | Which policy? | Verify scope |")
        self.assertIn("ZZ-02 held up by G001", self.run_release("--rules")[1])

    def test_a_share_is_never_rounded_up(self):
        states = {"A": ("approved", []), "B": ("approved", []), "C": ("held up", ["G001"])}
        self.assertIn("66%", release.summary("Test", ["A", "B", "C"], states))

    def test_a_wrong_list_gives_no_number(self):
        for rows, reason in ((["| One | ZZ-09 | |"], "ZZ-09"),
                             (["| One | ZZ-01, ZZ-02 | |"], "unknown rule ZZ-01,"),
                             (["| One | ZZ-01 | |", "| Two | | ZZ-01 |"], "more than once"),
                             (["| One | ZZ-01 |"], "three cells"),
                             ([], "empty")):
            with self.subTest(reason):
                self.listing(*rows)
                code, text = self.run_release()
                self.assertEqual(code, 1)
                self.assertIn(reason, text)
                self.assertNotIn("%", text)

    def test_a_row_outside_the_table_gives_no_number(self):
        good = "\n".join([release.HEADER, "|---|---|---|", "| One | ZZ-01 | |", "| Two | ZZ-02 | |"])
        self.assertEqual(len(release.parts(good + "\n\nProse\n\n| Other | table |\n")), 2)
        for text in (good.replace("|---|---|---|\n", ""), good.replace("\n| Two", "\n\n| Two"),
                     good.replace("\n| Two", "\n  | Two"), release.HEADER):
            with self.subTest(text), self.assertRaises(ValueError):
                release.parts(text)

    def test_a_missing_list_or_a_broken_vault_gives_no_number(self):
        self.gov("Coverage-Matrix", "# Empty")
        self.assertEqual(self.run_release()[0], 1)
        (Path(self.root) / release.NOTE).unlink()
        self.assertEqual(self.run_release()[0], 1)
