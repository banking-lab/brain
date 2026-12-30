"""Show the open tasks of the work queue as GitHub issues. The queue on main is the source."""
import argparse
import json
import re
import subprocess
import sys

REPO = "banking-lab/brain"
QUEUE = "09-Research-Governance/Work-Queue.json"
OWN = "work queue"
# A stranger can write the mark. Only people with rights can set the label or have one of these roles.
TRUSTED = {"OWNER", "MEMBER", "COLLABORATOR"}
FROM_STATE = {"active": "in progress", "blocked": "blocked"}
CHOSEN = {"needs your decision", "legal question"}
MANAGED = {OWN, *FROM_STATE.values(), *CHOSEN}
MILESTONES = ("First release 1: rules approved", "First release 2: functional specification",
              "First release 3: technical design")
MARK = re.compile(r"<!-- queue task: ([a-z0-9-]+) -->")


def check(tasks):
    """Refuse a wrong optional field, before it reaches an issue."""
    seen = set()
    for task in tasks:
        title, labels = task.get("title", "Task"), task.get("labels", [])
        if not isinstance(title, str) or not title or title != " ".join(title.split()) or len(title) > 100:
            raise ValueError(f"{task['id']} needs a title of 1 to 100 characters on one line without extra spaces, or none")
        if name(task) in seen:
            raise ValueError(f"{task['id']} has the title of another task")
        seen.add(name(task))
        if task.get("milestone", MILESTONES[0]) not in MILESTONES:
            raise ValueError(f"{task['id']} names an unknown milestone. Known: " + ", ".join(MILESTONES))
        if not isinstance(labels, list) or not all(isinstance(x, str) for x in labels) or set(labels) - CHOSEN:
            raise ValueError(f"{task['id']} may only have the labels " + ", ".join(sorted(CHOSEN)))


def hint(tasks):
    """Name the unfinished tasks whose issue shows only the ID. This blocks nothing."""
    bare = [t["id"] for t in tasks if t["state"] != "done" and not t.get("title")]
    return ("Hint: give these tasks a title that the owner understands, and a milestone if they belong to one: "
            + ", ".join(bare)) if bare else ""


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
                 "To change it, change the task. The next merge replaces what differs here. Comments and other labels stay.")
    lines.append(f"<!-- queue task: {task['id']} -->")
    labels = {OWN, *task.get("labels", [])} | {FROM_STATE[s] for s in [task["state"]] if s in FROM_STATE}
    return {"title": name(task), "body": "\n\n".join(lines), "labels": labels, "milestone": task.get("milestone")}


def name(task):
    return quiet(task.get("title") or task["id"].replace("-", " ").capitalize())


def ours(body):
    """The text up to the mark. A cloud session may add a footer after it."""
    text = (body or "").replace("\r\n", "\n")
    mark = MARK.search(text)
    return text[:mark.end()] if mark else text


def plan(tasks, issues):
    """List the changes as (issue number or None, fields). Issues of strangers and other issues are left alone."""
    check(tasks)
    known = {t["id"] for t in tasks}
    titles = {name(t): t["id"] for t in tasks}
    found, extra = {}, []
    for issue in sorted(issues, key=lambda i: i["number"]):
        labelled = OWN in {x["name"] for x in issue["labels"]}
        if "pull_request" in issue or not (labelled or issue.get("author_association") in TRUSTED):
            continue
        mark = MARK.search(issue["body"] or "")
        if mark and not labelled and f"Made from the task `{mark[1]}` in the" not in issue["body"]:
            continue  # An issue that only quotes a mark.
        # Somebody may have replaced the whole text. The label and the title then still tell the task.
        key = mark[1] if mark else titles.get(issue["title"]) if labelled else None
        if not key and not labelled:
            continue
        if key in found:
            extra.append(issue)
        elif key:
            found[key] = issue
        elif issue["state"] == "open":
            print(f"#{issue['number']} has the label {OWN} and no task. Close it by hand or remove the label.")
    extra += [i for key, i in found.items() if key not in known]
    steps = [(i["number"], {"state": "closed", "state_reason": "not_planned"}) for i in extra if i["state"] == "open"]
    waiting = {t["id"]: name(t) for t in tasks if t["state"] != "done"}
    for task in tasks:
        issue, done = found.get(task["id"]), task["state"] == "done"
        if done and not issue:
            continue
        want = wanted(task, waiting)
        if done:
            want = {"labels": {OWN}, "milestone": want["milestone"]}
        if not issue:
            steps.append((None, {**want, "labels": sorted(want["labels"])}))
            continue
        labels = {x["name"] for x in issue["labels"]}
        want["labels"] |= labels - MANAGED
        have = {"title": issue["title"], "body": ours(issue["body"]), "labels": labels,
                "milestone": (issue["milestone"] or {}).get("title")}
        change = {k: sorted(v) if k == "labels" else v for k, v in want.items() if v != have[k]}
        if done and issue["state"] == "open":
            change |= {"state": "closed", "state_reason": "completed"}
        elif not done and issue["state"] != "open":
            change["state"] = "open"
        if change:
            steps.append((issue["number"], change))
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
        page = api(f"{path}?state=all&per_page=100&page={number}")
        result += page
        if len(page) < 100:
            return result
        number += 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="change the issues. Without it only print the differences")
    args = parser.parse_args(argv)
    answers = {}
    for _ in range(4):
        # Never the working tree, so that unmerged work is not published.
        subprocess.run(["git", "fetch", "-q", "origin", "main"], check=True)
        tasks = json.loads(subprocess.check_output(["git", "show", f"FETCH_HEAD:{QUEUE}"], text=True, encoding="utf-8"))
        current = {i["number"]: i for i in pages("issues")}
        # The list can lag behind a change made a moment ago.
        for number, issue in answers.items():
            if number not in current or current[number]["updated_at"] < issue["updated_at"]:
                current[number] = issue
        steps = plan(tasks, list(current.values()))
        numbers = {m["title"]: m["number"] for m in pages("milestones")}
        missing = {f["milestone"] for _, f in steps if f.get("milestone")} - numbers.keys()
        if missing:
            raise ValueError("GitHub has no milestone " + ", ".join(sorted(missing)))
        for number, fields in steps:
            print(f"#{number}" if number else "new", fields.get("title", ""), ", ".join(sorted(fields)))
            if fields.get("milestone"):
                fields = {**fields, "milestone": numbers[fields["milestone"]]}
            if args.apply:
                issue = api(f"issues/{number}" if number else "issues", fields, "PATCH" if number else "POST")
                answers[issue["number"]] = issue
        if not steps or not args.apply:
            print(f"{len(steps)} to change. The queue on main has "
                  f"{sum(t['state'] != 'done' for t in tasks)} unfinished tasks.")
            return
    # Another merge may be writing at the same time.
    raise ValueError("they still differ after four rounds")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Issues not fully updated: {error}")
