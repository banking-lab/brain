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
from review import example_notes

GOV = "09-Research-Governance"
CHALLENGES = GOV + "/Independent-Challenges.md"
ATTEMPTS = GOV + "/Resolution-Attempts.md"
# Revision column, then the columns that must say what a renewal looked at.
RENEWED = {CHALLENGES: (4, (5, 6)), ATTEMPTS: (9, (5, 6)), GOV + "/Opinion-Challenges.md": (5, (6, 7))}
FINDINGS = GOV + "/Harness-Findings.md"
CHOICES = "07-Decisions/Owner-Choices.md"
IDS = re.compile(r"\b(?:" + research.RULE + r"|[A-Z]{1,2}\d{3,})\b")
SPANS = re.compile(r"\b([A-Z]{1,8}-?)(\d+)(?:[ \t]*(?:[-–—…]|\.\.+)[ \t]*|\s+(?:to|through|until|up to)\s+)(?:\1)?(\d+)\b")
ARTICLE = re.compile(r"[LR]\d{3,}")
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
    # A range such as A424–40 or A424 to 40 also uses its last number.
    pattern = re.compile(r"\b(" + "|".join(map(re.escape, prefixes)) + r")(-?)([0-9]+)"
                         r"(?:(?:[ \t]?[-–—][ \t]?|[ \t]to[ \t])([0-9]+))?\b")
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
    # Rows added and later deleted, on any branch, tag, stash or other remote.
    history = git(root, "log", "--all", "HEAD", "--diff-merges=first-parent", "-p", "-U0", "--no-renames",
                  "--no-ext-diff", "--format=", "--", GOV + "/*.md")
    texts.append("\n".join(m[1] for m in re.finditer(r"^[+-]\| ([A-Z]{1,8}-?\d+) \|", history, re.M)))
    top = {}
    for text in texts:
        for prefix, dash, digits, last in pattern.findall(research.URL.sub("]", text)):
            if (dash, len(digits)) in forms[prefix]:
                # A998–1002 gains a digit. A100–2026 is an ID beside a year.
                end = int(digits[:-len(last)] + last) if last else 0
                number = max(int(digits), end if len(last) <= len(digits) or end - int(digits) < 100 else 0)
                top[prefix] = max(top.get(prefix, (0, "", 0)), (number, dash, len(digits)))
    missing = set(prefixes) - top.keys()
    if missing:
        raise ValueError(f"No ID starts with {', '.join(sorted(missing))}. Use a prefix such as S, E or ACC.")
    return {p: f"{p}{top[p][1]}{top[p][0] + 1:0{top[p][2]}d}" for p in prefixes}


def clashes(root):
    """Find new rows here whose ID another branch uses for different text."""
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
    known = {key for _, key in base}
    own = "remotes/origin/" + git(root, "rev-parse", "--abbrev-ref", "HEAD").strip()
    # Anything already merged here, including an earlier push of this branch, is not another branch's work.
    for commit, names in branches(root, "--no-merged=HEAD").items() if new else ():
        names = [n for n in names if n != own]
        other = tables(root, commit) if names else {}
        placed = {key for _, key in other}
        for table, key in new:
            # One new ID may sit in several tables. Another branch using it elsewhere means another record.
            elsewhere = key in placed and key not in known and (table, key) not in other and not any(
                other.get((t, key)) == row for (t, k), row in new.items() if k == key)
            if elsewhere or other.get((table, key), new[table, key]) != new[table, key]:
                found[table, key].extend(names)
    return new, found


def choice_rows(text):
    """Return the numbered questions for the owner with their words, without the list of those that were asked."""
    text = re.sub(r"^## Asked and waiting$.*?(?=^## |\Z)", "", text, flags=re.M | re.S)
    return {int(m[1]): m[2] for m in re.finditer(r"^\| *[*`]*(\d+)[*`]* *\|(.*)$", text, re.M)}


