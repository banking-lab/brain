"""Public probes for draft prompts, impact, the index, delivery records and the handoff."""
from contextlib import closing, redirect_stderr, redirect_stdout
from datetime import date
from io import StringIO
import json
import os
import re
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import research
from review import PROMPTS, draft_questions
import shift_left as sl

RECORD = ("- Task: Probe one thing Counterexample: Two orders swapped "
          "Disposition: Isolated draft error Evidence: See `scripts/a.py` Resume: Return to audit")


class TemporaryCase(TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path


class DraftTests(TemporaryCase):
    def prompts(self, text):
        with redirect_stdout(StringIO()) as out:
            draft_questions(self.write("Draft.md", text))
        return out.getvalue()

    def test_lifecycle_leads_and_unrelated_text(self):
        for line, expected in [
                ("Freeze the account during a reservation", True),
                ("Mandate revoked before a correction", True),
                ("Account closure during an incoming return", True),
                ("The closest account has a hold", False),
                ("The window closes during delivery", False)]:
            self.assertEqual("Lifecycle review [possible lines Draft.md:1]" in self.prompts(line), expected, line)

    def test_claims_of_absence_are_listed(self):
        # The first five were written after reading too little. The rule existed. The next four
        # come from a later draft, which the first pattern passed over.
        for line, expected in [
                ("No text read protects income from a trade in the same way.", True),
                ("The French code has no article on who must prove it.", True),
                ("No Moroccan law covers a lost login.", True),
                ("At BE a duty to do this was not found.", True),
                ("Nothing was found for the time after the liquidation.", True),
                ("The law says nothing about who signs.", True),
                ("At FR and MA the texts read do not say so.", True),
                ("The Moroccan circular does not name a period.", True),
                ("If the statutes are silent, the bank asks.", True),
                # Forms that the second pattern passed over, taken from notes in the vault or modelled on them.
                ("Neither text speaks of a login.", True),
                ("None of the three sources says this.", True),
                ("The laws set no time for this.", True),
                ("The text sets no period.", True),
                ("The law orders a refusal but names no way to find out.", True),
                ("Article 24(2) does not say whether it counts.", True),
                ("S250 does not define the words.", True),
                ("No such decree was found.", True),
                ("None of the texts names it.", True),
                ("The code does not regulate this.", True),
                ("We could not find a ruling.", True),
                ("The directive gives no answer.", True),
                ("The guidelines do not address this.", True),
                ("The code contains no such rule.", True),
                ("The regulation text does not fix a day.", True),
                ("No circular was found.", True),
                ("Pending transfers are not mentioned.", True),
                ("An order sent before the death is not addressed.", True),
                ("The term was not further defined.", True),
                ("It does not say which event makes a transfer.", True),
                ("They do not expressly name the bank.", True),
                ("It says nothing on the deadline.", True),
                ("The case is not named, and the result is not stated.", True),
                ("Whether heirs count is not stated.", True),
                ("Whether a signature is enough is not said.", True),
                ("They were not named there.", True),
                ("They do not mention a wrong number.", True),
                ("It does not define the reason.", True),
                ("The regulation sets no period.", True),
                ("The payment is not settled and the customer is not covered.", False),
                ("It does not give the money back.", False),
                ("The company gives a reason that does not mention a suspicion.", False),
                ("The customer has no right by law.", False),
                ("Neither bank says why.", False),
                ("The law sets a period of ten days.", False),
                ("The bank has no doubt and refuses nobody.", False),
                ("The bank does not say that it reported.", False),
                ("The judgment names the assets covered.", False)]:
            self.assertEqual("Absence review [possible lines Draft.md:1]" in self.prompts(line), expected, line)
        self.assertRegex(self.prompts("Hello"), r"Absence review \[no wording.*decree part.*already cites")

    def test_questions_do_not_depend_on_wording(self):
        # None of these contains a lifecycle trigger. The question must still be asked once.
        for line in ("The customer dies while a transfer is pending", "Garnishment follows reservation",
                     "A joint holder is removed before the correction",
                     "A signatory is removed between approval and dispatch", "The account becomes dormant", "Hello"):
            text = self.prompts(line)
            for name in PROMPTS:
                self.assertEqual(text.count(name + " ["), 1, (line, name))
            self.assertIn("Lifecycle review [no wording match, still ask]", text)
        self.assertRegex(text, r"No wording matched for: .*\bdeadline\b.*not clearance")

    def test_scanned_amendments_are_questioned(self):
        self.assertRegex(self.prompts("Hello"), r"\[authority\].*page image.*struck-through")

    def test_every_location_is_listed(self):
        self.assertIn("Race review [possible lines Draft.md:1,3]", self.prompts("Retry\nplain\nCancel"))
        self.assertIn("Draft.md:1,2,3,4,5,6,7,8,9]", self.prompts("\n".join(["Account close dialog"] * 9)))


class ImpactTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = research.Audit(sl.ROOT, date.today())
        cls.data = sl.build(sl.ROOT)

    def test_related_rules_without_a_declared_link_are_visible(self):
        row = self.data["ACC-02"]
        seen = {r for name in ("impact", "prerequisites", "unlinked_same_case", "unlinked_same_note")
                for r in row[name]}
        self.assertLessEqual({"ACC-05", "ACC-06", "CFG-05"}, seen)
        self.assertIn("Delayed-Confirmation", row["examples"])

    def test_every_relation_of_every_rule_is_reported_once(self):
        for rid, owner in self.audit.defs.items():
            row = self.data[rid]
            lists = [row[n] for n in ("impact", "prerequisites", "unlinked_same_case", "unlinked_same_note")]
            seen = [r for values in lists for r in values]
            self.assertEqual(len(seen), len(set(seen)), rid)
            self.assertLessEqual({r for r, o in self.audit.defs.items() if o == owner}, set(seen), rid)
            self.assertIn(owner, row["notes"])
            direct = {r for r, cells in self.audit.matrix.items() if rid in cells[3].split()}
            self.assertLessEqual(direct, set(row["impact"]), rid)

    def test_cited_sources_never_look_unused(self):
        self.assertIn("G002", self.data["S091"]["open_gaps"]["evidence_records"])
        self.assertIn("Ordinary-Liability", self.data["S186"]["named_or_cited_in"])

    def test_named_notes_match_the_files(self):
        # Read the files directly. Comparing with the audit's own maps hid missing mentions.
        texts = {p.stem: p.read_text(encoding="utf-8") for area in research.AREAS
                 for p in (sl.ROOT / area).rglob("*.md")}
        words = {name: set(re.findall(r"[A-Za-z0-9-]+", re.sub(r"\]\([^)]*\)", "]", text)))
                 for name, text in texts.items()}
        for key, row in self.data.items():
            named = {name for name in texts if key in words[name]}
            if key in self.audit.sources:
                url = re.search(r"\]\(([^)#]+)", self.audit.sources[key][0])[1]
                named |= {name for name, text in texts.items() if re.search(re.escape(url) + r"[)#]", text)}
            self.assertLessEqual(named, set(row["named_or_cited_in"]), key)

    def test_governance_mentions(self):
        self.assertIn("Knowledge-Gaps", self.data["ACC-01"]["governance_notes"])
        for sid in self.audit.sources:
            row = self.data[sid]
            if not any([*row["open_gaps"].values(), row["impact"], row["named_or_cited_in"], row["governance_notes"]]):
                for folder in (sl.GOV, "07-Decisions"):
                    for path in (sl.ROOT / folder).glob("*.md"):
                        if path.stem not in research.INDEXES:
                            self.assertNotRegex(path.read_text(encoding="utf-8"), rf"\b{sid}\b", path.name)

    def test_open_gaps_and_flags(self):
        table = (sl.ROOT / sl.GOV / "Knowledge-Gaps.md").read_text(encoding="utf-8")
        for gap, rules in re.findall(r"^\| (G\d+) \| ([^|]+) \|", table, re.M):
            self.assertEqual(self.data[gap]["open_gaps"]["direct"], [gap])
            for rid in rules.split():
                self.assertIn(gap, self.data[rid]["open_gaps"]["direct"])
                self.assertIn(gap, self.data[rid]["direct_flags"][rid])
        # Independent of the audit's maps: a source shows every gap on a rule it directly supports.
        gaps = {rid: {g for g, rules in re.findall(r"^\| (G\d+) \| ([^|]+) \|", table, re.M) if rid in rules.split()}
                for rid in self.audit.defs}
        matrix = (sl.ROOT / sl.GOV / "Coverage-Matrix.md").read_text(encoding="utf-8")
        for line in matrix.splitlines():
            cells = [c.strip() for c in line.strip("|").split("|")]
            if cells[0] in gaps:
                for sid in re.findall(r"S\d+", cells[3]):
                    self.assertLessEqual(gaps[cells[0]], set(self.data[sid]["open_gaps"]["direct"]), (sid, cells[0]))
                    near = self.data[cells[0]]["open_gaps"]
                    far = self.data[sid]["open_gaps"]
                    self.assertLessEqual({*near["direct"], *near["only_via_prerequisites"]},
                                         {*far["direct"], *far["only_via_prerequisites"]}, (sid, cells[0]))
        # Gaps reached only through prerequisites stay separate and name the rule that carries them.
        self.assertNotIn("G002", gaps["BKS-04"])
        for key in ("BKS-04", "S326"):
            self.assertNotIn("G002", self.data[key]["open_gaps"]["direct"])
            self.assertIn("INS-07", self.data[key]["open_gaps"]["only_via_prerequisites"]["G002"])
        self.assertFalse(any(self.data["CFG-01"]["open_gaps"].values()))
        for row in self.data.values():
            for gap, rules in row["open_gaps"]["only_via_prerequisites"].items():
                self.assertTrue(rules and all(gap in gaps[r] for r in rules))
                self.assertNotIn(gap, row["open_gaps"]["direct"])
        # A gap that is both direct and reached through a prerequisite is listed once, so the label must say so.
        with redirect_stdout(StringIO()) as out:
            research.main(["--impact", "BKS-04"])
        self.assertIn("Further open gaps, only through prerequisites:", out.getvalue())

    def test_survey_background_is_not_evidence(self):
        table = (sl.ROOT / sl.GOV / "Evidence-Search.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| E\d+ \| (G\d+) \| [^|]+ \| [^|]+ \| (S\d+) \|", table, re.M)
        self.assertTrue(rows)
        for sid in self.audit.sources:
            links = self.data[sid]["open_gaps"]
            self.assertEqual(set(links["evidence_records"]), {g for g, s in rows if s == sid and g in self.audit.gaps}, sid)
            self.assertFalse(set(links["evidence_records"]) & set(links["survey_background"]))
        # A source cited only in a surveyed note is labelled background.
        self.assertTrue(any(self.data[s]["open_gaps"]["survey_background"] for s in self.audit.sources))

    def test_scanned_sources_are_questioned_by_rule(self):
        # The rule has an authority case, so wording and case prompts stay silent. The source form does not.
        for args in (["--review", "MAD-06"], ["--impact", "S251"]):
            with redirect_stdout(StringIO()) as out:
                research.main(args)
            self.assertRegex(out.getvalue(), r"Page image check:.*S251 \(amending scan\)")
        self.assertRegex(out.getvalue(), "struck-through")
        with redirect_stdout(StringIO()) as out:
            research.main(["--impact", "S326"])
        self.assertIn("PDF links with no recorded form: S326", out.getvalue())

    def test_direct_flags_are_printed(self):
        with redirect_stdout(StringIO()) as out:
            research.main(["--impact", "INS-07"])
        self.assertRegex(out.getvalue(), r"Open gaps on this rule: .*\bG002\b(.*\n)*Direct flags INS-07: .*\bG002\b")
        with redirect_stdout(StringIO()) as out:
            research.main(["--impact", "S039"])
        self.assertIn("Open gaps on rules this source supports:", out.getvalue())
        self.assertNotIn("Open gaps on this rule:", out.getvalue())

    def test_commands_show_the_same_relations(self):
        # Pick any rule with unlinked neighbours, so adding a real dependency does not break this.
        rid, others = next((r, self.data[r]["unlinked_same_note"]) for r in sorted(self.audit.defs)
                           if self.data[r]["unlinked_same_note"])
        for args in (["--impact", rid], ["--review", rid]):
            with redirect_stdout(StringIO()) as out:
                research.main(args)
            self.assertIn("unlinked_same_note: " + ", ".join(others), out.getvalue())
        self.assertIn("Lifecycle review [", out.getvalue())
        with redirect_stdout(StringIO()) as out:
            research.main(["--impact", "S091"])
        self.assertIn("Payment-Control-Evidence", out.getvalue())

    def test_vault_wide_gap(self):
        self.audit.gaps["G999"] = ("*", "issue", "resolution")
        self.addCleanup(self.audit.gaps.pop, "G999")
        self.assertEqual(self.audit.links("G999")["impact"], sorted(self.audit.defs))


class IndexTests(TemporaryCase):
    def setUp(self):
        super().setUp()
        self.note = self.write("05-Specifications/A.md", "a")
        self.file = self.root / ".harness-cache/impact.sqlite"
        patcher = patch.object(sl, "build", side_effect=lambda _: {"R1": [self.note.read_text()], "R2": ["b"]})
        self.build = patcher.start()
        self.addCleanup(patcher.stop)

    def get(self, keys=("R1",), **options):
        with redirect_stderr(StringIO()) as err:
            result = sl.lookup(self.root, list(keys), **options)
        self.notice = err.getvalue()
        return result

    def sql(self, *commands):
        with closing(sqlite3.connect(self.file)) as db, db:
            for command in commands:
                db.execute(command)

    def test_reuse_and_change(self):
        for _ in range(2):
            self.assertEqual(self.get(), {"R1": ["a"]})
        self.assertEqual((self.build.call_count, self.notice), (1, ""))
        self.note.write_text("c")
        self.assertEqual(self.get(), {"R1": ["c"]})
        self.assertEqual(self.build.call_count, 2)

    def test_fresh_bypasses_the_index(self):
        self.get()
        self.get(fresh=True)
        self.assertEqual(self.build.call_count, 2)

    def test_damage_is_rebuilt(self):
        damage = {
            "garbage": lambda: self.file.write_bytes(b"not a database"),
            "truncated": lambda: self.file.write_bytes(self.file.read_bytes()[:5000]),
            "empty": lambda: self.file.write_bytes(b""),
            "old schema": lambda: self.sql("DROP TABLE impact", "CREATE TABLE impact(id TEXT, data TEXT)"),
            "bad json": lambda: self.sql("UPDATE impact SET data='{'"),
            "plausible edit": lambda: self.sql("UPDATE impact SET data='[]'"),
            "lost row": lambda: self.sql("DELETE FROM impact WHERE id='R1'"),
        }
        for name, break_it in damage.items():
            with self.subTest(name):
                self.get()
                break_it()
                before = self.build.call_count
                self.assertEqual(self.get(), {"R1": ["a"]})
                self.assertEqual(self.build.call_count, before + 1)
                if name != "lost row":
                    self.assertIn("Using a fresh result", self.notice)
                self.assertEqual(self.get(), {"R1": ["a"]})
                self.assertEqual((self.build.call_count, self.notice), (before + 1, ""))

    def test_unusable_location_still_answers(self):
        self.write(".harness-cache", "a file where the folder belongs")
        self.assertEqual(self.get(), {"R1": ["a"]})
        self.assertIn("Using a fresh result", self.notice)
        with patch.object(sl.os, "replace", side_effect=PermissionError("read-only")):
            (self.root / ".harness-cache").unlink()
            self.assertEqual(self.get(), {"R1": ["a"]})
        self.assertEqual(list((self.root / ".harness-cache").iterdir()), [])

    def test_locked_index_still_answers(self):
        self.get()
        with closing(sqlite3.connect(self.file, isolation_level=None)) as db:
            db.execute("BEGIN EXCLUSIVE")
            self.assertEqual(self.get(), {"R1": ["a"]})

    def test_real_errors_still_fail(self):
        for fresh in (True, False):
            with self.assertRaisesRegex(ValueError, "Unknown .* NOPE-1"):
                self.get(["NOPE-1"], fresh=fresh)
        self.note.write_text("changed")
        self.build.side_effect = ValueError("broken vault")
        with self.assertRaisesRegex(ValueError, "broken vault"):
            self.get()

    def test_change_during_indexing_is_refused(self):
        with patch.object(sl, "fingerprint", side_effect=["before", "after"]), \
                self.assertRaisesRegex(ValueError, "changed during indexing"):
            self.get()
        self.assertFalse(self.file.exists())

    def test_fingerprint_covers_every_input(self):
        seen = {sl.fingerprint(self.root)}
        for name in ("scripts/x.py", ".agents/skills/x/SKILL.md", "09-Research-Governance/X.md", "42-New/X.md"):
            self.write(name, "x")
            seen.add(sl.fingerprint(self.root))
        with patch.object(sl, "date") as today:
            today.today.return_value = date(2000, 1, 1)
            seen.add(sl.fingerprint(self.root))
        self.assertEqual(len(seen), 6)


class DeliveryTests(TemporaryCase):
    """Use a real repository. Mocked Git output previously hid unfilled and copied records."""

    def git(self, *args):
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@example.org",
                        "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", *args],
                       check=True, env=env, stdout=subprocess.DEVNULL)

    def setUp(self):
        super().setUp()
        self.git("init", "-q", "-b", "main")
        self.write("scripts/a.py", "1")
        self.write("START.md", "start\n")
        self.write(sl.FINDINGS, RECORD + "\n")
        self.git("add", "-A")
        self.git("commit", "-qm", "base")
        self.git("checkout", "-qb", "work")

    def check(self, path="scripts/a.py", record=None, where="START.md", staged=True, text="changed"):
        self.git("reset", "-q", "--hard", "main")
        self.write(path, text)
        if record:
            self.write(where, (self.root / where).read_text() + record + "\n")
        self.git("add", "-A")
        if not staged:
            self.git("commit", "-qm", "work")
        sl.check_diff("main", staged, self.root)

    def test_valid_record(self):
        good = RECORD.replace("one thing", "another thing").replace("Two orders", "Three orders")
        for staged in (True, False):
            for where in ("START.md", sl.FINDINGS):
                self.check(record=good, where=where, staged=staged)
        for evidence in ("[a](a.py)", "../scripts/a.py", "./scripts/a.py", "a.py", "[[Note#Part]]", "commit 0123abc",
                         "test_real passes", "https://github.com/banking-lab/brain/pull/15", "PR #15", "Pull request 13",
                         "`.githooks/pre-commit`", "commit 0123ABC",
                         "[[05-Specifications/Note|the note]]", "R1 changed"):
            with self.subTest(evidence):
                files = {"scripts/a.py", "START.md", "05-Specifications/Note.md", ".githooks/pre-commit"}
                fields = sl.RECORD.findall(good.replace("See `scripts/a.py`", evidence))[0]
                self.assertEqual(sl.record_problems(
                    fields, files, {"R1"}, {"0123abc", "0123ABC", "test_real"}.__contains__), [])
        self.check(record=good.replace("Return to audit", "None."))
        self.git("reset", "-q", "--hard", "main")
        self.write("scripts/test_a.py", "def test_real(self):")
        self.git("add", "-A")
        self.git("commit", "-qm", "test")
        head = subprocess.check_output(["git", "-C", str(self.root), "rev-parse", "--short=9", "HEAD"], text=True)
        self.git("branch", "-f", "main")
        for staged in (True, False):
            for evidence in ("Commit " + head.strip(), "test_real passes"):
                self.check(record=good.replace("See `scripts/a.py`", evidence), staged=staged)
            with self.assertRaises(ValueError):
                self.check(record=good.replace("See `scripts/a.py`", "test_missing at 1234567"), staged=staged)
        self.git("config", "color.diff", "always")
        self.check(record=good)

    def test_worthless_records(self):
        good = RECORD.replace("one thing", "another thing").replace("Two orders", "Three orders")
        for record in (
                None, RECORD, RECORD.replace("Probe one thing", "probe, one thing!"),
                RECORD.replace("swapped", "swapped again"),
                "- Task: question Counterexample: attempted case Disposition: classification "
                "Evidence: result Resume: next action",
                "- Task: x Counterexample: y Disposition: z Evidence: a Resume: b",
                "- Task: tbd tbd Counterexample: tbd tbd Disposition: Isolated draft error Evidence: `scripts/a.py` Resume: tbd",
                good.replace("scripts/a.py", "README.md"), good.replace("See `scripts/a.py`", "Step #1 was done"),
                good.replace("See `scripts/a.py`", "https://github.com/other/repo/pull/3"),
                "- Task: my question Counterexample: an attempted case Disposition: existing checks suffice classification "
                "Evidence: `scripts/a.py` Resume: the next action",
                good.replace("scripts/a.py", "START.md"), good.replace("Three orders swapped", "None"),
                RECORD.replace("Probe one thing", "Something reworded entirely"),
                good.replace("Isolated draft error", "All is fine"),
                good.replace("scripts/a.py", "scripts/missing.py"),
                good.replace("See `scripts/a.py`", "It works now"),
                good.split(" Resume")[0]):
            with self.subTest(record), self.assertRaises(ValueError):
                self.check(record=record)

    def test_a_weakness_without_a_better_check_is_announced(self):
        """The author finds the weakness, records it and leaves the check as it was."""
        good = RECORD.replace("one thing", "another thing").replace("Two orders", "Three orders")
        weak = good.replace("Isolated draft error", "Reusable method weakness, recorded only")
        task = '[{"id": "improve-it", "state": "%s"}]'
        named = weak.replace("Return to audit", "Leave it to `improve-it`")
        for path, record, text, expected in (
                ("05-Specifications/X.md", weak, "x", 1), (sl.GOV + "/Knowledge-Gaps.md", weak, "x", 1), (sl.QUEUE, weak, task % "queued", 1),
                (sl.QUEUE, named, task % "queued", 0), (sl.QUEUE, named, task % "blocked", 0), (sl.QUEUE, named, task % "done", 1),
                (sl.QUEUE, named.replace("improve-it", "improve-it-all"), task % "queued", 1),
                (sl.QUEUE, named.replace("improve-it", "re-improve-it"), task % "queued", 1), (sl.QUEUE, named.replace("`improve-it`", "improve-it"), task % "queued", 1),
                (sl.QUEUE, named, '[{"id": null, "state": "queued"}]', 1), (sl.QUEUE, named, '[{"id": 5}]', 1), (sl.QUEUE, named, "{damaged", 1),
                (sl.QUEUE, good.replace("Return to audit", "Leave it to `improve-it`") + "\n" + weak.replace("Probe", "Test").replace("Three", "Four"), task % "queued", 1),
                (sl.QUEUE, weak + "\n" + good.replace("Probe", "Test").replace("Three", "Four"), task % "queued", 1),
                (sl.QUEUE, weak.replace("See `scripts/a.py`", "See `scripts/a.py` and `improve-it`"), task % "queued", 0),
                ("05-Specifications/X.md", good, "x", 0), ("scripts/a.py", weak, "x", 0), (".agents/skills/x/SKILL.md", weak, "x", 0),
                (sl.GOV + "/Draft-Review.md", weak, "x", 0), (sl.GOV + "/History-Review.md", weak, "x", 0)):
            for staged in (True, False):
                with self.subTest(path=path, text=text, staged=staged, record=record), redirect_stdout(StringIO()) as out:
                    self.check(path, record, staged=staged, text=text)
                self.assertEqual(out.getvalue().count("improves no check or instruction"), expected)

    def test_scope_covers_new_places(self):
        for path in ("AGENTS.md", ".github/workflows/x.yml", ".githooks/pre-commit", sl.QUEUE, "01-Research/X.md",
                     "02-Domain-Knowledge/X.md", "06-Evaluation-Strategy/X.md", "05-Specifications/Évil.md",
                     "09-Research-Governance/Coverage-Matrix.md", "42-Unheard-Of/X.md"):
            with self.subTest(path), self.assertRaisesRegex(ValueError, "Add a shift-left record"):
                self.check(path)
        self.assertEqual(sl.EXEMPT, {"README.md", "LICENSE", "START.md", sl.FINDINGS})
        for path in sl.EXEMPT:
            self.check(path)

    def test_staged_and_committed_are_distinct(self):
        self.check("README.md")
        self.write("scripts/a.py", "staged only")
        self.git("add", "-A")
        with self.assertRaises(ValueError):
            sl.check_diff("main", True, self.root)
        self.git("reset", "-q", "--hard")
        self.write("scripts/a.py", "committed")
        self.git("commit", "-qam", "work")
        with self.assertRaises(ValueError):
            sl.check_diff("main", False, self.root)

    def test_rename_out_of_scope_is_seen(self):
        self.git("mv", "-f", "scripts/a.py", "README.md")
        with self.assertRaisesRegex(ValueError, "scripts/a.py"):
            sl.check_diff("main", True, self.root)

    def test_a_copied_challenge_revision_stops_delivery(self):
        row = "| G001 | R | 2026-01-01 | passed | {} | objection | response |\n"
        name = sl.GOV + "/Independent-Challenges.md"
        self.git("checkout", "-q", "main")
        self.write(name, row.format("a"))
        self.git("add", "-A")
        self.git("commit", "-qm", "challenge")
        self.git("checkout", "-qB", "work")
        good = RECORD.replace("one thing", "another thing").replace("Two orders", "Three orders")
        for staged in (True, False):
            with self.subTest(staged), self.assertRaisesRegex(ValueError, "G001 has a new revision and the same reasoning"):
                self.check(name, good, staged=staged, text=row.format("b"))

    def test_a_task_that_main_closed_does_not_come_back(self):
        def queue(**states):
            return "[" + ",\n".join(f'{{"id": "{k.replace("_", "-")}", "state": "{v}"}}' for k, v in states.items()) + "]"

        self.git("checkout", "-q", "main")
        # The second version removes a task and finishes another one, as a merge to main does.
        for text in (queue(split_up="queued", ready="queued", open="queued").replace('"id": ', '"id":'),
                     queue(ready="done", open="queued")):
            self.write(sl.QUEUE, text)
            self.git("add", "-A")
            self.git("commit", "-qm", "queue")
        self.git("checkout", "-qB", "work")
        good = RECORD.replace("one thing", "another thing").replace("Two orders", "Three orders")
        for text, back in ((queue(split_up="queued", ready="done", open="queued"), "split-up"),
                           (queue(split_up="done", ready="done", open="queued"), "split-up"),
                           (queue(ready="queued", open="queued"), "ready"),
                           (queue(split_up="queued", ready="blocked", open="queued"), "split-up, ready"),
                           (queue(open="done", split="queued", split_up_more="queued"), None)):
            # The other test covers committed work.
            with self.subTest(text=text):
                if back:
                    with self.assertRaisesRegex(ValueError, f"brings them back: {back}\\. "):
                        self.check(sl.QUEUE, good, text=text)
                else:
                    self.check(sl.QUEUE, good, text=text)

    def test_an_old_branch_that_merges_main_is_stopped(self):
        row = '{"id": "%s", "state": "%s"}'
        good = RECORD.replace("one thing", "another thing").replace("Two orders", "Three orders")
        self.git("checkout", "-q", "main")
        self.write(sl.QUEUE, "[" + row % ("old", "queued") + "]")
        self.git("add", "-A")
        self.git("commit", "-qm", "queue")
        self.git("checkout", "-qB", "work")
        self.check(sl.QUEUE, good, staged=False, text="[" + row % ("old", "queued") + ", " + row % ("mine", "queued") + "]")
        self.git("checkout", "-q", "main")
        self.write(sl.QUEUE, "[" + row % ("new", "queued") + "]")
        self.git("commit", "-qam", "replace the task")
        self.git("checkout", "-q", "work")
        # A damaged queue on main can be repaired.
        sl.check_queue(sl.queue_states("{damaged"), {"old": "queued"}, lambda key: True)
        # Before the merge the branch has done nothing wrong.
        sl.check_diff("main", False, self.root)
        self.git("merge", "-q", "-X", "ours", "--no-edit", "main")
        with self.assertRaisesRegex(ValueError, "brings them back: old"):
            sl.check_diff("main", False, self.root)

    def test_bad_base_is_reported(self):
        with self.assertRaises(ValueError):
            sl.check_diff("no-such-revision", True, self.root)

    def test_base_ahead_does_not_blame_the_branch(self):
        self.write("README.md", "x")
        self.git("add", "-A")
        self.git("commit", "-qm", "readme")
        self.git("checkout", "-q", "main")
        self.write("scripts/a.py", "2")
        self.git("commit", "-qam", "ahead")
        self.git("checkout", "-q", "work")
        sl.check_diff("main", False, self.root)

    def test_the_hosted_check_answers_only_for_its_own_change(self):
        """GitHub merges a pull request into the newest main, which can be newer than the base that the event names."""
        def output(*args):
            return subprocess.check_output(["git", "-C", str(self.root), *args], text=True).strip()

        def hosted(event="", into=""):
            """Give the value of BASE as the workflow would. A run by hand has no event base and no target branch."""
            text = (Path(sl.__file__).parent.parent / ".github/workflows/research.yml").read_text(encoding="utf-8")
            values = {"github.event.pull_request.base.sha": event, "github.base_ref": into}
            return re.sub(r"\$\{\{(.*?)\}\}", lambda m: next(filter(None, (
                values.get(name.strip(), name.strip().strip("'")) for name in m[1].split("||")))),
                re.search(r"^ +BASE: (.*)$", text, re.M)[1])

        self.assertEqual(hosted(), "refs/remotes/origin/main")
        event = output("rev-parse", "main")
        record = RECORD.replace("one thing", "another thing").replace("Two orders", "Three orders")
        for path, others, own, fault in (("README.md", None, None, False), ("scripts/b.py", record, None, True),
                                         ("scripts/b.py", None, record, False), ("scripts/b.py", None, None, True)):
            with self.subTest(path=path, others=bool(others), own=bool(own)):
                self.git("checkout", "-qB", "work", event)
                self.write(path, "mine")
                if own:
                    self.write("START.md", "start\n" + own + "\n")
                self.git("add", "-A")
                self.git("commit", "-qm", "mine")
                self.git("checkout", "-qB", "main", event)
                self.write("scripts/a.py", "another pull request")
                if others:
                    self.write(sl.FINDINGS, RECORD + "\n" + others + "\n")
                self.git("commit", "-qam", "merged after the event")
                self.git("checkout", "-q", "--detach")
                self.git("merge", "-q", "--no-ff", "-m", "merge of GitHub", "work")
                # Main can move once more before the job fetches it.
                merge = output("rev-parse", "HEAD")
                self.git("checkout", "-q", "main")
                self.git("commit", "-q", "--allow-empty", "-m", "later")
                self.git("update-ref", "refs/remotes/origin/main", "main")
                self.git("checkout", "-q", "--detach", merge)
                if fault:
                    with self.assertRaisesRegex(ValueError, "Add a shift-left record"):
                        sl.check_diff(hosted(event, "main"), False, self.root)
                else:
                    sl.check_diff(hosted(event, "main"), False, self.root)


