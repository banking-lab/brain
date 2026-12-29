"""Compare public evidence with independently scoped propositions. No wire processing."""
from datetime import date, timedelta


def fields(raw):
    pairs = [token.split("=") for token in raw.split()]
    if any(len(pair) != 2 or not all(pair) for pair in pairs):
        raise ValueError("expected named evidence dimensions")
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate evidence dimension")
    return dict(pairs)


def evaluate(required, observed, start, stop, anchor):
    """A known mismatch defeats reliance even when another dimension is missing."""
    if not required or "?" in required.values() or observed.keys() != required.keys():
        raise ValueError("evidence must cover the declared dimensions, use ? for missing")
    lo = date.fromisoformat(start)
    hi = date.fromisoformat(stop) if stop != "-" else None
    if hi and hi <= lo:
        raise ValueError("empty profile interval")
    if anchor != "?":
        when = date.fromisoformat(anchor)
        if when < lo or (hi and when >= hi):
            return "incompatible"
    if any(v not in ("?", required[k]) for k, v in observed.items()):
        return "incompatible"
    if anchor == "?" or "?" in observed.values():
        return "inconclusive"
    return "supports"


def check(v):
    scopes, records = v.data["Proposition"], v.data["Record"]
    seen = set()
    for name, (key, anchor, facts, expected) in records.items():
        path, start, stop, _, conditions = scopes[key]
        group = v.data["Path"][path][0]
        required = fields(conditions)
        observed = fields(facts)
        actual = evaluate(required, observed, start, stop, anchor)
        v.record(group, "evidence", name, [] if actual == expected else ["authority"])
        if actual == expected == "supports":
            seen.add(key)
    for name, (key, wrong, missing, window) in v.data["Contrast"].items():
        path, start, stop, _, conditions = scopes[key]
        group = v.data["Path"][path][0]
        actual = records.get(name)
        valid = False
        if actual and actual[0] == key:
            _, anchor, facts, outcome = actual
            required, observed = fields(conditions), fields(facts)
            conflicts = {k for k, value in observed.items() if value not in ("?", required[k])}
            unknown = {k for k, value in observed.items() if value == "?"}
            interval = ("unknown" if anchor == "?" else "before" if anchor < start else
                        "after" if stop != "-" and anchor >= stop else "in")
            valid = (outcome != "supports" and interval == window
                     and conflicts == set(wrong.split()) - {"-"}
                     and unknown == set(missing.split()) - {"-"})
        v.record(group, "contrasts", name, [] if valid else ["lost-counterexample"])
    if seen != scopes.keys():
        for key in scopes.keys() - seen:
            group = v.data["Path"][scopes[key][0]][0]
            v.record(group, "evidence", "positive/" + key, ["no-valid-witness"])


def variants(data, groups, body):
    """Change a single observation, leaving the independent conclusion intact."""
    for name, (key, anchor, facts, expected) in data["Record"].items():
        path, start, stop, *_ = data["Proposition"][key]
        group = data["Path"][path][0]
        if group not in groups:
            continue
        line, = [s for s in body.splitlines() if s.startswith("| " + name + " |")]
        if expected != "supports":
            yield group, name, line, line.removesuffix(expected + " |") + "supports |"
            continue
        for dim, value in fields(facts).items():
            for other in ("?", "unrelated"):
                changed = fields(facts)
                changed[dim] = other
                replaced = " ".join(f"{k}={v}" for k, v in changed.items())
                yield group, name, line, line.replace(facts, replaced)
        for when in ("?", (date.fromisoformat(start) - timedelta(days=1)).isoformat(), stop):
            if when != "-":
                yield group, name, line, line.replace("| " + anchor + " |", "| " + when + " |")
