"""Warn when a change moves the revision that an owner approved or a reviewer passed. Never blocks and changes no file."""
from collections import defaultdict
from datetime import date
import io
import os
from pathlib import Path
import re
import tarfile
from tempfile import TemporaryDirectory

from parallel import edited, git, linked, named_ids
import research

LOG = "07-Decisions/Decision-Log.md"
KINDS = {"Owner approved": "owner approval", "Independent review passed": "independent review"}
RECORDED = re.compile(r"^- (" + "|".join(KINDS) + ") (" + research.RULE + r") ([0-9a-f]{64})$", re.M)


def load(root, tree):
    """Read one commit or tree. The checks that run are the ones in this clone."""
    with TemporaryDirectory() as folder:
        with tarfile.open(fileobj=io.BytesIO(git(root, "archive", tree, text=False))) as archive:
            archive.extractall(folder)
        audit = research.Audit(Path(folder), date.today())
    if audit.errors:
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


def unrelated(old, new, rule):
    """Name the models behind a moved revision when none of them checks the rule set. Otherwise return nothing."""
    def rest(audit):
        return [part for part in audit.inputs(rule) + audit.verified_inputs(rule) if part[0] != "Reviewed-Scope.json"]

    if not (old.verification and new.verification) or rest(old) != rest(new):
        return []
    before, after = old.verification.baseline, new.verification.baseline
    names = set()
    for key in before.keys() | after.keys():
        a, b = before.get(key), after.get(key)
        if a == b:
            continue
        if key not in ("bindings", "coverage"):
            return []
        a, b = a or {}, b or {}
        names |= {g for g in a.keys() | b.keys() if a.get(g) != b.get(g)}
    groups = old.verified_groups(rule) | new.verified_groups(rule)
    return sorted(research.spec_checks.LABEL.get(g, g) for g in names) if groups and not names & groups else []


def read_log(root, tree):
    if not git(root, "ls-tree", tree, "--", LOG):
        return ""
    return git(root, "show", f"{tree}:{LOG}").replace("\r\n", "\n")


def unclear(log):
    """Find lines that look like a review or approval but do not count as one, with the kind that their first words name."""
    result = {}
    for line in log.splitlines():
        words = " ".join(re.findall(r"\w+", line)).casefold()
        if RECORDED.fullmatch(line) or words.startswith("withdrawn"):
            continue
        kind = next((k for k in KINDS if words.startswith(k.casefold())), None)
        # Prose such as "Owner approved the plan" is fine. A rule or a revision after those words is not.
        rest = re.sub(r"\W+", " ", line).strip()[len(kind or ""):]
        if re.search(r"\b[0-9a-f]{64}\b", line, re.I) or kind and (
                re.match(r" [A-Z]{1,8} ?\d", rest) or re.search(r"\b(?=[a-f]*\d)(?=\d*[a-f])[0-9a-f]{7,}\b", rest, re.I)):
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
    withdrawn = "\n".join(line for line in after.splitlines() if line.startswith("- Withdrawn"))
    for kind, rule, revision in sorted(set(RECORDED.findall(before)) - set(RECORDED.findall(after))):
        if f"{kind} {rule} {revision}" not in withdrawn:
            yield (f"This change drops the {KINDS[kind]} of {rule} at {revision}. Restore the line, or start it with "
                   "'- Withdrawn' and give the reason.")


def outside(root, base, tree, now, rules):
    """Name changed notes that a recorded rule set sends its readers to but that its revision does not cover."""
    changed = git(root, "diff", "--no-renames", "--name-only", "-z", base, tree).split("\0")
    for rule in rules:
        scope = research.closure([rule], now.dependencies)
        own = {now.defs[r] for r in scope} | {now.matrix[r][-1][2:-2] for r in scope if now.matrix[r][-1] != "-"}
        covered = {name for name, *_ in now.inputs(rule) + now.verified_inputs(rule)} | {Path(LOG).name}
        named = {note: named_ids(now.notes[note]) - scope for note in own}
        links = {note: linked(now.notes[note]) | {now.defs[i] for i in named[note] if i in now.defs} for note in own}
        found = []
        for path in sorted(p for p in changed if p.endswith(".md") and Path(p).name not in covered):
            readers = sorted(note for note in own if Path(path).stem in links[note])
            if readers:
                # Rules that the approved notes name come first, because their meaning is the likeliest to matter.
                ids = named_ids(edited(root, base, tree, path)[1])
                used = sorted(ids & set().union(*(named[n] for n in readers)))
                found.append(f"{Path(path).name}" + (f" ({', '.join(used)})" if used else "") + f", from {', '.join(readers)}")
        if found:
            yield (f"The notes of {rule} send readers to text that its review or approval does not cover, and this change "
                   f"edits it: {'; '.join(found)}. This alone does not undo the recorded lines. Check that the rules of {rule} still "
                   "hold with the new text, and tell the owner if they do not.")


def warnings(root, base, tree):
    """Describe every approval or review that this change makes stale, drops or records for other content."""
    logs = {t: read_log(root, t) for t in (base, tree)}
    result = list(log_warnings(logs[base], logs[tree]))
    earlier, records = recorded(logs[base]), recorded(logs[tree])
    if not records:
        return result
    now, old = load(root, tree), None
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
                text += " It was already stale before this change."
                advice = f" {again[0].upper()}{again[1:]}, or mark the line withdrawn."
            if was and was != current:
                text += " Changed here: " + "; ".join(causes(old, now, rule)) + "."
                # Measured from the text that the line covers, never from one that was already stale.
                # A change to the checks themselves may alter what the same recorded state means.
                if was in revisions and not git(root, "diff", "--name-only", base, tree, "--", "scripts").strip() and (
                        others := unrelated(old, now, rule)):
                    text += (f" Only the recorded state of other checks moved it ({', '.join(others)}). The rules and "
                             f"checks of {rule} are unchanged, but the {name} no longer counts.")
        except (ValueError, KeyError, OSError) as error:
            text += f" The cause is unknown because the earlier files cannot be read ({error})."
        result.append(text + advice)
    return result + list(outside(root, base, tree, now, sorted(r for r in records if r in now.matrix and r in now.defs)))


def warn(root, base, staged):
    """Print warnings. This is advice, so no failure here may stop a delivery."""
    try:
        found = warnings(root, base, git(root, "write-tree").strip() if staged else "HEAD")
    except Exception as error:
        found = [f"Approvals and reviews were not checked: {error}"]
    for text in found:
        # One plain line each. File names and rule text could otherwise start a workflow command.
        text = " ".join(text.split()).encode("ascii", "backslashreplace").decode()
        print("WARNING:", text)
        if os.environ.get("GITHUB_ACTIONS") == "true":
            print("::warning title=Approval or review::" + text.replace("%", "%25"))
