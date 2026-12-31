"""Public tests for the package of texts that the builders of the small trial get."""
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest

import trial_package as package

NOTE = """# Rules

**Words.** A word.

- Its list.

| Rule | Must |
|---|---|
| AA-07 | seven |

**Others.** Another draft.

- Last.

## Kept

Text.

```
# no heading
```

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

    def test_a_passage_brings_its_list_and_stops(self):
        text = self.built(("Rules", "passage: Words."))["Rules.md"]
        self.assertIn("Its list.", text)
        self.assertNotIn("AA-07", text)
        self.assertNotIn("Another draft", text)
        text = self.built(("Rules", "passage: Others."))["Rules.md"]
        self.assertIn("Last.", text)
        self.assertNotIn("Kept", text)

    def test_reads_or_refuses_every_line_of_the_table(self):
        head = "| Note | Part |\n|---|---|\n| [[Rules]] | rules: AA-01 |\n"
        self.assertEqual(len(package.wanted(head + "\n| [[Rules]] | rules: AA-02 |\n")), 2)
        for line in (" | [[Rules]] | rules: AA-02 |", "| Rules | rules: AA-02 |", "[[Rules]] rules: AA-02", "| [[Rules]] | rules: AA-01 |"):
            with self.subTest(line), self.assertRaises(ValueError):
                package.wanted(head + line)
        with self.assertRaises(ValueError):
            package.wanted("no table")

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
        listed = (root / "08-Roadmap" / "First-Build.md").read_text(encoding="utf-8").split("The trial follows these 30 approved rules")[1].split("Everything else")[0]
        names = set(re.findall(r"[A-Z]+-[0-9]+", listed.replace("MSG-01 to MSG-05", "MSG-01, MSG-02, MSG-03, MSG-04 and MSG-05")))
        taken = {n.strip() for _, part in package.wanted(files["Trial-Package.md"]) if part.startswith("rules: ") for n in part[7:].split(",")}
        for name, part in package.wanted(files["Trial-Package.md"]):
            if part.startswith("passage: "):
                note = next(root.glob(f"0*/{name}.md")).read_text(encoding="utf-8")
                self.assertNotIn("\n|", package.take(note, part), f"{name}, {part}")
        self.assertEqual(len(names), 30)
        self.assertEqual(taken, names | {"CFG-02"})
        text = "\n".join(files.values())
        for name in taken:
            self.assertIn(f"\n| {name} |", text)


if __name__ == "__main__":
    unittest.main()
