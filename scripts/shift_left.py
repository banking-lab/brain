"""Local advisory preflight. No execution, approval or remote writes."""
import argparse
from datetime import date
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
from contextlib import closing
from graphlib import TopologicalSorter

ROOT = Path(__file__).resolve().parents[1]
GOV = "09-Research-Governance"
QUEUE = GOV + "/Work-Queue.json"
FINDINGS = GOV + "/Harness-Findings.md"
# Everything needs a record unless listed, so a new folder is covered from its first commit.
EXEMPT = {"README.md", "LICENSE", "START.md", FINDINGS}
RECORD = re.compile(r"^- Task: (.+) Counterexample: (.+) Disposition: (.+) Evidence: (.+) Resume: (.+)$", re.M)
FIELDS = ("Task", "Counterexample", "Disposition", "Evidence", "Resume")
DISPOSITIONS = ("reusable method weakness", "isolated draft error", "missing source or authority",
                "owner trade-off", "existing checks suffice")


def select(tasks, rules):
    by_id = {}
    if not isinstance(tasks, list):
        raise ValueError("Expected a queue list")
    for task in tasks:
        key = task["id"]
        if not re.fullmatch("[a-z][a-z0-9-]*", key) or key in by_id:
            raise ValueError(f"Invalid or duplicate task {key}")
        if task["rule"] not in rules or not task["task"].strip():
            raise ValueError(f"Invalid scope for {key}")
        if task["state"] not in ("queued", "active", "blocked", "done"):
            raise ValueError(f"Invalid state for {key}")
        field = {"blocked": "reopen", "done": "evidence", "active": "owner"}.get(task["state"])
        if field and not task.get(field, "").strip():
            raise ValueError(f"{key} needs {field}")
        by_id[key] = task
    graph = {}
    for key, task in by_id.items():
        deps = task["after"]
        if not isinstance(deps, list) or set(deps) - by_id.keys():
            raise ValueError(f"Invalid dependencies for {key}")
        if task["state"] == "done" and any(by_id[d]["state"] != "done" for d in deps):
            raise ValueError(f"{key} is done before its prerequisites")
        graph[key] = deps
    TopologicalSorter(graph).prepare()
    for task in tasks:
        if task["state"] == "queued" and all(by_id[d]["state"] == "done" for d in task["after"]):
            return task
    return None


def fingerprint(root):
    digest = hashlib.sha256(date.today().isoformat().encode())
    for folder in sorted(root.iterdir()):
        if not (re.match(r"^\d\d-", folder.name) or folder.name in (".agents", "scripts")):
            continue
        for p in sorted(folder.rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts:
                digest.update(str(p.relative_to(root)).encode() + b"\0")
                digest.update(hashlib.sha256(p.read_bytes()).digest())
    return digest.hexdigest()


def build(root):
    import research
    audit = research.Audit(root, date.today())
    if audit.errors:
        raise ValueError("\n".join(audit.errors))
    return {key: audit.links(key) for key in audit.defs.keys() | audit.sources.keys() | audit.gaps.keys()}


def checksum(stamp, key, data):
    return hashlib.sha256("\0".join((stamp, key, data)).encode()).hexdigest()


def notice(problem):
    print(f"Impact index unusable ({problem}). Using a fresh result.", file=sys.stderr)


def read_index(path, stamp, keys):
    """Return complete verified rows or None. A damaged index never decides the answer."""
    try:
        if not path.exists():
            return None
        result = {}
        with closing(sqlite3.connect(path.absolute().as_uri() + "?mode=ro", uri=True, timeout=1)) as db:
            if not db.execute("SELECT 1 FROM impact WHERE stamp=? LIMIT 1", (stamp,)).fetchone():
                return None
            for key in keys:
                row = db.execute("SELECT data, digest FROM impact WHERE id=? AND stamp=?", (key, stamp)).fetchone()
                if not row:
                    return None
                if row[1] != checksum(stamp, key, row[0]):
                    raise ValueError(f"checksum mismatch for {key}")
                result[key] = json.loads(row[0])
        return result
    except (sqlite3.Error, OSError, ValueError, TypeError) as error:
        notice(error)
        return None


def write_index(path, stamp, data):
    """Replace the whole file so old schemas, damage and locks cannot survive."""
    temporary = path.with_name(f"{path.name}.{os.getpid()}")
    try:
        path.parent.mkdir(exist_ok=True)
        try:
            temporary.unlink(missing_ok=True)
            with closing(sqlite3.connect(temporary)) as db, db:
                db.execute("CREATE TABLE impact(id TEXT PRIMARY KEY, stamp TEXT, data TEXT, digest TEXT)")
                rows = ((k, stamp, json.dumps(v)) for k, v in data.items())
                db.executemany("INSERT INTO impact VALUES (?,?,?,?)",
                               ((k, s, v, checksum(s, k, v)) for k, s, v in rows))
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)
    except (sqlite3.Error, OSError) as error:
        notice(error)


def lookup(root, keys, fresh=False):
    path = root / ".harness-cache" / "impact.sqlite"
    result = None
    if not fresh:
        stamp = fingerprint(root)
        result = read_index(path, stamp, keys)
    if result is None:
        data = build(root)
        if not fresh:
            if stamp != fingerprint(root):
                raise ValueError("Inputs changed during indexing. Retry.")
            write_index(path, stamp, data)
        for key in keys:
            if key not in data:
                raise ValueError(f"Unknown rule, source or gap {key}")
        result = {k: data[k] for k in keys}
    return result


def words(text):
    return re.findall(r"\w+", text.casefold())


