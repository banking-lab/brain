"""Find notes that cite an article of a registered source without naming the newer text that changes it.

It reads article numbers only. It cannot tell whether the change matters, and a citation without a source ID is invisible."""
from collections import defaultdict
import re

import research

NOTE = "09-Research-Governance/Source-Changes.md"
NUMBER = r"(?:[A-Z]+\.)?\d+(?:[/:-]\d+)*(?:[a-z]\b)?(?: (?:bis|ter|quater)\b)?"
LIST = rf"{NUMBER}(?:(?:, and |, | and | or | to |–){NUMBER})*"
LINK = re.compile(r"\[\[([^\]|#]+)")


def articles(text):
    """Expand a list such as 1 to 3, 11 bis and VII.57. A range between whole numbers holds every number between them."""
    found = set()
    for first, last in re.findall(rf"({NUMBER})(?:(?: to |–)({NUMBER}))?", text):
        found |= {first, last} - {""}
        ends = [re.match(r"\d+", part) for part in (first, last)]
        if all(ends):
            found |= {str(n) for n in range(int(ends[0][0]), int(ends[1][0]) + 1)}
    return found


def cited(line, source, part):
    """Return the articles that a line cites of one source, up to the next source ID or the next text in the same collection."""
    found = set()
    for piece in re.split(r"(?=\bS\d{3,}\b)", line):
        if not re.match(rf"{source}\b", piece):
            continue
        if part != "-":
            if part not in piece:
                continue
            piece = re.split(r"\b(?:law|directive|circular|decree)\b", piece.split(part, 1)[1], maxsplit=1, flags=re.I)[0]
        for group in re.findall(rf"\bArt(?:icles?|s?\.?)\s+({LIST})", piece):
            found |= articles(group)
    return found


def table(text, sources):
    """Return the changes by new source, and what is wrong with the table."""
    changes, problems = defaultdict(list), []
    for number, cells in research.rows(text):
        if cells[0] == "Newer text" or re.fullmatch("-+", cells[0]):
            continue
        if len(cells) != 5 or not all(cells) or cells[0] not in sources or cells[1] != "-" and cells[1] not in sources:
            problems.append(f"Source-Changes:{number} needs two registered sources or a dash, and five filled cells")
        elif cells[1] == "-":
            changes[cells[0]] += []
        elif not re.fullmatch(LIST, cells[3]):
            problems.append(f"Source-Changes:{number} needs a plain list of articles, as in 1 to 3, 7 bis and 9")
        else:
            changes[cells[0]].append((cells[1], cells[2], articles(cells[3]), set(LINK.findall(cells[4]))))
    return changes, problems


def open_citations(root, audit):
    """Return each place that cites a changed article in a note that names neither the newer text nor a note that compares both."""
    path = root / NOTE
    changes, problems = table(path.read_text(encoding="utf-8") if path.is_file() else "", audit.sources)
    found = {}
    for path in sorted(root.glob("0[1-8]*/**/*.md")):
        text = path.read_text(encoding="utf-8")
        links = set(LINK.findall(text)) | {path.stem}
        for newer, rows in changes.items():
            if re.search(rf"\b{newer}\b", text):
                continue
            for older, part, which, compared in rows:
                if older not in text or links & compared:
                    continue
                for number, line in enumerate(text.splitlines(), 1):
                    hit = cited(line, older, part) & which
                    if hit:
                        name = " ".join(sorted(hit, key=lambda part: (int(re.search(r"\d+", part)[0]), part)))
                        found.setdefault((path.stem, older, newer, name), f"{path.relative_to(root)}:{number}")
    unsorted = sorted(key for key, form in audit.forms.items() if "amending" in form and key not in changes)
    return found, unsorted, problems


def describe(found):
    return [f"{place} cites {older} {'Article' if ' ' not in hit else 'Articles'} {hit}, which {newer} changes"
            for (_, older, newer, hit), place in sorted(found.items(), key=lambda item: item[1])]