def check_retired(root, base, staged=False):
    """Refuse a new question with the number of another one that main once held, because an old answer or a chat can still name it."""
    now = show(root, "" if staged else "HEAD", CHOICES)
    held = show(root, base, CHOICES)
    if now == held:
        return
    row = r"^[+-]?\| *[*`]*([A-Z]?\d+|[A-Z])[*`]* *\|([^|\n]*)"
    # An answered row that is split into single numbers is no new question either.
    asked = r"^## (?:Asked and waiting|Already answered)$.*?(?=^## |\Z)"
    before = {number for number, _ in re.findall(row, held, re.M)}
    past = git(root, "log", base, "--diff-merges=first-parent", "-p", "-U0", "--format=", "--", CHOICES)
    # A row such as "146 to 148" sums up what was answered. The open row of such a question may stay for its details, but no new one takes its number.
    known = {str(n): set() for first, last in re.findall(r"^[+-]?\| *[*`]*(\d+)[*`]* *(?:to|and|[-–]) *[*`]*(\d+)[*`]* *\|", held + "\n" + past, re.M)
             for n in range(int(first), min(int(last), int(first) + 100) + 1)}
    for number, words in re.findall(row, past, re.M):
        known.setdefault(number, set()).add(" ".join(words.split()))
    reused = [number for number, words in re.findall(row, re.sub(asked, "", now, flags=re.M | re.S), re.M)
              if number not in before and number in known and " ".join(words.split()) not in known[number]]
    if reused:
        raise ValueError(f"Owner-Choices gives {', '.join(reused)} to a new question, but another one had this number before. "
                         "Take a free number from `shift_left.py ids choice`. If the old question comes back, use its old words first")


def report_choices(root):
    """Name the next free number and the new numbers here that another branch gives to another question."""
    here = (root / CHOICES).read_text(encoding="utf-8")
    # Deleted rows count too, because an old number can stand in an answer.
    history = git(root, "log", "--all", "HEAD", "--diff-merges=first-parent", "-p", "-U0", "--format=", "--", CHOICES)
    others = {name: choice_rows(show(root, commit, CHOICES)) for commit, names in branches(root).items() for name in names}
    # Rows such as "132 to 135" sum up what was answered.
    used = {int(n) for text in (here, re.sub(r"^[+-]", "", history, flags=re.M)) for pair in
            re.findall(r"^\| *[*`]*(\d+)[*`]*(?: *(?:to|[-–]) *(\d+))? *\|", text, re.M) for n in pair if n}
    print("choice next unused:", max(used | {n for rows in others.values() for n in rows}, default=0) + 1)
    main = choice_rows(show(root, git(root, "merge-base", "HEAD", "origin/main").strip(), CHOICES))
    own = "remotes/origin/" + git(root, "rev-parse", "--abbrev-ref", "HEAD").strip()
    merged = {name for names in branches(root, "--merged=HEAD").values() for name in names} | {own}
    clash = {}
    for number, words in choice_rows(here).items():
        names = sorted(n for n, rows in others.items() if n not in merged and rows.get(number, words) != words)
        if number not in main and names:
            clash[number] = names
    for number, names in sorted(clash.items()):
        print(f"{number} in Owner-Choices is another question in:", ", ".join(names))
    print("For Owner-Choices too, only pushed branches from the last git fetch are visible.")
    return not clash


def report_ids(root, prefixes):
    clear = report_choices(root) if "choice" in prefixes else True
    prefixes = [p for p in prefixes if p != "choice"]
    if not prefixes:
        return clear
    for prefix, free in next_ids(root, prefixes).items():
        print(prefix, "next unused:", free)
    new, found = clashes(root)
    for (table, key), names in sorted(found.items()):
        print(f"{key} in {table} is used for other text in:", ", ".join(sorted(names)))
    print(f"Checked {len(new)} new rows in governance tables here against other branches. {len(found)} differ.")
    print("Only pushed branches from the last git fetch are visible, and only the history this clone has. After renumbering, recheck every "
          "mention, because a wrong ID that exists passes validation.")
    return clear and not found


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
        for note in example_notes(audit.matrix[rid][-1]):
            named["example note", note] = audit.notes[note]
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
        for entry in b.decided(gap):
            named.setdefault(("decision about the question or an experiment", entry.splitlines()[0].lstrip("# ")), []).append(entry)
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


