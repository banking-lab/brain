"""Public examples for scoped evidence and readiness propagation."""
from contextlib import redirect_stdout
from datetime import date
from io import StringIO
from pathlib import Path
import unittest
from unittest.mock import patch

from evidence_checks import evaluate, fields
from research import Audit, ROOT, closure, main


class EvidenceTests(unittest.TestCase):
    def result(self, facts, day="2027-01-01"):
        return evaluate(fields("case=A role=sender"), fields(facts),
                        "2027-01-01", "2027-02-01", day)

    def test_release_window(self):
        for day, expected in (("2026-12-31", "incompatible"), ("2027-01-01", "supports"),
                              ("2027-02-01", "incompatible"), ("?", "inconclusive")):
            self.assertEqual(self.result("role=sender case=A", day), expected)

    def test_contradiction_survives_missing_evidence(self):
        self.assertEqual(self.result("case=? role=sender"), "inconclusive")
        self.assertEqual(self.result("case=B role=?", "?"), "incompatible")
        self.assertEqual(self.result("case=A role=receiver"), "incompatible")

    def test_malformed_evidence(self):
        for raw in ("case=A", "case=A case=B role=sender", "case= role=sender",
                    "case=A role=sender extra=1", "case=A role"):
            with self.assertRaises(ValueError):
                self.result(raw)

    def change(self, note, old, new):
        read = Path.read_text

        def modified(path, *args, **kwargs):
            body = read(path, *args, **kwargs)
            if path.stem != note:
                return body
            self.assertIn(old, body)
            return body.replace(old, new, 1)
        return patch.object(Path, "read_text", modified)

    def test_coverage_alone_misses_wrong_issuer(self):
        with self.change("Delayed-Confirmation", "Malformed evidence quarantined",
                         "Malformed evidence accepted"):
            audit = Audit(ROOT, date.today())
        self.assertFalse(audit.errors)
        self.assertFalse(any(audit.missing[r] for r in closure(["REC-02"], audit.dependencies)))
        self.assertTrue(audit.verification.results["P"]["paths"]["issuer-control"])

    def test_shared_issuer_authority(self):
        with self.change("Public-Traces", "sender=payeePSP", "sender=wrong"):
            audit = Audit(ROOT, date.today())
        for root in ("REC-02", "MSG-09", "ADP-07"):
            self.assertTrue(any("no-valid-witness" in issue for issue in audit.blocks[root]))

    def test_lost_witness_and_adapter_dependency(self):
        with self.change("Public-Traces", "crosswalk=approved | supports", "crosswalk=? | inconclusive"):
            audit = Audit(ROOT, date.today())
        self.assertEqual(audit.verification.results["M"]["evidence"]["positive/compatible"],
                         ["no-valid-witness"])
        for root in ("MSG-09", "ADP-07"):
            self.assertTrue(any("no-valid-witness" in issue for issue in audit.blocks[root]))

    def test_promoted_counterexample_blocks_controls(self):
        with self.change("Public-Traces", "evidence=broker | incompatible", "evidence=broker | supports"):
            out = StringIO()
            with redirect_stdout(out):
                self.assertEqual(main(["--controls", "ADP-07"]), 2)
            self.assertIn("offset-only", out.getvalue())
