"""Public infrastructure tests using only temporary synthetic notes."""
from contextlib import redirect_stdout
from datetime import date, timedelta
from io import StringIO
from unittest.mock import patch
import research
from review import cues, draft_questions
from pathlib import Path
import tempfile
import unittest

from decision_research import same_name
from research import Audit, SKILLS, closure


class DraftCueTests(unittest.TestCase):
    def test_booking_capacity_prompt_without_a_named_limit(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "Example.md"
            for line in ("Available EUR below principal", "Check available funds", "Consume matching hold"):
                path.write_text(line, encoding="utf-8")
                output = StringIO()
                with redirect_stdout(output):
                    draft_questions(path)
                self.assertIn("[capacity]", output.getvalue())
                self.assertIn("Replay at zero available", output.getvalue())

    def test_money_given_back_asks_for_other_ways_back(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "Draft.md"
            for line, found in (("Refund the payer once", True), ("The payable goes back to the deposit once", True),
                                ("If the answer fails, credit the payee once", True), ("Lift the hold once", True),
                                ("A refusal credits the €50 to the estate once", True), ("Send a monthly letter", False),
                                ("The bank repays €50", True), ("FR reverses the debit", True), ("The booking is undone", True), ("The payer has the money back", True),
                                ("MA reimburses the customer", True), ("The bank pays the €50 back", True), ("A rejection releases MAD 1,080", True), ("The hold is released", True),
                                ("Cancel the reservation", True), ("The bank undoes the transfer", True), ("A chargeback follows", True), ("The amount is restored to the balance", True), ("The first release has no screens", False),
                                ("The bank restores a copy of 09:00", False), ("A customer comes back to the branch", False), ("The payable is due", False)):
                path.write_text(line, encoding="utf-8")
                output = StringIO()
                with redirect_stdout(output):
                    draft_questions(path)
                self.assertIn("What if the money is already back?", output.getvalue())
                self.assertEqual("Money given back [no wording match" not in output.getvalue(), found, line)

    def test_authority_changes_and_collection(self):
        for word in ("revocation", "revoked", "irrevocability", "revoking"):
            self.assertIn("consent", cues(word))
        for word in ("set-off", "set off", "re-debit", "redebiting", "restitution"):
            self.assertIn("recovery", cues(word))
        self.assertNotIn("recovery", cues("debit or offset timestamp"))


class HarnessTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for name in SKILLS:
            self.write(f".agents/skills/{name}/SKILL.md", "Sample")
        self.write("07-Decisions/Decision-Log.md", "# Decisions")
        self.write("01-Research/Study.md", "[Sample](https://example.org/document#page=1)")
        self.write("05-Specifications/Example.md",
                   "| ZZ-01 | Input | Outcome |\n| ZZ-02 | Other | Effect |")
        self.cases = (
            "| Checks | Rules | Trigger | Expected evidence | Forbidden | Inconclusive if |\n"
            "|---|---|---|---|---|---|\n"
            "| outcome authority | ZZ-01 | Authorized input | S001 §1 requires receipt | Resend | Log lost |\n"
            "| outcome | ZZ-02 | Other input | Log refusal | Dispatch | No log |")
        self.write("05-Specifications/Cases.md", self.cases)
        self.source = "| S001 | [Sample](https://example.org/document) | 2026-01-01 | 30 | verified | Section 1 |"
        self.matrix = ("| ZZ-01 | [[Example]] | external | S001 | - | [[Cases]] |\n"
                       "| ZZ-02 | [[Example]] | policy | - | ZZ-01 | [[Cases]] |")
        self.gov("Source-Registry", self.source)
        self.gov("Coverage-Matrix", self.matrix)
        for name in ("Legal-Opinions", "Opinion-Challenges", "Legal-Scope", "Legal-Authorities", "Legal-Findings", "Blocker-Register", "Competing-Hypotheses", "Implementation-Evidence",
                     "Experiment-Plans", "Independent-Challenges", "Resolution-Attempts",
                     "Resolution-Questions", "Counterexample-Checks", "Discovery-Review",
                     "Configuration-Review", "Market-Comparison", "Research-Expansion", "Simulation-Review"):
            self.gov(name, "# Empty")
        self.gov("Evidence-Search", "# Empty")
        self.gov("Readiness-Dimensions", "# Empty")
        self.gov("Decision-Research", "# Empty")
        self.gov("Knowledge-Gaps", "# Empty")

    def write(self, name, text):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def gov(self, name, text):
        self.write(f"09-Research-Governance/{name}.md", text)

    def audit(self, day=1):
        return Audit(self.root, date(2026, 1, day))

    def test_report_counts_rules_that_wait_through_others(self):
        def report():
            with patch("research.ROOT", self.root), redirect_stdout(StringIO()) as output:
                research.main(["--as-of", "2026-01-01"])
            return output.getvalue()

        self.assertIn("\nRules named by an open gap: 0. Rules that wait only because they depend on one of these: 0.\n", report())
        self.gov("Knowledge-Gaps", "| G001 | ZZ-01 | Which policy? | Verify scope |\n| G002 | ZZ-02 | Which day? | Verify day |")
        text = report()
        self.assertRegex(text, r"G001 .*\| rules: 1 and 0 through them")
        self.assertIn("\nRules named by an open gap: 2. Rules that wait only because they depend on one of these: 0.", text)
        self.gov("Knowledge-Gaps", "| G001 | ZZ-01 | Which policy? | Verify scope |")
        # Another problem of a rule is no gap, and another gap has no part in what waits here.
        self.gov("Coverage-Matrix", self.matrix + "\n| R1 | [[Example]] | policy | - | - | - |")
        self.write("05-Specifications/Example.md", "| ZZ-01 | Input | Outcome |\n| ZZ-02 | Other | Effect |\n| R1 | Third | Effect |")
        self.gov("Knowledge-Gaps", "| G001 | ZZ-01 | Which policy? | Verify scope |\n| G002 | R1 | Which day? | Verify day |")
        self.assertRegex(report(), r"G001 .*\| rules: 1 and 1 through them(.|\n)*G002 .*\| rules: 1 and 0 through them")
        self.gov("Knowledge-Gaps", "| G001 | ZZ-01 | Which policy? | Verify scope |")
        text = report()
        self.assertRegex(text, r"G001 .*\| rules: 1 and 1 through them")
        self.assertIn("\nRules named by an open gap: 1. Rules that wait only because they depend on one of these: 1. Most depend on ZZ-01 (1).\n", text)

    def decision_fixture(self):
        self.gov("Knowledge-Gaps", "| G001 | ZZ-01 | Which policy? | Verify scope |")
        self.register()
        self.leads = (
            "| D001 | G001 | internal | local | Example | Input | E001 | Rule? | Found | assessed |\n"
            "| D002 | G001 | mechanism | authority | Cases | Authorized input | E001 | Consent? | Checked | assessed |\n"
            "| D003 | G001 | reframe | time | Example | Outcome | E001 | Before? | Earlier | assessed |\n"
            "| D004 | G001 | reframe | actor | Example | Other | E002 | Who? | Actor | assessed |")
        self.gov("Discovery-Review", self.leads)
        self.study = "| I001 | G001 | E006 | simulation | Test v1 | Counter | Local only |"
        self.plan = "| X001 | G001 | H001 H002 | I001 | reset | send | journal | forbidden | log loss | planned | - | - |"
        self.gov("Implementation-Evidence", self.study)
        self.gov("Experiment-Plans", self.plan)
        self.gov("Competing-Hypotheses", "\n".join(
            f"| H00{i} | G001 | E001 | Option {i} | Case | Risk | Scope | Cost | Failure | Limits |"
            for i in (1, 2)))
        layers = ["law", "guidance", "scheme", "operator", "standard", "bank", "bank"]
        self.search = "\n".join(
            f"| E{i:03} | G001 | {layer} | context | S{i:03} | 2026-01-01 | Issuer {i} | §1 | Local EUR | Leaves timing open |"
            for i, layer in enumerate(layers, 1)).replace("scheme | context", "scheme | discretion")
        self.gov("Evidence-Search", self.search)
        self.gov("Source-Registry", "\n".join([self.source] + [
            self.source.replace("S001", f"S{i:03}").replace("/document", f"/doc{i}")
            for i in range(2, 8)]))

    def assess(self, route="choice"):
        row = f"| G001 | {route} | - | Existing constraints | Scopes compared | No further conflict found | Timer choice |"
        self.gov("Decision-Research", row)
        revision = self.audit().decisions.revision("G001")
        self.gov("Decision-Research", row.replace("| - |", f"| {revision} |"))
        self.challenge()
        audit = self.audit()
        self.assertFalse(audit.errors)
        return audit.decisions.check("G001")[1]

    def decision_status(self):
        with patch.object(research, "ROOT", self.root), redirect_stdout(StringIO()):
            return research.main(["--as-of", "2026-01-01", "--decision", "G001"])

    def recheck(self, *records):
        self.gov("Source-Rechecks", "| Recheck | Reader | Result | Revision | Passages compared | Finding |\n|---|---|---|---|---|---|\n"
                 + "\n".join(records))

    def test_a_recheck_starts_the_interval_again_and_moves_no_revision(self):
        day = lambda n: Audit(self.root, date(2026, 1, 1) + timedelta(n))
        first = day(0)
        row = first.source_revision("S001")
        record = "| S001 2026-01-{} | Reader | {} | {} | Section 1 | Same edition |".format
        self.assertIn("S001", day(30).source_issues)
        self.recheck(record(21, "unchanged", row))
        for n, issue in ((30, None), (49, None), (50, "review due 2026-02-20")):
            audit = day(n)
            self.assertFalse(audit.errors)
            self.assertEqual(audit.source_issues.get("S001"), issue)
            self.assertEqual(audit.revision("ZZ-02"), first.revision("ZZ-02"))
        self.assertEqual(audit.due["S001"], "2026-02-20, last recheck 2026-01-21")
        for result, text in (("unavailable", row), ("withdrawn", row), ("unchanged", "a" * 64)):
            self.recheck(record(21, result, text))
            self.assertFalse(day(30).errors)
            self.assertEqual(day(30).source_issues["S001"], "review due 2026-01-31")
        self.assertEqual(day(30).old_rechecks, ["S001 2026-01-21"])
        # An older look cannot shorten the interval, and one from before the row's own date does nothing.
        self.recheck(record(21, "unchanged", row), record(11, "unchanged", row))
        self.assertNotIn("S001", day(49).source_issues)
        self.recheck(record(21, "unchanged", row).replace("2026-01-21", "2025-12-01"))
        self.assertEqual(day(29).source_issues, {})

    def test_an_edited_row_ends_its_rechecks(self):
        row = self.audit().source_revision("S001")
        self.recheck(f"| S001 2026-01-21 | Reader | unchanged | {row} | Section 1 | Same edition |")
        for old, new in (("Section 1", "Section 2"), ("[Sample]", "[Sample, second edition]"), ("2026-01-01", "2026-01-02"), ("| 30 |", "| 29 |")):
            self.gov("Source-Registry", self.source.replace(old, new))
            audit = self.audit(31)
            self.assertNotEqual(audit.source_revision("S001"), row)
            self.assertEqual(audit.old_rechecks, ["S001 2026-01-21"])
            self.assertIn("review due", Audit(self.root, date(2026, 2, 2)).source_issues["S001"])
        # A look at the text does not verify a source that was never verified.
        for state in ("imported", "superseded", "unavailable"):
            self.gov("Source-Registry", self.source.replace("verified", state))
            row = self.audit().source_revision("S001")
            self.recheck(f"| S001 2026-01-21 | Reader | unchanged | {row} | Section 1 | Same edition |")
            self.assertEqual(self.audit(30).source_issues["S001"], state)

    def test_a_changed_source_blocks_until_its_row_is_new(self):
        day = lambda n: Audit(self.root, date(2026, 1, n))
        row = day(1).source_revision("S001")
        record = "| S001 2026-01-{} | Reader | {} | {} | Section 1 | New edition |".format
        issue = "content changed, found 2026-01-11"
        # A wrongly copied revision and a later look that finds nothing new leave the block in place.
        for records in ([record(11, "changed", row)], [record(11, "changed", "a" * 64)],
                        [record(11, "changed", row), record(21, "unchanged", row)]):
            self.recheck(*records)
            self.assertFalse(day(22).errors)
            self.assertEqual(day(22).source_issues["S001"], issue)
            self.assertIn("S001 " + issue, day(22).blocks["ZZ-01"])
        for edit, blocked in ((("Section 1", "Section 2"), True), (("2026-01-01", "2026-01-11"), False)):
            self.gov("Source-Registry", self.source.replace(*edit))
            self.assertEqual("S001" in day(22).source_issues, blocked)
        self.gov("Source-Registry", self.source)
        # On the row's own day only the exact row can be told from one that was renewed that day.
        self.recheck(record("01", "changed", row))
        self.assertEqual(day(22).source_issues["S001"], "content changed, found 2026-01-01")
        self.recheck(record(11, "withdrawn", row))
        self.assertNotIn("S001", day(22).source_issues)

    def test_a_recheck_needs_its_facts(self):
        second = self.source.replace("S001", "S002").replace("example.org/document", "example.org/second")
        self.gov("Source-Registry", self.source + "\n" + second)
        row, other = self.audit().source_revision("S001"), self.audit().source_revision("S002")
        good = f"| S001 2026-01-02 | Reader | unchanged | {row} | Section 1 | Same edition |"
        self.recheck(good)
        self.assertFalse(self.audit(2).errors)
        for old, new in (("S001", "S999"), ("2026-01-02", "2026-01-03"), ("2026-01-02", "20260102"), (" 2026-01-02", ""),
                         ("unchanged", "same"), (row, row[:-1]), (row, other), ("Reader", "-"), ("Section 1", "-"), ("Same edition", "-"),
                         (" Same edition |", ""), ("| S001", " | S001"), ("| S001", "S001"), ("S001 2026-01-02", "-")):
            self.recheck(good.replace(old, new, 1))
            self.assertTrue(self.audit(2).errors, new)
        self.recheck(good, good)
        self.assertTrue(self.audit(2).errors)
        # A second slip in the same line, or a good row of that day, must not hide a line that the table does not hold.
        for bad in (good.replace("| S001", " | S001"), good.replace("| S001", "S001"), good.replace("| S001", "- S001")):
            for line in (bad.replace(row, row[:-1]), bad.replace(row, row.upper()), bad.replace("unchanged", "changed")):
                self.recheck(good, line)
                self.assertTrue(self.audit(2).errors, line)

    def test_source_form_marks(self):
        for mark, form in (("", None), (". Form: scan", {"scan"}), (". Form: scan amending", {"scan", "amending"}),
                           (" Form: text", {"text"})):
            self.gov("Source-Registry", self.source.replace("Section 1", "Section 1" + mark))
            audit = self.audit()
            self.assertFalse(audit.errors, mark)
            self.assertEqual(audit.forms.get("S001"), form)
        for mark in ("Form: Amending", "Form: amending, scan", "form: scan", "Form: scanned", "Form: scan. Later note", "Form:",
                     "Form: scan amending. Form: text", "Forms: amending", "Form; scan", "Form = scan", "(Form: scan)",
                     "Form: ammending", "Copy read, form: scan", "[note] Form: ammending", "Copy read; Form: ammending",
                     "- Form: ammending", "**Form:** scan", "Form, scan", "From: scan", "From: scan. Form: text",
                     "Form – amending. Form: text", "Form = ammending"):
            self.gov("Source-Registry", self.source.replace("Section 1", "Section 1. " + mark))
            found = [e.split("Found: ")[1] for e in self.audit().errors if "source form" in e]
            self.assertTrue(found and found[0] in "Section 1. " + mark, mark)
            self.assertTrue(mark == "Form:" or len(found[0]) > 7, mark)
        for phrase in ("Read from text layer", "Claim form: Annex II", "Applies from amending act 2026/1", "Form 12 only",
                       "Order form; see Annex", "Copy from scan service", "Unofficial form of the text"):
            self.gov("Source-Registry", self.source.replace("Section 1", phrase + ". Form: scan"))
            audit = self.audit()
            self.assertFalse(audit.errors, phrase)
            self.assertEqual(audit.forms["S001"], {"scan"})

    def test_pdf_links_without_an_extension(self):
        for url, listed in (("https://example.org/a.pdf", True), ("https://example.org/TXT/PDF/?uri=1", True),
                            ("https://example.org/document", False)):
            self.write("01-Research/Study.md", f"[Sample]({url})")
            self.gov("Source-Registry", self.source.replace("https://example.org/document", url))
            with redirect_stdout(StringIO()) as out:
                self.audit().print_forms({"S001"})
            self.assertEqual("no recorded form: S001" in out.getvalue(), listed, url)

    def test_new_gap_defaults_to_research(self):
        self.gov("Knowledge-Gaps", "| G001 | ZZ-01 | Which policy? | Verify scope |")
        route, flags = self.audit().decisions.check("G001")
        self.assertEqual(route, "research")
        self.assertIn("missing guidance investigation", flags)
        self.assertEqual(self.decision_status(), 2)
        self.assertTrue(any("--decision G001" in s for s in self.audit().readiness("ZZ-02")[1]))

    def test_choice_does_not_close_gap_or_approve_release(self):
        self.decision_fixture()
        self.assertFalse(self.assess())
        self.assertEqual(self.decision_status(), 0)
        self.assertIn("ZZ-01 G001", self.audit().readiness("ZZ-02")[1])
        self.assertIn("G001", self.audit().decisions.by_source["S007"])

    def test_distinct_bank_records_and_primary_layers(self):
        self.decision_fixture()
        for old, new in [("Issuer 7", "issuer 6"), ("S007", "S006"),
                         ("operator | context", "operator | pending"),
                         ("law | context", "law | searched"),
                         ("standard | context", "standard | unavailable"),
                         ("§1", "TBD")]:
            with self.subTest(old=old):
                self.gov("Evidence-Search", self.search.replace(old, new))
                self.assertTrue(self.assess())
                self.assertEqual(self.decision_status(), 2)

    def test_binding_and_conflicting_answers_cannot_be_escalated(self):
        self.decision_fixture()
        self.assertTrue(self.assess("conflict"))
        self.assertEqual(self.decision_status(), 2)
        self.gov("Evidence-Search", self.search.replace("law | context", "law | binding"))
        self.assertTrue(self.assess())
        self.gov("Evidence-Search", self.search.replace("law | context", "law | binding")
                 .replace("discretion", "context"))
        self.assertFalse(self.assess("requirement"))
        self.assertEqual(self.decision_status(), 2)
        self.gov("Evidence-Search", self.search.replace("bank | context", "bank | binding"))
        self.assertTrue(self.audit().errors)

    def test_decision_refresh_and_expiry(self):
        self.decision_fixture()
        self.assertFalse(self.assess())
        self.assertTrue(self.audit(31).decisions.check("G001")[1])
        self.gov("Evidence-Search", self.search.replace("§1", "§2"))
        self.assertEqual(self.decision_status(), 2)
        self.assertFalse(self.assess())
        self.gov("Knowledge-Gaps", "| G001 | ZZ-01 | Changed scope | Verify scope |")
        self.assertEqual(self.decision_status(), 2)
        self.assertFalse(self.assess())
        self.write("05-Specifications/Example.md",
                   "| ZZ-01 | Changed | Outcome |\n| ZZ-02 | Other | Effect |")
        self.assertEqual(self.decision_status(), 2)

    def test_invalid_or_unverified_searches(self):
        self.decision_fixture()
        for old, new in [("S003", "S999"), ("S003", "-"), ("G001", "G009"),
                         ("law", "other"), ("2026-01-01", "2026-01-02")]:
            with self.subTest(old=old):
                self.gov("Evidence-Search", self.search.replace(old, new))
                self.assertTrue(self.audit().errors)
        self.gov("Evidence-Search", self.search)
        p = self.root / "09-Research-Governance/Source-Registry.md"
        p.write_text(p.read_text().replace("verified", "imported"))
        self.assertTrue(self.assess())

    def register(self, kind="policy", state="explicit"):
        category = {"explicit": "bank", "binding": "regulation"}.get(state, "unresolved")
        ref = "E003" if state == "explicit" else "E001"
        self.setting = f"| K001 | G001 | primary | {category} | Local | {ref} | Early / Late | Time | No replay | No clock |"
        self.market = ("| M001 | G001 | K001 | E006 | Local | same | same | documented | Early |\n"
                       "| M002 | G001 | K001 | E007 | Local | same | unclear | silent | No timing |")
        self.gov("Configuration-Review", self.setting)
        self.gov("Market-Comparison", self.market)
        if state == "silent":
            self.gov("Simulation-Review", "| G001 | K001 | DEFER | - | - | - | - | No isolation | No live use | No history |")
        self.gov("Blocker-Register",
                 f"| G001 | {kind} | specification validation | Single order | {state} | "
                 "After comparison | New evidence | Unrelated work | Author |")

    def challenge(self, name="Reviewer", result="passed"):
        revision = self.audit().blockers.revision("G001")
        self.gov("Independent-Challenges",
                 f"| G001 | {name} | 2026-01-01 | {result} | {revision} | Replay risk in D003 | Compared both paths |")

    def questions_fixture(self, plans=1):
        self.gov("Legal-Scope", "| G001 | XX | - | Q001/timing | 2026-01-01 |")
        self.authority = "| E001 | G001 | XX | official | applicable | 2026-01-01 | Original law | - |"
        self.finding = "| Q001/timing/XX | G001 | qualified | E001 | Timing open | No rule for delay | Ruling |"
        self.gov("Legal-Authorities", self.authority)
        self.gov("Legal-Findings", self.finding)
        self.questions = (
            "| Q001 | G001 | legal | qualified | E001 | Is delay allowed? | Opinion | No default | No law | Counsel |\n"
            "| Q002 | G001 | financial | conditional | E002 E003 E004 E005 E006 E007 | Which balance? | Trace | No debit | No log | Inspect |")
        self.checks = "\n".join(
            f"| C{2*j+i:03} | G001 | Q002 | X{j+1:03} | H00{i} | Late result | Cap | Effect {i} | Risk {i} |"
            for j in range(plans) for i in (1, 2))
        self.gov("Resolution-Questions", self.questions)
        self.gov("Counterexample-Checks", self.checks)
        self.setting = self.setting.replace("| Local |", "| Q001 Local |")
        self.gov("Configuration-Review", self.setting)

    def work_fixture(self):
        self.decision_fixture()
        self.register("legal", "silent")
        self.gov("Evidence-Search", self.search.replace("discretion", "context"))
        self.studies = "\n".join([self.study] + [
            self.study.replace("I001", f"I00{i}").replace("simulation", method)
            for i, method in enumerate(("sandbox", "open-source", "integration-test"), 2)])
        self.gov("Implementation-Evidence", self.studies)
        self.questions_fixture()
        revision = self.audit().blockers.work_revision("G001")
        self.attempts = "\n".join(
            f"| A00{i} | G001 | {target} | 2026-01-01 | {status} | No control | Checked API | E006 | New build | {revision} |"
            for i, (target, status) in enumerate([("X001", "authorization"), ("I002", "limited"),
                                                  ("I003", "limited"), ("I004", "limited")], 1))
        self.attempts += (f"\n| A005 | G001 | Q001 | 2026-01-01 | limited | Checked law | "
                          f"Checked court index | E001 | New judgment | {revision} |")
        self.gov("Resolution-Attempts", self.attempts)

    def opinion_fixture(self, state="reasoned", reviewer="Peer", result="challenged"):
        self.work_fixture()
        self.opinion = (f"| Q001/XX | G001 | timing | {state} | Analyst | Debit | Duty applies | "
                        "Notice required | Move notice | Terms missing | Delay | Review clock |")
        self.gov("Legal-Opinions", self.opinion)
        digest = self.audit().blockers.interpretation.revision("G001")
        self.gov("Opinion-Challenges",
                 f"| V001 | G001 | {reviewer} | 2026-01-01 | {result} | {digest} | Later proof | Check times |")

    def test_opinion_never_substitutes_for_legal_support(self):
        self.opinion_fixture()
        audit = self.audit()
        self.assertFalse(audit.errors)
        self.assertIn("Q001/XX reasoned — Review clock", audit.decisions.check("G001")[1])
        with redirect_stdout(StringIO()) as output:
            self.assertFalse(audit.blockers.report("interpret", "G001"))
        self.assertIn("Independent research challenge: challenged", output.getvalue())
        self.assertIn("No qualified sign-off", output.getvalue())
        self.assertTrue(audit.readiness("ZZ-02")[1])

    def test_malformed_scope_with_existing_opinion_reports_error(self):
        self.opinion_fixture()
        for issue in ("Q001", "Q001/timing/extra"):
            self.gov("Legal-Scope", f"| G001 | XX | - | {issue} | 2026-01-01 |")
            self.assertIn("G001 invalid legal coverage scope", self.audit().errors)

    def test_opinion_needs_every_issue_and_a_distinct_alternative(self):
        self.opinion_fixture()
        for old, new in [("timing", "wrong"), ("timing", "timing timing"), ("XX", "YY"),
                         ("Notice required", "Duty applies"), ("reasoned", "approved"),
                         ("Terms missing", "-"), ("Duty applies", "E006 supports duty")]:
            self.gov("Legal-Opinions", self.opinion.replace(old, new))
            self.assertTrue(self.audit().errors, old)
        self.gov("Legal-Opinions", "# Empty")
        self.assertIn("Q001/XX missing interpretation", self.audit().decisions.check("G001")[1])

    def test_opinion_challenge_tracks_evidence_and_opposing_reasoning(self):
        self.opinion_fixture()
        for note, edited, original in [
                ("Legal-Opinions", self.opinion.replace("Notice required", "New objection"), self.opinion),
                ("Legal-Findings", self.finding.replace("Timing open", "Disputed"), self.finding),
                ("Resolution-Questions", self.questions.replace("delay", "delay ever"), self.questions)]:
            self.gov(note, edited)
            self.assertIn("missing or stale independent legal challenge",
                          self.audit().decisions.check("G001")[1])
            self.gov(note, original)

    def test_opinion_rejects_self_review_and_open_objections(self):
        own = "author cannot challenge own interpretation"
        for reviewer, result, flag in [("analyst", "challenged", own), ("Analyst.", "challenged", own),
                                       ("Independent analyst (agent)", "challenged", own),
                                       ("Peer", "revise", "independent objection remains open")]:
            self.opinion_fixture(reviewer=reviewer, result=result)
            self.assertIn(flag, self.audit().decisions.check("G001")[1])
        # Writing one of several opinions is enough.
        self.opinion_fixture(reviewer="Analyst")
        self.gov("Legal-Scope", "| G001 | XX YY | - | Q001/timing | 2026-01-01 |")
        self.gov("Legal-Opinions", self.opinion + "\n"
                 + self.opinion.replace("Q001/XX", "Q001/YY").replace("Analyst", "Other"))
        digest = self.audit().blockers.interpretation.revision("G001")
        self.gov("Opinion-Challenges",
                 f"| V001 | G001 | Analyst | 2026-01-01 | challenged | {digest} | Later proof | Check times |")
        self.assertIn(own, self.audit().blockers.interpretation.tasks("G001"))

    def test_opinion_cannot_turn_context_or_obligation_into_permission(self):
        self.opinion_fixture("permitted-discretion")
        self.gov("Legal-Findings", self.finding.replace("qualified", "supported"))
        self.gov("Resolution-Questions", self.questions.replace("qualified", "supported"))
        for layer in ("context", "binding", "discretion"):
            self.gov("Evidence-Search", self.search.replace("scheme | discretion", "scheme | context")
                     .replace("law | context", "law | " + layer))
            flags = self.audit().blockers.interpretation.tasks("G001")
            self.assertEqual(any("matching direct support" in flag for flag in flags), layer != "discretion")

    def test_direct_opinion_requires_current_authority_and_review(self):
        self.opinion_fixture("mandatory")
        self.gov("Legal-Findings", self.finding.replace("qualified", "supported"))
        self.gov("Resolution-Questions", self.questions.replace("qualified", "supported"))
        self.gov("Evidence-Search", self.search.replace("scheme | discretion", "scheme | context")
                 .replace("law | context", "law | binding"))
        digest = self.audit().blockers.interpretation.revision("G001")
        self.gov("Opinion-Challenges",
                 f"| V002 | G001 | Peer | 2026-01-01 | challenged | {digest} | Delay | Check proof |")
        with redirect_stdout(StringIO()):
            self.assertTrue(self.audit().blockers.report("interpret", "G001"))
            self.assertFalse(self.audit(31).blockers.report("interpret", "G001"))

    def test_legal_scope_requires_each_question_issue_and_jurisdiction(self):
        self.work_fixture()
        self.gov("Legal-Scope", "| G001 | XX YY | EU | Q001/timing Q001/proof | 2026-01-01 |")
        audit = self.audit()
        for flags in (audit.blockers.investigations.tasks("G001"), audit.blockers.work("G001")[0],
                      audit.blockers.documentary("G001"), audit.decisions.check("G001")[1]):
            self.assertIn("Q001/timing/YY assess separately", flags)
            self.assertIn("Q001/proof/XX assess separately", flags)
            self.assertIn("Q001/timing/XX verify applicable official authority for EU", flags)
        self.gov("Legal-Scope", "# Empty")
        self.assertIn("declare legal jurisdictions and issues", self.audit().blockers.legal.tasks("G001"))

    def test_url_path_is_not_a_rule_but_link_label_is(self):
        self.write("01-Research/Study.md", "[ABC-22](https://example.org/TAR-04.pdf)")
        errors = str(self.audit().errors)
        self.assertIn("undefined ABC-22", errors)
        self.assertNotIn("undefined TAR-04", errors)

    def test_shared_layer_only_applies_to_named_territories(self):
        self.work_fixture()
        for target in ("XX", "YY", "XX,YY"):
            self.gov("Legal-Scope", f"| G001 | XX YY | EU@{target} | Q001/timing | 2026-01-01 |")
            legal = self.audit().blockers.legal
            self.assertIn("EU", legal.areas("G001"))
            self.assertEqual("Q001/timing/XX verify applicable official authority for EU"
                             in legal.tasks("G001"), "XX" in target)
            self.assertIn("Q001/timing/YY assess separately", legal.tasks("G001"))
        for invalid in ("EU@", "EU@ZZ", "EU@XX,XX", "EU EU@XX", "XX@YY"):
            self.gov("Legal-Scope", f"| G001 | XX YY | {invalid} | Q001/timing | 2026-01-01 |")
            self.assertIn("G001 invalid legal coverage scope", self.audit().errors)

    def test_shared_law_and_bank_terms_cannot_replace_local_law(self):
        self.work_fixture()
        self.gov("Legal-Scope", "| G001 | XX | EU | Q001/timing | 2026-01-01 |")
        self.gov("Legal-Authorities", self.authority.replace("XX", "EU"))
        self.gov("Legal-Findings", self.finding.replace("E001", "E001 E006"))
        flags = self.audit().blockers.legal.tasks("G001")
        self.assertIn("Q001/timing/XX verify applicable official authority for XX", flags)
        self.assertIn("Q001/timing/XX link finding evidence in Q001", flags)
        self.gov("Legal-Authorities", self.authority.replace("E001", "E006"))
        self.assertTrue(self.audit().errors)

    def test_foreign_comparator_can_only_be_excluded(self):
        self.work_fixture()
        other = self.authority.replace("XX", "DE").replace(" - ", " Comparator only ")
        self.gov("Legal-Authorities", other)
        self.assertTrue(self.audit().errors)
        self.gov("Evidence-Search", self.search.replace("law | context", "law | excluded"))
        audit = self.audit()
        self.assertFalse(audit.errors)
        self.assertIn("Q001/timing/XX verify applicable official authority for XX",
                      audit.blockers.legal.tasks("G001"))

    def test_legal_currency_access_and_fallback(self):
        self.work_fixture()
        for old, new in [("official", "reproduction"), ("official", "index"),
                         ("official", "unavailable"), ("applicable", "historical")]:
            with self.subTest(new=new):
                row = self.authority.replace(old, new)
                self.gov("Legal-Authorities", row)
                flags = self.audit().blockers.legal.tasks("G001")
                self.assertIn("E001 document distinct alternative access and outcome", flags)
                self.gov("Legal-Authorities", row.replace(" - ", " Archive failed "))
                self.assertEqual(self.audit().blockers.legal.tasks("G001"),
                                 ["Q001/timing/XX verify applicable official authority for XX"])
        self.gov("Legal-Authorities", self.authority.replace("2026-01-01", "2025-12-31"))
        self.assertTrue(self.audit().errors)
        self.gov("Legal-Authorities", self.authority)
        self.assertTrue(self.audit(31).blockers.legal.tasks("G001"))

    def test_legal_limits_invalidate_reviews_and_block_promotion(self):
        self.work_fixture()
        b = self.audit().blockers
        self.assertFalse(b.legal.tasks("G001"))
        self.assertTrue(b.legal.tasks("G001", deciding=True))
        self.gov("Legal-Findings", self.finding.replace("qualified", "supported"))
        self.assertIn("Q001/timing/XX needs direct authority beyond context",
                      self.audit().blockers.legal.tasks("G001"))
        for state in ("conflict", "open"):
            self.gov("Legal-Findings", self.finding.replace("qualified", state))
            changed = self.audit().blockers
            self.assertTrue(changed.legal.tasks("G001"))
            self.assertNotEqual(changed.work_revision("G001"), b.work_revision("G001"))

    def test_legal_report_requires_supported_parent_and_current_direct_law(self):
        self.work_fixture()
        self.gov("Legal-Findings", self.finding.replace("qualified", "supported"))
        self.gov("Evidence-Search", self.search.replace("law | context", "law | binding")
                 .replace("discretion", "context"))
        self.assertIn("Q001 parent legal question remains unresolved",
                      self.audit().blockers.legal.tasks("G001", deciding=True))
        self.gov("Resolution-Questions", self.questions.replace("qualified", "supported"))
        with redirect_stdout(StringIO()):
            self.assertTrue(self.audit().blockers.report("legal", "G001"))
            self.gov("Legal-Authorities", self.authority.replace("official", "index"))
            self.assertFalse(self.audit().blockers.report("legal", "G001"))

    def test_named_legal_option_requires_usable_authority_and_stays_scoped(self):
        self.work_fixture()
        self.gov("Evidence-Search", self.search.replace("discretion", "context")
                 .replace("scheme | context", "law | option:K002"))
        option = self.authority.replace("E001", "E003")
        self.gov("Legal-Authorities", self.authority + "\n" + option)
        self.assertFalse(self.audit().blockers.legal.tasks("G001"))
        self.gov("Legal-Findings", self.finding.replace("E001", "E003"))
        self.assertIn("Q001/timing/XX verify applicable official authority for XX",
                      self.audit().blockers.legal.tasks("G001"))
        self.gov("Legal-Findings", self.finding)
        self.gov("Legal-Authorities", self.authority + "\n" +
                 option.replace("official", "reproduction").replace(" - ", " Archive failed "))
        self.assertIn("E003 cannot establish binding authority or discretion",
                      self.audit().blockers.documentary("G001"))

    def test_incomplete_legal_claim_blocks_questions_and_legal_report(self):
        self.work_fixture()
        for field in ("Issuer 1", "§1", "Local EUR", "Leaves timing open"):
            with self.subTest(field=field):
                self.gov("Evidence-Search", self.search.replace(field, "TBD", 1))
                b = self.audit().blockers
                self.assertIn("E001 complete legal issuer, locator, scope and finding",
                              b.investigations.tasks("G001"))
                self.assertIn("Q001/timing/XX verify applicable official authority for XX",
                              b.legal.tasks("G001", deciding=True))

    def simulation_fixture(self):
        self.work_fixture()
        self.gov("Knowledge-Gaps", "| G001 | ZZ-01 ZZ-02 | Which policy? | Verify scope |")
        self.gov("Configuration-Review", self.setting +
                 "\n| K002 | G001 | related | regulation | Fixed | E001 | Constraint | Time | No replay | No clock |")
        self.assessment = ("| G001 | K001 | EXPERIMENTAL_CONFIGURABLE | ZZ-02 | X001 | "
                           "EARLY=H001 LATE=H002 | K002 | Local isolated | No live use | Lost trace |")
        self.gov("Simulation-Review", self.assessment)
        self.profiles = ("| ZZ-01 | Input | Outcome |\n| ZZ-02 | Other | EARLY or LATE |\n\n"
                         "| Setting | Run | Bank | Profile version | Scope | Variant |\n"
                         "| K001 | First | A | A1 | Shared | EARLY |\n"
                         "| K001 | Second | A | A2 | Shared | LATE |")
        self.write("05-Specifications/Example.md", self.profiles)
        self.write("05-Specifications/Cases.md", self.cases.replace("Other input | Log refusal", "A1 | EARLY refusal") +
                   "\n| outcome | ZZ-02 | A2 | LATE pass | Dispatch | No log |")

    def dimension_fixture(self):
        self.simulation_fixture()
        self.boundaries = (
            "| G001/ZZ-01 | Q001 | fixed | Authorized input | Retry | One | Replay | Lost trace |\n"
            "| G001/ZZ-02 | Q002 | profile | A1 | Swap timing | Check refusal | Live use | No profile |")
        self.gov("Readiness-Dimensions", self.boundaries)
        self.write("05-Specifications/Cases.md", self.cases.replace(
            "outcome authority", "outcome authority logging tracing monitoring audit privacy proof").replace(
            "Other input | Log refusal", "A1 | EARLY refusal") +
            "\n| outcome recovery | ZZ-02 | A2 | LATE pass once after recovery | Repeat | No log |")

    def dimension_status(self, expected=2):
        with patch.object(research, "ROOT", self.root), redirect_stdout(StringIO()) as out:
            self.assertEqual(research.main(["--as-of", "2026-01-01", "--status", "ZZ-02"]), expected)
        return out.getvalue()

    def test_conditional_coverage_never_clears_legal_or_release_gates(self):
        self.dimension_fixture()
        report = self.dimension_status(0)
        self.assertIn("Assessment records: COMPLETE", report)
        self.assertIn("ZZ-02 G001", self.audit().readiness("ZZ-02")[1])
        for label in ("completeness: CONDITIONAL", "2/2 rules", "readiness: DESIGN ONLY",
                      "certainty: G001 OPEN", "Release: BLOCKED"):
            self.assertIn(label, report)
        self.gov("Readiness-Dimensions", self.boundaries.splitlines()[1])
        self.assertIn("unassessed boundary G001/ZZ-01", self.dimension_status())

    def test_missing_finding_or_unassessed_scope_cannot_pass_status(self):
        self.assertIn("UNASSESSED", self.dimension_status())
        self.dimension_fixture()
        self.gov("Legal-Findings", "# Empty")
        self.assertIn("Assessment records: INCOMPLETE", self.dimension_status())

    def test_simulation_controls_independent_of_case_coverage(self):
        self.dimension_fixture()
        self.write("05-Specifications/Example.md", self.profiles.replace("A2", "B2"))
        report = self.dimension_status()
        self.assertIn("completeness: CONDITIONAL", report)
        self.assertIn("readiness: INCOMPLETE", report)
        self.assertIn("B2 needs its variant", report)

    def test_boundary_rejects_wrong_rule_question_mode_and_case(self):
        self.dimension_fixture()
        for old, new in [("G001/", "G099/"), ("ZZ-01", "ZZ-99"), ("Q002", "Q099"),
                         ("fixed", "profile"), ("profile | A1", "input | A1"),
                         ("fixed", "input"), ("A1", "A"), ("A1", "EARLY refusal"),
                         ("Lost trace", "-")]:
            self.gov("Readiness-Dimensions", self.boundaries.replace(old, new))
            self.assertTrue(self.audit().errors, old)

    def test_conditional_input_is_not_a_profile(self):
        self.dimension_fixture()
        self.gov("Simulation-Review", "")
        self.register("legal", "incomplete")
        self.write("05-Specifications/Example.md", self.profiles.split("\n\n")[0])
        self.gov("Readiness-Dimensions", self.boundaries.replace("profile | A1", "input | A1"))
        report = self.dimension_status(0)
        self.assertIn("ZZ-02 input", report)
        self.assertIn("certainty: G001 OPEN", report)
        self.assertIn("Release: BLOCKED", report)

    def test_silent_question_needs_isolation_decision_or_deferral(self):
        self.work_fixture()
        self.assertFalse(self.audit().blockers.simulation.tasks("G001"))
        self.gov("Simulation-Review", "")
        b = self.audit().blockers
        self.assertIn("assess isolation", " ".join(b.work("G001")[0]))
        self.assertIn("assess isolation", " ".join(b.resolution("G001")[1]))

    def test_a_deferred_legal_question_is_asked_for_no_software(self):
        """Nobody can test who bears a loss under the law, so such a gap could never reach a clean stop."""
        asked = lambda: " ".join(self.audit().blockers.work("G001")[0])
        words = ("sandbox", "open-source", "integration-test", "implementation evidence", "comparable experiments")
        self.work_fixture()
        self.gov("Implementation-Evidence", "")
        self.gov("Experiment-Plans", "")
        self.gov("Resolution-Attempts", "")
        text = asked()
        for word in words:
            self.assertNotIn(word, text)
        self.assertIn("Q001", text)
        self.gov("Competing-Hypotheses", "")
        self.assertIn("compare at least two distinct alternatives", asked())
        # Without the recorded reason, for another kind of question, or once a study exists, the searches stay due.
        deferred = (self.root / "09-Research-Governance/Simulation-Review.md").read_text()
        self.gov("Simulation-Review", "")
        self.assertIn("sandbox", asked())
        self.register("policy", "silent")
        self.assertIn("sandbox", asked())
        self.register("legal", "silent")
        self.write("09-Research-Governance/Simulation-Review.md", deferred)
        self.assertNotIn("sandbox", asked())
        self.gov("Implementation-Evidence", self.study)
        self.assertIn("sandbox", asked())
        # A document that was only read is no trial, but its attempt stays due. Together with a trial the searches are due again.
        read = self.study.replace("simulation", "reference")
        self.gov("Implementation-Evidence", read)
        self.assertNotIn("sandbox", asked())
        self.assertIn("I001", asked())
        for method in ("sandbox", "open-source", "integration-test", "support", "controlled"):
            self.gov("Implementation-Evidence", read + "\n" + self.study.replace("I001", "I002").replace("simulation", method))
            self.assertIn("comparable experiments", asked())
        self.gov("Implementation-Evidence", "")
        self.assertNotIn("sandbox", asked())
        blockers = self.audit().blockers
        self.assertTrue(blockers.law_only("G001"))
        for change in (lambda b: b.plans["G001"].update(X001="planned"),
                       lambda b: b.simulation.rows.update(G001=b.simulation.rows["G001"]._replace(disposition="EXPERIMENTAL_CONFIGURABLE")),
                       lambda b: b.simulation.rows.update(G001=b.simulation.rows["G001"]._replace(variants="A=H001")),
                       lambda b: b.investigations.questions["G001"].update(Q009=next(iter(
                           b.investigations.questions["G001"].values()))._replace(kind="behavior"))):
            blockers = self.audit().blockers
            change(blockers)
            self.assertFalse(blockers.law_only("G001"))

    def test_isolation_never_grants_production_or_legal_authority(self):
        self.simulation_fixture()
        a = self.audit()
        self.assertFalse(a.errors)
        with redirect_stdout(StringIO()):
            self.assertTrue(a.blockers.report("simulation", "G001"))
        self.assertEqual(a.blockers.configuration.settings["G001"]["K001"].kind, "unresolved")
        self.assertIn("unresolved legal interpretation", a.blockers.resolution("G001")[1])
        self.assertIn("ZZ-02 G001", a.readiness("ZZ-02")[1])

    def test_simulation_cannot_replace_controls_or_select_unplanned_variants(self):
        self.simulation_fixture()
        for old, new in [("K002", "K001"), ("EARLY=", "DEFAULT="), ("H002", "H003"),
                         ("H001", "H002"), ("X001", "X002"), ("ZZ-02", "ZZ-01")]:
            self.gov("Simulation-Review", self.assessment.replace(old, new))
            self.assertTrue(self.audit().blockers.simulation.tasks("G001"), old)
        self.gov("Simulation-Review", self.assessment.replace("EXPERIMENTAL_CONFIGURABLE", "BANK_CONFIGURABLE"))
        self.assertTrue(self.audit().errors)

    def test_simulation_requires_paired_profiles_and_versioned_cases(self):
        self.simulation_fixture()
        rev = self.audit().blockers.work_revision("G001")
        for old, new in [("Second", "First"), ("A2", "A1"), ("A2", "B2"), ("A2 | Shared", "A2 | Other"),
                         ("Shared | EARLY", "Shared | AUTO")]:
            self.write("05-Specifications/Example.md", self.profiles.replace(old, new))
            b = self.audit().blockers
            self.assertTrue(b.simulation.tasks("G001"), old)
            self.assertNotEqual(rev, b.work_revision("G001"))
        self.write("05-Specifications/Example.md", self.profiles)
        self.write("05-Specifications/Cases.md", self.cases)
        self.assertTrue(self.audit().blockers.simulation.tasks("G001"))

    def expansion_fixture(self):
        self.work_fixture()
        self.gov("Market-Comparison", self.market.replace("same | same", "same | different"))
        entries = [
            ("domestic", "Home", "E006"), ("peers", "Peer", "E007"),
            ("footprint", "Areas/1/0", "E003"), ("language", "fr", "E006"),
            ("mechanism", "D002", "E001"), ("history", "Edition comparison", "E006"),
            ("authority", "Ombudsman", "E002"), ("stop", "Issue", "E001")]
        self.steps = "\n".join(
            f"| P{i:03} | G001 | {stage} | {target} | {ref} | 2026-01-01 | produit / limite | No match | checked |"
            for i, (stage, target, ref) in enumerate(entries, 1))
        self.areas = ("| Area | Rows | Lead | Limits | Search | Kind | Language | Depth |\n"
                      "| Home | 1 | [Source](https://example.org/doc6) S006 | Timing | limite | country | fr | terms |")
        self.write("01-Research/Areas.md", self.areas)
        self.gov("Research-Expansion", self.steps)

    def test_two_silent_banks_cannot_stop_or_escalate(self):
        self.expansion_fixture()
        self.gov("Research-Expansion", "# Missing")
        b = self.audit().blockers
        for flags in (b.documentary("G001"), b.work("G001")[0], b.resolution("G001")[1]):
            self.assertIn("expand footprint", " ".join(flags))
        for cmd in ("expand", "sufficiency"):
            out = StringIO()
            with redirect_stdout(out):
                self.assertFalse(b.report(cmd, "G001"))
            self.assertNotIn("Pause repeated searches", out.getvalue())

    def test_expansion_coverage_cannot_settle_legal_question(self):
        self.expansion_fixture()
        a = self.audit()
        self.assertFalse(a.errors)
        self.assertFalse(a.blockers.documentary("G001"))
        self.assertIn("unresolved legal interpretation", a.blockers.resolution("G001")[1])
        out = StringIO()
        with redirect_stdout(out):
            self.assertTrue(a.blockers.report("expand", "G001"))
        self.assertIn('"produit" "limite"', out.getvalue())
        self.assertIn("'terms': 1", out.getvalue())

    def test_expansion_area_identity_freshness_and_revision(self):
        self.expansion_fixture()
        rev = self.audit().blockers.work_revision("G001")
        for areas in ("", self.areas + "\n" + self.areas, self.areas.replace("S006", "S005"),
                      self.areas.replace("fr", "-"), self.areas.replace("terms", "bank")):
            self.write("01-Research/Areas.md", areas)
            b = self.audit().blockers
            self.assertTrue(b.expansion.tasks("G001"))
            self.assertNotEqual(rev, b.work_revision("G001"))
        self.write("01-Research/Areas.md", self.areas)
        self.assertTrue(self.audit(31).blockers.expansion.tasks("G001"))

    def test_expansion_reopens_for_new_leads_editions_and_weak_comparisons(self):
        self.expansion_fixture()
        for old, new in [("Peer | E007", "Peer | E006"), ("D002", "D003"),
                         ("produit / limite", "produit"), ("checked", "open"),
                         ("Areas/1/0", "Areas/1/1"), ("Ombudsman | E002", "Ombudsman | E006")]:
            self.gov("Research-Expansion", self.steps.replace(old, new))
            self.assertTrue(self.audit().blockers.expansion.tasks("G001"), old)
        self.gov("Research-Expansion", self.steps)
        self.gov("Evidence-Search", self.search.replace("discretion", "context").replace("Issuer 7", "Issuer 6"))
        self.assertIn("compare editions", " ".join(self.audit().blockers.documentary("G001")))
        self.gov("Discovery-Review", self.leads + "\n" + self.leads.splitlines()[1].replace("D002", "D005"))
        self.assertIn("expand mechanism D005", " ".join(self.audit().blockers.documentary("G001")))

    def test_expansion_respects_scope_and_reopens_on_later_search(self):
        self.expansion_fixture()
        narrow = self.steps.replace("Areas/1/0", "Scope restricted to domestic law").splitlines()
        narrow[2] = narrow[2].replace("checked", "bounded")
        self.gov("Research-Expansion", "\n".join(narrow))
        self.assertFalse(self.audit().blockers.expansion.tasks("G001"))
        narrow[3] = narrow[3].replace("2026-01-01", "2026-01-02")
        self.gov("Research-Expansion", "\n".join(narrow))
        self.assertIn("reassess stop", " ".join(self.audit(2).blockers.documentary("G001")))

    def test_expansion_rejects_unlinked_and_future_entries(self):
        self.expansion_fixture()
        for old, new in [("E006", "E999"), ("2026-01-01", "2026-01-02"),
                         ("checked", "bounded"), ("stop", "unknown")]:
            self.gov("Research-Expansion", self.steps.replace(old, new))
            self.assertTrue(self.audit().errors)

    def test_configuration_distinguishes_market_coverage_from_matching_answers(self):
        self.decision_fixture()
        config = self.audit().blockers.configuration
        self.assertEqual(config.banks("G001", "K001"), 2)
        self.assertEqual(config.banks("G001", "K001", True), 1)
        self.gov("Market-Comparison", self.market.replace("same | same", "same | different"))
        self.assertEqual(self.audit().blockers.configuration.banks("G001", "K001", True), 0)
        self.gov("Evidence-Search", self.search.replace("Issuer 7", "ISSUER  6"))
        self.assertEqual(self.audit().blockers.configuration.banks("G001", "K001"), 1)

    def test_missing_market_work_blocks_choice_even_with_independent_challenge(self):
        self.decision_fixture()
        self.gov("Market-Comparison", self.market.splitlines()[0])
        self.assertTrue(self.assess())
        self.assertEqual(self.decision_status(), 2)
        self.gov("Market-Comparison", self.market.replace("silent", "investigate"))
        self.assertIn("M002 investigate", " ".join(self.assess()))

    def test_classified_questions_cannot_disappear_or_imply_permission(self):
        self.work_fixture()
        self.gov("Configuration-Review", self.setting.replace("Q001 ", ""))
        self.assertIn("Q001 classify", " ".join(self.audit().blockers.work("G001")[0]))
        self.gov("Configuration-Review", self.setting.replace("unresolved", "bank"))
        flags = self.audit().blockers.configuration.tasks("G001")
        self.assertIn("qualified legal question", " ".join(flags))
        self.assertIn("lacks bank discretion", " ".join(flags))

    def test_scoped_option_does_not_authorize_primary_or_sibling_setting(self):
        self.decision_fixture()
        self.gov("Evidence-Search", self.search.replace("discretion", "option:K002"))
        related = self.setting.replace("K001", "K002").replace("primary", "related")
        self.gov("Configuration-Review", self.setting + "\n" + related)
        extra = self.market.replace("K001", "K002").replace("M00", "M01")
        self.gov("Market-Comparison", self.market + "\n" + extra)
        flags = self.assess()
        self.assertIn("K001 lacks bank discretion", " ".join(flags))
        self.assertNotIn("K002 lacks", " ".join(flags))
        self.assertEqual(self.decision_status(), 2)
        self.gov("Configuration-Review", self.setting + "\n" + related.replace("K002", "K003"))
        self.gov("Market-Comparison", self.market + "\n" + extra.replace("K002", "K003"))
        self.assertIn("K003 lacks bank discretion", " ".join(self.audit().blockers.work("G001")[0]))

    def test_configuration_rejects_bad_evidence_and_links(self):
        self.decision_fixture()
        for old, new in [("E006", "E001"), ("E006", "E999"), ("K001", "K999"),
                         ("G001", "G002"), ("silent", "TBD")]:
            self.gov("Market-Comparison", self.market.replace(old, new, 1))
            self.assertTrue(self.audit().errors, new)
        self.gov("Market-Comparison", self.market)
        self.gov("Evidence-Search", self.search.replace("bank | context", "bank | option:K001"))
        self.assertTrue(self.audit().errors)

    def test_names_are_compared_by_words(self):
        for author, reviewer in (("Codex", "codex."), ("Codex", "Codex (agent)"), ("Jane Smith", "Smith, Jane"),
                                 ("Claude research agent", "Claude"), ("Codex", "Ｃodex"), ("Codex", "_Codex_"),
                                 ("Codex", "..."), ("José", "Jose\u0301")):
            self.assertTrue(same_name(author, reviewer), (author, reviewer))
        for author, reviewer in (("Codex", "Independent refresh reviewer"), ("Claude", "Second attachment reviewer"),
                                 ("Ann", "Joanna"), ("Jane Smith", "Jane Doe")):
            self.assertFalse(same_name(author, reviewer), (author, reviewer))

    def test_market_change_invalidates_review_and_attempts(self):
        self.work_fixture()
        self.challenge()
        self.gov("Market-Comparison", self.market.replace("No timing", "Checked again"))
        b = self.audit().blockers
        self.assertIn("stale independent challenge", b.review_flags("G001"))
        self.assertIn("X001 reassess stale attempt", b.work("G001")[0])

    def test_discovery_finds_undeclared_mechanism_without_seed_word(self):
        self.work_fixture()
        self.challenge()
        self.write("04-Architecture/Design.md", "Single policy uses earmarking before execution.")
        b = self.audit().blockers
        self.assertIn("Design", [entry[1] for entry in b.discovery.scan("G001")["reservation"]])
        self.assertIn("assess reservation", " ".join(b.work("G001")[0]))
        self.assertIn("stale independent challenge", b.review_flags("G001"))

    def test_comparison_finds_other_vocabulary_without_shared_terms(self):
        self.work_fixture()
        self.gov("Knowledge-Gaps", "| G001 | ZZ-02 | Reimburse? | Verify scope |")
        self.write("04-Architecture/Peer.md", "A clawback requires authority.")
        self.write("01-Research/Other.md", "[Link](https://example.org/refund)")
        leads = list(self.audit().blockers.discovery.comparisons("G001"))
        self.assertIn(("recover value", "Peer", 1, "clawback"), leads)
        self.assertFalse(any(name == "Other" for _, name, _, _ in leads))

    def test_discovery_follows_dependencies_and_decisions(self):
        self.work_fixture()
        self.gov("Knowledge-Gaps", "| G001 | ZZ-02 | Which policy? | Verify scope |")
        self.write("07-Decisions/Decision-Log.md", "ZZ-01 uses a suspense account.")
        scan = self.audit().blockers.discovery.scan("G001")
        self.assertEqual(scan["reconciliation"][0][1], "Decision-Log")

    def test_a_passage_that_only_moved_down_reopens_nothing(self):
        self.work_fixture()
        work = lambda: self.audit().blockers.work_revision("G001")
        note, text = "04-Architecture/Design.md", "Single policy uses earmarking before execution.\n"
        self.write(note, text)
        before = work()
        self.write(note, "# Design\n\nA line about colours.\n\n" + text)
        self.assertEqual(work(), before)
        self.assertEqual([hit[2] for hit in self.audit().blockers.discovery.scan("G001")["reservation"] if hit[1] == "Design"], [5])
        for other in (text.replace("before", "after"), text * 2, ""):
            with self.subTest(other):
                self.write(note, other)
                self.assertNotEqual(work(), before)

    def test_discovery_requires_both_frames_and_grounded_mechanisms(self):
        self.work_fixture()
        for old, new, expected in [
                ("Who?", "Before?", "two distinct assumptions"),
                ("Authorized input", "No such passage", "relocate missing"),
                ("Cases | Authorized input", "Example | Outcome", "cite a passage"),
                ("Actor | assessed", "Actor | investigate", "D004 pursue")]:
            self.gov("Discovery-Review", self.leads.replace(old, new))
            self.assertIn(expected, " ".join(self.audit().blockers.work("G001")[0]))

    def test_discovery_rejects_dangling_note_and_foreign_evidence(self):
        self.work_fixture()
        for old, new in [("Example", "Missing"), ("E001", "E999"), ("G001", "G999"),
                         ("assessed", "done"), ("Actor", "TBD")]:
            self.gov("Discovery-Review", self.leads.replace(old, new, 1))
            self.assertTrue(self.audit().errors, new)

    def test_discovery_requires_current_independent_reframe_review(self):
        self.work_fixture()
        def status():
            with patch.object(research, "ROOT", self.root), redirect_stdout(StringIO()):
                return research.main(["--as-of", "2026-01-01", "--work", "G001"])
        self.assertEqual(status(), 2)
        self.challenge("Author")
        self.assertEqual(status(), 2)
        self.challenge()
        self.assertEqual(status(), 0)
        path = self.root / "09-Research-Governance/Independent-Challenges.md"
        path.write_text(path.read_text().replace("D003", "D001"))
        self.assertEqual(status(), 2)
        self.challenge()
        self.gov("Discovery-Review", self.leads.replace("Earlier", "New lead"))
        self.assertEqual(status(), 2)

    def test_objection_is_work_even_with_all_attempts_current(self):
        self.work_fixture()
        self.challenge(result="objected")
        tasks, _ = self.audit().blockers.work("G001")
        self.assertIn("Replay risk", " ".join(tasks))
        self.challenge()
        self.assertFalse(self.audit().blockers.work("G001")[0])

    def test_unassigned_evidence_survives_attempt_refresh(self):
        self.work_fixture()
        before = self.audit().blockers.work_revision("G001")
        self.gov("Evidence-Search", self.search.replace("discretion", "context") +
                 "\n| E008 | G001 | implementation | context | S006 | 2026-01-01 | Target | Test | EUR | Fault |")
        after = self.audit().blockers.work_revision("G001")
        self.gov("Resolution-Attempts", self.attempts.replace(before, after))
        audit = self.audit()
        self.assertFalse(audit.errors)
        self.assertIn("E008 inspect", " ".join(audit.blockers.work("G001")[0]))

    def test_new_guidance_needs_disposition_and_scenario_changes_reopen(self):
        self.work_fixture()
        self.gov("Resolution-Questions", self.questions.replace("E002 ", ""))
        self.assertIn("E002 assess relevance", " ".join(self.audit().blockers.work("G001")[0]))
        self.gov("Resolution-Questions", self.questions)
        self.gov("Counterexample-Checks", self.checks + "\nDifferent timing")
        self.assertIn("X001 reassess stale attempt", self.audit().blockers.work("G001")[0])

    def test_new_case_cannot_borrow_other_case_coverage(self):
        self.work_fixture()
        self.gov("Counterexample-Checks", self.checks + "\n" + self.checks.splitlines()[0]
                 .replace("C001", "C003").replace("Late result", "Restart"))
        audit = self.audit()
        self.assertFalse(audit.errors)
        self.assertIn("X001 Restart missing comparisons for H002", audit.blockers.work("G001")[0])

    def test_checks_require_same_question_and_plan_scope(self):
        self.work_fixture()
        for old, new in [("H001", "H999"), ("X001", "X999"), ("Q002", "Q999"),
                         ("G001", "G999"), ("Effect 1", "TBD")]:
            self.gov("Counterexample-Checks", self.checks.replace(old, new, 1))
            self.assertTrue(self.audit().errors, new)

    def test_qualified_review_cannot_hide_independent_question(self):
        self.work_fixture()
        self.gov("Resolution-Questions", self.questions.replace("conditional", "investigate"))
        tasks = self.audit().blockers.work("G001")[0]
        self.assertIn("Q002 Inspect", tasks)
        self.gov("Resolution-Questions", self.questions.replace("E001", "E006"))
        self.assertIn("qualified review question", " ".join(self.audit().blockers.work("G001")[0]))

    def test_silence_cannot_support_a_legal_conclusion(self):
        self.work_fixture()
        self.gov("Resolution-Questions", self.questions.replace("qualified", "supported"))
        self.assertIn("Q001 provide applicable support", " ".join(self.audit().blockers.work("G001")[0]))

    def test_work_stops_only_for_documented_limits_and_never_closes_gap(self):
        self.work_fixture()
        audit = self.audit()
        self.assertFalse(audit.errors)
        tasks, waits = audit.blockers.work("G001")
        self.assertFalse(tasks)
        self.assertEqual(len(waits), 5)
        with patch.object(research, "ROOT", self.root), redirect_stdout(StringIO()):
            for command, expected in [("work", 2), ("discover", 2), ("resolve", 2), ("decision", 2)]:
                self.assertEqual(research.main(["--as-of", "2026-01-01", "--" + command, "G001"]), expected)

    def test_qualified_question_requires_follow_through_even_without_studies(self):
        self.work_fixture()
        self.register("legal", "inaccessible")
        for name in ("Resolution-Attempts", "Implementation-Evidence", "Experiment-Plans",
                     "Counterexample-Checks"):
            self.gov(name, "# Empty")
        b = self.audit().blockers
        self.assertIn("Q001 pursue and record", " ".join(b.work("G001")[0]))

    def test_review_cannot_hide_available_or_unrelated_question_evidence(self):
        self.work_fixture()
        row = self.attempts.splitlines()[-1]
        self.gov("Resolution-Attempts", row.replace("limited", "available"))
        self.assertIn("Q001 available — pursue Checked court index", self.audit().blockers.work("G001")[0])
        self.gov("Resolution-Attempts", row.replace("E001", "E002"))
        self.assertTrue(self.audit().errors)

    def test_one_dependency_cannot_hide_other_candidates(self):
        self.work_fixture()
        for status in ("failed", "available"):
            self.gov("Resolution-Attempts", self.attempts.replace("limited", status, 1))
            tasks, waits = self.audit().blockers.work("G001")
            self.assertIn("I002 " + status, tasks[0])
            self.assertEqual(len(waits), 4)
        self.gov("Resolution-Attempts", self.attempts.splitlines()[0])
        self.assertEqual(len(self.audit().blockers.work("G001")[0]), 4)

    def test_missing_methods_are_independent_of_legal_review(self):
        self.work_fixture()
        self.gov("Resolution-Attempts", "")
        self.gov("Implementation-Evidence", self.study)
        tasks, _ = self.audit().blockers.work("G001")
        for path in ("sandbox", "open-source", "integration-test", "X001"):
            self.assertIn(path, " ".join(tasks))

    def test_work_reopens_on_changes_and_expiry(self):
        self.work_fixture()
        later = Audit(self.root, date(2026, 4, 1))
        self.assertIn("X001 reassess stale attempt", later.blockers.work("G001")[0])
        self.write("07-Decisions/Decision-Log.md", "New experimental scope")
        self.assertTrue(self.audit().blockers.work("G001")[0])
        self.gov("Implementation-Evidence", self.studies + "\n" + self.study.replace(
            "I001", "I005").replace("simulation", "sandbox"))
        self.assertIn("I005 check capability and alternatives", self.audit().blockers.work("G001")[0])

    def test_attempt_must_be_specific_and_grounded(self):
        self.work_fixture()
        for old, new in [("E006", "E007"), ("X001", "X999"), ("G001", "G999"),
                         ("authorization", "limited"), ("limited", "done"),
                         ("Checked API", "TBD"), ("2026-01-01", "2027-01-01")]:
            self.gov("Resolution-Attempts", self.attempts.replace(old, new, 1))
            self.assertTrue(self.audit().errors, new)

    def test_changed_fallback_invalidates_challenge(self):
        self.work_fixture()
        self.challenge()
        self.gov("Resolution-Attempts", self.attempts.replace("Checked API", "Checked test suite"))
        self.assertIn("stale independent challenge", self.audit().blockers.resolution("G001")[1])

    def test_implementation_cannot_substitute_for_authority(self):
        self.decision_fixture()
        self.gov("Evidence-Search", self.search.replace("scheme | discretion", "implementation | binding"))
        self.assertTrue(self.audit().errors)
        self.gov("Evidence-Search", self.search.replace("scheme | discretion", "implementation | context"))
        self.assertIn("missing scheme investigation", self.audit().blockers.documentary("G001"))

    def test_silent_evidence_stops_search_but_never_grants_policy_choice(self):
        self.decision_fixture()
        self.register("legal", "silent")
        self.gov("Evidence-Search", self.search.replace("discretion", "context"))
        self.questions_fixture()
        a = self.audit()
        self.assertFalse(a.blockers.documentary("G001"))
        self.assertIn("unresolved legal interpretation", a.blockers.resolution("G001")[1])
        self.assertTrue(self.assess())
        self.assertEqual(self.decision_status(), 2)

    def test_missing_stale_inaccessible_and_conflicting_evidence(self):
        self.decision_fixture()
        self.register("behavior", "silent")
        self.gov("Evidence-Search", self.search.replace("discretion", "context"))
        self.assertTrue(self.audit(31).blockers.documentary("G001"))
        for state in ["unsearched", "conflict", "incomplete", "inaccessible"]:
            self.register("legal", state)
            self.assertTrue(self.audit().blockers.documentary("G001"))
        self.register()
        self.assertTrue(self.assess())  # context alone cannot establish discretion

    def run_record(self, state="observed", reproduced="yes"):
        return ("| Run | Study | Date | State | Reproduced | Build and scope | Control trace | Actual result | Limits |\n"
                "|---|---|---|---|---|---|---|---|---|\n"
                f"| X001 | I001 | 2026-01-01 | {state} | {reproduced} | v1 local | baseline OK | at boundary | single run |")

    def test_run_must_match_and_reproduce(self):
        self.decision_fixture()
        self.gov("Experiment-Plans", self.plan.replace("planned | - | -", "observed | 2026-01-01 | [[Trace]]"))
        for body in ["A citation", self.run_record(reproduced="no"), self.run_record().replace("X001", "X003"),
                     self.run_record().replace("I001", "I002"), self.run_record() + "\n" + self.run_record()]:
            self.write("01-Research/Trace.md", body)
            self.assertTrue(self.audit().errors)

    def record_question_limit(self):
        revision = self.audit().blockers.work_revision("G001")
        self.gov("Resolution-Attempts",
                 f"| A005 | G001 | Q001 | 2026-01-01 | limited | Checked law | "
                 f"Checked court index | E001 | New judgment | {revision} |")

    def test_convention_needs_independent_replication(self):
        self.decision_fixture()
        self.register("convention", "silent")
        self.gov("Evidence-Search", self.search.replace("discretion", "context"))
        study = self.study.replace("simulation", "sandbox")
        plan = self.plan.replace("planned | - | -", "observed | 2026-01-01 | [[Trace]]")
        self.gov("Experiment-Plans", plan + "\n" + plan.replace("X001", "X002").replace("I001", "I002"))
        trace = self.run_record()
        self.write("01-Research/Trace.md", trace + "\n" + trace.replace("X001", "X002").replace("I001", "I002"))
        self.questions_fixture(2)
        for refs, allowed in [("E006", False), ("E006 E007", False), ("E007", True)]:
            self.gov("Implementation-Evidence", study + "\n" + study.replace("I001", "I002").replace("E006", refs))
            self.record_question_limit()
            self.challenge()
            a = self.audit()
            self.assertFalse(a.errors)
            self.assertEqual(not a.blockers.resolution("G001")[1], allowed)

    def test_inconclusive_and_self_modeled_results_do_not_settle_behavior(self):
        self.decision_fixture()
        self.gov("Evidence-Search", self.search.replace("discretion", "context"))
        self.register("behavior", "silent")
        self.questions_fixture()
        for method, state, allowed in [("simulation", "observed", False),
                                       ("controlled", "inconclusive", False),
                                       ("controlled", "observed", True)]:
            with self.subTest(method=method, state=state):
                self.write("01-Research/Trace.md", self.run_record(state))
                self.gov("Implementation-Evidence", self.study.replace("simulation", method))
                self.gov("Experiment-Plans", self.plan.replace("planned | - | -",
                                                              state + " | 2026-01-01 | [[Trace]]"))
                self.record_question_limit()
                self.challenge()
                a = self.audit()
                self.assertFalse(a.errors)
                self.assertEqual(not a.blockers.resolution("G001")[1], allowed)
                self.assertEqual(self.decision_status(), 2)
        self.write("01-Research/Trace.md", self.run_record() + "\nChanged observation")
        self.assertIn("stale independent challenge", self.audit().blockers.resolution("G001")[1])

    def test_incomplete_and_cross_gap_experiments(self):
        self.decision_fixture()
        for old, new in [("H001 H002", "H009"), ("I001", "I999"), ("forbidden", "-"),
                         ("planned", "observed"), ("planned | -", "planned | 2026-01-01")]:
            self.gov("Experiment-Plans", self.plan.replace(old, new))
            self.assertTrue(self.audit().errors)
        self.gov("Experiment-Plans", self.plan.replace("H001 H002", "H001"))
        self.assertTrue(self.audit().blockers.comparison("G001"))
        self.gov("Knowledge-Gaps", "| G001 | ZZ-01 | Test | Trace |\n| G002 | ZZ-02 | Other | Trace |")
        self.gov("Experiment-Plans", self.plan.replace("G001", "G002"))
        self.assertTrue(self.audit().errors)

    def test_review_is_separate_and_revision_bound(self):
        self.decision_fixture()
        self.assertFalse(self.assess())
        for name, result in [("author", "passed"), ("Reviewer", "objected")]:
            self.challenge(name, result)
            self.assertEqual(self.decision_status(), 2)
        self.challenge()
        self.assertEqual(self.decision_status(), 0)
        self.gov("Experiment-Plans", self.plan + "\nChanged protocol")
        self.assertEqual(self.decision_status(), 2)
        self.assertIn("stale independent challenge", self.audit().blockers.resolution("G001")[1])

    def test_binding_route_does_not_require_experimental_alternatives(self):
        self.decision_fixture()
        self.gov("Evidence-Search", self.search.replace("law | context", "law | binding")
                 .replace("discretion", "context"))
        self.register("regulation", "binding")
        self.assertIn("declare legal jurisdictions and issues", self.audit().blockers.work("G001")[0])
        self.questions_fixture()
        self.gov("Resolution-Questions", self.questions.splitlines()[0].replace(
            "legal | qualified", "regulation | supported"))
        self.gov("Counterexample-Checks", "")
        self.gov("Legal-Findings", self.finding.replace("qualified", "supported"))
        self.gov("Legal-Opinions", "| Q001/XX | G001 | timing | mandatory | Analyst | Debit | "
                 "E001 requires correction | Wait for notice | Delay | Terms | Delay risk | New law |")
        for name in ("Experiment-Plans", "Implementation-Evidence", "Competing-Hypotheses"):
            self.gov(name, "")
        self.assertIn("missing or stale independent legal challenge", self.assess("requirement"))
        digest = self.audit().blockers.interpretation.revision("G001")
        self.gov("Opinion-Challenges",
                 f"| V001 | G001 | Peer | 2026-01-01 | challenged | {digest} | Delay | Check proof |")
        self.assertFalse(self.assess("requirement"))
        self.challenge()
        self.assertFalse(self.audit().blockers.resolution("G001")[1])
        self.assertEqual(self.decision_status(), 2)

    def test_impact_and_cycles(self):
        a = self.audit()
        self.assertFalse(a.errors)
        self.assertEqual(closure(["S001"], a.reverse), {"S001", "ZZ-01", "ZZ-02"})
        self.assertEqual(closure(["a"], {"a": ["b"], "b": ["a"]}), {"a", "b"})

    def test_duplicate_and_dangling_rule(self):
        self.write("05-Specifications/Other.md", "| ZZ-01 | Duplicate | See ZZ-09 |")
        errors = " ".join(self.audit().errors)
        self.assertIn("duplicate ZZ-01", errors)
        self.assertIn("undefined ZZ-09", errors)

    def test_index_consistency(self):
        for bad in (self.matrix.replace("S001", "S999"),
                    self.matrix.replace(" ZZ-01 | [[Cases]]", " ZZ-09 | [[Cases]]"),
                    self.matrix.replace("[[Cases]]", "[[Example]]"),
                    self.matrix.splitlines()[0], self.matrix + "\n" + self.matrix):
            with self.subTest(bad=bad):
                self.gov("Coverage-Matrix", bad)
                self.assertTrue(self.audit().errors)

    def test_cases_can_stand_in_several_notes(self):
        """An approval can freeze a case note, so a rule outside it needs a second note for new cases."""
        extra = self.cases.splitlines()
        self.write("05-Specifications/More.md", "\n".join([*extra[:2], "| proof | ZZ-02 | Lost log | Report it | Guess | No log |"]))
        self.assertIn("More:3 ZZ-02 case outside indexed example", self.audit().errors)
        both = self.matrix.replace("ZZ-01 | [[Cases]]", "ZZ-01 | [[Cases]] [[More]]")
        self.gov("Coverage-Matrix", both)
        audit = self.audit()
        self.assertFalse(audit.errors)
        self.assertFalse({"outcome", "proof"} & audit.missing.get("ZZ-02", set()))
        self.assertEqual([p for p, why, _ in audit.inputs("ZZ-02") if why == "examples for ZZ-02"], ["Cases.md", "More.md"])
        # A change to either note must move the revision of its rule and of no other.
        before = audit.revision("ZZ-01"), audit.revision("ZZ-02")
        self.write("05-Specifications/More.md", "\n".join([*extra[:2], "| proof | ZZ-02 | Lost log | Repair it | Guess | No log |"]))
        after = self.audit()
        self.assertEqual(after.revision("ZZ-01"), before[0])
        self.assertNotEqual(after.revision("ZZ-02"), before[1])
        for bad in ("[[Cases]] [[Missing]]", "[[Cases]] [[Cases]]", "[[Cases]], [[More]]", "[[Cases]] -", "[[Cases]] [[Study]]"):
            with self.subTest(bad=bad):
                self.gov("Coverage-Matrix", self.matrix.replace("ZZ-01 | [[Cases]]", "ZZ-01 | " + bad))
                self.assertIn("ZZ-02 invalid example reference " + bad, self.audit().errors)

    def test_citation_and_dates(self):
        self.assertFalse(self.audit(30).source_issues)
        self.assertIn("S001", self.audit(31).source_issues)
        self.gov("Source-Registry", self.source.replace("2026-01-01", "2026-01-02"))
        self.assertTrue(self.audit().errors)
        self.gov("Source-Registry", self.source.replace("verified", "imported"))
        self.assertIn("S001", self.audit().source_issues)
        self.write("01-Research/Study.md", "[Other](https://example.org/other)")
        self.assertIn("unregistered citation", " ".join(self.audit().errors))

    def test_operational_review_is_scoped_to_dependencies_and_structured_cases(self):
        with patch.object(research, "ROOT", self.root), redirect_stdout(StringIO()):
            def check(rule):
                return research.main(["--as-of", "2026-01-01", "--controls", rule])
            self.write("05-Specifications/Cases.md", self.cases + "\nlogging monitoring audit tracing privacy proof")
            self.assertEqual(check("ZZ-02"), 2)
            self.assertIn("missing operational case [monitoring] in scope", self.audit().readiness("ZZ-02")[1])
            self.write("05-Specifications/Cases.md",
                       self.cases.replace("outcome | ZZ-02", "outcome logging monitoring audit tracing privacy proof | ZZ-02"))
            self.assertEqual(check("ZZ-01"), 2)
            self.assertEqual(check("ZZ-02"), 0)
            self.write("05-Specifications/Cases.md", self.cases.replace(
                "outcome authority", "outcome authority logging monitoring audit tracing privacy proof"))
            self.assertEqual(check("ZZ-02"), 0)

    def test_review_and_approval_are_separate_and_revision_bound(self):
        self.write("05-Specifications/Cases.md", self.cases.replace(
            "outcome authority", "outcome authority logging monitoring audit tracing privacy proof"))
        rev, reasons = self.audit().readiness("ZZ-02")
        self.assertEqual(len(reasons), 2)
        log = f"- Independent review passed ZZ-02 {rev}"
        self.write("07-Decisions/Decision-Log.md", log)
        self.assertEqual(len(self.audit().readiness("ZZ-02")[1]), 1)
        self.write("07-Decisions/Decision-Log.md", log + f"\n- Owner approved ZZ-02 {rev}")
        self.assertFalse(self.audit().readiness("ZZ-02")[1])
        self.assertTrue(self.audit(31).readiness("ZZ-02")[1])
        self.gov("Knowledge-Gaps", "| G001 | ZZ-01 | Conflict | Check |")
        self.assertIn("ZZ-01 G001", self.audit().readiness("ZZ-02")[1])
        self.gov("Knowledge-Gaps", "")
        self.write("01-Research/Study.md", "[Revised](https://example.org/document)")
        self.assertNotEqual(rev, self.audit().revision("ZZ-02"))
        self.assertTrue(self.audit().readiness("ZZ-02")[1])

    def test_the_quick_count_equals_the_full_one(self):
        every = "outcome authority logging monitoring audit tracing privacy proof"
        self.write("05-Specifications/Cases.md", self.cases.replace("outcome authority", every)
                   + f"\n| {every} | R1 | S001 Authorized input | Log refusal | Dispatch | No log |")
        self.write("05-Specifications/Example.md", "| ZZ-01 | Input | Outcome |\n| ZZ-02 | Other | Effect |\n| R1 | More | Effect |")
        self.gov("Coverage-Matrix", self.matrix + "\n| R1 | [[Example]] | external | S001 | - | [[Cases]] |")
        old, line = "0" * 64, {}
        for rule in ("ZZ-02", "R1"):
            rev = self.audit().revision(rule)
            line[rule] = f"- Independent review passed {rule} {rev}", f"- Owner approved {rule} {rev}"
        (review, approval), second = line["ZZ-02"], "\n".join(line["R1"])
        logs = {"": [], approval: [], review: [], f"{review}\n{approval}": ["ZZ-02"], second: ["R1"],
                f"{review}\n{approval}\n{second}": ["R1", "ZZ-02"],
                f"{review}\n- Owner approved ZZ-02 {old}": [],
                f"{review}\n- Owner approved ZZ-02 {old}\n{approval}": ["ZZ-02"],
                f"{review}\n{approval}\n- Owner approved ZZ-01 {old}\n- Owner approved ZZ-99 {old}": ["ZZ-02"],
                f"{review}\n{approval} and more": [], f"{review}\n {approval}": [],
                f"{review}\n- Owner approved": [], f"{review}\n- Owner approved ": [],
                f"{review}\n- Withdrawn {approval[2:]}": []}
        for log, expected in logs.items():
            self.write("07-Decisions/Decision-Log.md", log)
            audit = self.audit()
            with self.subTest(log):
                self.assertCountEqual(audit.ready(), expected)
                self.assertEqual(audit.ready(), [r for r in audit.defs if not audit.readiness(r)[1]])
        # The report works out only the rules with an approval line. All others cost minutes and can never pass.
        self.write("07-Decisions/Decision-Log.md", f"{review}\n{approval}\n{second}")
        for day, count in ((1, 2), (31, 0)):
            with patch.object(research, "ROOT", self.root), redirect_stdout(StringIO()) as out, patch.object(
                    research.Audit, "attested", autospec=True, side_effect=research.Audit.attested) as asked:
                research.main(["--as-of", f"2026-01-{day:02}"])
            self.assertIn(f"{count} rule scopes pass recorded readiness checks.", out.getvalue())
            self.assertCountEqual([call.args[1] for call in asked.call_args_list], ["ZZ-02", "R1"])

    def test_mixed_and_missing_examples(self):
        self.write("05-Specifications/Cases.md", "")
        self.gov("Coverage-Matrix", self.matrix.replace("external", "mixed").replace("[[Cases]]", "-"))
        self.assertIn("no indexed public example", self.audit().blocks["ZZ-01"])
        self.assertIn("separate external and local obligations", self.audit().blocks["ZZ-01"])

    def test_mentions_and_even_attestations_cannot_replace_cases(self):
        self.write("05-Specifications/Cases.md", "Exercise ZZ-01 and ZZ-02.")
        rev = self.audit().revision("ZZ-02")
        self.write("07-Decisions/Decision-Log.md",
                   f"- Independent review passed ZZ-02 {rev}\n- Owner approved ZZ-02 {rev}")
        self.assertIn("ZZ-01 missing review case [authority]", self.audit().readiness("ZZ-02")[1])

    def test_unindexed_prose_before_inventory(self):
        path = self.root / "New.md"
        path.write_text("Restore after 10 seconds. Send an inquiry. Count unresolved daily usage. Queued until 16:00. Check decimal places.")
        output = StringIO()
        with patch.object(research, "ROOT", self.root / "absent"), redirect_stdout(output):
            self.assertEqual(research.main(["--draft", str(path)]), 0)
        for tag in ("capacity", "authority", "deadline", "inquiry", "recovery", "sequence", "priority", "comparison"):
            self.assertIn(f"[{tag}]", output.getvalue())

    def test_prior_failure_patterns_without_registered_gaps(self):
        drafts = [
            ("Queued until 16:00", "Recredit after settlement", {"sequence", "deadline", "recovery"}),
            ("Overdue", "Check final window", {"deadline", "sequence"}),
            ("Two fractional digits", "Check refusal priority", {"priority"}),
            ("Recall", "Check date", {"recovery"}),
            ("No confirmation by T + 10,000 ms", "Restore the account and send pacs.028",
             {"deadline", "capacity", "proof", "inquiry", "recovery"}),
            ("Beneficiary acceptance", "Commit settlement and credit", {"proof"}),
            ("Late success", "Record exposure", {"recovery"}),
            ("Daily limit", "Count reservations", {"capacity"}),
            ("At authorization", "Check route and send", {"consent"}),
        ]
        for trigger, effect, expected in drafts:
            with self.subTest(trigger=trigger):
                self.write("05-Specifications/Example.md",
                           f"| ZZ-01 | {trigger} | {effect} |\n| ZZ-02 | Other | Effect |")
                a = self.audit()
                self.assertFalse(a.errors)
                self.assertFalse(a.gaps)
                self.assertTrue(expected <= a.missing["ZZ-01"])
                self.assertTrue(any("ZZ-01 missing review case" in s for s in a.readiness("ZZ-02")[1]))

    def test_comparison_requires_mapped_contrast_separate_from_authority(self):
        self.write("05-Specifications/Example.md",
                   "| ZZ-01 | Reimburse | Record credit |\n| ZZ-02 | Other | Effect |")
        self.assertIn("comparison", self.audit().missing["ZZ-01"])
        row = "\n| comparison | ZZ-01 | Same loss | S001 holds vs S002 debits | Import deadline | No proof |"
        self.gov("Source-Registry", self.source + "\n" + self.source.replace(
            "S001", "S002").replace("document", "peer"))
        self.write("01-Research/Peer.md", "[Peer](https://example.org/peer)")
        self.write("05-Specifications/Cases.md", self.cases + row)
        self.assertTrue(self.audit().errors)
        self.gov("Coverage-Matrix", self.matrix.replace("S001", "S001 S002"))
        self.assertFalse(self.audit().errors)
        self.assertNotIn("comparison", self.audit().missing["ZZ-01"])
        for invalid in (row.replace("S002", "S001"), row.replace("comparison", "comparison authority")):
            self.write("05-Specifications/Cases.md", self.cases + invalid)
            self.assertTrue(self.audit().errors)

    def test_review_surfaces_unnumbered_operator_table_outside_owners(self):
        self.write("05-Specifications/Example.md",
                   "| ZZ-01 | Overdue | Check result |\n| ZZ-02 | Other | Effect |")
        self.write("05-Specifications/Checklist.md",
                   "| Rejection before settlement | Release a hold | No movement |")
        output = StringIO()
        with redirect_stdout(output):
            self.audit().review({"ZZ-01"})
        self.assertIn("Checklist:1 inspect related table [sequence]", output.getvalue())

    def test_case_evidence_validation(self):
        for old, new in [("S001", "S999"), ("Log lost", "-"), ("Resend", "TBD"),
                         ("outcome authority", "made-up"), ("ZZ-01", "ZZ-99")]:
            with self.subTest(new=new):
                self.write("05-Specifications/Cases.md", self.cases.replace(old, new))
                self.assertTrue(self.audit().errors)

    def test_review_scope_prose_and_missing_edge(self):
        self.write("05-Specifications/Example.md",
                   "| ZZ-01 | Trigger | See ZZ-02 |\n| ZZ-02 | Other | Effect |\n"
                   "Keep daily capacity until resolution.")
        output = StringIO()
        with patch.object(research, "ROOT", self.root), redirect_stdout(output):
            status = research.main(["--as-of", "2026-01-01", "--review", "ZZ-01"])
        self.assertEqual(status, 2)
        self.assertIn("undeclared rule reference ZZ-02", output.getvalue())
        self.assertIn("Example:3 inspect prose [capacity]", output.getvalue())

    def test_complete_draft_needs_no_approval_for_early_check(self):
        with patch.object(research, "ROOT", self.root), redirect_stdout(StringIO()):
            self.assertEqual(research.main(["--as-of", "2026-01-01", "--review"]), 0)
            self.assertEqual(research.main(["--as-of", "2026-01-01", "--ready", "ZZ-02"]), 2)

    def test_new_risk_needs_its_own_evidence_and_changes_revision(self):
        self.write("05-Specifications/Example.md",
                   "| ZZ-01 | Input | Outcome |\n| ZZ-02 | Late success | Record exposure |")
        before = self.audit()
        self.assertEqual(before.missing["ZZ-02"], {"recovery"})
        self.write("05-Specifications/Cases.md", self.cases +
                   "\n| recovery | ZZ-02 | Replay success | One entry | Second debit | Missing journal |")
        after = self.audit()
        self.assertFalse(after.errors)
        self.assertFalse(after.missing["ZZ-02"])
        self.assertNotEqual(before.revision("ZZ-02"), after.revision("ZZ-02"))


if __name__ == "__main__":
    unittest.main()