def explain(root, now, gap, digest, path, revise, label, seen):
    """List what moved since the commit that recorded this revision."""
    added = git(root, "log", "--reverse", "--format=%H", "-S" + digest, "--", path).split()
    if not added:
        raise ValueError(f"No commit here records {label}. Inconclusive.")
    with TemporaryDirectory() as folder:
        with tarfile.open(fileobj=io.BytesIO(git(root, "archive", added[0], text=False))) as archive:
            archive.extractall(folder)
        then = research.Audit(Path(folder), date.today())
        if gap not in then.gaps or revise(then.blockers)(gap) != digest:
            raise ValueError(f"The files or checks of {added[0][:9]} do not give the revision recorded for {label}. "
                             "Inconclusive. Review it in full.")
        # One commit can record a revision and then change what it rested on, so this comes after the check above.
        if added[0] in seen:
            print(f"The list since {added[0][:9]} also covers {label}.")
            return
        old, new = inputs(then, gap), inputs(now, gap)
    seen.add(added[0])
    changed = sorted(k for k in old.keys() | new.keys() if old.get(k) != new.get(k))
    print(f"{gap} changed since {label} at {added[0][:9]}:")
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
    print(f"Read the changes with: git diff {added[0][:9]}. New files not yet added to Git are missing from it.")


def report_changes(root, gap):
    """Show what moved since the recorded challenge. A reviewer still decides what it means."""
    now = research.Audit(root, date.today())
    if now.errors:
        raise ValueError("\n".join(now.errors))
    b = now.blockers
    review = b.reviews.get(gap)
    if not review:
        raise ValueError(f"{gap} has no recorded challenge")
    if git(root, "rev-parse", "--is-shallow-repository").strip() == "true":
        raise ValueError("This clone lacks the full history. Run git fetch --unshallow. Inconclusive.")
    work = b.work_revision(gap)
    stale = [task.split()[0] for task in b.work(gap)[0] if task.endswith(" reassess stale attempt")]
    objections = b.review_flags(gap)
    # Print the state first, so it is visible even when an old revision cannot be rebuilt.
    print(f"{gap} challenge of {review[1]}, result {review[2]}:", "; ".join(objections) or "current")
    if stale:
        print("Stale attempts:", ", ".join(stale))
    causes = [(review[3], CHALLENGES, lambda x: x.revision, "its challenge")] if review[3] != b.revision(gap) else []
    # Attempts have their own revisions, so a renewed or unreadable challenge does not explain them.
    lagging = defaultdict(list)
    for key in stale:
        lagging[b.attempts[gap][key][-1]].append(key)
    if work in lagging:
        print("At least 90 days old:", ", ".join(lagging.pop(work)))
    causes += [(digest, ATTEMPTS, lambda x: x.work_revision, "attempts " + " ".join(keys))
               for digest, keys in lagging.items()]
    seen, unknown = set(), []
    for cause in causes:
        try:
            explain(root, now, gap, *cause, seen)
        except ValueError as error:
            unknown.append(str(error))
    if objections or stale:
        print("Not usable for a conclusion about this gap. When you work on it, decide whether each change alters "
              "the answer, then record new entries that say so. Never copy the new revision alone.")
        if unknown:
            raise ValueError("\n".join(unknown))
        return False
    print("Nothing the challenge depends on has changed.")
    others = len(b.work(gap)[0])
    if others:
        print(f"Other work remains, such as sources due for review. Run research.py --work {gap} ({others} tasks).")
    return True


