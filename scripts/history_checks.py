"""Bounded checks on public histories, never a payment processor."""
from itertools import permutations
import re

if __package__:
    from .review import case_rows
else:
    from review import case_rows


def unmodeled(v, scope):
    """Advisory only. Look for interactions before relying on the selected sample."""
    words = {"stop": r"withdraw|cancel|revok|expir|refus|reject",
             "commit": r"dispatch|send|debit|book|settle|deliver|credit",
             "fault": r"crash|restart|stale|lost|lose|missing|drop|timeout|uncertain",
             "retry": r"repeat|replay|duplicat|retry|resend"}
    selected = {(note, trigger, rule) for _, rule, note, trigger, _ in v.data["Path"].values()}
    for note, body in sorted(v.notes.items()):
        for n, row in case_rows(body):
            if len(row) != 6:
                continue
            ids = set(row[1].split()) & scope
            if not ids or any(name == note and trigger in row[2] and rule in ids
                              for name, trigger, rule in selected):
                continue
            cues = [k for k, pattern in words.items() if re.search(pattern, row[2], re.I)]
            if len(cues) >= 2:
                yield f"{note}:{n} {row[1]} [{'+'.join(cues)}] {row[2]}"



def orders(events, edges):
    """All linear extensions of supplied durable, causal or non-overlap edges."""
    if not 1 <= len(events) <= 6 or len(set(events)) != len(events):
        raise ValueError("expected one to six distinct events")
    if any(a not in events or b not in events for a, b in edges):
        raise ValueError("unknown endpoint")
    return ["".join(p) for p in permutations(events)
            if all(p.index(a) < p.index(b) for a, b in edges)]


def verdict(events, edges, permitted):
    """No witness is inconsistent. One good witness alone cannot prove safety."""
    possible = orders(events, edges)
    if not possible:
        return "conflict"
    results = {order in permitted for order in possible}
    if len(results) != 1:
        return "inconclusive"
    return "supported" if True in results else "violation"


def explore(events, supplied):
    """R is one crash/restart cut. A durable winner survives every such cut."""
    if events not in ("AB", "ABC"):
        raise ValueError("invalid contender set")
    expected = orders(events + "R", [])
    observations = {}
    for column in supplied.split():
        order, winner = column.split("=")
        if order not in expected or order in observations or winner not in events:
            raise ValueError("invalid or duplicate history " + column)
        observations[order] = winner
    for order in expected:
        if order not in observations:
            yield order, "omission"
        elif observations[order] != order.replace("R", "")[0]:
            yield order, "race"
        else:
            yield order, ""


def faults(outcome, facts):
    """Check a witness and its observation contract independently of wire status."""
    required = {
        "commit": {"intent", "work", "retain"},
        "suppress": {"tombstone", "release"},
        "unknown": {"retain", "inquiry"},
        "repair": {"funded", "advice"},
        "restore": {"restore", "inquiry"},
        "review": {"retain", "review"},
    }
    effects, attempts, capabilities, need, progress = facts
    actions = effects.split()
    errors = set()
    if set(actions) != required[outcome] or len(set(actions)) != len(actions):
        errors.add("effects")
    if not set(need.split()) <= set(capabilities.split()):
        errors.add("contract")
    seen = set()
    # attempt/operation/terms/effect. A dash means no financial posting.
    postings = []
    for token in ([] if attempts == "-" else attempts.split()):
        attempt, operation, terms, posting = token.split("/")
        if not posting or attempt in ('', '-') or attempt in seen or (operation, terms) != ("P", "v1"):
            errors.add("identity")
        seen.add(attempt)
        if posting != "-":
            postings.append(posting)
    if (outcome == "suppress" and seen) or len(postings) > 1:
        errors.add("exclusion")
    if postings and outcome != "commit":
        errors.add("unauthorized-effect")
    if len(seen) > 1 and "dedup" not in capabilities.split():
        errors.add("retry")
    # All declared recovery paths must end in a resolution or accountable handoff.
    graph = {}
    for edge in progress.split():
        node, targets = edge.split(">")
        if not node or node in graph or node in {"closed", "escalated"}:
            raise ValueError("invalid recovery node")
        graph[node] = targets.split(",")

    def terminates(node, path):
        if node in ("closed", "escalated"):
            return node == "escalated" or outcome not in ("unknown", "review")
        return (node in graph and node not in path
                and all(terminates(n, path | {node}) for n in graph[node]))
    if not terminates("start", set()):
        errors.add("recovery")
    return errors


def assess(v):
    data = v.data
    if data["Race"].keys() != data["Orders"].keys() or data["Boundary"].keys() != data["Witness"].keys():
        raise ValueError("unpaired history model and observation")
    for key, (path, events, *anchors) in data["Race"].items():
        group, rule, note, trigger, _ = data["Path"][path]
        row = v.match(rule, note, trigger)
        ok = len(events) == len(anchors) and row and all(a in row[3] for a in anchors)
        v.record(group, "races", key, [] if ok else ["winner-evidence"])
        for order, error in explore(events, data["Orders"][key][0]):
            v.record(group, "histories", key + "/" + order, [error] if error else [])
    for key, (path, outcome, promises, obligations, counts, posting) in data["Boundary"].items():
        group = data["Path"][path][0]
        effects, attempts, progress = data["Witness"][key]
        errors = faults(outcome, (effects, attempts, promises, obligations, progress))
        delivered = [] if attempts == "-" else attempts.split()
        refs = [item.split("/")[-1] for item in delivered if not item.endswith("/-")]
        if refs != ([] if posting == "-" else [posting]):
            errors.add("posting-reference")
        posted = len(refs)
        if counts != f"{len(delivered)}/{posted}":
            errors.add("attempt-count")
        v.record(group, "contracts", key, errors)
    for key, (path, events, constraints, valid, result) in data["Causal"].items():
        group = data["Path"][path][0]
        edges = [] if constraints == "-" else [e.split("<") for e in constraints.split()]
        permitted = valid.split()
        if not set(permitted) <= set(orders(events, [])):
            raise ValueError("invalid permitted order")
        actual = verdict(events, edges, permitted)
        v.record(group, "causality", key, [] if actual == result else ["knowledge"])
