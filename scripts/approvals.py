"""Warn when a change moves a reviewed revision, and refuse one that silently undoes an owner approval. Changes no file."""
from collections import Counter, defaultdict, namedtuple
from datetime import date, timedelta
import io
import os
from pathlib import Path
import json
import re
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory

from careful import PICK, WITHDRAWN
from parallel import GOV, ROW, edited, git, linked, named_ids, show
import research
from review import example_notes

LOG = "07-Decisions/Decision-Log.md"
RECHECKS = "09-Research-Governance/Source-Rechecks.md"
Recheck = namedtuple("Recheck", "reader result revision compared finding")
KINDS = {"Owner approved": "owner approval", "Independent review passed": "independent review"}
RECORDED = re.compile(r"^- (" + "|".join(KINDS) + ") (" + research.RULE + r") ([0-9a-f]{64})$", re.M)


# Only these two say which rules a gap names and which rules depend on others.
HOLDS = ["09-Research-Governance/Coverage-Matrix.md", "09-Research-Governance/Knowledge-Gaps.md"]


def load(root, tree, strict=True):
    """Read one commit or tree. The checks that run are the ones in this clone."""
    with TemporaryDirectory() as folder:
        with tarfile.open(fileobj=io.BytesIO(git(root, "archive", tree, text=False))) as archive:
            archive.extractall(folder)
        audit = research.Audit(Path(folder), date.today())
    if strict and audit.errors:
        raise ValueError(audit.errors[0])
    return audit


def recorded(log):
    """Return the recorded revisions by rule, then by kind."""
    result = defaultdict(lambda: defaultdict(set))
    for kind, rule, revision in RECORDED.findall(log):
        result[rule][kind].add(revision)
    return result


def causes(old, new, rule):
    """Name each file and row whose text differs between two versions of a rule set."""
    def parts(audit):
        return {(name, why): content for name, why, content in audit.inputs(rule) + audit.verified_inputs(rule)}

    before, after = parts(old), parts(new)
    found = defaultdict(list)
    for key in sorted(before.keys() | after.keys()):
        if before.get(key) != after.get(key):
            mark = " (new)" if key not in before else " (removed)" if key not in after else ""
            found[key[0]].append(key[1] + mark)
    return [f"{name}: {', '.join(why)}" for name, why in found.items()]


def read_log(root, tree):
    if not git(root, "ls-tree", tree, "--", LOG):
        return ""
    # The report splits lines at every kind of line break, so nothing may look like one line here and like two there.
    return "\n".join([*git(root, "show", f"{tree}:{LOG}").splitlines(), ""])


def unclear(log):
    """Find lines that look like a review or approval but do not count as one, with the kind that their first words name."""
    result = {}
    # A rule typed in lower case counts only if the log names rules of that kind, unlike "dec-29" or "pull request-77".
    kinds_of_rule = set(re.findall(r"\b([A-Z]{2,8})-\d", log))
    for line in log.splitlines():
        words = " ".join(re.findall(r"\w+", line)).casefold()
        if RECORDED.fullmatch(line) or PICK.fullmatch(line) or words.startswith("withdrawn"):
            continue
        kind = next((k for k in KINDS if words.startswith(k.casefold())), None)
        # Prose such as "Owner approved the plan" is fine. A rule or a revision after those words is not.
        rest = re.sub(r"\W+", " ", line).strip()[len(kind or ""):]
        short = re.search(r"\b(?=[a-f]*\d)(?=\d*[a-f])[0-9a-f]{7,}\b", rest, re.I)
        # A pull request is not a rule set, so its commit is no revision unless a recorded one starts that way.
        request = re.match(r"\s*(?:PR|pull request) ?[1-9]", rest, re.I)
        about = (not request or re.search(r"\b" + research.RULE + r"\b", line) or kinds_of_rule & set(re.findall(r"\b([A-Z]+)-\d", line.upper()))
                 or short and any(revision.startswith(short[0].lower()) for *_, revision in RECORDED.findall(log)))
        if re.search(r"\b[0-9a-f]{64}\b", line, re.I) or kind and about and (
                re.match(r" [A-Z]{1,8} ?\d", rest) or short) or not kind and not request and short and line.lstrip().startswith(("-", "*")) and re.search(
                r"\b(?:pass|approv)", line, re.I) and re.search(r"\b" + research.RULE + r"\b", line):
            result[line] = kind
    return result