def named_ids(text):
    """Return every record or rule ID in a text. A range such as MSG-01 to MSG-09 or A424–40 names each one in it."""
    text = re.sub(r"[*`]|\b_+|_+\b", "", research.URL.sub("]", text))
    ids = set(IDS.findall(text))
    for prefix, first, last in SPANS.findall(text):
        end = int(first[:-len(last)] + last) if len(last) < len(first) else int(last)
        # L133-8 is one French article, and no record starts with these letters and three digits.
        if ARTICLE.fullmatch(prefix + first):
            continue
        # A far larger second number is a year or an amount, not the end of a range.
        if int(first) < end < int(first) + 1000:
            ids |= {f"{prefix}{n:0{len(first)}d}" for n in range(int(first), end + 1)}
    return {i for i in ids if IDS.fullmatch(i)}


def linked(text):
    return set(re.findall(r"\[\[([^\]|#]+)", text)) | {
        Path(x).stem for x in re.findall(r"\]\(([^):#]+)[)#]", text)}


def around(lines, number):
    """Return a changed line with its paragraph and heading, which may name the rule. A table row stands alone."""
    if lines[number].startswith("|") or not lines[number].strip():
        return lines[number]
    first = last = number
    while first and lines[first - 1].strip() and not lines[first - 1].startswith("|"):
        first -= 1
    while last + 1 < len(lines) and lines[last + 1].strip() and not lines[last + 1].startswith("|"):
        last += 1
    heading = next((x for x in reversed(lines[:first]) if x.startswith("#")), "")
    return "\n".join([heading, *lines[first:last + 1]])


