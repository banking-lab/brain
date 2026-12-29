"""History review regressions. No candidate execution."""
from datetime import date
from pathlib import Path
from unittest.mock import patch
import unittest

import research
from history_checks import explore, faults, orders, unmodeled, verdict


class HistoryTests(unittest.TestCase):
    def test_order_and_incomplete_histories(self):
        self.assertEqual(24, len(orders("ABCR", [])))
        self.assertEqual(12, len(orders("ABCR", [("A", "B")])))
        self.assertEqual("conflict", verdict("AB", ["AB", "BA"], ["AB"]))
        self.assertEqual("inconclusive", verdict("AB", [], ["AB"]))
        self.assertEqual("violation", verdict("AB", ["BA"], ["AB"]))
        with self.assertRaises(ValueError):
            orders("AB", ["AC"])
        with self.assertRaises(ValueError):
            list(explore("AB", "RAB=A RAB=A"))
        actual = dict(explore("AB", "ARB=B BAR=B"))
        self.assertEqual(("race", "", "omission"), (actual["ARB"], actual["BAR"], actual["RAB"]))

    def test_crash_lost_ack_and_stale_worker(self):
        self.assertIn("exclusion", faults("suppress", (
            "tombstone release", "old/P/v1/-", "fence", "fence", "start>closed")))
        self.assertEqual({"contract", "recovery", "identity", "retry", "exclusion"}, faults(
            "commit", ("intent work retain", "a/P/v1/j1 b/P/v2/j2", "lookup", "lookup dedup",
                       "start>query query>closed,start")))
        self.assertIn("recovery", faults("unknown", (
            "retain inquiry", "-", "lookup", "lookup", "start>closed")))
        self.assertIn("effects", faults("commit", ("intent retain", "-", "a", "a", "start>closed")))

    def test_scan_finds_omitted_selection(self):
        v = research.Audit(research.ROOT, date.today()).verification
        del v.data["Path"]["competing"]
        self.assertTrue(any("swap durable order" in lead for lead in unmodeled(v, {"SCT-03"})))
        self.assertFalse(list(unmodeled(v, set())))

    def test_deferred_capability_cannot_be_selected(self):
        a = research.Audit(research.ROOT, date.today())
        sim = a.blockers.simulation
        row = sim.rows["G007"]
        self.assertFalse(sim.tasks("G007"))
        sim.rows["G007"] = row._replace(disposition="EXPERIMENTAL_CONFIGURABLE")
        self.assertTrue(sim.tasks("G007"))

    def test_limited_behavior_still_requires_current_proof(self):
        a = research.Audit(research.ROOT, date.today())
        b = a.blockers
        key = "Q020"
        gap = "G007"
        b.attempts[gap][key] = [a.today.isoformat(), "limited", "result", "fallback",
                                "E212", "new build", b.work_revision(gap)]
        tasks, waits = b.work(gap)
        self.assertTrue(any(s.startswith(key + " limited") for s in waits))
        self.assertFalse(any(s.startswith(key) for s in tasks))
        self.assertTrue(b.empirical_flags(gap, "behavior"))
        b.attempts[gap][key][-1] = "0" * 64
        self.assertIn(key + " reassess stale attempt", b.work(gap)[0])
        self.assertTrue(any(t.startswith(key) for t in b.investigations.tasks(gap)))
        b.attempts[gap][key][-1] = b.work_revision(gap)
        b.attempts[gap][key][0] = "2020-01-01"
        self.assertTrue(any(t.startswith(key) for t in b.investigations.tasks(gap)))
        del b.attempts[gap][key]
        self.assertTrue(any(s.startswith(key) for s in b.work(gap)[0]))

    def test_removing_race_without_losing_tags(self):
        read = Path.read_text
        def edited(p, *args, **kwargs):
            text = read(p, *args, **kwargs)
            if p.stem == "Ordinary-Cases":
                return "".join(s for s in text.splitlines(True) if "swap durable order" not in s)
            return text
        with patch.object(Path, "read_text", edited):
            a = research.Audit(research.ROOT, date.today())
        self.assertFalse(a.errors)
        self.assertFalse(any(a.missing[r] for r in research.closure(["SCT-20"], a.dependencies)))
        self.assertIn("winner-evidence", a.verification.results["O"]["races"]["request-first"])
        self.assertTrue(any("paths competing" in flag for flag in a.blocks["SCT-20"]))
