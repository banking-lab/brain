"""Print how many rules of the first release are approved."""
import argparse
from datetime import date
import re
import subprocess
import sys

try:
    from . import research
except ImportError:
    import research

NOTE = "08-Roadmap/First-Release.md"
LOG = "07-Decisions/Decision-Log.md"
HEADER = "| Part | In full | Recognised |"


def named(text, known):
    """Rule IDs that exist and stand in the text. T2 or ISO-20022 are none."""
    return [word for word in re.findall(r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*", text) if word in known]


def cells_of(line):
    return [c.strip() for c in line.replace("<!--", "").replace("-->", "").strip().strip("|").split("|")]


def looks_like_a_row(line, known):
    """A part of the list: a name and two cells that hold rule IDs and nothing else."""
    cells = cells_of(line)
    rules = " ".join(cells[1:]).split()
    return len(cells) == 3 and bool(rules) and all(r in known for r in rules)


def parts(text, known):
    """Read the parts of the list as (name, full rules, recognised rules)."""
    lines = text.splitlines()
    if lines.count(HEADER) != 1:
        raise ValueError(f"{NOTE} needs one table with the header {HEADER}")
    found = []
    start = lines.index(HEADER) + 1
    if start >= len(lines) or not re.fullmatch(r"\|(\s*:?-+:?\s*\|){3}", lines[start].strip()):
        raise ValueError("the line under the header must separate three columns")
    # A row that slipped out of the table would silently change the share.
    end = next((i for i in range(start, len(lines)) if not lines[i].startswith("|")), len(lines))
    if end < len(lines) and lines[end].strip() and not re.match(r"#{1,6} ", lines[end]):
        raise ValueError(f"a blank line must follow the table, not: {lines[end].strip()}")
    heading = next((i for i in range(end, len(lines)) if re.match(r"#{1,6} ", lines[i])), len(lines))
    for line in lines[end:heading]:
        if named(line, known) or line.lstrip().startswith("|"):
            raise ValueError(f"a row stands outside the table, or a rule is named before the next heading: {line.strip()}")
    for line in lines[:start] + lines[end:]:
        if looks_like_a_row(line, known):
            raise ValueError(f"a row of the list stands outside its table: {line.strip()}")
    before = re.sub(r"`[^`\n]*`", "", "\n".join(lines[:start]))
    if before.rfind("<!--") > before.rfind("-->"):
        raise ValueError("the table stands in a comment")
    for line in lines[start + 1:end]:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 3:
            raise ValueError(f"three cells expected: {line}")
        if named(cells[0], known):
            raise ValueError(f"the name of a part holds a rule: {line}")
        found.append((cells[0], cells[1].split(), cells[2].split()))
    return found


def problems(found, known):
    """Name rules that do not exist or stand twice in the list."""
    listed = [r for _, full, seen in found for r in full + seen]
    if not any(full for _, full, _ in found):
        yield "the list is empty"
    for rule in sorted(set(listed)):
        if rule not in known:
            yield f"unknown rule {rule}"
        if listed.count(rule) > 1:
            yield f"{rule} stands in the list more than once"


def states(audit, log):
    """Give each rule its state. An approval counts only while its whole set still passes."""
    approved = set()
    for rule in set(re.findall(r"^- Owner approved (\S+) ", log, re.M)) & audit.defs.keys():
        if not audit.readiness(rule)[1]:
            approved |= research.closure([rule], audit.dependencies)
    result = {}
    for rule in audit.defs:
        scope = research.closure([rule], audit.dependencies)
        gaps = sorted({f for r in scope for f in audit.blocks[r]} & audit.gaps.keys())
        result[rule] = ("approved", []) if rule in approved else ("held up", gaps) if gaps else ("open for review", [])
    return result


def summary(name, rules, state):
    count = {s: sum(state[r][0] == s for r in rules) for s in ("approved", "open for review", "held up")}
    share = 100 * count["approved"] // len(rules) if rules else 0
    return (f"{name}: {count['approved']} of {len(rules)} rules approved, {share}%. "
            f"Open for review {count['open for review']}, held up {count['held up']}.")


def builds_on(rules, listed, audit, state):
    """Rules outside the list that an approval of the open ones would cover too."""
    waiting = [r for r in rules if state[r][0] != "approved"]
    return {r for r in research.closure(waiting, audit.dependencies) if state[r][0] != "approved"} - set(listed)


def size(found):
    return f"{sum(len(f) for _, f, _ in found)} and {sum(len(s) for _, _, s in found)} rules in {len(found)} parts"


def on_main(root, known):
    """The list on main, because a shorter or an easier list raises the share."""
    try:
        text = subprocess.run(["git", "-C", str(root), "show", f"origin/main:{NOTE}"], capture_output=True, check=True)
        return parts(text.stdout.decode("utf-8"), known)
    except (OSError, UnicodeError, ValueError, subprocess.CalledProcessError):
        return None


def changes(found, before):
    """Say which rules came in, went out or changed their column against main."""
    now, old = ({r: column for _, full, seen in rows for column, rules in (("in full", full), ("recognised", seen)) for r in rules}
                for rows in (found, before))
    lists = (("Added", sorted(now.keys() - old.keys())), ("Removed", sorted(old.keys() - now.keys())),
             ("Moved to the other column", sorted(r for r in now.keys() & old.keys() if now[r] != old[r])))
    return [f"{name} against main: {' '.join(rules)}" for name, rules in lists if rules]


# The parts of the specification that say what carries out each rule. The table of Behaviour lists cases by group and proves
# no screen or part. The supplement counts from its first draft, because this line asks what nobody has written yet.
TRACES = [f"03-Product-Requirements/First-Release-{name}.md" for name in ("Screens", "Parts", "Supplement")]


def untraced(root, rules):
    """Rules that no table of the specification names. A mention in prose shows no screen or part for them."""
    try:
        from .parallel import named_ids
    except ImportError:
        from parallel import named_ids
    texts = [(root / path).read_text(encoding="utf-8") for path in TRACES if (root / path).is_file()]
    if not texts:
        return None
    return sorted(set(rules) - named_ids("\n".join(line for text in texts for line in text.splitlines() if line.startswith("|"))))


def main(argv=None, root=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rules", action="store_true", help="print the state of every rule in the list")
    args = parser.parse_args(argv)
    root = root or research.ROOT
    try:
        audit = research.Audit(root, date.today())
        found = parts((root / NOTE).read_text(encoding="utf-8"), audit.defs)
        errors = list(audit.errors) or list(problems(found, audit.defs))
        log = (root / LOG).read_text(encoding="utf-8")
    except (OSError, UnicodeError, ValueError) as exc:
        errors = [str(exc)]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    state = states(audit, log)
    marks = {rule: sorted(set().union(*(audit.careful.marks[r] for r in research.closure([rule], audit.dependencies))))
             for rule in audit.defs}
    full = [r for _, rules, _ in found for r in rules]
    print(summary("First release, rules needed in full", full, state))
    recognised = [r for _, _, rules in found for r in rules]
    print(summary("Rules that it only has to recognise", recognised, state))
    print(f"An approval of what is still open in full also covers {len(builds_on(full, full + recognised, audit, state))}"
          " rules that are not in the list and not approved.")
    along = sorted(builds_on(full, full, audit, state) & set(recognised))
    print(f"It also covers {len(along)} open rules that the release only has to recognise{': ' + ' '.join(along) if along else ''}.")
    missing = untraced(root, full)
    if missing is not None:
        print(f"No table of the functional specification names {len(missing)} of the rules needed in full"
              f"{': ' + ' '.join(missing) if missing else ''}.")
    before = on_main(root, audit.defs)
    print(f"The list holds {size(found)}. On main: {size(before) if before else 'unknown here'}.")
    for line in changes(found, before) if before else []:
        print(line)
    if args.rules:
        for name, rules, seen in found:
            print(name)
            for rule in rules + seen:
                kind, gaps = state[rule]
                print(f"  {rule} {kind}{' by ' + ' '.join(gaps) if gaps else ''}{' (recognised)' if rule in seen else ''}"
                      + (f" NOT LEGALLY CONFIRMED {' '.join(marks[rule])}" if marks[rule] else ""))
    print("This counts approved rules only. It does not measure missing rules, design or tests.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
