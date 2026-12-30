"""Show the open tasks of the work queue as GitHub issues. The queue on main is the source."""
import argparse
import json
import re
import subprocess
import sys

REPO = "banking-lab/brain"
QUEUE = "09-Research-Governance/Work-Queue.json"
# Only people with rights on the repository can set a label, so a stranger's issue is never taken for a task.
OWN = "work queue"
FROM_STATE = {"active": "in progress", "blocked": "blocked"}
CHOSEN = {"needs your decision", "legal question"}
MANAGED = {OWN, *FROM_STATE.values(), *CHOSEN}
MILESTONES = ("First release 1: rules approved", "First release 2: functional specification",
              "First release 3: technical design")
MARK = re.compile(r"<!-- queue task: ([a-z0-9-]+) -->")


def check(tasks):
    """Refuse a wrong optional field, before it reaches an issue."""
    for task in tasks:
        title, labels = task.get("title", "Task"), task.get("labels", [])
        if not isinstance(title, str) or not title.strip() or len(title) > 100:
            raise ValueError(f"{task['id']} needs a title of 1 to 100 characters, or none")
        if task.get("milestone", MILESTONES[0]) not in MILESTONES:
            raise ValueError(f"{task['id']} names an unknown milestone. Known: " + ", ".join(MILESTONES))
        if not isinstance(labels, list) or not all(isinstance(x, str) for x in labels) or set(labels) - CHOSEN:
            raise ValueError(f"{task['id']} may only have the labels " + ", ".join(sorted(CHOSEN)))


def quiet(text):
    """Keep GitHub from notifying a person named in a task."""
    return text.replace("@", "@\u200b")


def wanted(task, waiting):
    """The issue that an unfinished task should have."""
    lines = [quiet(task["task"])]
    if task["state"] == "blocked":
        lines.append("**Can go on when:** " + quiet(task["reopen"]))
    before = [waiting[i] for i in task["after"] if i in waiting]
    if before:
        lines.append("**Comes after:** " + ", ".join(before))
    lines.append(f"Made from the task `{task['id']}` in the [work queue](https://github.com/{REPO}/blob/main/{QUEUE}). "
                 "The next merge replaces changes made here to the text, state, milestone and the labels of the queue. "
                 "Comments and other labels stay.")
    lines.append(f"<!-- queue task: {task['id']} -->")
    labels = {OWN, *task.get("labels", [])} | {FROM_STATE[s] for s in [task["state"]] if s in FROM_STATE}
    return {"title": name(task), "body": "\n\n".join(lines), "labels": labels, "milestone": task.get("milestone")}


def name(task):
    return quiet(task.get("title") or task["id"].replace("-", " ").capitalize())


def plan(tasks, issues):
    """List the changes as (issue number or None, fields). Issues without the label or the mark are left alone."""
    check(tasks)
    found, extra = {}, []
    for issue in sorted(issues, key=lambda i: i["number"]):
        mark = MARK.search(issue["body"] or "")
        if "pull_request" in issue or not mark or OWN not in {x["name"] for x in issue["labels"]}:
            continue
        if mark[1] in found:
            extra.append(issue)
        else:
            found[mark[1]] = issue
    steps = [(i["number"], {"state": "closed", "state_reason": "not_planned"}) for i in extra if i["state"] == "open"]
    waiting = {t["id"]: name(t) for t in tasks if t["state"] != "done"}
    known = {t["id"] for t in tasks}
    for task in tasks:
        issue = found.get(task["id"])
        if task["state"] == "done":
            if issue and issue["state"] == "open":
                steps.append((issue["number"], {"state": "closed", "state_reason": "completed"}))
            continue
        want = wanted(task, waiting)
        if not issue:
            steps.append((None, {**want, "labels": sorted(want["labels"])}))
            continue
        labels = {x["name"] for x in issue["labels"]}
        want["labels"] |= labels - MANAGED
        have = {"title": issue["title"], "body": (issue["body"] or "").replace("\r\n", "\n"), "labels": labels,
                "milestone": (issue["milestone"] or {}).get("title")}
        change = {k: sorted(v) if k == "labels" else v for k, v in want.items() if v != have[k]}
        if issue["state"] != "open":
            change["state"] = "open"
        if change:
            steps.append((issue["number"], change))
    steps += [(i["number"], {"state": "closed", "state_reason": "not_planned"})
              for key, i in found.items() if key not in known and i["state"] == "open"]
    return steps


def api(path, data=None, method="GET"):
    command = ["gh", "api", f"repos/{REPO}/{path}", "-X", method]
    if data is not None:
        command += ["--input", "-"]
    return json.loads(subprocess.run(command, input=None if data is None else json.dumps(data), check=True,
                                     stdout=subprocess.PIPE, text=True, encoding="utf-8").stdout)


def pages(path):
    result, number = [], 1
    while True:
        page = api(f"{path}&per_page=100&page={number}")
        result += page
        if len(page) < 100:
            return result
        number += 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="change the issues. Without it only print the differences")
    args = parser.parse_args(argv)
    # Never the working tree, so that unmerged work is not published.
    subprocess.run(["git", "fetch", "-q", "origin", "main"], check=True)
    tasks = json.loads(subprocess.check_output(["git", "show", f"FETCH_HEAD:{QUEUE}"], text=True, encoding="utf-8"))
    steps = plan(tasks, pages("issues?state=all&labels=" + OWN.replace(" ", "%20")))
    numbers = {m["title"]: m["number"] for m in pages("milestones?state=all")}
    for number, fields in steps:
        print(f"#{number}" if number else "new", fields.get("title", ""), ", ".join(sorted(fields)))
        if fields.get("milestone"):
            fields = {**fields, "milestone": numbers[fields["milestone"]]}
        if args.apply:
            api(f"issues/{number}" if number else "issues", fields, "PATCH" if number else "POST")
    print(f"{len(steps)} {'changed' if args.apply else 'to change'}. The queue on main has "
          f"{sum(t['state'] != 'done' for t in tasks)} unfinished tasks.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Issues not updated: {error}")