def show(root, revision, path):
    run = subprocess.run(["git", "-C", str(root), "show", f"{revision}:{path}"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return "" if run.returncode else run.stdout.decode("utf-8", "replace")


def edited(root, base, tip, path):
    """Return the changed lines of one file, those lines with their surroundings, and everything it now says."""
    diff = git(root, "diff", "--no-renames", "--no-ext-diff", "--no-color", "-U0", base, tip, "--", path,
               text=False).decode("utf-8", "replace")
    exact, near = [], []
    versions = [show(root, r, path).split("\n") for r in (base, tip)]
    for hunk in re.finditer(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", diff, re.M):
        for which, start, count in ((0, hunk[1], hunk[2]), (1, hunk[3], hunk[4])):
            for number in range(int(start) - 1, int(start) - 1 + int(count or 1)):
                lines = versions[which]
                exact.append(lines[number])
                near.append(around(lines, number) if path.endswith(".md") else lines[number])
    return "\n".join(exact), "\n".join(near), "\n".join(versions[1])


def side(root, base, tip):
    """Collect what one side changed. The findings log is appended by everyone, so it says nothing here."""
    files = {f for f in git(root, "diff", "--no-renames", "--name-only", "-z", base, tip).split("\0") if f} - {FINDINGS}
    ids, links, rest = set(), set(), defaultdict(set)
    for path in files:
        exact, near, whole = edited(root, base, tip, path)
        ids |= named_ids(near)
        links |= linked(exact)
        for key in named_ids(whole):
            rest[key].add(Path(path).name)
    return files, ids, links, rest


def report_update(root, reviewed):
    """Show whether a reviewed head only took in main since, and where the two sides meet."""
    reviewed = git(root, "rev-parse", "--verify", reviewed + "^{commit}").strip()
    path = git(root, "rev-list", "--first-parent", f"{reviewed}..HEAD").split()
    start = git(root, "rev-parse", path[-1] + "^1").strip() if path else git(root, "rev-parse", "HEAD").strip()
    if start != reviewed:
        raise ValueError("HEAD does not build on the reviewed commit. Review it in full.")
    if git(root, "status", "--porcelain").strip():
        raise ValueError("Uncommitted changes are not covered. Commit or remove them first.")
    if not path:
        print("HEAD is the reviewed commit.")
        return True
    for commit in path:
        first, *others = git(root, "rev-list", "--parents", "-n", "1", commit).split()[1:]
        name = commit[:9]
        if len(others) != 1 or git(root, "rev-list", "-n", "1", others[0], "^refs/remotes/origin/main").strip():
            print(f"{name} is not a merge of main. Review its content.")
            return False
        merged = subprocess.run(["git", "-C", str(root), "merge-tree", "--write-tree", first, others[0]],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if merged.returncode or merged.stdout.split()[0] != git(root, "rev-parse", commit + "^{tree}").strip():
            print(f"{name} was resolved by hand or needs a newer Git to check. Review its content.")
            return False
    main = git(root, "merge-base", "HEAD", "refs/remotes/origin/main").strip()
    base = git(root, "merge-base", reviewed, main).strip()
    files, ids, links, rest = side(root, base, reviewed)
    theirs, their_ids, their_links, their_rest = side(root, base, main)
    print(f"Only automatic merges of main since {reviewed[:9]}. Main changed {len(theirs)} files, this branch {len(files)}.")
    meet = {"Same files": files & theirs, "Same IDs": ids & their_ids,
            "Linked notes": links & {Path(f).stem for f in theirs} | their_links & {Path(f).stem for f in files}}
    for label, names in meet.items():
        print(f"{label}:", ", ".join(sorted(names)) or "none")
    # One side changed text about these rules. The other changed a file that names them on a line it left alone.
    for label, keys, unchanged in (("Changed by main and named in a file changed here", their_ids - ids, rest),
                                   ("Changed here and named in a file changed by main", ids - their_ids, their_rest)):
        named = defaultdict(set)
        for key in keys & unchanged.keys():
            for name in unchanged[key]:
                named[name].add(key)
        print(f"{label}:", "; ".join(f"{n}: {', '.join(sorted(k))}" for n, k in sorted(named.items())) or "none")
    if all(FINDINGS in git(root, "diff", "--name-only", base, tip).splitlines() for tip in (reviewed, main)):
        print("Both sides added to Harness-Findings.md. Read those entries side by side, because Git keeps both.")
    print("Not compared: names in code, links on unchanged lines and the findings log. This list helps a reviewer. It does "
          "not replace the full review of the new head, and it can miss a conflict in meaning. The hosted check still runs "
          "on the new head.")
    return True


def check_renewals(before, after):
    """Refuse a new revision on a recorded row whose reasoning did not change. A reader judges the rest."""
    copied = []
    for path, (revision, reasons) in RENEWED.items():
        old, new = ({c[0]: c for _, c in research.rows(text[path]) if len(c) > max(revision, *reasons)}
                    for text in (before, after))
        for key, row in new.items():
            def same(other):
                return other[revision] != row[revision] and all(
                    re.findall(r"\w+", other[i].casefold()) == re.findall(r"\w+", row[i].casefold()) for i in reasons)
            if key in old and same(old[key]):
                raise ValueError(f"{Path(path).stem} {key} has a new revision and the same reasoning. Review what "
                                 "changed and record it. Append attempts instead of editing them.")
            if key not in old and any(same(other) and other[1] == row[1] for other in old.values()):
                copied.append(key)
    if copied:
        print("New rows repeat the text of an earlier one. Ask the reviewer whether they were rechecked:",
              ", ".join(copied))


def check_findings(root):
    """The findings log joins both sides of a merge, so look for one entry kept twice."""
    text = (root / FINDINGS).read_text(encoding="utf-8")
    keys = re.findall(r"^\| (HF\d+) \|", text, re.M)
    keys += [" ".join(re.findall(r"\w+", k.casefold())) for k in re.findall(r"^- Task: (.+?) Counterexample:", text, re.M)]
    keys += re.findall(r"^#+ .+$", text, re.M)
    twice = sorted({k for k in keys if keys.count(k) > 1})
    if twice:
        raise ValueError("Harness-Findings.md repeats an entry, perhaps after a merge: " + ", ".join(twice))