def log_warnings(before, after):
    """Notice approval and review lines that this change damages or drops."""
    known = unclear(before)
    for line, kind in sorted(unclear(after).items()):
        if line in known:
            continue
        # Never suggest an approval for a line that does not itself claim one.
        yield (f"'{line}' does not count as an {KINDS[kind]}. Write '- {kind} RULE REVISION' and nothing else." if kind
               else f"'{line}' names a revision but does not count as a review or an approval. Check what it should record.")
    for key, rules, revision in sorted(set(PICK.findall(before)) - set(PICK.findall(after))):
        if f"Owner picked {key} for {rules} {revision}" not in "\n".join(line for line in after.splitlines() if line.startswith("- Withdrawn")):
            yield (f"This change drops the owner's pick of {key} at {revision}. Restore the line, or start it with "
                   "'- Withdrawn' and give the reason.")
    for reason, key, rules, _ in sorted(set(WITHDRAWN.findall(after)) - set(WITHDRAWN.findall(before))):
        yield (f"This change withdraws the owner's pick of {key} for {rules}{reason.rstrip()} Read whether this law or ruling exists and "
               "answers the question. If not, the rule still needs the pick.")
    withdrawn = "\n".join(line for line in after.splitlines() if line.startswith("- Withdrawn"))
    for kind, rule, revision in sorted(set(RECORDED.findall(before)) - set(RECORDED.findall(after))):
        if f"{kind} {rule} {revision}" not in withdrawn:
            yield (f"This change drops the {KINDS[kind]} of {rule} at {revision}. Restore the line, or start it with "
                   "'- Withdrawn YYYY-MM-DD, REASON.'.")


# Tables that say what an ID means, with the cells to leave out. A new checking date or interval changes no meaning.
MEANING = {"Coverage-Matrix": (), "Source-Registry": (2, 3), "Knowledge-Gaps": ()}


def moved_rows(root, base, tree):
    """Return the IDs whose row changed, appeared or went away, by table, with the rules that a gap row names."""
    found = defaultdict(dict)
    for table, skip in MEANING.items():
        old, new = ({cells[0]: [c for i, c in enumerate(cells) if i not in skip] for _, cells in research.rows(
            show(root, r, f"{GOV}/{table}.md")) if cells and named_ids(cells[0])} for r in (base, tree))
        if table == "Source-Registry":
            # The last cell lists citing notes, which come and go. The words between them can limit the source.
            for rows in (old, new):
                for cells in rows.values():
                    cells[-1] = " ".join(re.findall(r"\b(?!and\b)\w+", re.sub(r"\[\[[^\]]*\]\]", " ", cells[-1])))
        for key in old.keys() | new.keys():
            pair = old.get(key, []), new.get(key, [])
            if pair[0] != pair[1]:
                affected = " ".join(row[1] for row in pair if len(row) > 1) if table == "Knowledge-Gaps" else ""
                # A gap that names * affects every rule.
                found[table][key] = named_ids(affected) | ({"*"} if "*" in affected.split() else set())
    return found


# Text without an ID that a recorded note tells its readers to use: by that note, by the note with the text, then the start of a line.
# A heading stands for its section, any other line for its paragraph or table, and "# " for the whole note if no part is named.
COMMON = {"Business-Specifications": ("## Common behavior for every rule",)}
# The deadline B and the calendar that says which days are open.
DEADLINE = ("Research draft", "Use a unique posting role")
READS = {
    "Account-Contract": {**COMMON},
    "Bank-Administrators": {**COMMON},
    "Signing-Keys": {**COMMON},
    "First-Customers": {**COMMON, "Lost-Logins": ("## Orders already given", "## Changes that a thief would make")},
    "Payment-Notices": {**COMMON, "Payment-Checks": ("## What the customer is told",)},
    "Payment-View": {**COMMON},
    "Account-Change-Basics": {**COMMON, "Account-Holder-Events": ("## A sent order that settles", "**Orders without valid consent.**"),
                              "Account-Lifecycle": ("**Returned payments.**",), "Joint-Account-Events": ("## Objection",), "Stopped-Payments": ("## How a stop ends",)},
    "Bank-Day": {**COMMON},
    "Handed-Over-Cases": {**COMMON},
    "Bank-Start": {**COMMON, "Data-Leaks": ("## Telling the supervisor", "## Telling the person")},
    "Name-Check-Link": {**COMMON, "Data-Leaks": ("## Telling the person",)},
    "Service-Setup": {**COMMON},
    "Stolen-Key-Stop": {**COMMON, "Data-Leaks": ("## Telling the supervisor", "## Telling the person")},
    "Bank-Configuration": {**COMMON, "Payment-Rules": ("# ",), "Ordinary-Transfers": DEADLINE},
    "Clearing-Settlement": {**COMMON},
    "Corridor-Cases": {"Correspondent-Operations": ("| Direction |",), "Foreign-Exchange": ("| Direction |",), "Moroccan-Exchange-Controls": ("# ",)},
    "Customer-Accounts": {**COMMON, "Account-Holder-Events": ("## A sent order that settles",), "Account-Lifecycle": ("**Restricted amount.**",), "Account-Mandates": ("## Recording a power",),
                          "Correspondent-Operations": ("| Direction |",), "Instant-Transfers": ("### Investigation and accounting",), "Payment-Recovery": ("# ",)},
    "Delayed-Confirmation": {**COMMON, **dict.fromkeys(("Instant-Transfers", "Payment-Recovery", "Payment-Rules"), ("# ",))},
    "Message-Contracts": {**COMMON, **dict.fromkeys(("Correspondent-Operations", "Instant-Transfers", "Ordinary-Transfers", "Payment-Recovery"), ("# ",))},
    "Message-Trials": {"Bank-Adapter-Contract": ("# ",), "Ledger-Trials": ("| Direction |", "The rate is")},
    "Operational-Evidence": {"Ordinary-Transfers": DEADLINE},
    "Ordinary-Cases": {**COMMON, "Ordinary-Transfers": DEADLINE},
    "Ordinary-Transfers": {**COMMON, "Stopped-Payments": ("## Before sending", "## How a stop ends")},
    "Payment-Checks": {**COMMON},
    "Payment-Entry": {**COMMON, "Payment-Rules": ("## Which route", "## Which amount")},
    "Payment-Exception-Basics": {**COMMON, "Message-Contracts": ("**Unmatched money",)},
    "Payment-Recovery": {**COMMON, "Foreign-Exchange": ("| Direction |",)},
}


