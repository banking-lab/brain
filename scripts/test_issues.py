"""Exercise the issue plan without network."""
from copy import deepcopy
import unittest
import issues


def task(key="one", state="queued", **more):
    extra = {"blocked": {"reopen": "The law is out."}, "done": {"evidence": "x"}, "active": {"owner": "x"}}
    return {"id": key, "rule": "R1", "state": state, "after": [], "task": "Do it.", **extra.get(state, {}), **more}


class IssueTests(unittest.TestCase):
    def github(self, tasks, before=()):
        """Apply a plan to made-up issues the way GitHub would."""
        now = {i["number"]: deepcopy(i) for i in before}
        for number, fields in issues.plan(tasks, list(now.values())):
            number = number or max(now, default=0) + 1
            row = now.setdefault(number, {"number": number, "state": "open", "milestone": None})
            row.update({k: v for k, v in fields.items() if k not in ("labels", "milestone")})
            if "labels" in fields:
                row["labels"] = [{"name": x} for x in fields["labels"]]
            if "milestone" in fields:
                row["milestone"] = fields["milestone"] and {"title": fields["milestone"]}
        return list(now.values())

    def test_a_second_run_changes_nothing(self):
        tasks = [task(), task("two", "blocked", after=["one"], title="Second", labels=["legal question"],
                              milestone=issues.MILESTONES[0]), task("three", "done")]
        made = self.github(tasks)
        self.assertEqual([i["title"] for i in made], ["One", "Second"])
        self.assertEqual({x["name"] for x in made[1]["labels"]}, {"work queue", "blocked", "legal question"})
        self.assertIn("**Can go on when:** The law is out.", made[1]["body"])
        self.assertIn("**Comes after:** One", made[1]["body"])
        self.assertEqual(issues.plan(tasks, made), [])

    def test_follows_the_queue(self):
        made = self.github([task(state="active", milestone=issues.MILESTONES[0])])
        for changed in (task(state="blocked"), task(task="Other."), task(title="New name")):
            with self.subTest(changed=changed):
                after = self.github([changed], made)
                self.assertEqual(issues.plan([changed], after), [])
                self.assertIsNone(after[0]["milestone"])
                self.assertNotIn({"name": "in progress"}, after[0]["labels"])
        self.assertEqual(issues.plan([task(state="done")], made), [(1, {"state": "closed", "state_reason": "completed"})])
        self.assertEqual(issues.plan([], made), [(1, {"state": "closed", "state_reason": "not_planned"})])

    def test_repairs_a_change_made_on_github_and_keeps_other_labels(self):
        made = self.github([task()])
        made[0].update(state="closed", title="Changed")
        made[0]["labels"].append({"name": "documentation"})
        after = self.github([task()], made)
        self.assertEqual((after[0]["state"], after[0]["title"]), ("open", "One"))
        self.assertIn({"name": "documentation"}, after[0]["labels"])

    def test_leaves_foreign_issues_and_pull_requests_alone(self):
        made = self.github([task()])[0]
        for foreign in ({**made, "labels": []}, {**made, "body": None}, {**made, "pull_request": {}}):
            with self.subTest(foreign=foreign):
                self.assertEqual([n for n, _ in issues.plan([task()], [foreign])], [None])
                self.assertEqual(issues.plan([task(state="done")], [foreign]), [])

    def test_closes_the_later_of_two(self):
        made = self.github([task()])[0]
        self.assertEqual(issues.plan([task()], [{**made, "number": 9}, made]),
                         [(9, {"state": "closed", "state_reason": "not_planned"})])

    def test_notifies_nobody(self):
        made = self.github([task(state="blocked", task="Ask @someone.", reopen="@other agrees", title="For @third")])[0]
        self.assertNotRegex(made["body"] + made["title"], r"@\w")

    def test_refuses_wrong_fields(self):
        for wrong in ({"title": ""}, {"title": "x" * 101}, {"milestone": "Soon"}, {"milestone": None},
                      {"labels": ["blocked"]}, {"labels": "legal question"}):
            with self.subTest(wrong=wrong), self.assertRaises(ValueError):
                issues.check([task(**wrong)])
        issues.check([task(), task("two", title="Good", milestone=issues.MILESTONES[1], labels=["needs your decision"])])


if __name__ == "__main__":
    unittest.main()