class QueueTests(TemporaryCase):
    first = dict(id="first", task="audit", rule="R1", state="blocked", after=[], reopen="new source")

    def test_selection(self):
        first = self.first
        second = dict(first, id="second", state="queued", after=["first"])
        third = dict(second, id="third", after=[])
        done = dict(first, state="done", evidence="review")
        self.assertEqual(sl.select([first, second, third], {"R1"}), third)
        self.assertIsNone(sl.select([first, second], {"R1"}))
        self.assertEqual(sl.select([done, second], {"R1"}), second)
        for bad in [dict(first, reopen=""), dict(first, state="done"), dict(first, state="active"),
                    dict(first, after=["second"]), dict(first, after=["unknown"]), second]:
            with self.assertRaises(ValueError):
                sl.select([bad, second], {"R1"})
        with self.assertRaisesRegex(ValueError, "before its prerequisites"):
            sl.select([first, dict(done, id="second", after=["first"])], {"R1"})

    def handoff(self, line, *tasks):
        self.write(sl.QUEUE, json.dumps(tasks))
        self.write(sl.GOV + "/Coverage-Matrix.md", "| R1 | x |\n")
        self.write("START.md", line)
        sl.check_handoff(self.root)

    def test_handoff_follows_the_queue(self):
        queued = dict(self.first, state="queued")
        active = dict(self.first, id="other", state="active", owner="someone")
        self.handoff("- **Next task** — `first` for R1", queued)
        self.handoff("- **Next task** — `other`, already started", active, queued)
        self.handoff("- **Next task** — none eligible", self.first)
        self.write(".agents/skills/shift-left/SKILL.md", "x")
        self.handoff("- **Next task** — `first`, using `shift-left`", queued)
        self.handoff("- **Next task** — `first`, starting from `main`. Uses SHA-256, ISO-20022, PR-15, "
                     "R2026 and CT-01. Run `python3 -B scripts/shift_left.py next`", queued)
        for line, *listed in [("- **Next task** — repeat the finished audit", queued),
                           ("- **Next task** — `other`", queued), ("no task", queued),
                           ("- **Next task** — `first`", self.first),
                           ("- **Next task** — `first`\n- **Next task** — `first`", queued),
                           ("- **Next task** — `first` for R99", queued),
                           ("- **Next task** — the finished audit, not `first`", queued),
                           ("- **Next task** — `first`. Finished. Do `second` instead", queued,
                            dict(queued, id="second", after=["first"])),
                           ("- **Next task** — none eligible", queued),
                           ("- **Next task** — `first`. Finished. Do `not-in-queue` instead", queued),
                           ("- **Next task** — `first`", dict(queued, rule="ZZ-99")),
                           ("- **Next task** — `first`", dict(queued, state="odd"))]:
            with self.subTest(line), self.assertRaises(ValueError):
                self.handoff(line, *listed)

    def test_repository_handoff(self):
        sl.check_handoff(sl.ROOT)


