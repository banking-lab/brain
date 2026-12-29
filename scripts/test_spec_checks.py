"""Public regression examples. Never access private evaluation material."""
from contextlib import redirect_stdout
from copy import deepcopy
from datetime import date
from io import StringIO
from pathlib import Path
import unittest
from unittest.mock import patch

import research
import spec_checks as checks
import spec_mutations as mutations


class VerificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = research.Audit(research.ROOT, date.today())
        cls.v = cls.audit.verification

    def changed(self, **kwargs):
        v = self.v
        inputs = dict(notes=v.notes, sources=v.sources, issues=v.issues, owners=v.owners,
                      evidence=v.evidence, baseline=v.baseline)
        return checks.Verification(**{**inputs, **kwargs})

    def test_reviewed_examples_and_all_mutations(self):
        # Age reminders are exercised separately. Expiry alone must not break unrelated commits.
        v = self.changed(issues={k: reason for k, reason in self.v.issues.items()
                                 if not reason.startswith("review due ")})
        self.assertFalse(self.audit.errors)
        self.assertEqual([], v.failures(v.active))
        with redirect_stdout(StringIO()):
            self.assertTrue(mutations.run(v, v.active))

    def test_survivor_and_dirty_baseline_never_pass(self):
        v = self.v
        edit = ("I", "paths", "timeout", "missing-or-ambiguous", checks.TRACES, "absent", "")
        dirty = self.changed(issues={"S051": "unavailable"})
        with patch.object(mutations, "edits", return_value=[edit]), redirect_stdout(StringIO()):
            self.assertFalse(mutations.run(self.changed(issues={}), {"I"}))
            self.assertFalse(mutations.run(dirty, {"I"}))
            self.assertFalse(v.report(set()))

    def test_actual_corridor_deletions(self):
        read = Path.read_text
        for term, path in (("exactly €100", "exact"), ("replay after credit", "replay"),
                           ("Lose every span", "corridor-loss")):
            def edited(p, *args, **kwargs):
                body = read(p, *args, **kwargs)
                if p.stem == "Corridor-Cases":
                    return "".join(line for line in body.splitlines(True) if term not in line)
                return body
            with self.subTest(path=path), patch.object(Path, "read_text", edited):
                audit = research.Audit(research.ROOT, date.today())
                self.assertEqual([], audit.errors)
                scope = research.closure(["MAD-10"], audit.dependencies)
                if path != "corridor-loss":
                    self.assertFalse(any(audit.missing[r] for r in scope))
                self.assertTrue(all(audit.control_cases("MAD-10").values()))
                self.assertIn("missing-or-ambiguous", audit.verification.results["X"]["paths"][path])
                rev, reasons = audit.readiness("MAD-10")
                self.assertNotEqual(self.audit.readiness("MAD-10")[0], rev)
                self.assertTrue(any("paths " + path in r for r in reasons))
                with patch.object(research, "Audit", return_value=audit), redirect_stdout(StringIO()):
                    for mode in ("--invariants", "--status", "--ready", "--controls", "--review"):
                        self.assertEqual(2, research.main([mode, "MAD-10"]), mode)

    def test_scoped_mutations_ignore_unrelated_missing_examples(self):
        notes = dict(self.v.notes)
        notes["Corridor-Cases"] = "".join(line for line in notes["Corridor-Cases"].splitlines(True)
                                          if "exactly €100" not in line)
        v = self.changed(notes=notes, issues={})
        self.assertTrue(v.failures({"X"}))
        self.assertFalse(v.failures({"I"}))
        edits = list(mutations.edits(v, {"I"}))
        self.assertTrue(edits)
        self.assertEqual({"I"}, {edit[0] for edit in edits})

    def test_direct_inga_cannot_precede_correspondent_credit(self):
        data = deepcopy(self.v.data)
        history = data["Trace"]["direct"][-1]
        self.assertIn("debit=0,0,0 send=0,0,0", history)
        # The early dispatch still has an intact hold and correct arithmetic.
        data["Trace"]["direct"][-1] = history.replace(
            "debit=0,0,0 send=0,0,0", "send=10000,10000,0 debit=0,0,0")
        self.assertEqual({"transition"}, checks.trace_errors(data, "direct"))

    def test_accounting_mutants(self):
        for key, index, value, reason in (("p", 4, "108001", "balance"),
                                          ("p", 3, "MA.EUR.fx", "posting"),
                                          ("d", 3, "BE.EUR.customer", "snapshot"),
                                          ("j", 5, "BE.EUR.customer", "posting")):
            data = deepcopy(self.v.data)
            entry = data["Entry"][key]
            entry[index] = value
            self.assertIn(reason, checks.trace_errors(data, entry[0]))
        data = deepcopy(self.v.data)
        data["Entry"]["p"][4] = data["Entry"]["p"][6] = "107999"
        self.assertIn("principal", checks.trace_errors(data, "direct"))

    def test_bounds(self):
        self.assertEqual("U", checks.within(None, 0, 0, "inclusive"))
        self.assertEqual("U", checks.within(9999, 10000, 10000, "exclusive"))
        self.assertEqual("in", checks.within(9999, 10000, 10000, "inclusive"))
        with self.assertRaises(ValueError):
            checks.within(10, 9, 10, "inclusive")

    def test_edition_and_impact(self):
        sources = deepcopy(self.v.sources)
        sources["S066"][0] += " amended"
        v = self.changed(sources=sources)
        with redirect_stdout(StringIO()) as out:
            v.impact("S066")
        for value in ("MAD-13", "MAD-15", "MAD-10", "edition-or-review-changed"):
            self.assertIn(value, out.getvalue())
        for reason in ("superseded", "review due", "unavailable"):
            v = self.changed(issues={"S066": reason})
            self.assertIn("unverified-or-due", v.results["X"]["claims"]["authority"])

    def test_preserved_anchor_cannot_hide_changed_meaning(self):
        notes = dict(self.v.notes)
        note = self.v.owners["INS-07"]
        notes[note] = notes[note].replace("Immediately restore the account", "Never Immediately restore the account")
        self.assertIn("bindings", self.changed(notes=notes).results["I"]["inventory"])

    def test_malformed_and_shrinking_samples(self):
        notes = dict(self.v.notes)
        notes[checks.TRACES] = notes[checks.TRACES].replace("| b | instant-success", "| a | instant-success")
        with self.assertRaises(ValueError):
            self.changed(notes=notes)
        notes = dict(self.v.notes)
        notes[checks.MODEL] = "".join(line for line in notes[checks.MODEL].splitlines(True)
                                      if not line.startswith("| relay |"))
        inventory = self.changed(notes=notes).results["C"]["inventory"]
        self.assertIn("reviewed-scope", inventory)
        self.assertIn("model", inventory)
