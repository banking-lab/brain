"""Check public specification examples offline. No bank, external API or application."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
import json
import re

if __package__:
    from . import book_checks, evidence_checks, history_checks
    from .review import case_rows
else:
    import book_checks, evidence_checks, history_checks
    from review import case_rows


ROOTS = {"BKS-04": "B", "MSG-09": "M", "ADP-07": "A", "DLT-13": "D", "DLT-08": "D", "DLT-10": "D", "REC-02": "I", "SCT-20": "O", "COR-06": "C", "MAD-10": "X"}
LABEL = {"B": "Books", "P": "Issuer", "M": "Messages", "A": "Adapters", "D": "Dispatch", "I": "Instant", "O": "Ordinary", "C": "Correspondent", "X": "Expanded corridor"}
WIDTH = {"Pair": 7, "Close": 5, "Ticket": 3, "Amount": 2, "Outstanding": 2, "Roster": 2,
         "Contrast": 5, "Proposition": 6, "Record": 5, "Race": 5, "Orders": 2, "Boundary": 7, "Witness": 4, "Causal": 6,
         "Path": 6, "Sequence": 4, "Role": 3, "Gate": 4, "Branch": 4, "Oracle": 2,
         "Clock": 9, "Claim": 5, "Link": 6, "Fault": 8, "Trace": 6, "Entry": 8, "Probe": 9}
MODEL = "Verification-Model"
TRACES = "Public-Traces"


def digest(text):
    return sha256(text.encode()).hexdigest()


def tables(notes):
    """Read standalone Markdown tables, retaining the first cell as a unique key."""
    result = {name: {} for name in WIDTH}
    for note in (MODEL, TRACES):
        kind = None
        for n, line in enumerate(notes[note].splitlines(), 1):
            if not line.startswith("|"):
                kind = None
                continue
            cells = [s.strip() for s in line.strip("|").split("|")]
            key = cells[0]
            if kind is None:
                kind = key
                public = {"Close", "Roster", "Amount", "Checks", "Probe", "Entry", "Trace", "Orders", "Witness", "Record"}
                if kind not in WIDTH.keys() | {"Checks"} or (kind in public) != (note == TRACES):
                    raise ValueError(f"{note}:{n} unexpected table {kind}")
                continue
            if kind == "Checks" or re.fullmatch("-+", key):
                continue
            width = len(cells)
            valid = width == WIDTH[kind] or (kind == "Race" and width == 6)
            if not valid or not all(cells) or key in result[kind]:
                raise ValueError(f"{note}:{n} malformed or duplicate {kind} {key}")
            result[kind][key] = cells[1:]
    return result


def within(low, high, limit, test):
    """Classify a bounded observation. Never treat missing or overlapping evidence as late."""
    if low is None or high is None:
        return "U"
    if low > high or test not in {"inclusive", "exclusive"}:
        raise ValueError("invalid interval or comparison")
    last = limit if test == "inclusive" else limit - 1
    return "in" if high <= last else "out" if low > last else "U"


# Where a row of the model names its rules, or the path that leads to them. A row without either concerns every rule.
RULE_CELLS = {"Path": (3,), "Clock": (3,), "Link": (3, 5)}
PATH_CELLS = {"Path": 1, "Sequence": 3, "Fault": 4}


def own_rows(text, groups, rules, paths):
    """Leave out each model row that belongs to another check and to other rules. Keep every line where that is not certain."""
    kept, kind = [], None
    for line in text.splitlines():
        cells = [s.strip() for s in line.split("|")]
        kind = (kind or cells[1]) if line.startswith("|") else None
        if kind and len(cells) > 5 and cells[2] in LABEL.keys() - groups:
            named = {cells[n] for n in RULE_CELLS.get(kind, ()) if n < len(cells)}
            if kind in PATH_CELLS:
                named |= paths.get(cells[PATH_CELLS[kind]], {None})
            if named and None not in named and not named & rules:
                continue
        kept.append(line)
    return "\n".join(kept)


def units(account, eur):
    if not re.fullmatch(r"[A-Z]{2}\.(EUR|MAD)\.[a-z]+", account) or eur <= 0:
        raise ValueError(f"invalid account or amount {account}")
    # Exact positive 10.80 fixture, half up to one centime.
    return eur if ".EUR." in account else (eur * 108 + 5) // 10


def trace_errors(data, name):
    """Compare a hand-authored history to independent roles and per-event observations."""
    errors = set()
    _, _, sequence = data["Sequence"][name]
    payer, opening, other, principal, history = data["Trace"][name]
    booked, other, eur = map(int, (opening, other, principal))
    amount = units(payer, eur)
    if not payer.endswith(".customer") or other < 0 or booked < other:
        raise ValueError(f"invalid opening for {name}")
    required, order = Counter(), []
    for token in sequence.split():
        event, _, roles = token.partition(":")
        order.append(event)
        if roles:
            required.update((event, role) for role in roles.split(","))
    steps = [s.split("=") for s in history.split()]
    if [event for event, _ in steps] != order or len(set(order)) != len(order):
        errors.add("transition")
    actual, delta = Counter(), Counter()
    for trace, event, role, debit, dr, credit, cr in data["Entry"].values():
        if name != trace:
            continue
        actual[event, role] += 1
        if [debit, credit] != data["Role"].get(role) or debit == credit:
            errors.add("posting")
        if debit.split(".")[:2] != credit.split(".")[:2] or int(dr) != int(cr):
            errors.add("balance")
        if int(dr) != units(debit, eur) or int(cr) != units(credit, eur):
            errors.add("principal")
        delta[event] += int(cr) * (credit == payer) - int(dr) * (debit == payer)
    if actual != required or any(count != 1 for count in actual.values()):
        errors.add("cardinality")
    debited = False
    held = 0
    for event, snapshot in steps:
        if event == "reserve":
            if held or booked - other < amount:
                errors.add("capacity")
            held = amount
        elif event in ("debit", "release"):
            if held != amount or delta[event] != (-amount if event == "debit" else 0):
                errors.add("consumption")
            debited = event == "debit"
            held = 0
        elif event == "send" and not held and not debited:
            errors.add("unfunded")
        booked += delta[event]
        available = booked - held - other
        if available < 0 or [booked, held, available] != list(map(int, snapshot.split(","))):
            errors.add("snapshot")
    if held:
        errors.add("leaked-hold")
    return errors


def partitions(data, name):
    """Exhaust the declared finite input space. A conflict is never resolved by order."""
    _, axes, outcomes = data["Gate"][name]
    labels, ranges = [], []
    for axis in axes.split():
        label, values = axis.split("=")
        choices = values.split(",")
        if not label or label in labels or len(set(choices)) != len(choices) or {"", "*"} & set(choices):
            raise ValueError(f"bad axis {axis}")
        labels.append(label)
        ranges.append(choices)
    expected = data["Oracle"][name][0].split()
    size = 1
    for choices in ranges:
        size *= len(choices)
    if size != len(expected) or not set(expected) == set(outcomes.split()):
        raise ValueError(f"{name} incomplete decision oracle")
    branches = []
    for gate, pattern, result in data["Branch"].values():
        if gate != name:
            continue
        parts = pattern.split()
        if (len(parts) != len(ranges) or result not in outcomes.split()
                or any(x != "*" and x not in options for x, options in zip(parts, ranges))):
            raise ValueError(f"{name} invalid decision row {pattern}")
        branches.append((parts, result))
    for case, outcome in zip(product(*ranges), expected):
        matches = [res for parts, res in branches
                   if all(p == "*" or p == x for p, x in zip(parts, case))]
        reason = ("gap" if not matches else "overlap" if len(matches) > 1
                  else "outcome" if matches[0] != outcome else "")
        yield ",".join(case), reason


class Verification:
    """Separate expected cases from actual public rows and existing aggregate coverage."""

    def __init__(self, notes, sources, evidence, issues, owners, baseline):
        self.notes, self.sources, self.evidence = notes, sources, evidence
        self.active, self.baseline = set(LABEL), baseline
        self.owners = owners
        self.pins = {}
        self.results = defaultdict(lambda: defaultdict(dict))
        self.claims = defaultdict(list)
        self.inputs = {}
        self.issues = issues
        self.cases = {}
        self.data = tables(notes)
        self.check()

    def record(self, group, metric, key, errors=()):
        self.results[group][metric][key] = sorted(errors)

    def match(self, rule, note, trigger):
        if note == "Business-Specifications":
            rows = ([s.strip() for s in line.strip("|").split("|")]
                    for line in self.notes[note].splitlines() if line.startswith("|"))
            matches = [["", ids, t, observation, "", ""] for t, ids, observation in
                       (row for row in rows if len(row) == 3)
                       if trigger in t and rule in ids.replace(",", " ").split()]
        else:
            if note not in self.cases:
                self.cases[note] = list(case_rows(self.notes[note]))
            matches = [row for _, row in self.cases[note] if len(row) == 6
                       and rule in row[1].split() and trigger in row[2] and all(row)]
        return matches[0] if len(matches) == 1 else None

    def check(self):
        d = self.data
        for kind, parent in (("Entry", "Trace"), ("Branch", "Gate"), ("Claim", "Path")):
            for key, row in d[kind].items():
                if row[0] not in d[parent]:
                    raise ValueError(f"{kind} {key} unknown {parent} {row[0]}")
        for kind, parent in (("Trace", "Sequence"), ("Probe", "Clock"), ("Oracle", "Gate")):
            if d[kind].keys() != d[parent].keys():
                raise ValueError(f"{kind} must match {parent} keys")
        for kind in ("Path", "Sequence", "Gate", "Clock", "Link", "Fault"):
            for key, row in d[kind].items():
                if row[0] not in LABEL:
                    raise ValueError(f"{kind} {key} invalid set")
        rules = {}
        for note in set(self.owners.values()):
            body = self.notes[note]
            for line in body.splitlines():
                if line.startswith("|"):
                    rule = line.split("|")[1].strip()
                    if self.owners.get(rule) == note:
                        rules[rule] = line
        observed = self.observed = {}
        for key, (group, rule, note, trigger, outcome) in d["Path"].items():
            row = self.match(rule, note, trigger)
            observed[key] = row
            errors = set()
            if not row or rule not in rules:
                errors.add("missing-or-ambiguous")
            elif outcome.casefold() not in row[3].casefold():
                errors.add("observation")
            self.record(group, "paths", key, errors)
        for key, (group, path, _) in d["Sequence"].items():
            if d["Path"][path][0] != group:
                raise ValueError(f"{key} wrong path set")
            errors = trace_errors(d, key)
            self.record(group, "transitions", key, errors & {"transition", "unfunded"})
            self.record(group, "accounting", key, errors - {"transition", "unfunded"})
        for key, (group, *_) in d["Gate"].items():
            for case, error in partitions(d, key):
                self.record(group, "decisions", f"{key}/{case}", [error] if error else [])
        for key, (group, rid, start, stop, unit, bound, test, phrase) in d["Clock"].items():
            origin, event, basis, target, *expected = d["Probe"][key]
            threshold = int(target)
            actual = [within(t, t, int(bound), test) for t in range(threshold-1, threshold+2)]
            actual.append(within(threshold-1, threshold+1, int(bound), test))
            errors = []
            if (origin, event, basis) != (start, stop, unit):
                errors.append("clock-origin")
            if threshold != int(bound) or actual != expected or phrase not in rules.get(rid, ""):
                errors.append("deadline")
            self.record(group, "clocks", key, errors)
        for key, (path, src, locator, phrase) in d["Claim"].items():
            group, rid, *_ = d["Path"][path]
            self.claims[src].append((key, rid, path))
            case = observed[path]
            errors = []
            if (src not in self.evidence.get(rid, ()) or phrase not in rules.get(rid, "")
                    or not case or "authority" not in case[0].split()
                    or f"{src} {locator}" not in case[3]):
                errors.append("claim-link")
            source = self.sources.get(src)
            if not source or src in self.issues:
                errors.append("unverified-or-due")
            if source:
                self.inputs[src] = digest(" | ".join(source))
                if self.inputs[src] != self.baseline["sources"].get(src):
                    errors.append("edition-or-review-changed")
            self.record(group, "claims", key, errors)
        for key, (group, first, left, second, right) in d["Link"].items():
            ok = (left.casefold() in rules.get(first, "").casefold()
                  and right.casefold() in rules.get(second, "").casefold())
            self.record(group, "consistency", key, [] if ok else ["cross-spec"])
        for key, (group, boundary, path, checks, signal, forbidden, missing) in d["Fault"].items():
            row = observed[path]
            ok = (d["Path"][path][0] == group and row and set(checks.split()) <= set(row[0].split())
                  and all(fragment in field for fragment, field in
                          zip((signal, forbidden, missing), row[3:])))
            self.record(group, "faults", boundary + "/" + key, [] if ok else ["boundary"])
        history_checks.assess(self)
        evidence_checks.check(self)
        book_checks.assess(self)
        for group in sorted(self.active):
            ids = {r for g, r, *_ in d["Path"].values() if g == group}
            ids.update(r for g, r, *_ in d["Clock"].values() if g == group)
            for g, first, _, second, _ in d["Link"].values():
                if g == group:
                    ids.update([first, second])
            bindings = {r: rules.get(r) for r in ids}
            bindings.update({key: row for key, row in observed.items() if d["Path"][key][0] == group})
            bindings.update({"opening/" + key: d["Trace"][key][:4]
                             for key, (g, *_) in d["Sequence"].items() if g == group})
            bindings.update({"record/" + key: row for key, row in d["Record"].items()
                             if d["Path"][d["Proposition"][row[0]][0]][0] == group})
            self.pins[group] = digest(json.dumps(bindings, sort_keys=True))
            if self.pins[group] != self.baseline["bindings"].get(group):
                self.record(group, "inventory", "bindings", ["review-rule-or-example " + self.pins[group]])
            manifest = {kind: sorted(keys) for kind, keys in self.results[group].items() if kind != "inventory"}
            if manifest != self.baseline["coverage"].get(group):
                self.record(group, "inventory", "reviewed-scope", ["changed"])
        if digest(self.notes[MODEL]) != self.baseline["model"]:
            for group in sorted(self.active):
                self.record(group, "inventory", "model", ["reconcile-independent-model"])

    def tested(self, path):
        """Return the rule of a path and every rule that its example names. None stands for an example that was not found."""
        row = self.observed[path]
        return {self.data["Path"][path][1], *(row[1].replace(",", " ").split() if row else [None])}

    def own_state(self, groups, rules):
        """Return the recorded state of these checks and of the claims about these rules. The model has its own part, so its digest is left out."""
        used = {src for src, claims in self.claims.items()
                if any(self.tested(path) & rules or self.data["Path"][path][0] in groups for *_, path in claims)}
        return {kind: {key: value for key, value in self.baseline[kind].items() if key in keep}
                for kind, keep in (("bindings", groups), ("coverage", groups), ("sources", used))}

    def parts(self, groups, rules):
        """List what a fingerprint rests on, as file, reason and content. Another check counts as far as it tests one of the rules."""
        paths = {key: self.tested(key) for key in self.data["Path"]}
        cases = {key: row for key, row in self.observed.items() if paths[key] & rules and self.data["Path"][key][0] not in groups}
        return [(MODEL + ".md", "verification", own_rows(self.notes[MODEL], groups, rules, paths)),
                (TRACES + ".md", "verification", self.notes[TRACES]),
                ("Reviewed-Scope.json", "verification", self.own_state(groups, rules)),
                ("Rules and cases", "examples that another check uses for these rules", cases),
                *(("Rules and cases", "verified under " + LABEL[g], self.pins[g]) for g in sorted(groups))]

    def fingerprint(self, groups, rules):
        return digest(json.dumps([content for *_, content in self.parts(groups, rules)], sort_keys=True))

    def impact(self, src):
        for key, rid, path in self.claims.get(src, []):
            locator = self.data["Claim"][key][2]
            group = self.data["Path"][path][0]
            affected = [root for root in ROOTS if group in scope_for(root)]
            flags = self.results[group]["claims"][key]
            print("Recheck", src, locator, "claim", key, rid, path, *affected,
                  ", ".join(flags) or "if changed")
        if src in self.inputs:
            print("Current registry fingerprint", self.inputs[src])

    def failures(self, groups):
        return [f"{LABEL[g]} {metric} {key}: {', '.join(errors)}"
                for g in sorted(groups) for metric, checks in self.results[g].items()
                for key, errors in checks.items() if errors]

    def report(self, groups):
        if not groups:
            print("No independent model for this scope.")
            return False
        for group in sorted(groups):
            counts = [f"{name} {sum(not e for e in cases.values())}/{len(cases)}"
                      for name, cases in self.results[group].items()]
            print(LABEL[group], " | ".join(counts))
        if digest(self.notes[MODEL]) != self.baseline["model"]:
            print("Current model fingerprint", digest(self.notes[MODEL]))
        for problem in self.failures(groups):
            print(" -", problem)
        print("Finite public examples only. No execution, legal or release authority.")
        return not self.failures(groups)


def load(audit):
    notes = dict(audit.notes)
    for name in (MODEL, TRACES):
        notes[name] = (audit.gov / (name + ".md")).read_text(encoding="utf-8")
    baseline = json.loads((audit.gov / "Reviewed-Scope.json").read_text(encoding="utf-8"))
    return Verification(notes, audit.sources, audit.evidence, audit.source_issues, audit.defs, baseline)


def scope_for(rule):
    if rule == "*":
        return set(LABEL)
    if rule == "BKS-04":
        return {"A", "B", "C", "I", "M", "O", "P", "X"}
    if rule == "ADP-07":
        return {"A", "M", "P"}
    if rule == "MSG-09":
        return {"M", "P"}
    if rule == "REC-02":
        return {"I", "P"}
    if rule == "MAD-10":
        return {"C", "X"}
    return {ROOTS[rule]} if rule in ROOTS else set()
