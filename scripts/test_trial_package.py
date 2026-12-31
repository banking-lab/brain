"""Public tests for the package of texts that the builders of the small trial get."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import trial_package as package

NOTE = """# Rules

## Kept

Text.

| Rule | Must |
|---|---|
| AA-01 | one |
| AA-02 | two |

### Below

More.

## Left out

Draft.

| Trigger | Inconclusive if |
|---|---|
| first | - |
| second | - |
"""


class PackageTests(unittest.TestCase):
    def built(self, *parts):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "Rules.md").write_text(NOTE)
            rows = "".join(f"| [[{note}]] | {part} |\n" for note, part in parts)
            (root / "Trial-Package.md").write_text("# Trial package\n\n| Note | Part |\n|---|---|\n" + rows)
            return package.build(root)

    def test_takes_only_the_named_parts(self):
        text = self.built(("Rules", "rules: AA-02"), ("Rules", "cases: 2"))["Rules.md"]
        self.assertIn("| AA-02 | two |", text)
        self.assertIn("| second | - |", text)
        for other in ("AA-01", "first", "Draft", "More"):
            self.assertNotIn(other, text)

    def test_a_section_brings_its_sub_sections_and_stops(self):
        text = self.built(("Rules", "section: Kept"))["Rules.md"]
        self.assertIn("More.", text)
        self.assertNotIn("Draft", text)

    def test_refuses_what_it_cannot_find(self):
        for part in (("Rules", "rules: AA-02, AA-09"), ("Rules", "cases: 3"), ("Rules", "section: Gone"), ("Rules", "all"), ("Gone", "section: Kept")):
            with self.subTest(part), self.assertRaises(ValueError):
                self.built(part)
        with self.assertRaises(ValueError):
            self.built()

    def test_the_real_package_holds_every_rule_that_it_names(self):
        root = Path(__file__).resolve().parent.parent
        files = package.build(root)
        self.assertEqual(package.listing(files), package.listing(package.build(root)))
        self.assertGreater(len(files), 10)


if __name__ == "__main__":
    unittest.main()
