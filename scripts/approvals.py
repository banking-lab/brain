"""Warn when a change moves the revision that an owner approved. Reads Git only and never blocks."""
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


def warnings(root, base, tree):
    """Describe every approval that this change makes stale or records for other content."""
    if not git(root, "ls-tree", tree, "--", LOG):
        return []
    logs = {t: approved(git(root, "show", f"{t}:{LOG}")) if git(root, "ls-tree", t, "--", LOG) else {}
            for t in (base, tree)}
    if not logs[tree]:
        return []
    now, result, old = load(root, tree), [], None
    for rule, revisions in sorted(logs[tree].items()):
        if rule not in now.matrix or rule not in now.defs:
            result.append(f"The owner approved {rule}, which this change removes or leaves undefined.")
            continue
        current = now.attested(rule)
        if current in revisions:
            continue
        text = f"The owner approval of {rule} does not cover the text in this change. Its revision is now {current}."
        try:
            old = old or load(root, base)
            was = old.attested(rule) if rule in old.matrix and rule in old.defs else None
            if revisions - logs[base].get(rule, set()):
                text += " This change records the approval, so check the revision it names."
            elif was not in revisions:
                text += " It was already stale before this change."
            if was and was != current:
                text += " Changed here: " + "; ".join(causes(old, now, rule)) + "."
        except (ValueError, KeyError, OSError) as error:
            text += f" The cause is unknown because the earlier files cannot be read ({error})."
        result.append(text + " Undo the change, or plan a new review and ask the owner again.")
    return result


def warn(root, base, tree):
    """Print warnings. A failure here is reported and leaves the other checks to decide."""
    try:
        found = warnings(root, base, tree)
    except (ValueError, KeyError, IndexError, TypeError, OSError) as error:
        found = [f"Approvals were not checked: {error}"]
    for text in found:
        print("WARNING:", text)
        if os.environ.get("GITHUB_ACTIONS") == "true":
            # Shown on the pull request page. Newlines and percent signs would end or alter the command.
            print("::warning title=Owner approval::" + text.replace("%", "%25").replace("\r", " ").replace("\n", " "))
    return found
