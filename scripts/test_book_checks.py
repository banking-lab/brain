"""Regression probes for public financial evidence only."""
from datetime import date
import unittest

from book_checks import rounded, compare, items
from research import Audit, ROOT
from spec_checks import Verification, TRACES


class BookTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.v = Audit(ROOT, date.today()).verification

    def altered(self, old, new):
        v = self.v
        notes = v.notes.copy()
        self.assertEqual(notes[TRACES].count(old), 1)
        notes[TRACES] = notes[TRACES].replace(old, new)
        return Verification(notes, v.sources, v.evidence, v.issues, v.owners, v.baseline).results

    def test_lost_negative_despite_consistent_verdict(self):
        result = self.altered("pages=gap opening=prior-close totals=matched | incompatible",
                              "pages=complete opening=prior-close totals=matched | supports")
        self.assertEqual(result["A"]["contrasts"]["lost-page"], ["lost-counterexample"])

    def test_balanced_but_unmatched(self):
        for bad in ("X1:10000", "I1:10000 I1:10000 I3:-10000"):
            results = self.altered("I1:10000", bad)
            self.assertEqual(results["B"]["statements"]["in-ma"], ["entries"])

    def test_mirror_differs(self):
        results = self.altered("through | FR.EUR.be | 10000 | FR.EUR.ma | 10000",
                               "through | FR.EUR.be | 9999 | FR.EUR.ma | 9999")
        for key in ("in-ma", "in-be"):
            self.assertIn("mirror", results["B"]["statements"][key])

    def test_known_conflict_with_gap(self):
        self.assertEqual(compare(dict(scope="A", balance=5), dict(scope="B", balance="?")),
                         {"scope", "unknown"})

    def test_signed_identity_and_multiplicity(self):
        self.assertNotEqual(items("A:1 B:-1"), items("-"))
        self.assertNotEqual(items("A:1 A:1"), items("A:2"))
        self.assertEqual(items("A:1 B:-1"), items("B:-1 A:1"))

    def test_exact_amounts(self):
        for rate in ("0", "-1", "?", "1e3"):
            self.assertEqual(rounded(100, rate), "blocked")
        self.assertEqual(rounded(1, "0.499999999999999999999"), "blocked")
        self.assertEqual(rounded(1, "0.500"), "1")
        self.assertEqual(rounded(100, "10.805"), "1081")
