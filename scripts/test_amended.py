"""Public probes for citations of a text that a newer source has changed."""
from contextlib import redirect_stdout
from datetime import date
from io import StringIO
import os
from unittest import TestCase
from unittest.mock import patch

import amended
import approvals
import research
import test_parallel
import test_research

OWNER = "05-Specifications/Owner.md"


class AmendedTests(TestCase):
    write, gov = test_research.HarnessTests.write, test_research.HarnessTests.gov
    git, commit = test_parallel.Repository.git, test_parallel.Repository.commit

    def setUp(self):
        test_research.HarnessTests.setUp(self)
        hosted = patch.dict(os.environ, GITHUB_ACTIONS="")
        hosted.start()
        self.addCleanup(hosted.stop)
        self.newer = self.source.replace("S001", "S002").replace("/document", "/newer")
        self.gov("Source-Registry", self.source + "\n" + self.newer)
        self.changes("| S002 | S001 | - | 3 to 5, 7 bis and 9 | [[Comparison]] |")

    def changes(self, *lines):
        self.gov("Source-Changes", "\n".join(["| Newer text | Older text | Part | Articles | Remarks |", "|---|---|---|---|---|", *lines]))

    def look(self, text=None):
        if text is not None:
            self.write(OWNER, text)
        return amended.Citations(self.root, research.Audit(self.root, date(2026, 1, 1)))

    def test_only_a_changed_article_without_its_change_is_listed(self):
        for text, listed in (("S001 Article 4 asks it", True), ("x\n| MA | (S001 Art 1 and 9) |", True), ("S001 Articles 1 to 3", True),
                             ("S001 Art. 7 bis", True), ("S001 Articles 8–10", True), ("S001 Articles 1, 2 and 6", False),
                             ("S001 Article 7", False), ("S001 Article 40", False), ("S001 on page 4", False),
                             ("S001 Article 2, S003 Article 4", False), ("Article 4 of S003 and S001", False),
                             ("S001 Article 4 and later S002", False), ("S001 Article 4\n\nS002 leaves it as it is.", False),
                             ("S001 Articles 1(f), 2, 4 and 6b", True), ("S001 article 1 §2 and 9", True), ("S001 Articles 10 to 12", False),
                             ("S001 Articles 5 to 7", True), ("S001 Article 7 ter", False), ("S001 Article 6b to 8", True), ("S001 VII.4", False),
                             ("S001 Article 4, see [[Comparison]]", False), ("S001 Article 4, see [[Other]]", True), ("S0011 Article 4", False)):
            with self.subTest(text):
                self.assertEqual(bool(self.look(text).found), listed)
        self.assertEqual(amended.describe(self.look("a\nS001 Articles 9 and 3\nb\nS001 Article 9").found),
                         [f"{OWNER}:2 cites S001 Articles 9, 3, which S002 changes", f"{OWNER}:4 cites S001 Article 9, which S002 changes"])

    def test_articles_with_the_number_of_their_book(self):
        self.changes("| S002 | S001 | - | VII.57, VII.59 and VII.59/3 | - |")
        for text, listed in (("S001 VII.59 §2", True), ("S001 VII.57 to VII.59/1 and more", True), ("S001 VII.56/1 to VII.58", True),
                             ("S001 VII.2, VII.59", True), ("S001 VII.59/2", False), ("S001 VII.58", False), ("S001 XX.59", False),
                             ("S001 Article 59", False), ("S001 VII.59/2 to VII.59/4", True), ("VII.59 of S001", False)):
            with self.subTest(text):
                self.assertEqual(bool(self.look(text).found), listed)

    def test_a_range_holds_what_lies_between(self):
        self.changes("| S002 | S001 | - | 1 to 11 bis | - |")
        for text, listed in (("S001 Article 7 bis", True), ("S001 Article 11 bis", True), ("S001 Article 11 ter", False), ("S001 Article 12", False)):
            with self.subTest(text):
                self.assertEqual(bool(self.look(text).found), listed)

    def test_a_settled_place_leaves_the_note_alone(self):
        row = "| S002 | S001 | - | 4 | - |"
        for line, listed, wrong in (("| [[Owner]] | S002 | Only a date changes |", False, 0), ("| [[Example]] | S002 | Only a date changes |", True, 0),
                                    ("| [[Other]] | S002 | Only a date changes |", True, 1),
                                    ("| [[Owner]] | S001 | Only a date changes |", True, 0), ("| [[Owner]] | S002 | Fine |", True, 1),
                                    ("| Owner | S002 | Only a date changes |", True, 1)):
            self.changes(row, "", "| Note | Newer text | What was compared |", "|---|---|---|", line)
            look = self.look("S001 Article 4")
            self.assertEqual((bool(look.found), len(look.problems)), (listed, wrong), line)

    def test_one_text_of_a_collection(self):
        self.changes("| S002 | S001 | 5/W/2017 or circular Art | 7 | - |")
        for text, listed in (("S001 circular 5/W/2017 Article 7", True), ("S001 law 103 Article 7", False), ("S001 circular Art 7", True), ("S001 Circular article 7", True),
                             ("S001 circular 5/W/2017 Article 2 and circular Article 7", True),
                             ("S001 circular 5/W/2017 Article 2, and directive 2/W/2019, Article 7", False),
                             ("S001 law 103 Article 7 and circular 5/W/2017 Article 2", False)):
            with self.subTest(text):
                self.assertEqual(bool(self.look(text).found), listed)

    def test_table_and_unsorted_sources(self):
        for row in ("| S002 | S999 | - | 3 | x |", "| S999 | S001 | - | 3 | x |", "| S002 | S001 | - | some | x |", "| S002 | S001 | 3 | x |"):
            self.changes(row)
            self.assertEqual(len(self.look().problems), 1, row)
            with patch.object(research, "ROOT", self.root), redirect_stdout(StringIO()) as out:
                self.assertEqual(research.main(["--as-of", "2026-01-01", "--amended"]), 1)
            self.assertIn("Source-Changes:", out.getvalue())
        self.gov("Source-Registry", self.source + "\n" + self.newer.replace("Section 1", "Section 1. Form: amending"))
        self.changes()
        self.assertEqual(self.look().unsorted, ["S002"])
        for row in ("| S002 | - | - | - | A bill |", "| S002 | S001 | - | 3 | x |"):
            self.changes(row)
            look = self.look()
            self.assertEqual((look.unsorted, look.problems), ([], []))
        (self.root / amended.NOTE).unlink()
        self.assertEqual(self.look().unsorted, ["S002"])

    def test_report(self):
        for text, code, words in (("S001 Article 4", 2, "1 places to check"), ("S001 Article 1", 0, "0 places to check")):
            self.write(OWNER, text)
            with patch.object(research, "ROOT", self.root), redirect_stdout(StringIO()) as out:
                self.assertEqual(research.main(["--as-of", "2026-01-01", "--amended"]), code)
            self.assertIn(words, out.getvalue())

    def test_delivery_names_only_what_the_change_adds(self):
        def warned():
            return " ".join(approvals.amended_citations(self.root, "main", "HEAD"))

        table = (self.root / amended.NOTE).read_text(encoding="utf-8")
        self.changes()
        self.write(OWNER, "S001 Article 4")
        self.git("init", "-q", "-b", "main")
        self.commit()
        self.git("checkout", "-qb", "task")
        self.commit(("README.md", "x"))
        self.assertEqual(warned(), "")
        # The newer text arrives after the note.
        self.commit((amended.NOTE, table))
        self.assertIn(f"{OWNER}:1 cites S001 Article 4, which S002 changes. Read the newer text.", warned())
        with redirect_stdout(StringIO()) as out:
            approvals.warn(self.root, "main", False)
        self.assertIn("WARNING: " + OWNER, out.getvalue())
        self.git("branch", "-qf", "main", "HEAD")
        # A moved line is not new, and a new citation is.
        self.commit((OWNER, "More\n\nS001 Article 4"))
        self.assertEqual(warned(), "")
        self.commit((OWNER, "S001 Article 4\nS001 Article 9"))
        self.assertIn("cites S001 Article 9,", warned())
        self.assertNotIn("Article 4", warned())
        self.commit((OWNER, "S001 Article 4\nS001 Article 4"))
        self.assertIn(f"{OWNER}:2 cites S001 Article 4,", warned())
        self.commit((OWNER, "\n".join(f"S001 Article {n % 3 + 3}" for n in range(12))))
        self.assertIn(" and 3 more. Read", warned())
        # Only the staged text is read before a commit.
        self.commit((OWNER, "S001 Article 4"))
        self.write(OWNER, "S001 Article 9")
        for staged in (False, True):
            if staged:
                self.git("add", "-A")
            with redirect_stdout(StringIO()) as out:
                approvals.warn(self.root, "main", True)
            self.assertEqual("cites S001 Article 9" in out.getvalue(), staged)
        # A lost row and a damaged one are named, and a failure stops nothing.
        self.changes()
        self.commit((OWNER, "S001 Article 4"))
        self.assertIn("no longer says that S002 changes S001", warned())
        self.changes("| S002 | S001 | 3 | x |")
        self.commit(("README.md", "y"))
        self.assertIn("Source-Changes:3 needs", warned())
        with patch.object(amended, "Citations", side_effect=ValueError("odd")), redirect_stdout(StringIO()) as out:
            approvals.warn(self.root, "main", False)
        self.assertIn("WARNING: Citations of changed texts were not checked: odd", out.getvalue())
        self.commit((amended.NOTE, table))
        self.commit(("09-Research-Governance/Source-Registry.md",
                     self.source + "\n" + self.newer + "\n" + self.newer.replace("S002", "S003").replace("newer", "third")
                     .replace("Section 1", "Section 1. Form: amending")))
        self.assertIn("Say in Source-Changes which registered source these change, or put a dash: S003.", warned())

    def test_delivery_names_what_one_mention_or_a_settled_place_keeps_quiet(self):
        def warned():
            return " ".join(approvals.amended_citations(self.root, "main", "HEAD"))

        table = (self.root / amended.NOTE).read_text(encoding="utf-8")
        settled = table + "\n\n| Note | Newer text | What was compared |\n|---|---|---|\n| [[Owner]] | S002 | Only a date changes |"
        self.write(OWNER, "S001 Article 4\nS001 Article 9")
        self.git("init", "-q", "-b", "main")
        self.commit()
        self.git("checkout", "-qb", "task")
        cites = f"{OWNER}:1 cites S001 Article 4, which S002 changes; {OWNER}:2 cites S001 Article 9"
        for change in ((OWNER, "S001 Article 4\nS001 Article 9\n\nS002 is newer."), (OWNER, "S001 Article 4\nS001 Article 9\nSee [[Comparison]]"), (amended.NOTE, settled)):
            with self.subTest(change[0]):
                self.git("reset", "-q", "--hard", "main")
                self.commit(change)
                self.assertIn(cites, warned())
                self.assertIn("counts as compared", warned())
        # The line itself names the newer text, so nothing is hidden.
        self.git("reset", "-q", "--hard", "main")
        self.commit((OWNER, "S001 Article 4 and S002\nS001 Article 9, unchanged in S002"))
        self.assertEqual(warned(), "")
        for quiet in ((OWNER, "S001 Article 4\nS002 is newer."), (amended.NOTE, settled)):
            with self.subTest(quiet[0]):
                self.git("checkout", "-q", "main")
                self.commit(quiet)
                self.git("checkout", "-q", "-B", "task")
                self.commit((OWNER, "More\n" + (self.root / OWNER).read_text(encoding="utf-8")))
                self.assertEqual(warned(), "")
                self.commit((OWNER, (self.root / OWNER).read_text(encoding="utf-8") + "\nS001 Article 3"))
                self.assertRegex(warned(), "^" + OWNER + r":\d cites S001 Article 3, which S002 changes. The note names the newer source elsewhere")

    def test_delivery_names_articles_that_a_row_loses(self):
        def warned(*rows):
            self.changes(*rows)
            self.commit()
            return " ".join(approvals.amended_citations(self.root, "main", "HEAD"))

        self.git("init", "-q", "-b", "main")
        self.commit()
        self.git("checkout", "-qb", "task")
        for row, lost in (("3 to 5 and 9", "Article 7 bis"), ("4, 7 bis and 9", "Articles 3 to 5"), ("1 to 6, 7 bis, 9 and 12", ""), ("9, 7 bis, 3 to 5", "")):
            with self.subTest(row):
                text = warned(f"| S002 | S001 | - | {row} | [[Comparison]] |")
                self.assertEqual("no longer says that S002 changes S001 " + lost in text, bool(lost), text)
        self.assertIn("Articles 3 to 5, 7 bis, 9", warned("| S002 | S001 | circular Art | 3 to 5, 7 bis and 9 | - |"))
        self.assertEqual("", warned("| S002 | S001 | - | 3 to 5 | - |", "| S002 | S001 | - | 7 bis and 9 | - |"))
