"""Synthetic probes for draft review, delivery, impact and selection."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from review import draft_questions
import shift_left as sl


class ShiftLeftTests(TestCase):
    def test_lifecycle_transfer_and_unrelated_text(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "Draft.md"
            for line, expected in [
                    ("Freeze the account during a reservation", True),
                    ("Mandate revoked before a correction", True),
                    ("Account closure during an incoming return", True),
                    ("The closest account has a hold", False),
                    ("The window closes during delivery", False)]:
                path.write_text(line)
                with redirect_stdout(StringIO()) as out:
                    draft_questions(path)
                self.assertEqual("Lifecycle review:" in out.getvalue(), expected, line)

    def test_selection(self):
        first = dict(id="first", task="audit", rule="R1", state="blocked", after=[], reopen="new source")
        second = dict(first, id="second", state="queued", after=["first"])
        third = dict(second, id="third", after=[])
        self.assertEqual(sl.select([first, second, third], {"R1"}), third)
        self.assertIsNone(sl.select([first, second], {"R1"}))
        self.assertEqual(sl.select([dict(first, state="done", evidence="review"), second], {"R1"}), second)
        for bad in [dict(first, reopen=""), dict(first, state="done"), dict(first, state="active"),
                    dict(first, after=["second"]), dict(first, after=["unknown"]), second]:
            with self.assertRaises(ValueError):
                sl.select([bad, second], {"R1"})

    def test_new_record_required(self):
        record = "+- Task: x Counterexample: y Disposition: z Evidence: a Resume: b"
        for line in ("", record[1:], record.split(" Resume")[0]):
            with patch.object(sl.subprocess, "check_output", side_effect=["scripts/a.py", line]):
                with self.assertRaises(ValueError):
                    sl.check_diff("main")
        with patch.object(sl.subprocess, "check_output", side_effect=["05-Specifications/x.md", record]):
            sl.check_diff("main")

    def test_cache_matches_fresh_after_change_and_removal(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "05-Specifications"
            folder.mkdir()
            path = folder / "A.md"
            path.write_text("a")
            def build(_):
                return {"R1": path.read_text() if path.exists() else "gone"}
            with patch.object(sl, "build", side_effect=build) as mock:
                for _ in range(2):
                    self.assertEqual(sl.lookup(root, ["R1"]), {"R1": "a"})
                self.assertEqual(mock.call_count, 1)
                path.write_text("b")
                self.assertEqual(sl.lookup(root, ["R1"]), {"R1": "b"})
                path.unlink()
                self.assertEqual(sl.lookup(root, ["R1"]), {"R1": "gone"})
                self.assertEqual(sl.lookup(root, ["R1"], True), sl.lookup(root, ["R1"]))

    def test_vault_wide_gap(self):
        with patch("research.Audit") as audit:
            audit.return_value.configure_mock(
                errors=[], defs={"A": "One", "B": "Two"}, sources={}, reverse={},
                gaps={"G999": ("*", "issue", "resolution")},
                blocks={"A": {"G999"}, "B": {"G999"}})
            row = sl.build(Path("."))["G999"]
            self.assertEqual(row["impact"], ["A", "B"])
            self.assertEqual(row["direct_flags"], {"A": ["G999"], "B": ["G999"]})
