"""Refuse a recorded review of a text that no earlier commit holds. Reads Git only and changes no file."""
import re

import approvals
from careful import PICK
import parallel
import research

OPINIONS = parallel.GOV + "/Opinion-Challenges.md"
# Table, then the columns of the gap and the revision.
TABLES = {parallel.CHALLENGES: ("challenge", 0, 4), OPINIONS: ("opinion challenge", 1, 5)}
LIMIT = 50
FIND = {"challenge": lambda audit, gap: audit.blockers.revision(gap) if gap in audit.gaps else None,
        "opinion challenge": lambda audit, gap: audit.blockers.interpretation.revision(gap) if gap in audit.gaps else None}


def records(read):
    """Return every recorded result as its kind, its gap or rule and the revision it names."""
    found = set()
    for path, (kind, name, revision) in TABLES.items():
        for _, cells in research.rows(read(path)):
            if len(cells) > revision and re.fullmatch("[0-9a-f]{64}", cells[revision]):
                found.add((kind, cells[name], cells[revision]))
    found |= {("owner pick", key, revision) for key, _, revision in PICK.findall(read(approvals.LOG))}
    return found | {(approvals.KINDS[k], rule, r) for k, rule, r in approvals.RECORDED.findall(read(approvals.LOG))}


def computed(audit, kind, key):
    if kind == "owner pick":
        return audit.careful.revision(key) if key in audit.careful.rows else None
    if kind in FIND:
        return FIND[kind](audit, key)
    return audit.attested(key) if key in audit.matrix and key in audit.defs else None


def check(root, base, staged):
    """Each new record needs a commit that gives its revision and does not hold the record yet."""
    def at(revision):
        return records(lambda path: "\n".join(parallel.show(root, revision, path).splitlines()))

    missing = at("" if staged else "HEAD") - at(base) - at(parallel.git(root, "merge-base", base, "HEAD").strip())
    if not missing:
        return
    tips = [parallel.git(root, "rev-parse", "HEAD").strip()]
    if staged:  # A merge that is not committed yet brings in the other side's commits.
        merging = root / parallel.git(root, "rev-parse", "--git-path", "MERGE_HEAD").strip()
        tips += merging.read_text().split() if merging.exists() else []
    seen = list(dict.fromkeys(tips + parallel.git(root, "rev-list", "--parents", *tips, "--not", base).split()))
    # A reviewer reads a recent commit. Without a limit a long branch could outlast the hosted check.
    unread, partly = [f"{len(seen) - LIMIT} older ones"] if len(seen) > LIMIT else [], []
    for commit in seen[:LIMIT]:
        open_here = missing - at(commit)
        if not open_here:
            continue
        try:
            audit = approvals.load(root, commit, strict=False)
            missing -= {r for r in open_here if computed(audit, *r[:2]) == r[2]}
            # The revision of a rule set also covers checks that do not run when a file is missing or wrong. Another one then says nothing.
            if audit.errors and any(kind not in FIND for kind, _, _ in missing & open_here):
                partly.append(f"{commit[:9]} ({audit.errors[0]})")
        except Exception as error:
            unread.append(f"{commit[:9]} ({type(error).__name__})")
        if not missing:
            return
    # A challenge that every commit refutes is refused first. The doubt about the other records shows once it is gone.
    if partly and not unread and any(kind in FIND for kind, _, _ in missing):
        missing, partly = {r for r in missing if r[0] in FIND}, []
    unread += partly
    names = ", ".join(f"{kind} of {key} at {revision[:8]}" for kind, key, revision in sorted(missing))
    text = (f"No compared commit gives the revision of this new record: {names}. The text and its result may have arrived together. "
            "Take the record out, commit the text, have that commit read and record what the answer says. If it was read before, that was "
            "perhaps on another branch, or a squash, a rebase, a newer main or a change to scripts/ moved the revision. Then ask the "
            "reviewer to confirm the commit on this branch.")
    if unread:
        approvals.show_warnings([f"{text} Inconclusive, because these commits were not compared: {', '.join(unread[:5])}."], "Review record")
    else:
        raise ValueError(text)