def passage(text, start):
    """Return the words of the section, paragraph or table that starts with this line."""
    lines = text.splitlines()
    first = next((n for n, line in enumerate(lines) if line.startswith(start)), None)
    if first is None:
        return []
    ends = re.compile("#{1,%d} " % len(start.split()[0]) if start.startswith("#") else r"\s*$")
    last = next((n for n in range(first + 1, len(lines)) if ends.match(lines[n])), len(lines))
    return " ".join(lines[first:last]).split()


def decisions(before, after):
    """Name each decision that was edited, added or removed. The review and approval lines have their own warnings."""
    def sections(log):
        found = defaultdict(str)
        title = "text above the first decision"
        for line in log.splitlines():
            if line.startswith("## "):
                title = line[3:].strip()
            else:
                found[title] += line + "\n"
        return found

    def plain(text):
        return [line.split() for line in text.splitlines() if line.strip()
                and not RECORDED.fullmatch(line) and not (line.startswith("- Withdrawn") and re.search(r"\b[0-9a-f]{64}\b", line))]

    old, new = sections(before), sections(after)
    return sorted(t for t in old.keys() | new.keys() if sum(plain(old.get(t, "")), []) != sum(plain(new.get(t, "")), [])
                  # A new entry that records a review or approval of a rule set is taken to decide nothing else.
                  and not (t not in old and RECORDED.search(new[t])))


def outside(root, base, tree, now, rules, logs):
    """Name changed text that a recorded rule set sends its readers to but that its revision does not cover."""
    changed = [p for p in git(root, "diff", "--no-renames", "--name-only", "-z", base, tree).split("\0") if p.endswith(".md")]
    # A changed space or blank line says nothing new.
    changed = [p for p in changed if git(root, "diff", "--no-renames", "--no-ext-diff", "-b", "--ignore-blank-lines", base, tree, "--", p)]
    rows = moved_rows(root, base, tree) if {Path(p).stem for p in changed} & MEANING.keys() else {}
    titles = decisions(*logs) if LOG in changed else []
    # Rule sets that share their notes would repeat the same notice, so it names all of them once.
    full, low = {}, {}
    for rule in rules:
        scope = research.closure([rule], now.dependencies)
        own = {now.defs[r] for r in scope} | {note for r in scope for note in example_notes(now.matrix[r][-1])}
        inputs = now.inputs(rule) + now.verified_inputs(rule)
        covered = {name for name, *_ in inputs} | {Path(LOG).name}
        named = {note: named_ids(now.notes[note]) - scope for note in own}
        links = {note: linked(now.notes[note]) | {now.defs[i] for i in named[note] if i in now.defs} for note in own}
        # The approved rules count as well. Text elsewhere that changes one of them matters most.
        ids = scope.union(*named.values())
        found, plain = [], []
        for path in sorted(p for p in changed if Path(p).name not in covered):
            readers = sorted(note for note in own if Path(path).stem in links[note])
            if not readers:
                continue
            # The rules whose own row changed come first, because their meaning is the likeliest to matter.
            exact, near, _ = edited(root, base, tree, path)
            defined = {m[1] for m in ROW.finditer(exact)} & ids
            nearby = named_ids(near) & ids - defined
            old, new = (show(root, r, path) for r in (base, tree))
            starts = dict.fromkeys(start for note in readers for start in READS.get(note, {}).get(Path(path).stem, ()))
            shared = ["anywhere in it"] if "# " in starts else [
                f"under '{start.strip('#| ')}'" for start in starts if passage(old, start) != passage(new, start)]
            words = [w for w in (shared and "changes shared text " + ", ".join(shared),
                                 defined and "changes " + ", ".join(sorted(defined)),
                                 nearby and "mentions " + ", ".join(sorted(nearby))) if w]
            (found if words else plain).append(Path(path).name + (f" ({'; '.join(words)})" if words else "")
                                               + f", from {', '.join(readers)}")
        known = {why[4:] for _, why, _ in inputs if why.startswith("row ")}
        for table, keys in sorted(rows.items()):
            hit = sorted(k for k, affected in keys.items() if k not in known and (k in ids or affected & {*scope, "*"}))
            if hit:
                found.append(f"{table}.md (row {', '.join(hit)})")
        readers = sorted(note for note in own if Path(LOG).stem in links[note])
        if titles and readers:
            found.append(f"{Path(LOG).name} ({'; '.join(titles)}), from {', '.join(readers)}")
        for texts, notices in ((found, full), (plain, low)):
            if texts:
                notices.setdefault("; ".join(texts), []).append(rule)
    for text, same in full.items():
        rule = ", ".join(same)
        yield (f"The notes of {rule} send readers to text that its review or approval does not cover, and this change "
               f"edits it: {text}. This alone does not undo the recorded lines. Check that the rules of {rule} still "
               "hold with the new text, and tell the owner if they do not.")
    for text, same in low.items():
        yield (f"Lower priority: this change edits notes that the notes of {', '.join(same)} link to, but the edited text names no rule, source "
               f"or gap that they use by its ID: {text}. A rule without an ID may still have changed.")


