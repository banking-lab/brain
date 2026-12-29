"""Local advisory preflight. No execution, approval or remote writes."""
import argparse
from datetime import date
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import subprocess
from contextlib import closing
from graphlib import TopologicalSorter

ROOT = Path(__file__).resolve().parents[1]
GOV = "09-Research-Governance"
QUEUE = GOV + "/Work-Queue.json"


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
    result = {}
    for key in audit.defs.keys() | audit.sources.keys() | audit.gaps.keys():
        seeds = research.items(audit.gaps[key][0]) if key in audit.gaps else {key}
        if "*" in seeds:
            seeds = set(audit.defs)
        affected = research.closure(seeds, audit.reverse) & audit.defs.keys()
        result[key] = {"impact": sorted(affected),
                       "notes": sorted({audit.defs[r] for r in affected}),
                       "direct_flags": {r: sorted(audit.blocks[r]) for r in sorted(seeds)
                                        if audit.blocks[r]}}
    return result


def lookup(root, keys, fresh=False):
    if fresh:
        data = build(root)
        return {k: data[k] for k in keys}
    folder = root / ".harness-cache"
    folder.mkdir(exist_ok=True)
    stamp = fingerprint(root)
    with closing(sqlite3.connect(folder / "impact.sqlite")) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS impact(id TEXT PRIMARY KEY, stamp TEXT, data TEXT)")
        if not db.execute("SELECT 1 FROM impact WHERE stamp=? LIMIT 1", (stamp,)).fetchone():
            data = build(root)
            if stamp != fingerprint(root):
                raise ValueError("Inputs changed during indexing. Retry.")
            db.execute("DELETE FROM impact")
            db.executemany("INSERT INTO impact VALUES (?,?,?)",
                           ((k, stamp, json.dumps(v)) for k, v in data.items()))
        result = {}
        for k in keys:
            row = db.execute("SELECT data FROM impact WHERE id=? AND stamp=?", (k, stamp)).fetchone()
            if not row:
                raise ValueError(f"Missing impact entry for {k}. Check ID or use --fresh.")
            result[k] = json.loads(row[0])
        return result


def check_diff(base, staged=False):
    args = ["git", "diff", "--no-ext-diff", "--no-renames"]
    args += ["--cached", base] if staged else [base, "HEAD"]
    def diff(*extra):
        return subprocess.check_output(args + list(extra), text=True).splitlines()
    targets = ("05-Specifications/", "scripts/", ".agents/skills/", "01-Research/", "04-Architecture/")
    if not any(p.startswith(targets) for p in diff("--name-only")):
        return
    lines = diff("-U0", "--", "START.md", GOV + "/Harness-Findings.md")
    if not any(re.fullmatch(r"\+\- Task: .+ Counterexample: .+ Disposition: .+ Evidence: .+ Resume: .+", s)
               for s in lines):
        raise ValueError("Add the shift-left record described in Harness-Improvement.md.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmd = parser.add_subparsers(required=True, dest="command")
    for name in ("next", "assess"):
        sub = cmd.add_parser(name)
        sub.add_argument("--fresh", action="store_true")
        if name == "assess":
            sub.add_argument("keys", nargs="+")
    sub = cmd.add_parser("delivery")
    sub.add_argument("base")
    sub.add_argument("--staged", action="store_true")
    args = parser.parse_args()
    if args.command == "delivery":
        check_diff(args.base, args.staged)
        return
    if args.command == "next":
        tasks = json.loads((ROOT / QUEUE).read_text())
        import research
        rules = {cells[0] for _, cells in research.rows((ROOT / GOV / "Coverage-Matrix.md").read_text())
                 if cells and re.fullmatch(research.RULE, cells[0])}
        task = select(tasks, rules)
        if not task:
            print("No eligible work. Check active owners, reopening conditions and dependencies.")
            return
        print(task["id"], task["task"])
        keys = [task["rule"]]
    else:
        keys = args.keys
    for key, row in lookup(ROOT, keys, args.fresh).items():
        print(key, json.dumps(row, sort_keys=True))
    print("Advisory only. Challenge the framing and test a contrary case. Resume the original task.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, sqlite3.Error) as error:
        raise SystemExit(str(error))
