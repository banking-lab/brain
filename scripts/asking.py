"""Print a question for the owner only when every named reader has passed its exact text, with the risks they found.

The delivery check refuses an answer whose question was not ready like that before. Reads files and Git and changes nothing."""
from collections import defaultdict, namedtuple
from hashlib import sha256
import json
import re

if __package__:
    from . import research
    from .decision_research import blank
else:
    import research
    from decision_research import blank

NOTE = "09-Research-Governance/Owner-Questions.md"
CHOICES = "07-Decisions/Owner-Choices.md"
WAITING = "## Asked and waiting"
KEY = r"OQ[0-9]{3,}"
Question = namedtuple("Question", "covers words choices")
Reading = namedtuple("Reading", "reader commit revision examined result risks")
TARGET = re.compile(r"(" + research.RULE + r")|choice ([A-Z]?[0-9]+|[A-Z])|\[\[([^\]|#]+)\]\]")


def tables(text):
    """Return the questions, their readings and what is wrong with the rows."""
    questions, readings, errors = {}, defaultdict(list), []
    for number, cells in research.rows(text):
        if not re.fullmatch(KEY, cells[0]):
            if cells[0].upper().startswith("OQ"):
                errors.append(f"line {number}: write the ID as OQ001")
            continue
        if len(cells) == 4:
            if cells[0] in questions:
                errors.append(f"{cells[0]} stands twice")
            questions[cells[0]] = Question(*cells[1:])
        elif len(cells) == 7:
            readings[cells[0]].append(Reading(*cells[1:]))
        else:
            errors.append(f"line {number}: a question has 4 cells and a reading has 7")
    return questions, readings, errors + [f"{key} has a reading and no question" for key in sorted(readings.keys() - questions.keys())]


def choice(text, number):
    """Return the open row of a question on the owner's list."""
    found = [cells for _, cells in research.rows(text) if cells[0] == number]
    return found[0] if len(found) == 1 else None


def covered(question, audit, choices):
    """Return the present text of each thing that the question is about, and what cannot be found."""
    parts, unknown = {}, []
    names = [part.strip() for part in question.covers.split(",") if part.strip()]
    for name in names:
        match = TARGET.fullmatch(name)
        text = None
        if match and match[1]:
            text = audit.attested(name) if name in audit.matrix and name in audit.defs else None
        elif match and match[2]:
            row = choice(choices, match[2])
            # The explanation and the risks of a choice usually stand in the note that its row names.
            text = row and [row, {n: audit.notes[n] for n in sorted(set(re.findall(r"\[\[([^\]|#]+)", " ".join(row)))) if n in audit.notes}]
        elif match:
            text = audit.notes.get(match[3])
        if text is None:
            unknown.append(name)
        else:
            parts[name] = text
    return parts, unknown


def revision(parts):
    return sha256(json.dumps(parts, sort_keys=True).encode()).hexdigest()


def problems(key, text, audit, choices):
    """Say why this question may not go to the owner yet."""
    questions, readings, errors = tables(text)
    if key not in questions:
        return [f"{key} has no row under Questions"]
    question = questions[key]
    found = [e for e in errors if key in e or e.startswith("line")]
    parts, unknown = covered(question, audit, choices)
    found += [f"{name} is no rule, no open choice and no note that can be found" for name in unknown]
    if not parts and not unknown:
        found.append("nothing is named under Covers")
    found += [f"{name} is empty" for name, value in question._asdict().items() if blank(value)]
    now = revision(parts)
    if not readings[key]:
        found.append("no reader is named")
    for name in sorted({r.reader for r in readings[key] if [x.reader for x in readings[key]].count(r.reader) > 1}):
        found.append(f"{name} has more than one row. Keep the last result")
    for r in readings[key]:
        if r.result == "pending":
            found.append(f"{r.reader} has not answered yet")
        elif r.result != "passed":
            found.append(f"{r.reader} did not pass it ({r.result or 'no result'})")
        elif r.revision != now:
            found.append(f"{r.reader} read another text. Ask whether the result holds for {now}")
        elif not re.fullmatch("[0-9a-f]{7,40}", r.commit) or blank(r.examined):
            found.append(f"{r.reader} needs a commit and what was examined")
        elif blank(r.risks):
            found.append(f"{r.reader} names no risk. Ask, and write 'none found' if that is the answer")
    return found


