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
# Files that tell authors and reviewers what to do, or that check it.
METHOD = ("AGENTS.md", "scripts/", ".agents/", ".github/", ".githooks/", *(f"{GOV}/{n}.md" for n in (
    "Blocker-Resolution", "Decision-Research", "Definition-Of-Ready", "Draft-Review", "Harness-Improvement", "History-Review", "Legal-Scope",
    "Product-Coverage-Review", "Research-Methodology", "Specification-Standard", "Specification-Verification")))
FIELDS = ("Task", "Counterexample", "Disposition", "Evidence", "Resume")
DISPOSITIONS = ("reusable method weakness", "isolated draft error", "missing source or authority",
                "owner trade-off", "existing checks suffice")
FILLER = set("question attempted case classification result next action tbd todo na n a x y z see".split())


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


def record_problems(fields, files, ids, exists=lambda name: False):
    """Check form and that evidence points at something real. A reviewer judges the content."""
    problems = []
    for name, value in zip(FIELDS, fields):
        said = set(words(value)) - FILLER
        if len(said) < (1 if name == "Evidence" or "none" in said and name == "Resume" else 2):
            problems.append(f"{name} is empty or still a placeholder")
    if not fields[2].casefold().startswith(DISPOSITIONS):
        problems.append("Disposition must start with one of: " + ", ".join(DISPOSITIONS))
    # Accept root paths, relative links and wikilinks by comparing the trailing path.
    cited = [re.sub(r"^(?:\.{1,2}/)+", "", c) for c in re.findall(r"[\w./-]+\.(?:md|py|json|yml)\b", fields[3])]
    cited += [n.strip().removesuffix(".md") + ".md" for n in re.findall(r"\[\[([^\]|#]+)", fields[3])]
    named = re.findall(r"\b(?:[A-Z]{2,8}-\d{2,}|R\d+|[SG]\d{3,}|HF\d{2,})\b", fields[3])
    # The record's own files and the front page are not evidence for it.
    usable = files - EXEMPT
    checkable = re.findall(r"\b(?:[0-9a-fA-F]{7,40}|test_\w+)\b", fields[3])
    pull = re.search(r"\b(?:PR|pull request)[ -]?#?\d+\b|github\.com/banking-lab/[\w-]+/pull/\d+\b", fields[3], re.I)
    quoted = set(re.findall(r"`([^`]+)`", fields[3]))
    if not (quoted & usable or any(("/" + f).endswith("/" + c) for c in cited for f in usable)
            or set(named) & ids or any(map(exists, checkable)) or pull):
        problems.append("Evidence must name an existing file, note, indexed ID, test or commit, or a pull request")
    return problems


def queue_states(text):
    """Map each task to its state. The handoff check reports a damaged queue."""
    try:
        return {t["id"]: t["state"] for t in json.loads(text) if isinstance(t["id"], str)}
    except (ValueError, TypeError, KeyError):
        return {}


def check_queue(before, after, seen):
    """Refuse a task that main has finished or removed. A merge of an older branch can bring it back."""
    if not before:
        return  # Main has no queue or a damaged one, and this change may repair it.
    back = [k for k, state in after.items() if before.get(k) == "done" != state or k not in before and seen(k)]
    if back:
        raise ValueError("Main has finished or removed these tasks, and this change brings them back: " + ", ".join(back)
                         + ". Take the row of main. Give further work a task with a new ID.")


