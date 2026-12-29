"""Warn when a change moves the revision that an owner approved. Never blocks and changes no file."""
from collections import defaultdict
from datetime import date
import io
import os
from pathlib import Path
import re
import tarfile
from tempfile import TemporaryDirectory

from parallel import git
import research

LOG = "07-Decisions/Decision-Log.md"
APPROVED = re.compile(r"^- Owner approved (" + research.RULE + r") ([0-9a-f]{64})$", re.M)
# Prose such as "Owner approved the plan" is no attestation, but one with a rule ID may be a typing error.
UNCLEAR = re.compile(r"^- Owner approved " + research.RULE + r"\b.*$", re.M)


def load(root, tree):
    """Read one commit or tree. The checks that run are the ones in this clone."""
    with TemporaryDirectory() as folder:
        with tarfile.open(fileobj=io.BytesIO(git(root, "archive", tree, text=False))) as archive:
            archive.extractall(folder)
        audit = research.Audit(Path(folder), date.today())
    if audit.errors:
        raise ValueError(audit.errors[0])
    return audit


def approved(log):
    result = defaultdict(set)
    for rule, revision in APPROVED.findall(log):
        result[rule].add(revision)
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
    return git(root, "show", f"{tree}:{LOG}").replace("\r\n", "\n")


def log_warnings(before, after):
    """Notice approval lines that this change damages or drops."""
    for line in sorted(set(UNCLEAR.findall(after)) - set(UNCLEAR.findall(before))):
        if not APPROVED.fullmatch(line):
            yield f"'{line}' does not count as an approval. Write '- Owner approved RULE REVISION' and nothing else."
    withdrawn = "\n".join(line for line in after.splitlines() if line.startswith("- Withdrawn"))
    for rule, revision in sorted(set(APPROVED.findall(before)) - set(APPROVED.findall(after))):
        if f"Owner approved {rule} {revision}" not in withdrawn:
            yield (f"This change drops the owner approval of {rule} at {revision}. Restore the line, or start it with "
                   "'- Withdrawn' and give the reason.")


def warnings(root, base, tree):
    """Describe every approval that this change makes stale, drops or records for other content."""
    logs = {t: read_log(root, t) for t in (base, tree)}
    result = list(log_warnings(logs[base], logs[tree]))
    recorded = approved(logs[tree])
    if not recorded:
        return result
    now, old = load(root, tree), None
    for rule, revisions in sorted(recorded.items()):
        if rule not in now.matrix or rule not in now.defs:
            result.append(f"The owner approved {rule}, which is now removed or undefined.")
            continue
        current = now.attested(rule)
        if current in revisions:
            continue
        text = f"The owner approval of {rule} does not cover the current text. Its revision is now {current}."
        advice = " Undo the change, or plan a new review and ask the owner again."
        try:
            old = old or load(root, base)
            was = old.attested(rule) if rule in old.matrix and rule in old.defs else None
            if revisions - approved(logs[base]).get(rule, set()):
                text += " This change records the approval, so check the revision it names."
            elif was not in revisions:
                text += " It was already stale before this change."
                advice = " Plan a new review and ask the owner again, or mark the approval withdrawn."
            if was and was != current:
                text += " Changed here: " + "; ".join(causes(old, now, rule)) + "."
        except (ValueError, KeyError, OSError) as error:
            text += f" The cause is unknown because the earlier files cannot be read ({error})."
        result.append(text + advice)
    return result


def warn(root, base, staged):
    """Print warnings. This is advice, so no failure here may stop a delivery."""
    try:
        found = warnings(root, base, git(root, "write-tree").strip() if staged else "HEAD")
    except Exception as error:
        found = [f"Approvals were not checked: {error}"]
    for text in found:
        # One plain line each. File names and rule text could otherwise start a workflow command.
        text = " ".join(text.split()).encode("ascii", "backslashreplace").decode()
        print("WARNING:", text)
        if os.environ.get("GITHUB_ACTIONS") == "true":
            print("::warning title=Owner approval::" + text.replace("%", "%25"))