def warnings(root, base, tree):
    """Describe every approval or review that this change makes stale, drops or records for other content."""
    logs = {t: read_log(root, t) for t in (base, tree)}
    result = list(log_warnings(logs[base], logs[tree]))
    earlier, records = recorded(logs[base]), recorded(logs[tree])
    if not records and not earlier:
        return result
    now, old = load(root, tree), None
    # Both versions run the checks in this clone, so a change to them can alter what the same recorded state means.
    code = bool(git(root, "diff", "--name-only", base, tree, "--", "scripts").strip())
    for rule, kind, revisions in sorted((r, k, v) for r, kinds in records.items() for k, v in kinds.items()):
        name = KINDS[kind]
        waiting = kind != "Owner approved"
        # When both lines name the same text, the warning about the approval covers the review.
        if waiting and revisions == records[rule].get("Owner approved"):
            continue
        if rule not in now.matrix or rule not in now.defs:
            result.append(f"The {name} covers {rule}, which is now removed or undefined.")
            continue
        current = now.attested(rule)
        if current in revisions:
            continue
        again = ("repeat the review and replace any question that the owner has not answered yet" if waiting
                 else "plan a new review and ask the owner again")
        text = f"The {name} of {rule} does not cover the current text. Its revision is now {current}."
        advice = f" Undo the change, or {again}."
        try:
            old = old or load(root, base)
            was = old.attested(rule) if rule in old.matrix and rule in old.defs else None
            if revisions - earlier[rule][kind]:
                text += f" This change records the {name}, so check the revision it names."
            elif was not in revisions:
                text += (" It was stale before this change, or this change to scripts/ alters how revisions are computed. Run the "
                         "check at the earlier commit to tell which." if code else " It was already stale before this change.")
                advice = f" {again[0].upper()}{again[1:]}, or mark the line withdrawn."
            if was and was != current:
                text += " Changed here: " + "; ".join(causes(old, now, rule)) + "."
        except (ValueError, KeyError, OSError) as error:
            text += f" The cause is unknown because the earlier files cannot be read ({error})."
        result.append(text + advice)
    try:
        old = old or load(root, base)
        # A gap, a source or a mark in the log can stop an approved set although its text is the same. Above only moved texts with a live line show.
        for rule in sorted(set(old.ready()) - set(now.ready())):
            live = records[rule]["Owner approved"]
            if rule in now.matrix and rule in now.defs and (not live or now.attested(rule) in live):
                why = [reason for reason in now.readiness(rule)[1] if reason not in old.readiness(rule)[1]]
                result.append(f"The approved set {rule} stops counting: {'; '.join(why[:3])}. Check that this is meant and tell the owner.")
    except (ValueError, KeyError, OSError) as error:
        result.append(f"Whether approved sets stop counting was not checked: {error}")
    try:
        result += starting(root, base, old or load(root, base), now, earlier, records, code)
    except Exception as error:
        result.append(f"Whether sets start to count as approved was not checked: {error}")
    try:
        result += outside(root, base, tree, now, sorted(r for r in records if r in now.matrix and r in now.defs),
                          (logs[base], logs[tree]))
    except Exception as error:
        # The warnings above stand on their own and must not be lost.
        result.append(f"Text outside the recorded reviews and approvals was not checked: {error}")
    return result