def record_problems(fields, files, ids):
    """Check form and that evidence points at something real. A reviewer judges the content."""
    problems = []
    template = ("question", "attempted case", "classification", "result", "next action")
    for name, value, unfilled in zip(FIELDS, fields, template):
        if len(words(value)) < 2 or " ".join(words(value)) == unfilled:
            problems.append(f"{name} is empty or still a placeholder")
    if not fields[2].casefold().startswith(DISPOSITIONS):
        problems.append("Disposition must start with a finding named in Harness-Improvement.md")
    stems = {Path(f).stem for f in files}
    cited = re.findall(r"[\w./-]+\.(?:md|py|json|yml)\b", fields[3])
    notes = re.findall(r"\[\[([^\]|#]+)", fields[3])
    named = re.findall(r"\b(?:[A-Z]{2,8}-\d{2,}|R\d+|[SG]\d{3,}|HF\d{2,})\b", fields[3])
    if not (set(cited) & files or set(notes) & stems or set(named) & ids):
        problems.append("Evidence must name an existing file, note or indexed ID")
    return problems


def check_diff(base, staged=False, root=ROOT):
    def git(*args):
        run = subprocess.run(["git", "-C", str(root), *args], stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, text=True, encoding="utf-8")
        if run.returncode:
            raise ValueError(run.stderr.strip())
        return run.stdout

    base = git("merge-base", base, "HEAD").strip()
    target = ["--cached", base] if staged else [base, "HEAD"]
    changed = set(git("diff", "--no-ext-diff", "--no-renames", "--name-only", "-z", *target).split("\0")) - {""}
    if not changed - EXEMPT:
        return
    listing = ["ls-files", "-z"] if staged else ["ls-tree", "-r", "-z", "--name-only", "HEAD"]
    files = set(git(*listing).split("\0")) - {""}

    def read(revision, names):
        available = files if revision != base else set(git("ls-tree", "-r", "-z", "--name-only", base).split("\0"))
        return "\n".join(git("show", f"{revision}:{n}") for n in names if n in available)

    now = "" if staged else "HEAD"
    old = {tuple(words(r[0])) for r in RECORD.findall(read(base, ("START.md", FINDINGS)))}
    new = [r for r in RECORD.findall(read(now, ("START.md", FINDINGS))) if tuple(words(r[0])) not in old]
    if not new:
        raise ValueError("Add a shift-left record with a new Task as described in Harness-Improvement.md. "
                         "Changed: " + ", ".join(sorted(changed - EXEMPT)[:5]))
    index = read(now, [f"{GOV}/{n}.md" for n in ("Coverage-Matrix", "Source-Registry", "Knowledge-Gaps",
                                                "Harness-Findings")])
    ids = set(re.findall(r"^\| ([A-Z]+-?\d+) \|", index, re.M))
    for record in new:
        problems = record_problems(record, files, ids)
        if problems:
            raise ValueError(f"Shift-left record '{record[0][:60]}': " + ". ".join(problems))


def known_rules(root):
    import research
    return {cells[0] for _, cells in research.rows((root / GOV / "Coverage-Matrix.md").read_text(encoding="utf-8"))
            if cells and re.fullmatch(research.RULE, cells[0])}


def check_handoff(root):
    """The queue owns task order. The handoff may only point at it."""
    import research
    rules = known_rules(root)
    tasks = json.loads((root / QUEUE).read_text(encoding="utf-8"))
    task = select(tasks, rules)
    text = (root / "START.md").read_text(encoding="utf-8")
    lines = re.findall(r"^- \*\*Next task\*\*(.*)$", text, re.M)
    if len(lines) != 1:
        raise ValueError("START.md needs exactly one Next task line")
    allowed = {t["id"] for t in tasks if t["state"] == "active"} | ({task["id"]} if task else set())
    named = set(re.findall(r"`([a-z][a-z0-9-]*)`", lines[0]))
    if not (named and named <= allowed if allowed else "none eligible" in lines[0].casefold()):
        raise ValueError("START.md Next task must name only active or next eligible queue IDs: "
                         + (", ".join(sorted(allowed)) or "none eligible"))
    unknown = set(re.findall(r"\b" + research.RULE + r"\b", text)) - rules
    if unknown:
        raise ValueError("START.md names unknown rules " + ", ".join(sorted(unknown)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmd = parser.add_subparsers(required=True, dest="command")
    for name in ("next", "assess"):
        sub = cmd.add_parser(name)
        sub.add_argument("--fresh", action="store_true")
        if name == "assess":
            sub.add_argument("keys", nargs="+")
    cmd.add_parser("handoff")
    sub = cmd.add_parser("delivery")
    sub.add_argument("base")
    sub.add_argument("--staged", action="store_true")
    args = parser.parse_args()
    if args.command == "delivery":
        check_diff(args.base, args.staged)
        return
    if args.command == "handoff":
        check_handoff(ROOT)
        print("Queue is valid and START.md agrees with it.")
        return
    if args.command == "next":
        tasks = json.loads((ROOT / QUEUE).read_text())
        task = select(tasks, known_rules(ROOT))
        if not task:
            print("No eligible work. Check active owners, reopening conditions and dependencies.")
            return
        print(task["id"], task["task"])
        keys = [task["rule"]]
    else:
        keys = args.keys
    for key, row in lookup(ROOT, keys, args.fresh).items():
        print(key, json.dumps(row, sort_keys=True))
    print("Only declared relations are searched. An empty list is not clearance. Unlinked rules are leads.")
    print("Advisory only. Challenge the framing and test a contrary case. Resume the original task.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, sqlite3.Error) as error:
        raise SystemExit(str(error))
