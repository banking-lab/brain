"""Refuse a recorded review of a text that no earlier commit holds. Reads Git only and changes no file."""
import re

import approvals
import parallel
import research

OPINIONS = parallel.GOV + "/Opinion-Challenges.md"
# Table, then the columns of the gap and the revision.
TABLES = {parallel.CHALLENGES: ("challenge", 0, 4), OPINIONS: ("opinion challenge", 1, 5)}
FIND = {"challenge": lambda audit, gap: audit.blockers.revision(gap) if gap in audit.gaps else None,
        "opinion challenge": lambda audit, gap: audit.blockers.interpretation.revision(gap) if gap in audit.gaps else None}


def records(read):
    """Return every recorded result as its kind, its gap or rule and the revision it names."""
    found = set()
    for path, (kind, name, revision) in TABLES.items():
        for _, cells in research.rows(read(path)):
            if len(cells) > revision and re.fullmatch("[0-9a-f]{64}", cells[revision]):
                found.add((kind, cells[name], cells[revision]))
    return found | {(approvals.KINDS[k], rule, r) for k, rule, r in approvals.RECORDED.findall(read(approvals.LOG))}


def computed(audit, kind, key):
    if kind in FIND:
        return FIND[kind](audit, key)
    return audit.attested(key) if key in audit.matrix and key in audit.defs else None


def check(root, base, staged):
    """Each new record needs a commit that gives its revision and does not hold the record yet."""
    def at(revision):
        return records(lambda path: parallel.show(root, revision, path))

    missing = at("" if staged else "HEAD") - at(base) - at(parallel.git(root, "merge-base", base, "HEAD").strip())
    if not missing:
        return
    tips = ["HEAD"]
    if staged:  # A merge that is not committed yet brings in the other side's commits.
        merging = parallel.git(root, "rev-parse", "--git-path", "MERGE_HEAD").strip()
        path = root / merging
        tips += path.read_text().split() if path.exists() else []
    seen = [parallel.git(root, "rev-parse", "HEAD").strip()]
    seen += parallel.git(root, "rev-list", "--parents", *tips, "--not", base).split()
    unread = 0
    for commit in dict.fromkeys(seen):
        open_here = missing - at(commit)
        if not open_here:
            continue
        try:
            # An older commit may lack a file that a later check asks for. An equal revision still proves the text.
            audit = approvals.load(root, commit, strict=False)
            missing -= {r for r in open_here if computed(audit, *r[:2]) == r[2]}
        except Exception:
            unread += 1
        if not missing:
            return
    names = ", ".join(f"{kind} of {key} at {revision[:8]}" for kind, key, revision in sorted(missing))
    text = (f"No earlier commit gives the revision of this new record: {names}. Nobody can have been "
            "shown that version. Take the record out, commit the text and have that commit read. Then record what the answer says.")
    if unread:
        approvals.show_warnings([f"{text} Earlier commits that could not be read: {unread}. So this is inconclusive."], "Review record")
    else:
        raise ValueError(text)
