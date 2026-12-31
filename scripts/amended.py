"""Find notes that cite an article of a registered source without naming the newer text that changes it.

It reads article numbers only. It cannot tell whether the change matters, and a citation without a source ID is invisible."""
from collections import defaultdict
import re

import research

NOTE = "09-Research-Governance/Source-Changes.md"
MARKS = ("", "bis", "ter", "quater", "quinquies")
NUMBER = r"(?:[A-Z]+\.)?\d+(?:[/:-]\d+)*(?:[a-z]\b)?(?: (?:bis|ter|quater|quinquies)\b)?"
# A paragraph in brackets or after a section sign belongs to its article and ends no list.
ITEM = rf"{NUMBER}(?:\(\w+\))*(?: ?§+ ?\d+)?"
LIST = rf"{ITEM}(?:(?:, and |, | and | or | to |–){ITEM})*"
LINK = re.compile(r"\[\[([^\]|#]+)")


def order(number):
    """Place an article among the others, so that 7 bis lies between 1 and 11 and VII.58 between VII.57 and VII.59/2."""
    book, first, rest, letter, mark = re.fullmatch(r"([A-Z]+\.)?(\d+)((?:[/:-]\d+)*)([a-z])?(?: (\w+))?", number).groups()
    return book or "", int(first), tuple(map(int, re.findall(r"\d+", rest))), letter or "", MARKS.index(mark or "")


def articles(text):
    """Return each article or range of a list by its own words, with its first and last place."""
    found = {}
    for first, last in re.findall(rf"({NUMBER})(?:\(\w+\))*(?: ?§+ ?\d+)?(?:(?: to |–)({NUMBER}))?", text):
        found[f"{first} to {last}" if last else first] = order(first), order(last or first)
    return found


def cited(line, source, forms):
    """Return the articles that a line cites of one source, up to the next source ID or the next text in the same collection."""
    found = {}
    for piece in re.split(r"(?=\bS\d{3,}\b)", line):
        if not re.match(rf"{source}\b", piece):
            continue
        starts = [m.start() for form in forms for m in re.finditer(re.escape(form), piece, re.I)] if forms else [0]
        for start in starts:
            text = piece[start:]
            if forms:
                text = re.split(r"(?!^)\b(?:law|directive|circular|decree)\b", text, maxsplit=1, flags=re.I)[0]
            # An article with the number of its book, such as VII.59, needs no word before it.
            for group in re.findall(rf"\b(?:[Aa]rt(?:icles?|s?\.?)\s+|(?=[A-Z]+\.\d))({LIST})", text):
                found.update(articles(group))
    return found


def table(text, sources):
    """Return the changes by newer source, the places that somebody settled, and what is wrong with the two tables."""
    changes, settled, problems = defaultdict(list), set(), []
    for number, cells in research.rows(text):
        if cells[0] in {"Newer text", "Note"} or re.fullmatch("-+", cells[0]):
            continue
        if len(cells) == 3:
            if LINK.fullmatch(cells[0].rstrip("]")) and cells[1] in sources and len(cells[2].split()) > 2:
                settled.add((LINK.match(cells[0])[1], cells[1]))
            else:
                problems.append(f"Source-Changes:{number} needs a linked note, a registered source and a reason")
        elif len(cells) != 5 or not all(cells) or cells[0] not in sources or cells[1] != "-" and cells[1] not in sources:
            problems.append(f"Source-Changes:{number} needs two registered sources or a dash, and five filled cells")
        elif cells[1] == "-":
            changes[cells[0]] += []
        elif not re.fullmatch(LIST, cells[3]):
            problems.append(f"Source-Changes:{number} needs a plain list of articles, as in 1 to 3, 7 bis and 9")
        else:
            forms = [] if cells[2] == "-" else cells[2].split(" or ")
            changes[cells[0]].append((cells[1], forms, articles(cells[3]), set(LINK.findall(cells[4]))))
    return changes, settled, problems


class Citations:
    """Every place that cites a changed article in a note that names neither the newer text nor a note that compares both.

    The places that such a name or a settled row keeps quiet stand apart, unless their own line names the newer text."""

    def __init__(self, root, audit):
        path = root / NOTE
        changes, settled, self.problems = table(path.read_text(encoding="utf-8") if path.is_file() else "", audit.sources)
        self.rows = [(newer, *row[:3]) for newer, rows in changes.items() for row in rows]
        self.pairs = {row[:2] for row in self.rows}
        notes = {path.stem for path in root.glob("0[1-8]*/**/*.md")}
        self.problems += [f"Source-Changes settles a place in {note}, which is no note" for note, _ in sorted(settled) if note not in notes]
        self.unsorted = sorted(key for key, form in audit.forms.items() if "amending" in form and key not in changes)
        self.found, self.quiet = defaultdict(list), defaultdict(list)
        for path in sorted(root.glob("0[1-8]*/**/*.md")):
            text = path.read_text(encoding="utf-8")
            links = set(LINK.findall(text)) | {path.stem}
            for newer, rows in changes.items():
                known = (path.stem, newer) in settled or re.search(rf"\b{newer}\b", text)
                for older, forms, which, compared in rows:
                    if older not in text:
                        continue
                    places = self.quiet if known or links & compared else self.found
                    for number, line in enumerate(text.splitlines(), 1):
                        if older not in line or re.search(rf"\b{newer}\b", line):
                            continue
                        for name, (first, last) in cited(line, older, forms).items():
                            if any(first <= end and start <= last for start, end in which.values()):
                                places[path.stem, older, newer, name].append(f"{path.relative_to(root)}:{number}")


def cut(old, now):
    """Name the articles that a row listed before and no row for the same two texts and the same part lists now."""
    lost = []
    for newer, older, forms, which in old.rows:
        left = [span for a, b, f, others in now.rows if (a, b) == (newer, older) and (not f or forms and set(forms) <= set(f)) for span in others.values()]
        names = [name for name, (first, last) in which.items() if not any(start <= first and last <= end for start, end in left)]
        if names and (newer, older) in now.pairs:
            lost.append(f"{newer} changes {older} {'Articles' if len(names) > 1 or ' to ' in names[0] else 'Article'} {', '.join(names)}")
    return lost


def describe(found):
    """Give one sentence for each line of a note."""
    lines = defaultdict(list)
    for (_, older, newer, name), places in found.items():
        for place in places:
            lines[place, older, newer].append(name)
    return [f"{place} cites {older} Article{'s' if len(names) > 1 or ' to ' in names[0] else ''} {', '.join(names)}, which {newer} changes"
            for (place, older, newer), names in sorted(lines.items(), key=lambda item: (item[0][0].rsplit(":", 1)[0], int(item[0][0].rsplit(":", 1)[1]), item[0]))]