def check_diff(base, staged=False, root=ROOT, push=False):
    def git(*args):
        run = subprocess.run(["git", "-C", str(root), *args], stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, text=True, encoding="utf-8")
        if run.returncode:
            raise ValueError(run.stderr.strip())
        return run.stdout

    upstream = base
    base = git("merge-base", base, "HEAD").strip()
    target = ["--cached", base] if staged else [base, "HEAD"]
    changed = set(git("diff", "--no-ext-diff", "--no-renames", "--name-only", "-z", *target).split("\0")) - {""}
    if not changed - EXEMPT:
        return
    # First, so that a missing record below cannot hide it.
    import approvals
    approvals.warn(root, base, staged)
    try:
        approvals.keep(root, base, staged)
    except approvals.Undone as error:
        # Someone must read a new text before the owner can answer. The hosted check and the merge refuse it until then.
        if not push:
            raise
        approvals.show_warnings([f"{error} You can push this for a review and the owner's answer. It cannot be merged before."], "Not mergeable")
    import reviewed
    reviewed.check(root, upstream, staged)
    import asking
    asking.check(root, upstream, staged)
    from parallel import check_retired
    check_retired(root, base, staged)
    listing = ["ls-files", "-z"] if staged else ["ls-tree", "-r", "-z", "--name-only", "HEAD"]
    files = set(git(*listing).split("\0")) - {""}

    def read(revision, names):
        available = files if revision != base else set(git("ls-tree", "-r", "-z", "--name-only", base).split("\0"))
        return "\n".join(git("show", f"{revision}:{n}") for n in names if n in available)

    now = "" if staged else "HEAD"
    import parallel
    parallel.check_renewals(*({name: read(revision, [name]) for name in parallel.RENEWED}
                              for revision in (base, now)))

    # The history of the base, so that a task that this branch adds itself is no hit.
    check_queue(queue_states(read(base, [QUEUE])), queue_states(read(now, [QUEUE])),
                lambda i: bool(git("log", "-1", "--format=%h", f'-G"id": *"{re.escape(i)}"', base, "--", QUEUE)))

    def key(fields):
        return tuple(tuple(words(f)) for f in fields)

    def exists(name):
        try:
            if name.startswith("test_"):
                return bool(git("grep", "-l", *(["--cached"] if staged else []), "-e", f"def {name}(",
                                *([] if staged else ["HEAD"]), "--", "scripts"))
            return git("cat-file", "-t", name).strip() == "commit"
        except ValueError:
            return False

    # A reworded Task over old content, or old Task over new content, is not a new record.
    old = [key(r) for r in RECORD.findall(read(base, ("START.md", FINDINGS)))]
    tasks, bodies = {r[0] for r in old}, {r[1:] for r in old}
    new = [r for r in RECORD.findall(read(now, ("START.md", FINDINGS)))
           if key(r)[0] not in tasks and key(r)[1:] not in bodies]
    if not new:
        raise ValueError("Add a shift-left record with a new Task as described in Harness-Improvement.md. "
                         "Changed: " + ", ".join(sorted(changed - EXEMPT)[:5]))
    index = read(now, [f"{GOV}/{n}.md" for n in ("Coverage-Matrix", "Source-Registry", "Knowledge-Gaps",
                                                "Harness-Findings")])
    ids = set(re.findall(r"^\| ([A-Z]+-?\d+) \|", index, re.M))
    for record in new:
        problems = record_problems(record, files, ids, exists)
        if problems:
            raise ValueError(f"Shift-left record '{record[0][:60]}': " + ". ".join(problems))
    # A task hands the improvement on only if the record names its ID in backticks and it is still open.
    try:
        waiting = [t["id"] for t in json.loads(read(now, [QUEUE])) if t["state"] != "done"]
    except (ValueError, TypeError, KeyError):
        waiting = []  # The handoff check reports a damaged queue.
    if not any(name.startswith(METHOD) for name in changed):
        approvals.show_warnings([
            f"The record '{record[0][:60]}' names a reusable method weakness, but this change improves no check or instruction. "
            "Improve the one that missed it, or name an open task of the work queue in the record, with its ID in backticks. If neither is worth it, say why there."
            for record in new if record[2].casefold().startswith(DISPOSITIONS[0])
            and not any(f"`{i}`" in " ".join(record) for i in waiting)], "Weakness without a better check")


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
    import issues
    issues.check(tasks)
    text = (root / "START.md").read_text(encoding="utf-8")
    lines = re.findall(r"^- \*\*Next task\*\*(.*)$", text, re.M)
    if len(lines) != 1:
        raise ValueError("START.md needs exactly one Next task line")
    allowed = {t["id"] for t in tasks if t["state"] == "active"} | ({task["id"]} if task else set())
    lead = re.match(r" — (?:`([a-z][a-z0-9-]*)`|none eligible\b)", lines[0])
    if not lead or (lead[1] not in allowed if allowed else lead[1]):
        raise ValueError("START.md Next task must start with an active or the next eligible queue ID: "
                         + (", ".join(sorted(allowed)) or "none eligible"))
    others = {t["id"] for t in tasks} - {lead[1]}
    if any(re.search(rf"(?<![\w-]){re.escape(i)}(?![\w-])", lines[0]) for i in others):
        raise ValueError("START.md Next task must name one queue ID. Leave the order to the queue.")
    stray = set(re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", lines[0])) - {lead[1]}
    stray = {s for s in stray if not (root / ".agents/skills" / s).is_dir()}
    if stray:
        raise ValueError("START.md Next task names something not in the queue: " + ", ".join(sorted(stray)))
    # Only prefixes in use, so standards such as SHA-256 are not mistaken for rules.
    prefixes = {re.match("[A-Z]+", r)[0] for r in rules}
    unknown = {r for r in re.findall(r"\b" + research.RULE + r"\b", text)
               if re.match("[A-Z]+", r)[0] in prefixes} - rules - set().union(*research.NON_RULES.values())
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
    sub.add_argument("--push", action="store_true", help="only warn about an approval that would end, because a push merges nothing")
    sub = cmd.add_parser("ids", help="next unused IDs and clashes with other branches. The prefix choice stands for the owner's questions")
    sub.add_argument("prefixes", nargs="+")
    sub = cmd.add_parser("changes", help="what changed since the recorded challenge of a gap")
    sub.add_argument("gap")
    sub = cmd.add_parser("update", help="what a branch took in from main since its reviewed commit")
    sub.add_argument("reviewed")
    args = parser.parse_args()
    if args.command in ("ids", "changes", "update"):
        import parallel
        current = (parallel.report_ids(ROOT, args.prefixes) if args.command == "ids"
                   else parallel.report_changes(ROOT, args.gap) if args.command == "changes"
                   else parallel.report_update(ROOT, args.reviewed))
        if not current:
            raise SystemExit(2)
        return
    if args.command == "delivery":
        check_diff(args.base, args.staged, push=args.push)
        return
    if args.command == "handoff":
        check_handoff(ROOT)
        from parallel import check_findings
        check_findings(ROOT)
        print("Queue is valid and START.md agrees with it.")
        import issues
        hint = issues.hint(json.loads((ROOT / QUEUE).read_text(encoding="utf-8")))
        if hint:
            print(hint)
        return
    if args.command == "next":
        # First, because the hosted run repeats this every day and nobody else counts the days.
        import approvals
        approvals.show_warnings(approvals.lapsing(ROOT), "Approvals that lapse")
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
    from review import UNSEARCHED
    print("An empty list is not clearance. Unlinked rules are leads.", UNSEARCHED)
    print("Advisory only. Challenge the framing and test a contrary case. Resume the original task.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, sqlite3.Error) as error:
        raise SystemExit(str(error))