def starting(root, base, old, now, earlier, records, code):
    """Name every new approval of the present text, and every set that counts only since this change. The owner must have given each one."""
    # Easier checks in this change would count the old files as well, so the base answers for itself.
    before = set(on_main(root, base) if code else old.ready())
    counting = set(now.ready())
    for rule in sorted(r for r in records if r in now.matrix and r in now.defs and r not in counting):
        # Later only the lifted block would show, and nobody would look for the owner's words any more.
        if now.attested(rule) in records[rule]["Owner approved"] - earlier[rule]["Owner approved"]:
            yield (f"This change records the owner's approval of {rule}. It does not count yet, because of: {'; '.join(now.readiness(rule)[1][:3])}. "
                   "Check now that the owner gave it, for this text and in words of their own.")
    for rule in sorted(counting):
        fresh = records[rule]["Owner approved"] - earlier[rule]["Owner approved"]
        if rule in before and not fresh:
            continue
        size = len(research.closure([rule], now.dependencies))
        text = f"The set {rule} with {size} rule{'s' * (size != 1)} now counts as approved{' for a new text' if rule in before else ''}. "
        if fresh:
            text += "This change records the answer. Check that the owner gave it, for this text and in words of their own."
        else:
            why = old.readiness(rule)[1] if rule in old.matrix and rule in old.defs else []
            text += ("Its approval was recorded before, but it did not count, " + (f"because of: {'; '.join(why[:3])}. " if why else
                     "and this change to scripts/ alters what counts. ") + "Check that the reason is really gone and that the log holds the owner's answer.")
        yield text


