"""Sort made-up pull requests, and read the facts of one from a real repository."""
from contextlib import redirect_stdout
from io import StringIO
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
import unittest.mock
import pulls


def pull(*labels, **more):
    return {"number": 7, "state": "open", "body": "Text.", "milestone": None, "pull_request": {"merged_at": None},
            "author_association": "MEMBER", "labels": [{"name": x} for x in labels], **more}


def fact(*files, finished=(), started=(), approval=False):
    return {"files": files, "finished": list(finished), "started": list(started), "approval": approval}


class SortTests(unittest.TestCase):
    def test_kind(self):
        for given, kind in ((fact("05-Specifications/A.md", "scripts/a.py"), pulls.RULES), (fact("scripts/a.py", "START.md"), pulls.METHOD),
                            (fact("05-Specifications/A.md", approval=True), pulls.APPROVAL),
                            (fact("04-Architecture/A.md", "START.md"), pulls.DESIGN), (fact("08-Roadmap/Roadmap.md", "scripts/a.py"), pulls.METHOD), (fact("08-Roadmap/Roadmap.md"), pulls.DESIGN),
                            (fact("09-Research-Governance/Independent-Challenges.md", "START.md"), pulls.RULES),
                            (fact("09-Research-Governance/Harness-Findings.md"), pulls.METHOD),
                            (fact("04-Architecture/A.md", "05-Specifications/A.md"), pulls.RULES)):
            self.assertEqual(pulls.kind(given, {}), kind)

    def test_place(self):
        rules, stages = fact("05-Specifications/A.md", finished=["one", "two"]), {"two": "First"}
        self.assertEqual(pulls.change(pull(), rules, stages, {}, {"two": pulls.RULES}), {"milestone": "First", "labels": [pulls.RULES]})
        self.assertEqual(pulls.change(pull(), rules, {}, {}, {}), {"labels": [pulls.RULES, pulls.LATER]})
        self.assertEqual(pulls.change(pull(), fact("scripts/a.py", finished=["one"]), stages, {}, {}), {"labels": [pulls.METHOD]})
        self.assertEqual(pulls.change(pull(state="closed"), rules, {}, {}, {}), {"labels": [pulls.RULES]})

    def test_each_place_has_its_kind(self):
        for kind, names in ((pulls.RULES, ("01-Research/A.md", "02-Domain-Knowledge/A.md", "03-Product-Requirements/A.md", *pulls.RESULTS)),
                            (pulls.DESIGN, ("00-Vision/A.md", "04-Architecture/A.md", "06-Evaluation-Strategy/A.md", "08-Roadmap/A.md")),
                            (pulls.METHOD, ("README.md", "09-Research-Governance/A.md"))):
            for name in names:
                self.assertEqual(pulls.kind(fact(name), {}), kind, name)
        for tool in ("scripts/a.py", ".agents/skills/a/SKILL.md", ".github/workflows/a.yml", ".githooks/pre-commit", "AGENTS.md"):
            self.assertEqual(pulls.kind(fact(tool, "08-Roadmap/Roadmap.md"), {}), pulls.METHOD, tool)
        root = Path(pulls.__file__).resolve().parents[1]
        self.assertEqual([n for n in pulls.RESULTS if not (root / n).is_file()], [])

    def test_the_finished_task_decides_before_the_files(self):
        kinds, stages = {"design": pulls.DESIGN, "rules": pulls.RULES, "method": pulls.METHOD}, {"design": "Third", "method": "First", "list": "First"}
        for files, finished, expected in (
                (["05-Specifications/A.md"], ["design"], {"milestone": "Third", "labels": [pulls.DESIGN]}),
                (["scripts/a.py"], ["design"], {"milestone": "Third", "labels": [pulls.DESIGN]}),
                (["04-Architecture/A.md"], ["rules", "design"], {"milestone": "Third", "labels": [pulls.DESIGN]}),
                (["04-Architecture/A.md"], ["rules"], {"labels": [pulls.RULES, pulls.LATER]}),
                (["scripts/a.py"], ["method"], {"milestone": "First", "labels": [pulls.METHOD]}),
                (["04-Architecture/A.md", "list"], ["rules"], {"labels": [pulls.RULES, pulls.LATER]}),
                (["04-Architecture/A.md", "list"], ["not-on-main"], {"milestone": "First", "labels": [pulls.DESIGN]}),
                (["list"], [], {"labels": [pulls.METHOD]}), (["04-Architecture/A.md", "list"], [], {"milestone": "First", "labels": [pulls.DESIGN]}),
                (["04-Architecture/A.md"], [], {"labels": [pulls.DESIGN, pulls.LATER]})):
            with self.subTest(files=files, finished=finished):
                self.assertEqual(pulls.change(pull(), fact(*files, finished=finished), stages, {}, kinds), expected)
        self.assertEqual(pulls.kind(fact("scripts/a.py", finished=["design"], approval=True), kinds), pulls.APPROVAL)

    def test_never_overwrites_a_choice(self):
        rules = fact("05-Specifications/A.md", finished=["one"])
        for chosen in (pull(pulls.DESIGN, pulls.LATER), pull(pulls.METHOD), pull(pulls.RULES, milestone={"title": "Other"})):
            self.assertEqual(pulls.change(chosen, rules, {"one": "First"}, {}, {}), {})

    def test_an_approval_in_a_later_push_shows(self):
        given = fact("05-Specifications/A.md", approval=True)
        self.assertEqual(pulls.change(pull(pulls.RULES, pulls.LATER), given, {}, {}, {}), {"labels": [pulls.APPROVAL, pulls.LATER]})
        self.assertEqual(pulls.change(pull(pulls.APPROVAL, pulls.LATER), given, {}, {}, {}), {})
        self.assertEqual(pulls.change(pull(pulls.RULES, state="closed"), given, {}, {}, {}), {})

    def test_a_started_task_decides_if_none_is_finished(self):
        stages, kinds = {"spec": "Second"}, {"spec": pulls.DESIGN, "law": pulls.RULES}
        draft = fact("03-Product-Requirements/A.md", started=["spec"])
        self.assertEqual(pulls.change(pull(), draft, stages, {"spec": 5}, kinds), {"milestone": "Second", "labels": [pulls.DESIGN]})
        self.assertEqual(pulls.change(pull(), {**draft, "started": ["law", "spec"]}, stages, {}, kinds)["milestone"], "Second")
        self.assertEqual(pulls.change(pull(), {**draft, "finished": ["law"]}, stages, {}, kinds), {"labels": [pulls.RULES, pulls.LATER]})

    def test_puts_back_nothing_that_somebody_removed(self):
        rules = fact("05-Specifications/A.md", finished=["one"])
        for stages in ({}, {"one": "First"}):
            self.assertEqual(pulls.change(pull(pulls.RULES), rules, stages, {}, {"one": pulls.RULES}), {})

    def test_links_the_issue_once(self):
        rules, sorted_ = fact(finished=["one", "two"]), (pulls.RULES, pulls.LATER)
        for body, expected in (("Text.", "Text.\n\nCloses #5"), ("Fixes #55", "Fixes #55\n\nCloses #5"), (None, "\n\nCloses #5"),
                               ("Text.\r\n\r\n---\r\n_Generated by [a](b)_", "Text.\n\nCloses #5"), ("<!-- Closes #5 -->", "<!-- Closes #5 -->\n\nCloses #5"), ("```\nCloses #5\n```", "```\nCloses #5\n```\n\nCloses #5"), ("Use `Closes #5`", "Use `Closes #5`\n\nCloses #5"),
                               ("closes #5.", None), ("Resolved: #5", None),
                               ("Closes Banking-Lab/brain#5", None), ("Closes https://github.com/banking-lab/brain/issues/5", None),
                               ("Closes other/brain#5", "Closes other/brain#5\n\nCloses #5"),
                               ("Closes https://github.com/banking-lab/brain/issues/55", "Closes https://github.com/banking-lab/brain/issues/55\n\nCloses #5")):
            with self.subTest(body=body):
                self.assertEqual(pulls.change(pull(*sorted_, body=body), rules, {}, {"one": 5}, {}).get("body"), expected)
        self.assertEqual(pulls.change(pull(*sorted_, state="closed"), rules, {}, {"one": 5}, {}), {})

    def test_looks_only_at_what_needs_it(self):
        merged = {"merged_at": "x"}
        skipped = [pull(author_association="NONE"), pull(state="closed"), pull(pulls.RULES, state="closed", pull_request=merged),
                   {k: v for k, v in pull().items() if k != "pull_request"}]
        with unittest.mock.patch.object(pulls, "git"), unittest.mock.patch.object(pulls, "facts", return_value="facts"):
            wanted = [pull(), pull(pulls.RULES), pull(state="closed", pull_request=merged)]
            self.assertEqual(pulls.look(skipped + wanted, {"MEMBER"}, "a/b", lambda p: {"base": {"sha": "x"}, "head": {"sha": "y"}}),
                             [(w, "facts") for w in wanted])
        with unittest.mock.patch.object(pulls, "git", side_effect=subprocess.CalledProcessError(1, "git")), \
                redirect_stdout(StringIO()) as out:
            self.assertEqual(pulls.look([pull()], {"MEMBER"}, "a/b", None), [])
        self.assertIn("#7 could not be read", out.getvalue())

    def test_facts_come_from_the_change_alone(self):
        here = os.getcwd()
        with TemporaryDirectory() as folder:
            os.chdir(folder)
            try:
                def commit(name, text):
                    Path(name).parent.mkdir(exist_ok=True)
                    Path(name).write_text(text)
                    pulls.git("add", "-A")
                    pulls.git("-c", "user.name=t", "-c", "user.email=t@example.org", "-c", "commit.gpgsign=false", "commit", "-qm", "x")
                pulls.git("init", "-qb", "main")
                commit("a.md", "1")
                pulls.git("checkout", "-qb", "work")
                self.assertEqual(pulls.facts("main", "work"), fact() | {"files": []})
                commit(pulls.shift_left.QUEUE, '[{"id": "one", "state": "done"}, {"id": "two", "state": "queued"}, {"id": "three", "state": "active"}]')
                commit(pulls.LOG, "- Owner approved R1 abc\n")
                pulls.git("checkout", "-q", "main")
                commit("later.md", "main went on")
                self.assertEqual(pulls.facts("main", "work"), {"files": [pulls.LOG, pulls.shift_left.QUEUE],
                                                                "finished": ["one"], "started": ["three"], "approval": True})
            finally:
                os.chdir(here)


if __name__ == "__main__":
    unittest.main()
