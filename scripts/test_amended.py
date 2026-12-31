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
        return amended.open_citations(self.root, research.Audit(self.root, date(2026, 1, 1)))

    def test_only_a_changed_article_without_its_change_is_listed(self):
        for text, listed in (("S001 Article 4 asks it", True), ("x\n| MA | (S001 Art 1 and 9) |", True), ("S001 Articles 1 to 3", True),
                             ("S001 Art. 7 bis", True), ("S001 Articles 8–10", True), ("S001 Articles 1, 2 and 6", False),
                             ("S001 Article 7", False), ("S001 Article 40", False), ("S001 on page 4", False),
                             ("S001 Article 2, S003 Article 4", False), ("Article 4 of S003 and S001", False),
                             ("S001 Article 4 and later S002", False), ("S001 Article 4\n\nS002 leaves it as it is.", False),
                             ("S001 Article 4, see [[Comparison]]", False), ("S001 Article 4, see [[Other]]", True), ("S0011 Article 4", False)):
            with self.subTest(text):
                self.assertEqual(bool(self.look(text)[0]), listed)
        self.assertEqual(amended.describe(self.look("a\nS001 Articles 9 and 3")[0]),
                         [f"{OWNER}:2 cites S001 Articles 3 9, which S002 changes"])

    def test_one_text_of_a_collection(self):
        self.changes("| S002 | S001 | 5/W/2017 | 7 | - |")
        for text, listed in (("S001 circular 5/W/2017 Article 7", True), ("S001 law 103 Article 7", False),
                             ("S001 circular 5/W/2017 Article 2, and directive 2/W/2019, Article 7", False),
                             ("S001 law 103 Article 7 and circular 5/W/2017 Article 2", False)):
            with self.subTest(text):
                self.assertEqual(bool(self.look(text)[0]), listed)

    def test_table_and_unsorted_sources(self):
        for row in ("| S002 | S999 | - | 3 | x |", "| S999 | S001 | - | 3 | x |", "| S002 | S001 | - | some | x |", "| S002 | S001 | 3 | x |"):
            self.changes(row)
            self.assertEqual(len(self.look()[2]), 1, row)
        self.gov("Source-Registry", self.source + "\n" + self.newer.replace("Section 1", "Section 1. Form: amending"))
        self.changes()
        self.assertEqual(self.look()[1], ["S002"])
        for row in ("| S002 | - | - | - | A bill |", "| S002 | S001 | - | 3 | x |"):
            self.changes(row)
            self.assertEqual(self.look()[1:], ([], []))
        (self.root / amended.NOTE).unlink()
        self.assertEqual(self.look()[1], ["S002"])

    def test_report(self):
        for text, code, words in (("S001 Article 4", 2, "1 citations to check"), ("S001 Article 1", 0, "0 citations to check")):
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
        self.commit(("09-Research-Governance/Source-Registry.md",
                     self.source + "\n" + self.newer + "\n" + self.newer.replace("S002", "S003").replace("newer", "third")
                     .replace("Section 1", "Section 1. Form: amending")))
        self.assertIn("Say in Source-Changes which registered source these change, or put a dash: S003.", warned())
