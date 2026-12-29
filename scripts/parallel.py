"""Help branches that change the shared tables at the same time. Reads Git only and records nothing."""
from collections import defaultdict
from datetime import date
import io
from pathlib import Path
import re
import subprocess
import tarfile
from tempfile import TemporaryDirectory

import research

GOV = "09-Research-Governance"
CHALLENGES = GOV + "/Independent-Challenges.md"
FINDINGS = GOV + "/Harness-Findings.md"
ROW = re.compile(r"^\| ([A-Z]{1,8}-?\d+) \|.*$", re.M)


def git(root, *args, text=True):
    run = subprocess.run(["git", "-C", str(root), *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if run.returncode:
        raise ValueError(run.stderr.decode("utf-8", "replace").strip())
    return run.stdout.decode("utf-8") if text else run.stdout


def tables(root, revision):
    """Return every row that starts with an ID, by table and ID."""
    run = subprocess.run(["git", "-C", str(root), "grep", "-zE", r"^\| [A-Z]{1,8}-?[0-9]+ \|", revision,
                          "--", GOV + "/*.md"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if run.returncode > 1:
        raise ValueError(run.stderr.decode("utf-8", "replace").strip())
    data = {}
    for line in run.stdout.decode("utf-8").splitlines():
        name, row = line.split("\0", 1)
        data[Path(name).stem, ROW.match(row)[1]] = row
    return data


def branches(root, *only):
    """List local and fetched branches. One commit can carry several names."""
    result = defaultdict(list)
    for line in git(root, "for-each-ref", *only, "--format=%(objectname) %(refname:lstrip=1)", "refs/heads",
                    "refs/remotes/origin").splitlines():
        commit, name = line.split()
        result[commit].append(name)
    return result


def documents(root):
    return [p for p in root.rglob("*") if p.suffix in {".md", ".json"} and p.is_file()
            and ".git" not in p.relative_to(root).parts]


def next_ids(root, prefixes):
    """Count every number named anywhere, so a closed or archived ID is not offered again."""
    pattern = re.compile(r"\b(" + "|".join(map(re.escape, prefixes)) + r")(-?)([0-9]+)\b")
    blobs = {line.split()[2] for commit in {"HEAD", *branches(root)}
             for line in git(root, "ls-tree", "-r", "-z", commit).split("\0") if line.endswith((".md", ".json"))}
    texts = [p.read_text(encoding="utf-8") for p in documents(root)]
    texts.append(subprocess.run(["git", "-C", str(root), "cat-file", "--batch"], input="\n".join(sorted(blobs)).encode(),
                                stdout=subprocess.PIPE, check=True).stdout.decode("utf-8", "replace"))
    # Rows set the form. Case C-561/19, profile SCT25 and case number G54728 are not IDs.
    forms = defaultdict(set)
    for text in texts:
        for key in ROW.findall(text):
            prefix, dash, digits = re.fullmatch(r"([A-Z]+)(-?)(\d+)", key).groups()
            forms[prefix].add((dash, len(digits)))
    top = {}
    for text in texts:
        for prefix, dash, digits in pattern.findall(research.URL.sub("]", text)):
            if (dash, len(digits)) in forms[prefix]:
                top[prefix] = max(top.get(prefix, (0, "", 0)), (int(digits), dash, len(digits)))
    missing = set(prefixes) - top.keys()
    if missing:
        raise ValueError(f"No ID starts with {', '.join(sorted(missing))}. Use a prefix such as S, E or ACC.")
    return {p: f"{p}{top[p][1]}{top[p][0] + 1:0{top[p][2]}d}" for p in prefixes}


def clashes(root):
    """Find new rows here whose ID another branch uses in the same table for different text."""
    try:
        base = tables(root, git(root, "merge-base", "HEAD", "origin/main").strip())
    except ValueError as error:
        raise ValueError(f"Clashes not checked. Run git fetch origin with full history first. {error}") from error
    mine = {}
    for path in (root / GOV).glob("*.md"):
        for match in ROW.finditer(path.read_text(encoding="utf-8")):
            mine[path.stem, match[1]] = match[0]
    new = {k: v for k, v in mine.items() if k not in base}
    found = defaultdict(list)
    # Anything already merged here, including an earlier push of this branch, is not another branch's work.
    for commit, names in branches(root, "--no-merged=HEAD").items() if new else ():
        other = tables(root, commit)
        for key in new.keys() & other.keys():
            if new[key] != other[key]:
                found[key].extend(names)
    return new, found


def report_ids(root, prefixes):
    for prefix, free in next_ids(root, prefixes).items():
        print(prefix, "next unused:", free)
    new, found = clashes(root)
    for (table, key), names in sorted(found.items()):
        print(f"{key} in {table} has other text in:", ", ".join(sorted(names)))
    print(f"Checked {len(new)} new rows in governance tables here against other branches. {len(found)} differ.")
    print("Only pushed branches from the last git fetch are visible. After renumbering, recheck every "
          "mention, because a wrong ID that exists passes validation.")
    return not found


def inputs(audit, gap):
    """Name what a challenge depends on. Blockers.revision decides, this list only explains."""
    b, d = audit.blockers, audit.decisions
    own = audit.gaps[gap][0].split()
    own = sorted(audit.defs) if "*" in own else own
    scope = research.closure(own, audit.dependencies)
    named, citing = {}, set()
    for rid in scope:
        kind = "own rule" if rid in own else "prerequisite rule"
        named[kind, rid] = [audit.matrix[rid], audit.drafts[rid][1]]
        note = audit.defs[rid]
        named["defining note", note] = audit.notes[note]
        if audit.matrix[rid][-1] != "-":
            named["example note", audit.matrix[rid][-1][2:-2]] = audit.notes[audit.matrix[rid][-1][2:-2]]
        for source in audit.evidence[rid]:
            named["source", source] = audit.sources[source]
            url = research.URL.search(audit.sources[source][0])[1].split("#")[0]
            citing |= audit.urls[url]
    for note in citing - {name for _, name in named}:
        named["note citing the same source", note] = audit.notes[note]
    for key, row in d.records[gap].items():
        named["evidence record", key] = row
        if row[3] != "-":
            named["source", row[3]] = audit.sources[row[3]]
    for name, value in (("question", audit.gaps[gap]), ("assessment", d.assessments.get(gap)),
                        ("classification", b.register.get(gap)), ("legal review", b.legal.snapshot(gap)),
                        ("configuration", b.configuration.snapshot(gap)), ("survey", b.expansion.snapshot(gap)),
                        ("simulation", b.simulation.snapshot(gap)), ("discovery leads", b.discovery.entries[gap])):
        named[name, gap] = value
    for name, rows in (("alternative", b.options), ("study", b.implementations), ("experiment", b.plans),
                       ("question", b.investigations.questions), ("counterexample", b.investigations.checks),
                       ("attempt", b.attempts)):
        for key, row in rows[gap].items():
            named[name, key] = row
    if b.investigations.questions[gap]:
        named["text around tables", "Resolution-Questions and Counterexample-Checks"] = b.investigations.context
    if b.plans[gap]:
        named["whole note", "Experiment-Plans"] = b.protocols
        named["whole note", "Decision-Log"] = audit.log
    for key, plan in b.plans[gap].items():
        if plan.record != "-":
            named["run record", key] = audit.notes[plan.record[2:-2]]
    for key, lead in b.discovery.entries[gap].items():
        named["passage cited by a lead", key] = [line for line in b.discovery.notes[lead.note].splitlines()
                                                 if lead.anchor in line]
    for hits in b.discovery.scan(gap).values():
        for _, note, _, line in hits:
            named["passage sharing its words", f"{note}: {line}"] = True
    return named


def report_changes(root, gap):
    """Show what moved since the recorded challenge. A reviewer still decides what it means."""
    now = research.Audit(root, date.today())
    if now.errors:
        raise ValueError("\n".join(now.errors))
    review = now.blockers.reviews.get(gap)
    if not review:
        raise ValueError(f"{gap} has no recorded challenge")
    if review[3] == now.blockers.revision(gap):
        print(f"{gap} challenge is current and its result is {review[2]}. Nothing it depends on has changed.")
        # Attempts carry their own revision and age, so a current challenge does not cover them.
        stale = [task for task in now.blockers.work(gap)[0] if "stale" in task]
        if stale:
            print("Attempts are stale:", "; ".join(stale) + ". This command does not explain them. "
                  f"Run research.py --work {gap}")
        return not stale
    if git(root, "rev-parse", "--is-shallow-repository").strip() == "true":
        raise ValueError("This clone lacks the full history. Run git fetch --unshallow. Inconclusive.")
    added = git(root, "log", "--reverse", "--format=%H", "-S" + review[3], "--", CHALLENGES).split()
    if not added:
        raise ValueError(f"No commit here records the challenge of {gap}. Inconclusive.")
    with TemporaryDirectory() as folder:
        with tarfile.open(fileobj=io.BytesIO(git(root, "archive", added[0], text=False))) as archive:
            archive.extractall(folder)
        then = research.Audit(Path(folder), date.today())
        if gap not in then.gaps or then.blockers.revision(gap) != review[3]:
            raise ValueError(f"The files or checks of {added[0][:9]} do not give the recorded revision of {gap}. "
                             "Inconclusive. Review it in full.")
        old, new = inputs(then, gap), inputs(now, gap)
    changed = sorted(k for k in old.keys() | new.keys() if old.get(k) != new.get(k))
    print(f"{gap} changed since its challenge at {added[0][:9]}:")
    groups = defaultdict(list)
    for key in changed:
        mark = "added " if key not in old else "removed " if key not in new else ""
        groups[key[0]].append(mark + key[1])
    passages = groups.pop("passage sharing its words", [])
    for kind, names in sorted(groups.items()):
        print(f"{kind}:", ", ".join(names))
    if passages:
        notes = defaultdict(int)
        for passage in passages:
            notes[passage.split(" ", 1)[1].split(": ", 1)[0]] += 1
        print("passage sharing its words:", ", ".join(f"{n} ({c})" for n, c in sorted(notes.items())))
    if not changed:
        print("No listed input differs. The order or an unlisted input changed. Review it in full.")
    print("The list explains the revision. It may omit an input, so read the whole difference.")
    print(f"Read the changes with: git diff {added[0][:9]}")
    print("Still stale. Decide whether each change alters the answer, then record a new challenge. "
          "Never copy the new revision alone.")
    return False


def check_findings(root):
    """The findings log joins both sides of a merge, so look for one entry kept twice."""
    text = (root / FINDINGS).read_text(encoding="utf-8")
    keys = re.findall(r"^\| (HF\d+) \|", text, re.M)
    keys += [" ".join(k.casefold().split()) for k in re.findall(r"^- Task: (.+?) Counterexample:", text, re.M)]
    keys += re.findall(r"^#+ .+$", text, re.M)
    twice = sorted({k for k in keys if keys.count(k) > 1})
    if twice:
        raise ValueError("Harness-Findings.md repeats an entry, perhaps after a merge: " + ", ".join(twice))