def on_main(root, base, rules=None):
    """Return what the checks of the base give for its own files: the revisions of these rules, or the sets that count as approved.
    The checks of this change may count differently."""
    if not git(root, "ls-tree", base, "--", "scripts/research.py"):
        audit = load(root, base)
        return audit.ready() if rules is None else {rule: audit.attested(rule) for rule in rules if rule in audit.matrix and rule in audit.defs}
    wanted = "audit.ready()" if rules is None else "{r: audit.attested(r) for r in sys.argv[1:] if r in audit.matrix and r in audit.defs}"
    code = ("import datetime, json, pathlib, sys; sys.path.insert(0, 'scripts'); import research\n"
            "audit = research.Audit(pathlib.Path('.').resolve(), datetime.date.today())\n"
            f"print(json.dumps({wanted}))")
    with TemporaryDirectory() as folder:
        with tarfile.open(fileobj=io.BytesIO(git(root, "archive", base, text=False))) as archive:
            archive.extractall(folder)
        run = subprocess.run([sys.executable, "-B", "-c", code, *(rules or [])], cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if run.returncode:
        error = (run.stderr.decode("utf-8", "replace").strip().splitlines() or ["no message"])[-1]
        raise ValueError(f"The owner approvals cannot be checked, because the scripts of the base fail on its own files: {error}")
    return json.loads(run.stdout)


class Undone(ValueError):
    """An approval on main would end. The text may still be pushed, so that a reviewer and the owner can read it."""


def explained(reason, earlier=""):
    """Accept three words of three letters or more that were not there before. No script can tell whether they are true."""
    def words(text):
        return Counter(re.findall(r"[^\W\d_]{3,}", text.casefold()))
    return (words(reason) - words(earlier)).total() > 2


def withdrawals(before, after):
    """Return the approvals that this change marks as withdrawn. An older mark says nothing about a line that counted again since."""
    def marks(log):
        found = Counter()
        for day, reason, rule, revision in re.findall(r"(?m)^- Withdrawn ([0-9-]{10}), (.+) Owner approved (\S+) ([0-9a-f]{64})$", log):
            try:
                found[rule, revision] += date.fromisoformat(day) <= date.today() and explained(reason)
            except ValueError:
                pass
        return found

    return set(marks(after) - marks(before))


def revived(before, after):
    """Find old lines that count again or can do so in silence. Only a new line may bring an ended approval back."""
    was_marked, is_marked = (Counter(re.findall(r"(?m)^- Withdrawn .*(Owner approved|Independent review passed) (\S+) ([0-9a-f]{64})$", text))
                             for text in (before, after))
    marked = set(was_marked)
    old, new = set(RECORDED.findall(before)), set(RECORDED.findall(after))
    lines = Counter(re.findall(r"(?m)^- (?:Withdrawn .*)?(Owner approved|Independent review passed) (\S+) ([0-9a-f]{64})$", after))
    was = Counter(re.findall(r"(?m)^- (?:Withdrawn .*)?(Owner approved|Independent review passed) (\S+) ([0-9a-f]{64})$", before))
    dropped = set(was_marked - is_marked)
    for kind, rule, revision in sorted((new - old) & marked):
        if lines[kind, rule, revision] <= was[kind, rule, revision]:
            dropped.discard((kind, rule, revision))
            yield (f"The {KINDS[kind]} of {rule} at {revision[:8]} is withdrawn on main, and this change takes the mark off. Put the mark back. "
                   "An answer that the owner gives again needs a line of its own.")
    for kind, rule, revision in sorted(dropped):
        yield (f"This change drops or damages the withdrawn {KINDS[kind]} of {rule} at {revision[:8]}. Put the line back. Without it nobody "
               "sees that this approval ended.")
    for rule, kinds in sorted(recorded(after).items()):
        if len(kinds["Owner approved"]) > 1 and kinds["Owner approved"] - recorded(before)[rule]["Owner approved"]:
            yield (f"{rule} has more than one approval that is not withdrawn. Put '- Withdrawn YYYY-MM-DD, REASON.' before the older lines, "
                   "so that they cannot count again if the old text returns.")


def read_rechecks(root, tree):
    if not git(root, "ls-tree", tree, "--", RECHECKS):
        return {}
    return {cells[0]: Recheck(*cells[1:]) for _, cells in research.rows(git(root, "show", f"{tree}:{RECHECKS}"))
            if len(cells) == 6 and re.match(r"S\d+ ", cells[0])}


def rechecked(root, base, tree):
    """Show each new or edited record of a source that somebody opened again. A script sees only its form, so a reader must compare it."""
    was, now = read_rechecks(root, base), read_rechecks(root, tree)
    new = sorted(key for key, row in now.items() if was.get(key) != row)
    if not new:
        return
    audit, log = load(root, tree, strict=False), recorded(read_log(root, tree))
    approved = [rule for rule in sorted(log) if log[rule]["Owner approved"] and rule in audit.matrix]
    for key in new:
        row, source = now[key], key.split()[0]
        sets = [rule for rule in approved if any(source in audit.evidence[r] for r in research.closure([rule], audit.dependencies))]
        rests = f"Approved sets that rest on it: {', '.join(sets) or 'none'}."
        if key in was and was[key].result == "changed" and row.result == "withdrawn":
            # The new words usually stand behind a long old finding.
            old = was[key].finding
            reason = f"Reason added: {row.finding[len(old):].strip(' .;,')}. Before: {old}" if row.finding.startswith(old) else f"Finding now: {row.finding.rstrip('.')}. Before: {old}"
            yield (f"{key} no longer says that the source changed, so approvals can count again. {reason}. {rests} "
                   "Open the source and check that the reason is true.")
        elif key in audit.old_rechecks and (row.result == "unchanged" or row.result == "changed" and not audit.source_issues.get(
                source, "").startswith("content changed")):
            yield (f"{key} has no effect, because its revision is not that of the present row in Source-Registry. Take the one that "
                   f"`research.py --impact {source}` prints. {rests}")
        else:
            yield (f"Source check {key} by {row.reader} is {'edited' if key in was else 'new'}. Result: {row.result}. Compared: {row.compared}. "
                   f"Finding: {row.finding}. {rests} A reviewer opens at least three of the sources in this change, or all if there are "
                   "fewer, and compares the passages.")


def lapsing(root, days=14):
    """Say which approved sets need a source opened again within some days, or needed it before, to count."""
    today = date.today()
    now, later = (research.Audit(root, today + timedelta(days=d)) for d in (0, days))
    given, still = recorded(now.log), set(later.ready())
    due, sets = {}, []
    for rule in sorted(given):
        if rule in still or rule not in now.matrix or rule not in now.defs or now.attested(rule) not in given[rule]["Owner approved"]:
            continue
        found = {source: later.source_issues[source][-10:] for r in research.closure([rule], later.dependencies) for source in later.evidence[r]
                 if later.source_issues.get(source, "").startswith("review due ")}
        # A set that something else stops today, such as a changed source, needs these sources as well before it can count again.
        if found and now.attested(rule) in given[rule]["Independent review passed"]:
            due |= found
            sets.append(rule)
    if sets:
        yield (f"{len(sets)} approved set{'s do' if len(sets) > 1 else ' does'} not count on {today + timedelta(days=days)} unless these sources are opened again: "
               f"{', '.join(f'{source} by {day}' for source, day in sorted(due.items(), key=lambda item: (item[1], item[0])))}. Record each under "
               f"Source-Rechecks before that day. The sets: {', '.join(sets)}.")


def rechecks_stay(root, base, tree):
    """Refuse the silent loss of a record that a source changed. It would bring approvals back that rest on the old text."""
    was, now = read_rechecks(root, base), read_rechecks(root, tree)
    changed = {key: row for key, row in was.items() if row.result == "changed"}
    lost = sorted(key for key in changed if key not in now or now[key].result not in {"changed", "withdrawn"})
    silent = sorted(key for key, row in changed.items() if key not in lost and now[key].result == "withdrawn"
                    and not explained(now[key].finding, row.finding))
    if silent:
        raise ValueError(f"This change takes back the record that a source changed, without a new reason: {', '.join(silent)}. The approvals that "
                         "rest on the old text would count again. Add to the Finding what was wrong, in three words of three letters or more.")
    # On the day of the row's checking date only the revision says that the record is about this row.
    moved = sorted(key for key, row in changed.items() if key not in lost and now[key].result == "changed" and now[key].revision != row.revision)
    if moved:
        audit = load(root, tree)
        moved = [key for key in moved if key.split()[0] not in audit.sources or now[key].revision != audit.source_revision(key.split()[0])]
    if moved:
        raise ValueError(f"This change edits the revision in the record that a source changed: {', '.join(moved)}. That could end its block. Restore "
                         "it, or correct it to the revision of the present row. If the record was wrong, set its result to withdrawn and give the reason.")
    if lost:
        raise ValueError(f"This change drops the record that a source changed: {', '.join(lost)}. Keep the row. If the record was wrong, "
                         "set its result to withdrawn and give the reason under Finding.")


def keep(root, base, staged):
    """Refuse a change that ends an approval which counts on main, unless the log says so or holds the owner's new answer.

    An approval counts while the log holds its line and the line of the review for the present revision."""
    tree = git(root, "write-tree").strip() if staged else "HEAD"
    rechecks_stay(root, base, tree)
    log, was = read_log(root, tree), read_log(root, base)
    problems = list(revived(was, log))
    if problems:
        raise ValueError(" ".join(problems))
    given, after = ({rule: (kinds["Owner approved"], kinds["Independent review passed"]) for rule, kinds in recorded(text).items()}
                    for text in (was, log))
    given = {rule: lines for rule, lines in given.items() if lines[0]}
    if not given:
        return
    try:
        now = load(root, tree)
    except (ValueError, KeyError, OSError) as error:
        raise ValueError(f"The owner approvals cannot be checked, because this change has an error: {error}") from error
    revisions = {rule: now.attested(rule) if rule in now.matrix and rule in now.defs else None for rule in given}

    def missing(rule):
        approved, passed = after.get(rule, (set(), set()))
        return [name for name, lines, needed in (("approval", approved, True), ("review", passed, given[rule][1]))
                if needed and revisions[rule] not in lines]

    moved = [rule for rule in given if missing(rule)]
    if not moved:
        return
    main, withdrawn = on_main(root, base, sorted(moved)), withdrawals(was, log)
    # A review line that main does not have cannot be lost.
    lost = sorted(rule for rule in moved if main.get(rule) in given[rule][0] and (rule, main[rule]) not in withdrawn
                  and (main[rule] in given[rule][1] or "approval" in missing(rule)))
    if not lost:
        return
    try:
        old = load(root, base)
    except (ValueError, KeyError, OSError):
        old = None  # The cause only helps the reader.
    why = defaultdict(list)
    for rule in lost:
        if revisions[rule] == main[rule]:
            cause = f"the {' and the '.join(missing(rule))} line of the present revision is missing or damaged in Decision-Log"
        elif revisions[rule] is None:
            cause = "the rule is removed or undefined"
        else:
            named = causes(old, now, rule) if old else []
            cause = "; ".join(named[:3]) + (f" and {len(named) - 3} more" if len(named) > 3 else "")
        why[cause or "the way a revision is computed"].append(rule)
    raise Undone(
        "This change undoes owner approvals that count on main. Undo that part, or follow 'End an approval' in Definition-Of-Ready. "
        "An approval that must end keeps its line, with '- Withdrawn YYYY-MM-DD, REASON.' before 'Owner approved', today's date and a reason of at least three words with three letters or more. `finish.py` can push a new text for its review and the owner's answer. Undone: "
        + ". ".join(f"{', '.join(rules)} ({cause})" for cause, rules in sorted(why.items(), key=lambda item: item[1])) + ".")


def held_up(root, base, tree):
    """Name the rules that start to wait for an open question only through another rule.

    A new draft, a new dependency and a new gap can all cause it, and none of them shows it in its own text.
    A rule that was blocked before is left out, also when it now has a second cause or another one."""
    if not git(root, "diff", "--name-only", base, tree, "--", *HOLDS).strip():
        return
    old, now = load(root, base, strict=False), load(root, tree, strict=False).waiting()
    blocked = old.waiting().keys() | {rule for rule in old.defs if old.blocks[rule] & old.gaps.keys()}
    new = {rule: roots for rule, roots in now.items() if rule not in blocked}
    if new:
        names = sorted(new)
        start = "1 more rule now waits for an open question only because it depends" if len(new) == 1 else \
            f"{len(new)} more rules now wait for an open question only because they depend"
        yield (f"{start} on another rule: "
               f"{', '.join(names[:12])}{' and others' if len(names) > 12 else ''}.{research.widest(new.values())} "
               f"In all {len(now)} wait this way. Do they need the open part? If not, depend on the rule that holds only the settled part, or split it off if there is none yet.")


def without_example(root, base, tree):
    """Name the kinds of public case that a rule asks for and lacks only since this change. An older lack is left to the report."""
    if not git(root, "diff", "--name-only", base, tree, "--", "0*.md").strip():
        return
    old, now = (load(root, name, strict=False).missing for name in (base, tree))
    new = {rule: sorted(kinds - old.get(rule, set())) for rule, kinds in now.items() if kinds - old.get(rule, set())}
    if new:
        names = [f"{rule} ({', '.join(new[rule])})" for rule in sorted(new)]
        yield (f"By their own words these rules need a public case of a kind that they do not have, and this change adds the lack: {'; '.join(names[:12])}"
               f"{f' and {len(names) - 12} more' if len(names) > 12 else ''}. Add each to the example note of the rule. "
               "`python3 -B scripts/research.py --review RULE` prints what each kind asks, and without a rule it goes through all.")


def amended_citations(root, base, tree):
    """Name citations of an article that a newer source changes, if this change adds the citation or the newer source."""
    import amended
    if not git(root, "diff", "--name-only", base, tree, "--", "0*.md").strip():
        return

    def look(name):
        with TemporaryDirectory() as folder:
            with tarfile.open(fileobj=io.BytesIO(git(root, "archive", name, text=False))) as archive:
                archive.extractall(folder)
            return amended.Citations(Path(folder), research.Audit(Path(folder), date.today()))

    old, now = look(base), look(tree)
    yield from now.problems
    # A moved line is not new. A second citation of the same article in a note is.
    new = amended.describe({key: places[len(old.found.get(key, ())):] for key, places in now.found.items()})
    if new:
        more = f" and {len(new) - 8} more" if len(new) > 8 else ""
        yield (f"{'; '.join(new[:8])}{more}. Read the newer text. If it changes what the note says, correct the note. If not, name the "
               "newer source there and say why. If an owner approval rests on the note, use the table of settled places in Source-Changes instead.")
    silent = {key: places[len(old.quiet.get(key, ())) + (0 if key in now.found else len(old.found.get(key, ()))):] for key, places in now.quiet.items()}
    silent = amended.describe(silent)
    if silent:
        more = f" and {len(silent) - 8} more" if len(silent) > 8 else ""
        yield (f"{'; '.join(silent[:8])}{more}. The note names the newer source elsewhere or stands under Settled places, so this is not "
               "asked again. Did anybody read the newer text for this new citation?")
    settled = amended.describe({key: places for key, places in now.quiet.items() if key in old.found})
    if settled:
        more = f" and {len(settled) - 8} more" if len(settled) > 8 else ""
        yield (f"{'; '.join(settled[:8])}{more}. From now on this counts as compared, because of one mention or a settled place for the whole "
               "note. The reviewer should see that each place was read against the newer text.")
    new = sorted(set(now.unsorted) - set(old.unsorted))
    if new:
        yield f"Say in Source-Changes which registered source these change, or put a dash: {', '.join(new)}."
    lost = sorted(old.pairs - now.pairs)
    if lost:
        yield f"Source-Changes no longer says that {', '.join(f'{newer} changes {older}' for newer, older in lost)}. Its places are not checked any more."
    lost = amended.cut(old, now)
    if lost:
        yield f"Source-Changes no longer says that {'; '.join(lost)}. Its places are not checked any more. Give the reason in the pull request."


def warn(root, base, staged):
    """Print warnings. This is advice, so no failure here may stop a delivery."""
    try:
        found = list(held_up(root, base, git(root, "write-tree").strip() if staged else "HEAD"))
    except Exception as error:
        found = [f"Rules that wait through others were not checked: {error}"]
    show_warnings(found, "Waiting through another rule")
    try:
        found = list(without_example(root, base, git(root, "write-tree").strip() if staged else "HEAD"))
    except Exception as error:
        found = [f"Missing public cases were not checked: {error}"]
    show_warnings(found, "Rule without an example")
    try:
        found = list(amended_citations(root, base, git(root, "write-tree").strip() if staged else "HEAD"))
    except Exception as error:
        found = [f"Citations of changed texts were not checked: {error}"]
    show_warnings(found, "Changed text")
    try:
        found = list(rechecked(root, base, git(root, "write-tree").strip() if staged else "HEAD"))
    except Exception as error:
        found = [f"New source checks were not listed: {error}"]
    show_warnings(found, "Source check")
    try:
        found = warnings(root, base, git(root, "write-tree").strip() if staged else "HEAD")
    except Exception as error:
        found = [f"Approvals and reviews were not checked: {error}"]
    show_warnings(found, "Approval or review")


def show_warnings(found, title):
    for text in found:
        # One plain line each. File names and rule text could otherwise start a workflow command.
        text = " ".join(text.replace("\u2014", "-").split()).encode("ascii", "backslashreplace").decode()
        print("WARNING:", text)
        if os.environ.get("GITHUB_ACTIONS") == "true":
            print(f"::warning title={title}::" + text.replace("%", "%25"))
