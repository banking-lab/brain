"""Print a question for the owner only when every named reader has passed its exact text, with the risks they found.

The delivery check refuses an answer whose question was not ready like that before. Reads files and Git and changes nothing."""
from collections import defaultdict, namedtuple
from functools import cache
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
LIMIT = 200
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


def split(covers):
    return [part.strip() for part in covers.split(",") if part.strip()]


def covered(question, audit, read):
    """Return the present text of each thing that the question is about, and what cannot be found."""
    def note(name):
        return audit.notes.get(name) or read(f"09-Research-Governance/{name}.md") or read(f"07-Decisions/{name}.md") or None

    parts, unknown = {}, []
    for name in split(question.covers):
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


def subjects(cell):
    """Return the rules and choices that the first cell of an asked question names. "3 rules" and "A limit" name none."""
    rule = r"\b" + research.RULE + r"\b"
    words = re.split(r"[,;:/()–-]|\b(?:and|or|to)\b", re.sub(rule + "|" + KEY + r"|[*_`]", "", cell))
    words = [re.sub(r"^(?:choices?|questions?|no\.?|nos\.?) ", "", w.strip(), flags=re.I) for w in words]
    return set(re.findall(rule, cell)) | {"choice " + w for w in words if re.fullmatch(NUMBER, w)}


def check(root, base, staged):
    """Refuse a new answer, or a new row of an asked question, whose question was not finished in an earlier commit."""
    import approvals
    import parallel
    from careful import PICK

    @cache
    def show(name, path):
        return parallel.show(root, name, path)

    now = "" if staged else "HEAD"
    fork = parallel.git(root, "merge-base", base, "HEAD").strip()
    if not show(base, NOTE):
        return  # The change that brings the note starts the rule.

    @cache
    def at(name):
        log = show(name, approvals.LOG)
        return ({("approval", rule, rev) for kind, rule, rev in approvals.RECORDED.findall(log) if kind == "Owner approved"}
                | {("pick", key, rev) for key, _, rev in PICK.findall(log)}
                | {("asked question", cell, "") for cell in waiting(show(name, CHOICES))})

    @cache
    def ended(name, rev):
        return [line for line in show(name, approvals.LOG).splitlines() if rev and line.startswith("- Withdrawn") and rev in line]

    missing = at(now) - at(base) - at(fork)
    if not missing:
        return
    careful = show(now, "09-Research-Governance/Careful-Results.md")
    results = {cells[0]: " ".join(cells[4].split()) for _, cells in research.rows(careful) if len(cells) == 8}
    asked, present, errors = tables(show(now, NOTE))
    if errors:
        # A damaged row can hide a reader who objected.
        raise ValueError(f"{NOTE} has damaged rows, so no new answer can be checked: {'; '.join(errors)}")
    audits, unread, reasons, states = {}, [], [], defaultdict(list)
    # The rows can be older than the text that they name, so every commit of this branch counts. On main the note tells which ones do.
    commits = parallel.git(root, "rev-list", "HEAD", "--not", base).split()[:LIMIT] + [base, fork] + parallel.git(
        root, "rev-list", "--first-parent", base, "--", NOTE).split()[:LIMIT]
    for commit in dict.fromkeys(commits):
        text = show(commit, NOTE)
        questions, readings, damaged = tables(text)
        for key, question in questions.items() if not damaged else ():
            if question == asked.get(key) and not unfinished(readings[key]):
                states[key, tuple(readings[key])].append((commit, text))

    def ready(key, record):
        """Yield the commits before this record in which the question was finished.

        Since then no reader took a result back or named another risk."""
        for (name, readings), found in states.items():
            if name != key or unfinished(present[key]) or set(risks(present[key])) - set(risks(readings)):
                continue
            # An answer that ended needs a question of its own, so rows from before its end do not count.
            if any(len(ended(c, record[2])) < len(ended(now, record[2])) for c, _ in found):
                continue
            found = [(c, text) for c, text in found if record not in at(c)]
            # The oldest and the newest commit nearly always decide. A few others are tried, because each takes about a second.
            for commit, text in (found[-1:] + found[:-1])[:12]:
                if holds(key, commit, text):
                    yield commit

    def holds(key, commit, text):
        try:
            if commit not in audits:
                audits[commit] = approvals.load(root, commit, strict=False)
            return not problems(key, text, audits[commit], lambda path: show(commit, path))
        except Exception as error:
            unread.append(f"{commit[:9]} ({type(error).__name__})")
            return False

    def supported(record):
        kind, name, rev = record
        if kind == "asked question":
            keys = re.findall(KEY, name)
            other = subjects(name) - {part for key in keys if key in asked for part in split(asked[key].covers)}
            if not keys or other:
                reasons.append(f"“{name}” names {'no question ID' if not keys else ', '.join(sorted(other)) + ', which its question does not cover'}")
                return False
            return all(any(ready(key, record)) for key in keys)
        for key, question in asked.items():
            covers = split(question.covers)
            if kind == "approval" and name not in covers or kind == "pick" and name not in results:
                continue
            for commit in ready(key, record):
                if kind == "approval":
                    if audits[commit].attested(name) == rev:
                        return True
                    continue
                choices = show(commit, CHOICES)
                rows = " ".join(choice(choices, c[7:]) or "" for c in covers if c.startswith("choice "))
                if f"“{results[name]}”" in " ".join(rows.split()):
                    return True
        return False

    missing = {record for record in missing if not supported(record)}
    if missing:
        names = ", ".join(f"{kind} of {name} at {rev[:8]}" if rev else f"{kind} “{name}”" for kind, name, rev in sorted(missing))
        raise ValueError(f"No earlier commit holds a finished question for the owner behind this new record: {names}. Owner-Questions needs "
                         "the question and a pass of every reader for that exact text, committed before the answer. Since then no reader may "
                         "have objected or named another risk. " + "".join(r + ". " for r in reasons) + "Follow 'Ask the owner' in Definition-Of-Ready. If the owner answered "
                         "already, let the readers finish, tell the owner what is new and ask again."
                         + (f" Not compared: {', '.join(unread[:5])}." if unread else ""))