def report(key, root, audit):
    text, choices = ((root / path).read_text(encoding="utf-8") for path in (NOTE, CHOICES))
    questions, readings, _ = tables(text)
    if key in questions:
        print("Text revision:", revision(covered(questions[key], audit, choices)[0]))
    found = problems(key, text, audit, choices)
    if found:
        print("\n".join(["Do not ask the owner yet:", *("- " + f for f in found)]))
        return False
    print(f"Ready to ask. Use these words and name every risk.\n\n{questions[key].words}\n\n{questions[key].choices}\n")
    risks = list(dict.fromkeys(r.risks for r in readings[key] if r.risks.casefold().rstrip(".") != "none found"))
    print("Risks that the readers named:", *("- " + r for r in risks or ["none found by any reader"]), sep="\n")
    print("\nReaders:", *(f"- {r.reader} at {r.commit}: {r.examined}" for r in readings[key]), sep="\n")
    print("\nA script cannot see a reader who was left out of the table, or a risk that nobody named.")
    return True


def waiting(text):
    """Return the rows of questions that were put to the owner."""
    section = text.partition(WAITING + "\n")[2].partition("\n## ")[0]
    return {tuple(cells) for _, cells in research.rows(section) if cells[0] and cells[0] != "No. or subject" and set(cells[0]) - set("-: ")}


def check(root, base, staged):
    """Refuse a new answer, or a new row of an asked question, without a commit in which its question was ready."""
    import approvals
    import parallel
    from careful import PICK

    def at(name):
        log, choices = (parallel.show(root, name, path) for path in (approvals.LOG, CHOICES))
        return ({("approval", rule, rev) for kind, rule, rev in approvals.RECORDED.findall(log) if kind == "Owner approved"}
                | {("pick", key, rev) for key, _, rev in PICK.findall(log)} | {("asked question", row, "") for row in waiting(choices)})

    fork = parallel.git(root, "merge-base", base, "HEAD").strip()
    missing = at("" if staged else "HEAD") - at(base) - at(fork)
    if not missing or not parallel.show(root, base, NOTE):
        return  # The change that brings the note starts the rule.
    careful = parallel.show(root, "" if staged else "HEAD", "09-Research-Governance/Careful-Results.md")
    results = {cells[0]: " ".join(cells[4].split()) for _, cells in research.rows(careful) if len(cells) == 8}
    unread = []
    for commit in [*parallel.git(root, "rev-list", "HEAD", "--not", base).split()[:50], base]:
        text = parallel.show(root, commit, NOTE)
        questions = tables(text)[0]
        if not questions:
            continue
        choices, audit = parallel.show(root, commit, CHOICES), None
        for record in sorted(missing - at(commit)):
            kind, name, rev = record
            if kind == "approval":
                keys = [k for k, q in questions.items() if name in map(str.strip, q.covers.split(","))]
            elif kind == "pick":
                quoted = "“" + results.get(name, "") + "”"
                rows = {k: " ".join(" ".join(choice(choices, n) or []) for n in re.findall(r"choice (\w+)", q.covers)) for k, q in questions.items()}
                keys = [k for k, row in rows.items() if name in results and quoted in " ".join(row.split())]
            else:
                keys = [k for k in re.findall(r"\b" + KEY + r"\b", " ".join(name)) if k in questions]
            if not keys:
                continue
            try:
                audit = audit or approvals.load(root, commit, strict=False)
                if any(not problems(k, text, audit, choices) for k in keys) and (kind != "approval" or audit.attested(name) == rev):
                    missing.discard(record)
            except Exception as error:
                unread.append(f"{commit[:9]} ({type(error).__name__})")
    if missing:
        names = ", ".join(f"{kind} of {name} at {rev[:8]}" if rev else f"{kind} “{name[0]}”" for kind, name, rev in sorted(missing))
        raise ValueError(f"No commit holds a finished question for the owner behind this new record: {names}. Before the owner is asked, "
                         "Owner-Questions needs the question and the result of every reader for that exact text, see 'Ask the owner' in "
                         "Definition-Of-Ready. If the owner answered already, let the readers finish, tell the owner each risk that was "
                         "not named and ask again." + (f" Not compared: {', '.join(unread[:5])}." if unread else ""))
