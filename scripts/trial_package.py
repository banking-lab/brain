#!/usr/bin/env python3
"""Copy only what Trial-Package names into a folder outside this vault, with a list of the files and their check values.

Reads the vault and writes only to the new folder. It refuses a part that it cannot find or a row that it cannot read, so that
nothing is left out in silence. It does not check whether a rule is approved. Whoever changes the table of parts does."""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

NOTE = "Trial-Package"
RULE = r"\| *([A-Z]+[0-9]*-?[0-9]+) *\|"
HEAD = "Copied from {} for the small trial. Only what stands here counts for the builder. A link in double brackets to a text that is not in this package is a pointer and no task.\n"


def tables(lines):
    """Yield the header, the line of dashes and one row, for each row of each table."""
    for index, line in enumerate(lines):
        if re.fullmatch(r"\|[\s:|-]+\|\s*", line) and index and lines[index - 1].startswith("|"):
            for row in lines[index + 1:]:
                if not row.startswith("|"):
                    break
                yield lines[index - 1], line, row


def grouped(rows):
    """Put rows of one table under one header."""
    out, last = [], None
    for header, dashes, row in rows:
        out += ([""] if out and header != last else []) + ([header, dashes] if header != last else []) + [row]
        last = header
    return "\n".join(out)


def headings(lines):
    """Yield the place, level and title of each heading, but of no line inside a block of code."""
    code = False
    for index, line in enumerate(lines):
        if line.lstrip().startswith(("```", "~~~")):
            code = not code
        elif not code and (m := re.fullmatch(r"(#+) (.+?)\s*", line)):
            yield index, len(m[1]), m[2]


def section(lines, title):
    """Return a section with its sub-sections."""
    found = [(i, level) for i, level, name in headings(lines) if name == title]
    if len(found) != 1:
        raise ValueError(f"{len(found)} sections are called {title}")
    start, level = found[0]
    ends = [i for i, other, _ in headings(lines) if i > start and other <= level]
    return "\n".join(lines[start:ends[0] if ends else len(lines)]).strip()


def passage(lines, title):
    """Return a paragraph that begins with this title in bold, with its list, up to the next one, a table or a heading."""
    starts = [i for i, line in enumerate(lines) if line.startswith("**")]
    found = [i for i in starts if lines[i].startswith(f"**{title}**")]
    if len(found) != 1:
        raise ValueError(f"{len(found)} paragraphs begin with {title}")
    others = [i for i, line in enumerate(lines) if line.startswith("|")] + [i for i, _, _ in headings(lines)]
    ends = [i for i in starts + others if i > found[0]]
    return "\n".join(lines[found[0]:min(ends, default=len(lines))]).strip()


def take(text, wish):
    """Return one named part of a note."""
    lines, (kind, _, value) = text.splitlines(), wish.partition(": ")
    if kind == "section":
        return section(lines, value)
    if kind == "passage":
        return passage(lines, value)
    names = [n.strip() for n in value.split(",")]
    if kind == "rules":
        found = [r for r in tables(lines) if (m := re.match(RULE, r[2])) and m[1] in names]
        missing = set(names) - {re.match(RULE, r[2])[1] for r in found}
    elif kind == "cases":
        rows = [r for r in tables(lines) if "Inconclusive" in r[0]]
        found = [r for number, r in enumerate(rows, 1) if str(number) in names]
        missing = set(names) - {str(n) for n in range(1, len(rows) + 1)}
    else:
        raise ValueError(f"{wish} is no section, passage, rules or cases")
    if missing or len(found) != len(set(names)):
        raise ValueError(f"{wish}: {len(found)} found, missing {', '.join(sorted(missing)) or 'none'}")
    return grouped(found)


def wanted(order):
    """Return each row of the table of parts. Refuse any other line after its header."""
    lines = order.splitlines()
    heads = [i for i, line in enumerate(lines) if line.replace(" ", "") == "|Note|Part|"]
    if len(heads) != 1:
        raise ValueError(f"{NOTE} has {len(heads)} tables of parts")
    rows = []
    for line in lines[heads[0] + 2:]:
        if line.strip():
            if not (m := re.fullmatch(r"\| \[\[([^\]|#]+)\]\] \| ([a-z]+: [^|]+?) \|", line)):
                raise ValueError(f"This line under the table of parts cannot be read: {line}")
            rows.append((m[1], m[2]))
    if not rows or len(rows) != len(set(rows)):
        raise ValueError(f"{NOTE} names no part, or one twice")
    return rows


def build(root):
    """Return each file of the package with its text."""
    notes = {p.stem: p for p in root.rglob("*.md") if ".git" not in p.parts}
    order = notes[NOTE].read_text(encoding="utf-8")
    files = {}
    for name, wish in wanted(order):
        if name not in notes:
            raise ValueError(f"No note is called {name}")
        try:
            files.setdefault(name + ".md", []).append(take(notes[name].read_text(encoding="utf-8"), wish))
        except ValueError as error:
            raise ValueError(f"{name}, {error}") from None
    result = {n: f"# {n[:-3].replace('-', ' ')}\n\n{HEAD.format(n)}\n" + "\n\n".join(parts) + "\n" for n, parts in files.items()}
    return {f"{NOTE}.md": order, **result}


def listing(files):
    lines = [f"{sha256(text.encode()).hexdigest()}  {name}" for name, text in sorted(files.items())]
    return "\n".join(lines) + "\n"


def main(arguments):
    root = Path(__file__).resolve().parent.parent
    files = build(root)
    listed = listing(files)
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True).stdout.strip() or "unknown"
    dirty = subprocess.run(["git", "status", "--porcelain"], cwd=root, capture_output=True, text=True).stdout.strip()
    if arguments:
        target = Path(arguments[0]).resolve()
        if target == root or root in target.parents:
            raise ValueError("Choose a folder outside this vault")
        if target.exists():
            raise ValueError(f"{target} exists. Choose a new folder")
        if dirty or commit == "unknown":
            raise ValueError("Commit every change first, so that the package belongs to one commit")
        target.mkdir(parents=True)
        for name, text in {**files, "LIST.txt": listed, "COMMIT.txt": commit + "\n"}.items():
            (target / name).write_text(text, encoding="utf-8")
    print(listed, end="")
    print(f"{len(files)} files from commit {commit}{' with changes that are not committed' if dirty else ''}")
    print(f"Check value of the list: {sha256(listed.encode()).hexdigest()}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, KeyError, OSError) as error:
        sys.exit(f"No package was made. {error}")
