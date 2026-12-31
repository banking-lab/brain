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
CLOSED = ("## Already answered", "## Asked and waiting")
# These change with every delivery and say nothing about one choice.
MOVING = {"Decision-Log", "Harness-Findings", "Owner-Choices", "Owner-Questions", "START"}
KEY = r"OQ[0-9]{3,}"
Question = namedtuple("Question", "covers words choices")
Reading = namedtuple("Reading", "reader commit revision examined result risks")
NUMBER = r"[A-Z]?[0-9]+|[A-Z]"
TARGET = re.compile(r"(" + research.RULE + r")|choice (" + NUMBER + r")|\[\[([^\]|#]+)\]\]")


def tables(text):
    """Return the questions, their readings and what is wrong with the rows. No row may vanish without a message."""
    questions, readings, errors = {}, defaultdict(list), []
    for number, line in enumerate(text.splitlines(), 1):
        if "|" not in line or not set(line) - set("|-: \t"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells[0] == "Question":
            continue
        if not re.match(r"\| *" + KEY + r" *\|.*\| *$", line):
            errors.append(f"line {number}: a row starts with | and an ID such as OQ001, and it ends with |")
        elif len(cells) == 4:
            if cells[0] in questions:
                errors.append(f"line {number}: {cells[0]} stands twice under Questions")
            questions[cells[0]] = Question(*cells[1:])
        elif len(cells) == 7:
            readings[cells[0]].append(Reading(*cells[1:]))
        else:
            errors.append(f"line {number}: a question has 4 cells and a reading has 7. Write a link without |")
    return questions, readings, errors + [f"{key} has a reading and no question" for key in sorted(readings.keys() - questions.keys())]


def sections(text):
    """Yield each line of a note with the heading of its main section."""
    title = ""
    for line in text.splitlines():
        title = line.strip() if line.startswith("## ") else title
        yield title, line


def choice(text, number):
    """Return the row, or the line of a list, of a question that is still open."""
    found = [line for title, line in sections(text) if title not in CLOSED and line.startswith("|")
             and line.strip("| ").split("|")[0].strip() == number]
    found += [line for _, line in sections(text) if line.startswith(f"- {number}. ")]
    return found[0] if len(found) == 1 else None


def covered(question, audit, read):
    """Return the present text of each thing that the question is about, and what cannot be found."""
    def note(name):
        return audit.notes.get(name) or read(f"09-Research-Governance/{name}.md") or read(f"07-Decisions/{name}.md") or None

    parts, unknown = {}, []
    for name in filter(None, map(str.strip, question.covers.split(","))):
        match, text = TARGET.fullmatch(name), None
        if match and match[1]:
            text = audit.attested(name) if name in audit.matrix and name in audit.defs else None
        elif match and match[2]:
            row = choice(read(CHOICES), match[2])
            # The explanation and the risks of a choice usually stand in the note that its row names.
            text = row and [row, {n: note(n) for n in sorted(set(re.findall(r"\[\[([^\]|#]+)", row)) - MOVING)}]
        elif match:
            text = note(match[3])
        if text is None:
            unknown.append(name)
        else:
            parts[name] = text
    return parts, unknown


def revision(question, parts):
    """Cover what the owner decides about and the words that the owner reads."""
    return sha256(json.dumps([question, parts], sort_keys=True).encode()).hexdigest()


def unfinished(readings):
    """Say which readers have not passed, whatever text they read."""
    found = [] if readings else ["no reader is named"]
    names = [r.reader for r in readings]
    found += [f"{name} has more than one row. Keep the last result" for name in sorted({n for n in names if names.count(n) > 1})]
    for r in readings:
        if r.result == "pending":
            found.append(f"{r.reader} has not answered yet")
        elif r.result != "passed":
            found.append(f"{r.reader} did not pass it ({r.result or 'no result'})")
        elif blank(r.reader) or blank(r.examined) or not re.fullmatch("[0-9a-f]{7,40}", r.commit):
            found.append(f"{r.reader} needs a name, a commit and what was examined")
        elif blank(r.risks):
            found.append(f"{r.reader} names no risk. Ask, and write 'none found' if that is the answer")
    return found


def problems(key, text, audit, read):
    """Say why this question may not go to the owner yet."""
    questions, readings, found = tables(text)
    if key not in questions:
        return found + [f"{key} has no row under Questions"]
    question = questions[key]
    parts, unknown = covered(question, audit, read)
    found += [f"{name} is no rule, no open choice and no note that can be found" for name in unknown]
    found += [f"{name} is empty" for name, value in question._asdict().items() if blank(value)]
    found += unfinished(readings[key])
    now = revision(question, parts)
    found += [f"{r.reader} read another text. Ask whether the result holds for {now}" for r in readings[key]
              if r.result == "passed" and r.revision != now]
    return found


def risks(readings):
    return list(dict.fromkeys(r.risks for r in readings if r.risks.casefold().rstrip(".") != "none found"))


def report(key, root, audit):
    def read(path):
        return (root / path).read_text(encoding="utf-8") if (root / path).is_file() else ""

    text = read(NOTE)
    questions, readings, _ = tables(text)
    found = problems(key, text, audit, read)
    if key in questions:
        print("Text revision:", revision(questions[key], covered(questions[key], audit, read)[0]))
    if found:
        print("\n".join(["Do not ask the owner yet:", *("- " + f for f in found)]))
        return False
    question = questions[key]
    print("Ready. A script cannot see a reader who was left out, or a risk that nobody named.")
    print("Readers:", "; ".join(f"{r.reader} at {r.commit} ({r.examined})" for r in readings[key]))
    print("Send the owner everything between the two lines.\n\n----------")
    print(f"{question.words}\n\nThis is about: {question.covers}\n\n{question.choices}\n\nRisks that the readers named:")
    print("\n".join("- " + r for r in risks(readings[key]) or ["The readers found none."]) + "\n----------")
    return True


def waiting(text):
    """Return the first cells of the questions that were put to the owner."""
    found = (line.strip("| ").split("|")[0].strip() for title, line in sections(text) if title == CLOSED[1] and line.startswith("|"))
    return {cell for cell in found if cell != "No. or subject" and set(cell) - set("-: ")}


def check(root, base, staged):
    """Refuse a new answer, or a new row of an asked question, whose question was not finished in an earlier commit."""
    import approvals
    import parallel
    from careful import PICK

    now = "" if staged else "HEAD"
    fork = parallel.git(root, "merge-base", base, "HEAD").strip()
    if not parallel.show(root, base, NOTE):
        return  # The change that brings the note starts the rule.

    def at(name):
        log = parallel.show(root, name, approvals.LOG)
        return ({("approval", rule, rev) for kind, rule, rev in approvals.RECORDED.findall(log) if kind == "Owner approved"}
                | {("pick", key, rev) for key, _, rev in PICK.findall(log)}
                | {("asked question", cell, "") for cell in waiting(parallel.show(root, name, CHOICES))})

    def ended(name, rev):
        return [line for line in parallel.show(root, name, approvals.LOG).splitlines() if rev and line.startswith("- Withdrawn") and rev in line]

    missing = at(now) - at(base) - at(fork)
    if not missing:
        return
    careful = parallel.show(root, now, "09-Research-Governance/Careful-Results.md")
    results = {cells[0]: " ".join(cells[4].split()) for _, cells in research.rows(careful) if len(cells) == 8}
    asked, present, _ = tables(parallel.show(root, now, NOTE))
    # A result of a reader is recorded in a commit that changes the note, on this branch or earlier on main.
    commits = parallel.git(root, "rev-list", "-30", "HEAD", "--not", base, "--", NOTE).split() + parallel.git(
        root, "rev-list", "-10", "--first-parent", base, "--", NOTE).split()
    audits, unread = {}, []

    def ready(key, commit):
        """The question was finished there, and since then no reader took a result back or named another risk."""
        text = parallel.show(root, commit, NOTE)
        questions, readings, _ = tables(text)
        if (key not in questions or questions[key] != asked.get(key) or unfinished(readings[key]) or unfinished(present[key])
                or set(risks(present[key])) - set(risks(readings[key]))):
            return False
        try:
            if commit not in audits:
                audits[commit] = approvals.load(root, commit, strict=False)
            return not problems(key, text, audits[commit], lambda path: parallel.show(root, commit, path))
        except Exception as error:
            unread.append(f"{commit[:9]} ({type(error).__name__})")
            return False

    def supported(record):
        kind, name, rev = record
        if kind == "asked question":
            keys = re.findall(KEY, name)
            numbers = set(re.findall(r"\b(?:" + NUMBER + r")\b", re.sub(KEY, "", name)))
            named = {n for key in keys if key in asked for n in re.findall(r"choice (" + NUMBER + r")\b", asked[key].covers)}
            return bool(keys) and numbers <= named and all(any(ready(key, c) for c in commits) for key in keys)
        for commit in commits:
            # An answer that ended needs a question of its own.
            if record in at(commit) or len(ended(commit, rev)) < len(ended(now, rev)):
                continue
            for key, question in asked.items():
                covers = [part.strip() for part in question.covers.split(",")]
                if kind == "pick":
                    choices = parallel.show(root, commit, CHOICES)
                    rows = " ".join(choice(choices, c[7:]) or "" for c in covers if c.startswith("choice "))
                    if name in results and f"“{results[name]}”" in " ".join(rows.split()) and ready(key, commit):
                        return True
                elif name in covers and ready(key, commit) and audits[commit].attested(name) == rev:
                    return True
        return False

    missing = {record for record in missing if not supported(record)}
    if missing:
        names = ", ".join(f"{kind} of {name} at {rev[:8]}" if rev else f"{kind} “{name}”" for kind, name, rev in sorted(missing))
        raise ValueError(f"No earlier commit holds a finished question for the owner behind this new record: {names}. Owner-Questions needs "
                         "the question and a pass of every reader for that exact text, committed before the answer. Since then no reader may "
                         "have objected or named another risk. Follow 'Ask the owner' in Definition-Of-Ready. If the owner answered "
                         "already, let the readers finish, tell the owner what is new and ask again."
                         + (f" Not compared: {', '.join(unread[:5])}." if unread else ""))
