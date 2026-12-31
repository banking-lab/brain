"""Public tests for careful results that the owner picked. Every note is made up."""
from contextlib import redirect_stdout
from io import StringIO
from unittest import TestCase

import approvals
import careful
import release
import test_research
import test_reviewed

RULE = "| ZZ-01 | Input | Outcome. Not legally confirmed (LR001) |\n| ZZ-02 | Other | Effect |"
ROW = "| LR001 | G001 | Q001/XX | ZZ-01 | Pay at once | The customer never waits | A ruling that allows a delay | Analyst |"


class CarefulTests(TestCase):
    base = test_research.HarnessTests
    write, gov, audit = base.write, base.gov, base.audit
    for name in ("decision_fixture", "register", "questions_fixture", "work_fixture", "opinion_fixture", "challenge"):
        locals()[name] = getattr(base, name)
    del name

    def setUp(self):
        self.base.setUp(self)
        self.opinion_fixture()
        self.write("05-Specifications/Example.md", RULE)
        self.gov("Careful-Results", ROW)
        self.write("05-Specifications/Cases.md", self.cases.replace(
            "| outcome authority |", "| outcome authority audit logging monitoring privacy proof tracing |"))
        self.renew()
        self.pick()

    def renew(self):
        """Do what a researcher and two reviewers do after a change of the evidence."""
        self.gov("Resolution-Attempts", self.attempts)
        blockers = self.audit().blockers
        old = blockers.work_revision("G001")
        lines = [line.split("|") for line in self.attempts.splitlines()]
        for cells in lines:
            cells[-2] = f" {old} "
        self.gov("Resolution-Attempts", "\n".join("|".join(c) for c in lines))
        self.challenge()
        digest = self.audit().blockers.interpretation.revision("G001")
        self.gov("Opinion-Challenges", f"| V001 | G001 | Peer | 2026-01-01 | challenged | {digest} | Later proof | Check times |")

    def pick(self, revision=None, mark="- "):
        revision = revision or self.audit().careful.revision("LR001")
        self.log = f"# Decisions\n\n## Pick\n\nThe owner chose “Pay at once”.\n\n{mark}Owner picked LR001 for ZZ-01 {revision}\n"
        self.write("07-Decisions/Decision-Log.md", self.log)
        self.renew()

    def attest(self, rule):
        """Record a review and an approval of the present text."""
        digest = self.audit().attested(rule)
        self.write("07-Decisions/Decision-Log.md", self.log + "".join(
            f"- {kind} {rule} {digest}\n" for kind in approvals.KINDS))
        self.renew()

    def design(self, rule="ZZ-01", errors=()):
        audit = self.audit()
        self.assertEqual(audit.errors, list(errors))
        return audit.careful.design(rule, test_research.closure([rule], audit.dependencies))[1]

    def missing(self):
        return audit.careful.check("ZZ-01", "G001")[1] if not (audit := self.audit()).errors else audit.errors

    def test_a_picked_result_lets_the_rule_and_its_dependents_move_on(self):
        for rule in ("ZZ-01", "ZZ-02"):
            with self.subTest(rule):
                self.assertEqual({r.split(" for this")[0] for r in self.design(rule)},
                                 {"missing independent review passed", "missing owner approved"})
                self.attest(rule)
                self.assertEqual(self.design(rule), [])

    def test_only_a_decision_about_the_question_or_an_experiment_reopens_its_checks(self):
        """A pick could not stay usable while each later approval made the checks of its question stale."""
        path, head = "07-Decisions/Decision-Log.md", "# Decisions\n\n"
        rest, line = self.log.removeprefix(head), "a" * 64
        work = lambda: self.audit().blockers.work_revision("G001")
        before = work()
        self.assertEqual(self.missing(), [])
        for entry in ("## Colour\n\nThe owner chose blue.\n\n",
                      "## Approval\n\nThe owner approved these. The entry approves no run.\n\n"
                      f"- Owner approved ZZ-01 {line}\n- Independent review passed ZZ-01 {line}\n\n",
                      f"## Old\n\n- Withdrawn 2026-01-01, the text changed. Owner approved ZZ-01 {line}\n\n",
                      "## Rules\n\nThis approves no run, permits no\nrun, permits no  run and settled gap 10. The bank stops sending until the run ends. It starts the daily run of the bank.\n\n",
                      "## Simulated names\n\nEvery name in the lab is simulated.\n\n",
                      "## Others\n\nG000 and G009 differ. G002 to G008 and G000 - 2026-12-31 stay as they are. So does T000 to T002.\n\n"):
            with self.subTest(entry):
                self.write(path, head + entry + rest)
                self.assertEqual(work(), before)
        # Records inside an entry that counts are no evidence either, and neither is an empty line.
        permit = "## Runs\n\nThe owner permits X001 on an isolated build.\n"
        self.write(path, head + permit + "\n" + rest)
        permitted = work()
        self.assertNotEqual(permitted, before)
        self.write(path, head + permit + f"\n- Owner picked LR002 for ZZ-02 {line}\n\n\n" + rest)
        self.assertEqual(work(), permitted)
        for entry in ("## Stop\n\nNo trial may start.\n\n", "## Stop\n\nThe owner halts every Experiment.\n\n",
                      "## Tool\n\nThe simulator is ready.\n\n", "## Scope\n\nG001 leaves the first version.\n\n",
                      "## Study\n\nI003 is no longer available.\n\n", "## Q001\n\nThe lab waits.\n\n",
                      "## Reading\n\nH001 is out.\n\n", "## Scope\n\nG000 to G008 leave the first version.\n\n",
                      "## Stop\n\n**X000**–3 are over.\n\n", "## Stop\n\nEvery test\nrun is over.\n\n", "## Stop\n\nThe pilot is over.\n\n",
                      "## Stop\n\nThe owner stops every run until further notice.\n\n", "## Permit\n\nThe owner allows a dry\nrun.\n\n",
                      "## Permit\n\nThis permits a proof of concept.\n\n", "## Law\n\nThe ruling settled gap 1.\n\n", "## Stop\n\nIt pauses all further runs.\n\n", "## Permit\n\nThe owner authorized a run.\n\n", "## Stop\n\nEvery bank paused each run.\n\n",
                      "## Permit\n\n- Owner approved X001 on an isolated build.\n\n",
                      f"## Permit\n\n- Owner approved X001 {line}\n\n",
                      f"## Permit\n\n- Owner approved X001 on the isolated build sha256:{line}\n\n",
                      f"## Answer\n\n- Owner approved G001 as answered {line}\n\n",
                      f"## Review\n\n- Independent review passed X001 with objections {line}\n\n",
                      f"## Old\n\n- Withdrawn 2026-01-01, stopped. Owner approved X001 {line}\n\n",
                      f"## Old\n\n- Withdrawn 2026-01-01, a run of X001 failed. Owner approved ZZ-01 {line}\n\n"):
            with self.subTest(entry):
                self.write(path, head + entry + rest)
                self.assertNotEqual(work(), before)

    def test_real_use_stays_blocked_and_the_mark_stays_visible(self):
        self.attest("ZZ-02")
        audit = self.audit()
        reasons = audit.readiness("ZZ-02")[1]
        self.assertIn("ZZ-01 G001", reasons)
        self.assertIn("ZZ-01 LR001 careful result, not legally confirmed", reasons)
        self.assertIn("G001", audit.gaps)
        with redirect_stdout(StringIO()) as out:
            self.assertTrue(audit.careful.report("ZZ-02", {"ZZ-01", "ZZ-02"}))
        for text in ("NOT LEGALLY CONFIRMED: LR001 for Q001/XX (G001)", "A ruling that allows a delay", "a lawyer checks them", "no release check"):
            self.assertIn(text, out.getvalue())
        self.assertFalse(audit.decisions.check("G001")[0] == "choice")

    def test_a_gap_that_disappears_does_not_confirm_the_rule(self):
        self.attest("ZZ-01")
        self.gov("Careful-Results", "# Empty")
        audit = self.audit()
        self.assertIn("ZZ-01 LR001 careful result, not legally confirmed", audit.readiness("ZZ-01")[1])
        self.assertTrue(audit.errors)

    def test_no_result_without_the_owner_or_after_a_change(self):
        for change in (lambda: self.pick("0" * 64), lambda: self.pick(mark="- Withdrawn, the text changed. "),
                       lambda: self.pick(mark="- An agent says: "),
                       lambda: self.gov("Careful-Results", ROW.replace("Pay at once", "Pay later"))):
            self.pick()
            self.assertEqual(self.missing(), [])
            change()
            self.renew()
            self.assertIn("LR001 not picked by the owner in its present text", self.missing())
            self.gov("Careful-Results", ROW)

    def test_two_picks_for_one_result_are_an_error(self):
        first = self.audit().careful.revision("LR001")
        for older in ("0" * 64, first):
            self.write("07-Decisions/Decision-Log.md", f"- Owner picked LR001 for ZZ-01 {older}\n- Owner picked LR001 for ZZ-01 {first}\n")
            self.assertTrue(any("more than one pick" in e for e in self.audit().errors))
        self.write("07-Decisions/Decision-Log.md", f"“Pay at once”\n- Withdrawn, text changed. Owner picked LR001 for ZZ-01 {'0' * 64}\n- Owner picked LR001 for ZZ-01 {first}\n")
        self.renew()
        self.assertEqual(self.missing(), [])

    def test_the_mark_is_shown_and_is_no_defect(self):
        with redirect_stdout(StringIO()) as out:
            audit = self.audit()
            audit.dimensions.report("ZZ-02", {"ZZ-01", "ZZ-02"})
        self.assertIn("NOT LEGALLY CONFIRMED: ZZ-01 follows LR001", out.getvalue())
        self.assertNotIn(careful.REASON, out.getvalue())
        self.write(release.NOTE, f"{release.HEADER}\n|---|---|---|\n| One | ZZ-02 | |\n")
        with redirect_stdout(StringIO()) as out:
            self.assertEqual(release.main(["--rules"], self.root), 0)
        self.assertIn("ZZ-02 held up by G001 NOT LEGALLY CONFIRMED LR001", out.getvalue())
        self.assertIn("0 of 1 rules approved", out.getvalue())

    def test_the_recording_steps_end_with_a_pass(self):
        """Mark and row with their renewals, then pick, review and approval. Recording those reopens nothing."""
        self.write("07-Decisions/Decision-Log.md", "# Decisions")
        audit = self.audit()
        self.write("07-Decisions/Decision-Log.md", f"“Pay at once”\n- Owner picked LR001 for ZZ-01 {audit.careful.revision('LR001')}\n" + "".join(
            f"- {kind} ZZ-01 {audit.attested('ZZ-01')}\n" for kind in approvals.KINDS))
        self.assertEqual(self.design(), [])

    def test_new_law_for_the_question_undoes_the_pick(self):
        self.gov("Legal-Findings", self.finding.replace("Timing open", "A new ruling narrows it"))
        self.renew()
        self.assertIn("LR001 not picked by the owner in its present text", self.missing())

    def refused(self, text):
        self.pick()
        self.assertTrue(any(text in m for m in self.missing()), self.missing())
        self.assertTrue(any(text in r for r in self.design()))

    def test_no_result_where_the_law_is_clear(self):
        for state in ("mandatory", "prohibited", "permitted-discretion"):
            with self.subTest(state):
                self.gov("Legal-Opinions", self.opinion.replace("reasoned", state))
                self.refused(f"the legal position is {state}")
        self.gov("Legal-Opinions", self.opinion)
        self.gov("Legal-Findings", self.finding.replace("qualified", "supported"))
        self.refused("the law answers Q001/timing/XX")
        self.gov("Legal-Findings", self.finding)
        self.register("legal", "binding")
        self.refused("the law gives an answer")

    def test_no_result_if_the_law_answers_one_issue_of_the_question(self):
        self.gov("Legal-Scope", "| G001 | XX | - | Q001/timing Q001/refund | 2026-01-01 |")
        self.gov("Legal-Opinions", self.opinion.replace("| timing |", "| timing refund |"))
        self.gov("Legal-Findings", self.finding + "\n" + self.finding.replace("timing", "refund").replace("qualified", "supported"))
        self.refused("the law answers Q001/refund/XX")

    def test_no_result_while_any_evidence_is_open(self):
        law = next(line for line in self.search.splitlines() if line.startswith("| E001")).replace("discretion", "context")
        kept = self.search.replace("discretion", "context")
        for state in ("pending", "unavailable", "binding"):
            with self.subTest(state):
                cells = law.replace("E001", "E008").split("|")
                cells[4] = f" {state} "
                self.gov("Evidence-Search", kept + "\n" + "|".join(cells))
                self.gov("Legal-Authorities", self.authority + "\n" + self.authority.replace("E001", "E008"))
                self.refused("reconcile the binding answer" if state == "binding" else f"E008 law {state}")
        cells = law.replace("E001", "E008").split("|")
        self.gov("Evidence-Search", kept + "\n" + "|".join(cells))
        self.refused("E008 assess relevance")
        self.gov("Evidence-Search", kept)
        self.gov("Legal-Authorities", self.authority)
        self.gov("Decision-Research", "| G001 | conflict | - | - | - | - | - |")
        self.refused("resolve conflicting evidence")

    def test_no_result_while_research_is_unfinished(self):
        for note, text, old, new, reason in (
                ("Resolution-Questions", self.questions, "legal | qualified", "legal | investigate", "the question is investigate"),
                ("Legal-Findings", self.finding, "qualified", "open", "Q001/timing/XX open"),
                ("Legal-Findings", self.finding, "qualified", "conflict", "Q001/timing/XX conflict"),
                ("Legal-Opinions", self.opinion, "reasoned", "evidence-unavailable", "the legal position is evidence-unavailable"),
                ("Legal-Authorities", self.authority, "official", "reproduction", "verify applicable official authority")):
            with self.subTest(reason):
                self.gov(note, text.replace(old, new))
                self.refused(reason)
                self.gov(note, text)
        for state in ("incomplete", "unsearched", "inaccessible", "conflict"):
            with self.subTest(state):
                self.register("legal", state)
                self.refused(f"the search of documents is {state}")

    def test_no_result_without_current_independent_challenges(self):
        self.challenge(name="Author")
        self.assertTrue(any("author cannot" in m for m in self.missing()))
        self.challenge(result="objected")
        self.assertTrue(any("independent challenge outstanding" in m for m in self.missing()))
        self.renew()
        self.gov("Opinion-Challenges", "# Empty")
        self.assertTrue(any("no current independent challenge of the legal position" in m for m in self.missing()))
        self.gov("Resolution-Attempts", "# Empty")
        self.assertTrue(any("no recorded end of the search" in m for m in self.missing()))

    def test_a_conditional_policy_or_scheme_question_is_open(self):
        for kind in ("policy", "scheme"):
            with self.subTest(kind):
                self.gov("Resolution-Questions", self.questions.replace("financial | conditional", f"{kind} | conditional"))
                self.refused("Q002 has no careful result")
                self.gov("Resolution-Questions", self.questions.replace("financial | conditional", f"{kind} | supported"))
                self.pick()
                self.assertNotIn("Q002 has no careful result", self.missing())

    def test_the_entry_quotes_the_words_that_the_owner_picked(self):
        digest = self.audit().careful.revision("LR001")
        line = f"- Owner picked LR001 for ZZ-01 {digest}\n"
        for entry, passes in ((f"## A\n\nHe chose “Pay\nat once”.\n\n{line}", True), (f"## A\n\nHe agreed.\n\n{line}", False),
                              (f"## B\n\n“Pay at once”\n\n## A\n\nHe agreed.\n\n{line}", False),
                              (f"## A\n\nHe refused to “Pay at once or later”. Pay at once?\n\n{line}", False)):
            with self.subTest(entry):
                self.write("07-Decisions/Decision-Log.md", entry)
                self.renew()
                self.assertEqual(not any("word for word" in m for m in self.missing()), passes)

    def test_whoever_prepared_the_result_did_not_challenge_it(self):
        for name in ("Peer", "peer ", "Reviewer"):
            with self.subTest(name):
                self.gov("Careful-Results", ROW.replace("| Analyst |", f"| {name} |"))
                self.refused("who challenged this gap")

    def test_a_pick_needs_its_row_until_it_is_withdrawn(self):
        self.write("05-Specifications/Example.md", RULE.replace(" Not legally confirmed (LR001)", ""))
        self.gov("Careful-Results", "# Empty")
        self.gov("Knowledge-Gaps", "# Empty")
        self.assertTrue(any("LR001 was picked and has no valid row" in e for e in self.audit().errors))
        self.write("07-Decisions/Decision-Log.md", self.log.replace("- Owner", "- Withdrawn, a ruling answers it. Owner"))
        self.assertFalse(any("LR001" in e for e in self.audit().errors))

    def test_a_picked_rule_cannot_leave_the_row_unnoticed(self):
        both = ROW.replace("| ZZ-01 |", "| ZZ-01 ZZ-02 |")
        self.gov("Knowledge-Gaps", "| G001 | ZZ-01 ZZ-02 | Which policy? | Verify scope |")
        self.write("05-Specifications/Example.md", RULE.replace("Effect", "Effect. Not legally confirmed (LR001)"))
        self.gov("Careful-Results", both)
        line = f"“Pay at once”\n- Owner picked LR001 for ZZ-01 ZZ-02 {self.audit().careful.revision('LR001')}\n"
        self.write("07-Decisions/Decision-Log.md", line)
        self.renew()
        self.assertEqual((self.audit().errors, self.missing()), ([], []))
        self.gov("Knowledge-Gaps", "| G001 | ZZ-01 | Which policy? | Verify scope |")
        self.write("05-Specifications/Example.md", RULE)
        self.gov("Careful-Results", ROW)
        self.assertTrue(any("LR001 was picked for ZZ-02" in e for e in self.audit().errors))
        self.write("07-Decisions/Decision-Log.md", line.replace(" ZZ-02 ", " "))
        self.renew()
        self.assertIn("LR001 not picked by the owner in its present text", self.missing())

    def test_an_overdue_source_blocks_although_no_text_changed(self):
        path = self.root / "09-Research-Governance/Source-Registry.md"
        path.write_text(path.read_text(encoding="utf-8").replace("2026-01-01", "2024-01-01"), encoding="utf-8")
        self.pick()
        self.assertTrue(any("review due" in m for m in self.missing()), self.missing())

    def test_every_question_of_the_gap_needs_its_own_result(self):
        self.gov("Resolution-Questions", self.questions.replace("financial | conditional", "financial | investigate"))
        self.refused("Q002 has no careful result")
        self.gov("Resolution-Questions", self.questions)
        self.gov("Legal-Scope", "| G001 | XX YY | - | Q001/timing | 2026-01-01 |")
        self.refused("Q001/YY has no careful result")

    def test_a_rule_that_the_result_does_not_name_stays_blocked(self):
        self.gov("Knowledge-Gaps", "| G001 | ZZ-01 ZZ-02 | Which policy? | Verify scope |")
        self.refused_rule = self.design("ZZ-02")
        self.assertIn("ZZ-02 G001 Q001/XX has no careful result", self.refused_rule)

    def test_mark_and_result_belong_together(self):
        for rule, row in ((RULE.replace(" Not legally confirmed (LR001)", ""), ROW), (RULE, "# Empty"),
                          (RULE.replace("Effect", "Effect. Not legally confirmed (LR001)"), ROW)):
            self.write("05-Specifications/Example.md", rule)
            self.gov("Careful-Results", row)
            self.assertTrue(any("must carry the mark" in e for e in self.audit().errors))
        self.write("05-Specifications/Example.md", RULE)
        for old, new in (("G001", "G009"), ("Q001/XX", "Q002/XX"), ("ZZ-01", "ZZ-09"), ("| ZZ-01 |", "| ZZ-01 ZZ-01 |"), ("LR001", "L001"),
                         ("A ruling that allows a delay", "-")):
            self.gov("Careful-Results", ROW.replace(old, new))
            self.assertTrue(any("invalid careful result" in e for e in self.audit().errors), new)
        self.write("05-Specifications/Example.md", RULE.replace("Effect", "Effect. Not legally confirmed (LR001)"))
        self.gov("Careful-Results", ROW.replace("| ZZ-01 |", "| ZZ-01 ZZ-02 |"))
        self.assertIn("LR001 names a rule that G001 does not affect", self.audit().errors)
        self.write("05-Specifications/Example.md", RULE)
        self.gov("Careful-Results", ROW + "\n" + ROW.replace("LR001", "LR002"))
        self.assertTrue(any("second careful result" in e for e in self.audit().errors))

    def test_a_vault_without_results_works_as_before(self):
        (self.root / "09-Research-Governance/Careful-Results.md").unlink()
        self.write("05-Specifications/Example.md", RULE.replace(" Not legally confirmed (LR001)", ""))
        self.write("07-Decisions/Decision-Log.md", "# Decisions")
        audit = self.audit()
        self.assertEqual(audit.errors, [])
        self.assertIn("ZZ-01 G001", audit.readiness("ZZ-01")[1])
        self.assertTrue(audit.careful.design("ZZ-01", {"ZZ-01"})[1])

    def test_a_pick_line_is_no_damaged_approval(self):
        self.assertEqual(approvals.unclear(self.log), {})
        self.assertTrue(approvals.unclear(self.log.replace("picked", "approved")))
        self.assertIn("drops the owner's pick", "".join(approvals.log_warnings(self.log, "# Decisions")))
        gone = self.log.replace("- Owner", "- Withdrawn, a ruling of 3 May answers it. Owner")
        found = list(approvals.log_warnings(self.log, gone))
        self.assertEqual(len(found), 1)
        self.assertIn("LR001 for ZZ-01, a ruling of 3 May answers it. Read whether", found[0])
        self.assertEqual(list(approvals.log_warnings(gone, gone + "More\n")), [])

    def test_a_withdrawn_pick_gives_a_reason(self):
        for start, wrong in (("- Withdrawn. ", True), ("- Withdrawn: ", True), ("- Withdrawn 2026-01-01. ", True), ("- Withdrawn, wrong. ", True), ("- Withdrawn. _", True),
                             ("- Withdrawn 2026-01-01, a ruling answers it. ", False)):
            with self.subTest(start):
                self.write("07-Decisions/Decision-Log.md", self.log.replace("- Owner", start + "Owner"))
                self.assertEqual(any("gives no reason" in e for e in self.audit().errors), wrong)

    def test_a_record_that_readers_do_not_see_is_an_error(self):
        line = self.log.strip()
        for text in (f"```\n{line}\n```", f"~~~text\n{line}\n~~~", f"<!--\n{line}\n-->", f"<!-- note --> {line}", f"<details>\n{line}\n</details>",
                     f"<div hidden\n>\n{line}\n</div>", f"<?\n{line}\n?>", f"<![CDATA[\n{line}\n]]>", f"%%\n{line}\n%%", f"$$\n{line}\n$$", f"$$ {line} $$", f"```\r\n{line}\r\n```",
                     f"```\n- Owner approved ZZ-01 {'0' * 64}\n```"):
            with self.subTest(text):
                self.write("07-Decisions/Decision-Log.md", text)
                self.assertTrue(any("would count unseen" in e for e in self.audit().errors))
        self.write("07-Decisions/Decision-Log.md", line + "\n\nWrite `<!-- x -->` or `--ready`. Two < three > one.\n")
        self.assertFalse(any("unseen" in e for e in self.audit().errors))


class PickRecordTests(TestCase):
    """The text comes first. The owner's pick of exactly that text comes in a later commit."""
    git, commit = test_reviewed.ReviewedTests.git, test_reviewed.ReviewedTests.commit
    refused, accepted = test_reviewed.ReviewedTests.refused, test_reviewed.ReviewedTests.accepted

    def setUp(self):
        test_reviewed.ReviewedTests.setUp(self)
        self.write(test_reviewed.NOTE, RULE)
        self.write("09-Research-Governance/Careful-Results.md", ROW)

    def pick(self):
        self.write(approvals.LOG, f"# Decisions\n\n- Owner picked LR001 for ZZ-01 {self.audit().careful.revision('LR001')}\n")

    def test_text_and_pick_cannot_arrive_together(self):
        self.pick()
        self.refused("owner pick", staged=True)

    def test_a_pick_of_a_committed_text_is_accepted(self):
        self.commit()
        self.pick()
        self.accepted(staged=True)

    def test_a_pick_of_another_text_is_refused(self):
        self.commit()
        self.write("09-Research-Governance/Careful-Results.md", ROW.replace("Pay at once", "Pay later"))
        self.pick()
        self.refused("owner pick", staged=True)
