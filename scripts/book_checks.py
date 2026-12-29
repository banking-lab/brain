"""Independent checks on finite public journal excerpts, never a posting engine."""
from collections import Counter
from fractions import Fraction
import re


def rounded(cents, rate):
    """Use exact arithmetic. Invalid inputs and a rounded zero block the quote."""
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", rate) or cents <= 0:
        return "blocked"
    amount = cents * Fraction(rate) + Fraction(1, 2)
    return str(int(amount)) if amount >= 1 else "blocked"


def items(raw):
    result = Counter()
    if raw != "-":
        for token in raw.split():
            identity, amount = token.split(":")
            if not identity or not int(amount):
                raise ValueError("invalid item")
            result[identity, int(amount)] += 1
    return result


def compare(expected, observed):
    """Separate known differences from missing evidence. Preserve multiplicity."""
    errors = set()
    for key, value in expected.items():
        if observed[key] == "?":
            errors.add("unknown")
        elif value != observed[key]:
            errors.add(key)
    return errors


def movement(data, trace, account, normal):
    # Read both sides independently, using account-owner and servicer perspectives.
    total = 0
    for name, _, _, debit, dr, credit, cr in data["Entry"].values():
        if name == trace:
            total += normal * (int(dr) * (debit == account) - int(cr) * (credit == account))
    return total


def assess(v):
    d = v.data
    for model, public in (("Pair", "Close"), ("Ticket", "Amount"), ("Outstanding", "Roster")):
        if d[model].keys() != d[public].keys():
            raise ValueError(f"{model} and {public} require identical keys")
    for name, (trace, asset, liability, opening, scope, ref) in d["Pair"].items():
        local = movement(d, trace, asset, 1)
        remote = movement(d, trace, liability, -1)
        cut, start, lines, end = d["Close"][name]
        expected = dict(scope=scope, opening=int(opening), entries=Counter([(ref, local)]),
                        closing=int(opening) + local)
        actual = dict(scope=cut, opening=int(start) if start != "?" else start,
                      entries=items(lines) if lines != "?" else lines,
                      closing=int(end) if end != "?" else end)
        errors = compare(expected, actual)
        if local != remote or not local:
            errors.add("mirror")
        if expected["closing"] < 0:
            errors.add("overdrawn")
        v.record("B", "statements", name, errors)
    for name, (cents, rate) in d["Ticket"].items():
        ok = rounded(int(cents), rate) == d["Amount"][name][0]
        v.record("B", "pricing", name, [] if ok else ["rounding"])
    for name, (expected,) in d["Outstanding"].items():
        actual, = d["Roster"][name]
        errors = compare({"open-items": items(expected)},
                         {"open-items": items(actual) if actual != "?" else actual})
        v.record("B", "exceptions", name, errors)


def edits(d, row):
    for name, (scope, start, lines, end) in d["Close"].items():
        for field, bad, diagnostic in ((0, "other", "scope"), (1, str(int(start)+1), "opening"),
                                       (2, lines + " extra:1 reverse:-1", "entries"),
                                       (2, "?", "unknown"), (3, str(int(end)-1), "closing")):
            fields = [scope, start, lines, end]
            fields[field] = bad
            yield "statements", name, diagnostic, row(name), "| " + " | ".join([name] + fields) + " |"
    for name, (value,) in d["Amount"].items():
        wrong = "1" if value == "blocked" else str(int(value) - 1)
        yield "pricing", name, "rounding", row(name), f"| {name} | {wrong} |"
    for name, (roster,) in d["Roster"].items():
        bad = "-" if roster != "-" else "stale:1"
        yield "exceptions", name, "open-items", row(name), f"| {name} | {bad} |"