class CommandTests(TestCase):
    def test_the_daily_run_names_approvals_that_lapse(self):
        import approvals
        with patch.object(sys, "argv", ["shift_left.py", "next"]), patch.object(sl, "select", return_value=None), \
                patch.object(approvals, "lapsing", return_value=["2 approved sets stop counting"]), redirect_stdout(StringIO()) as out:
            sl.main()
        self.assertIn("WARNING: 2 approved sets stop counting\n", out.getvalue())
        hosted = (Path(sl.__file__).parent.parent / ".github/workflows/research.yml").read_text(encoding="utf-8")
        self.assertRegex(hosted, r"cron: '\d+ \d+ \* \* \*'")
        self.assertIn("shift_left.py next --fresh | tee", hosted)

    def test_options_reach_the_checks(self):
        with patch.object(sl, "lookup", return_value={}) as lookup, patch.object(sl, "check_diff") as check, \
                redirect_stdout(StringIO()) as out:
            for extra, fresh in ([], False), (["--fresh"], True):
                with patch.object(sys, "argv", ["x", "assess", "ACC-01", *extra]):
                    sl.main()
                self.assertEqual(lookup.call_args.args, (sl.ROOT, ["ACC-01"], fresh))
                self.assertIn("An empty list is not clearance", out.getvalue())
            for extra, staged, push in ([], False, False), (["--staged"], True, False), (["--push"], False, True):
                with patch.object(sys, "argv", ["x", "delivery", "main", *extra]):
                    sl.main()
                self.assertEqual((check.call_args.args, check.call_args.kwargs), (("main", staged), {"push": push}))

    def test_parallel_commands_refuse_and_signal(self):
        import parallel
        for argv, name in ((["ids", "S"], "report_ids"), (["changes", "G014"], "report_changes"),
                           (["update", "HEAD"], "report_update")):
            for clear in (True, False):
                with patch.object(parallel, name, return_value=clear), patch.object(sys, "argv", ["x", *argv]):
                    if clear:
                        sl.main()
                    else:
                        with self.assertRaises(SystemExit) as stop:
                            sl.main()
                        self.assertEqual(stop.exception.code, 2)
        with patch.object(sys, "argv", ["x", "handoff"]), patch.object(sl, "check_handoff"), \
                patch.object(parallel, "check_findings", side_effect=ValueError("repeats")), \
                self.assertRaisesRegex(ValueError, "repeats"):
            sl.main()
