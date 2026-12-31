"""Public tests for the count of approved rules in the first release."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

import release
import research
import test_research

KNOWN = {"ZZ-01", "ZZ-02", "R1"}


class ReleaseTests(TestCase):
    write, gov = test_research.HarnessTests.write, test_research.HarnessTests.gov

    def setUp(self):
        test_research.HarnessTests.setUp(self)
        self.listing("| One | ZZ-01 | ZZ-02 |")

    def listing(self, *rows):
        self.write(release.NOTE, "\n".join(["# List", "", release.HEADER, "|---|---|---|", *rows, "", "## Next", "", "ZZ-01 in prose"]))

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
        self.assertEqual(len(release.parts(good + "\n\nProse\n\n## Next\n\n| Other | ZZ-01 |\n", KNOWN)), 2)
        for text in (good.replace("|---|---|---|\n", ""), good.replace("\n| Two", "\n\n| Two"),
                     good.replace("\n| Two", "\n  | Two"), release.HEADER,
                     good.replace("\n| Two", "\nTwo"), good.replace("\n| Two", "\n\nTwo"),
                     good.replace("\n| Two", "\n<!-- | Two") + " -->", good.replace("\n| Two", "\n\n<!--\n\n| Two") + "\n-->",
                     good.replace("\n| Two", "\n\nProse\n\n| Two"), good + "\nProse", "<!--\n" + good + "\n-->"):
            with self.subTest(text), self.assertRaises(ValueError):
                release.parts(text, KNOWN)

    def test_a_missing_list_or_a_broken_vault_gives_no_number(self):
        self.gov("Coverage-Matrix", "# Empty")
        self.assertEqual(self.run_release()[0], 1)
        (Path(self.root) / release.NOTE).unlink()
        self.assertEqual(self.run_release()[0], 1)

    def test_prose_with_a_named_link_may_follow_the_table(self):
        text = "\n".join(["<!-- a note -->", release.HEADER, "|---|---|---|", "| One | ZZ-01 | |", "", "See [[A|b]] and [[C|d]].", "", "<!-- harmless -->"])
        self.assertEqual(len(release.parts(text, KNOWN)), 1)

    def test_it_counts_what_an_approval_covers_beyond_the_list(self):
        self.listing("| One | ZZ-02 | |")
        self.assertIn("also covers 1 rules that are not in the list", self.run_release()[1])
        self.approve("ZZ-01")
        self.assertIn("also covers 0 rules", self.run_release()[1])
        self.listing("| One | ZZ-02 | ZZ-01 |")
        self.write(release.LOG, "# Decisions\n")
        self.assertIn("also covers 0 rules", self.run_release()[1])

    def test_a_rule_that_no_table_of_the_specification_names_is_shown(self):
        """A rule approved after the specification was in no screen and no part, and only readers noticed."""
        self.listing("| One | ZZ-01 ZZ-02 | |")
        self.assertEqual(self.run_release()[0], 0)
        self.assertNotIn("functional specification", self.run_release()[1])
        for text, missing in (("| P1 | ZZ-01 |", "1 of the rules needed in full: ZZ-02."), ("| P1 | ZZ-01 to ZZ-02 |", "0 of the rules needed in full."),
                              ("| P1 | ZZ-01 |\n\nZZ-02 in prose", "1 of the rules needed in full: ZZ-02."),
                              ("Prose", "2 of the rules needed in full: ZZ-01 ZZ-02.")):
            with self.subTest(text):
                self.write(release.TRACES[1], text)
                self.assertIn("names " + missing, self.run_release()[1])
        self.write(release.TRACES[2], "| P2 | ZZ-01, ZZ-02 |")
        self.assertIn("names 0 of", self.run_release()[1])
        # A rule that is only recognised needs no screen.
        self.listing("| One | ZZ-01 | ZZ-02 |")
        self.write(release.TRACES[2], "| P2 | ZZ-01 |")
        self.assertIn("names 0 of", self.run_release()[1])

    def test_a_shorter_list_shows_next_to_main(self):
        self.assertIn("The list holds 1 and 1 rules in 1 parts. On main: unknown here.", self.run_release()[1])
        longer = "\n".join([release.HEADER, "|---|---|---|", "| One | ZZ-01 ZZ-02 | |", "| Two | | ZZ-03 |"]).encode()
        with patch.object(release.subprocess, "run", return_value=release.subprocess.CompletedProcess([], 0, longer)):
            self.assertIn("On main: 2 and 1 rules in 2 parts.", self.run_release()[1])

    def test_a_row_behind_a_heading_or_a_rule_in_a_name_gives_no_number(self):
        good = "\n".join([release.HEADER, "|---|---|---|", "| One | ZZ-01 | |", "| Two | ZZ-02 | |"])
        for text in (good.replace("\n| Two", "\n\n### More\n\n| Two"), good.replace("\n| Two", "\n\n## More\n\nTwo"),
                     good.replace("\n| Two", "\n### More\n| Two"), "| Two | | R1 |\n\n" + good,
                     good + "\n\n## Next\n\n<!-- | Three | R1 | | -->", good.replace("Two | ZZ-02 |", "Two ZZ-02 | |"),
                     good.replace("Two | ZZ-02 |", "R1 | |"), good + "\n\nR1 follows."):
            with self.subTest(text), self.assertRaises(ValueError):
                release.parts(text, KNOWN)

    def test_other_words_with_digits_and_a_heading_right_below_are_fine(self):
        good = "\n".join([release.HEADER, "|---|---|---|", "| One, T2 | ZZ-01 | |"])
        for text in (good + "\n\nT2, SHA-256 and ISO-20022 are no rules.", good + "\n## Next\n\nZZ-01",
                     "A comment starts with `<!--`.\n\n" + good,
                     good + "\n\n## Next\n\n| Step | Rules | Needed |\n|---|---|---|\n| 1 | ZZ-01 ZZ-02 | Review ZZ-01 |\n\n| Event | ZZ-02 |"):
            with self.subTest(text):
                self.assertEqual(len(release.parts(text, KNOWN)), 1)

    def test_a_swap_of_the_same_size_shows_against_main(self):
        self.listing("| One | ZZ-01 | |")
        other = "\n".join([release.HEADER, "|---|---|---|", "| One | ZZ-02 | |"]).encode()
        with patch.object(release.subprocess, "run", return_value=release.subprocess.CompletedProcess([], 0, other)):
            text = self.run_release()[1]
        self.assertIn("Added against main: ZZ-01", text)
        self.assertIn("Removed against main: ZZ-02", text)
        self.listing("| One | | ZZ-02 |", "| Two | ZZ-01 | |")
        with patch.object(release.subprocess, "run", return_value=release.subprocess.CompletedProcess([], 0, other)):
            self.assertIn("Moved to the other column against main: ZZ-02", self.run_release()[1])

    def test_it_names_the_recognised_rules_that_come_along(self):
        self.listing("| One | ZZ-02 | ZZ-01 |")
        self.assertIn("It also covers 1 open rules that the release only has to recognise: ZZ-01.", self.run_release()[1])
