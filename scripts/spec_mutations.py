"""One deliberate defect per copy. Only the intended diagnostic counts."""
if __package__:
    from .spec_checks import MODEL, TRACES, Verification, book_checks, evidence_checks
else:
    from spec_checks import MODEL, TRACES, Verification, book_checks, evidence_checks


def edits(v, groups):
    """Yield group, metric, target, diagnostic, note, original row, replacement."""
    d = v.data

    def row(note, prefix):
        return next(line for line in v.notes[note].splitlines() if line.startswith("| " + prefix + " |"))

    def example(path):
        _, rid, note, trigger, _ = d["Path"][path]
        line, = [line for line in v.notes[note].splitlines() if line.startswith("|")
                 and trigger in line and rid in line]
        return note, line

    if "B" in groups:
        for metric, name, reason, before, after in book_checks.edits(d, lambda key: row(TRACES, key)):
            yield "B", metric, name, reason, TRACES, before, after
    for key, (prop, *_) in d["Contrast"].items():
        group = d["Path"][d["Proposition"][prop][0]][0]
        if group in groups:
            positive = next(k for k, r in d["Record"].items() if r[0] == prop and r[-1] == "supports")
            copy = row(TRACES, positive).replace("| " + positive + " |", "| " + key + " |", 1)
            yield group, "contrasts", key, "lost-counterexample", TRACES, row(TRACES, key), copy
    for g, key, before, after in evidence_checks.variants(d, groups, v.notes[TRACES]):
        yield g, "evidence", key, "authority", TRACES, before, after
    for path, (g, *_) in d["Path"].items():
        if g not in groups:
            continue
        yield g, "paths", path, "missing-or-ambiguous", *example(path), ""
    for name, (g, boundary, path, _, signal, *_) in d["Fault"].items():
        if g not in groups:
            continue
        note, line = example(path)
        yield g, "faults", boundary + "/" + name, "boundary", note, line, line.replace(signal, "absent")
    for name, (path, src, locator, _) in d["Claim"].items():
        g = d["Path"][path][0]
        if g not in groups:
            continue
        note, line = example(path)
        yield (g, "claims", name, "claim-link", note, line,
               line.replace(src + " " + locator, src + " unrelated section"))
    for name, (g, rid, phrase, *_) in d["Link"].items():
        if g not in groups:
            continue
        note = v.owners[rid]
        line = row(note, rid)
        yield g, "consistency", name, "cross-spec", note, line, line.replace(phrase, "contrary")
    for name, (g, _, origin, *_) in d["Clock"].items():
        if g not in groups:
            continue
        line = row(TRACES, name)
        yield g, "clocks", name, "clock-origin", TRACES, line, line.replace(origin, "retry")
        yield g, "clocks", name, "deadline", TRACES, line, line.replace("| U |", "| out |")
    for name, (g, *_) in d["Sequence"].items():
        if g not in groups:
            continue
        line = row(TRACES, name)
        prefix, history, _ = line.rsplit("|", 2)
        events = history.split()
        events[0], events[2] = events[2], events[0]
        yield g, "transitions", name, "transition", TRACES, line, prefix + "| " + " ".join(events) + " |"
        yield g, "accounting", name, "snapshot", TRACES, line, line.replace("replay=", "replay=9")
    for entry, (name, event, *_) in d["Entry"].items():
        g = d["Sequence"][name][0]
        if g not in groups:
            continue
        line = row(TRACES, entry)
        yield g, "accounting", name, "cardinality", TRACES, line, ""
        extra = line.replace("| " + entry + " |", "| duplicate |", 1).replace("| " + event + " |", "| replay |")
        yield g, "accounting", name, "cardinality", TRACES, line, line + "\n" + extra
    for key, (gate, pattern, result) in d["Branch"].items():
        g, axes, outcomes = d["Gate"][gate]
        if g not in groups:
            continue
        choices = [axis.split("=")[1].split(",")[0] for axis in axes.split()]
        case = ",".join(c if p == "*" else p for c, p in zip(choices, pattern.split()))
        target = gate + "/" + case
        line = row(MODEL, key)
        other = next(x for x in outcomes.split() if x != result)
        yield g, "decisions", target, "gap", MODEL, line, ""
        yield (g, "decisions", target, "overlap", MODEL, line,
               line + "\n" + line.replace("| " + key + " |", "| duplicate |", 1))
        yield (g, "decisions", target, "outcome", MODEL, line,
               line.removesuffix(result + " |") + other + " |")
    for kind, target, reason in (("Race", "histories", "omission"),
                                  ("Boundary", "contracts", "recovery"),
                                  ("Causal", "causality", "knowledge")):
        for key, (path, *fields) in d[kind].items():
            g = d["Path"][path][0]
            if g not in groups:
                continue
            note = MODEL if kind == "Causal" else TRACES
            line = row(note, key)
            if kind == "Race":
                for token in d["Orders"][key][0].split():
                    name = key + "/" + token.split("=")[0]
                    yield g, target, name, reason, note, line, line.replace(token, "")
                    wrong = token[:-1] + ("B" if token[-1] == "A" else "A")
                    yield g, target, name, "race", note, line, line.replace(token, wrong)
            elif kind == "Causal":
                yield g, target, key, reason, note, line, line.replace(fields[-1], "unsupported")
            else:
                effects, attempts, graph = d["Witness"][key]
                yield g, target, key, reason, note, line, line.replace(graph, "start>start")
                yield g, target, key, "effects", note, line, line.replace(effects, effects + " release")
                contract = row(MODEL, key)
                yield (g, target, key, "contract", MODEL, contract,
                       contract.replace("| " + fields[1] + " |", "| absent |", 1))
                if attempts != "-":
                    yield (g, target, key, "attempt-count", note, line,
                           line.replace("| " + attempts + " |", "| - |"))
                    yield g, target, key, "identity", note, line, line.replace("/v1/", "/v2/", 1)
                if fields[-1] != "-":
                    yield (g, target, key, "posting-reference", note, line,
                           line.replace("/" + fields[-1], "/unrelated"))
                if fields[0] == "suppress":
                    yield g, target, key, "exclusion", note, line, line.replace("| - |", "| stale/P/v1/- |")


def run(v, groups):
    if not groups or v.failures(groups):
        print("Inconclusive. Establish a clean selected baseline first.")
        return False
    counts = {g: [0, 0] for g in groups}
    for g, metric, key, reason, note, old, new in edits(v, groups):
        counts[g][1] += 1
        notes = dict(v.notes)
        notes[note] = notes[note].replace(old + "\n", new + "\n" if new else "", 1)
        candidate = Verification(notes, v.sources, v.evidence, v.issues, v.owners, v.baseline)
        if reason in candidate.results[g][metric].get(key, []):
            counts[g][0] += 1
        else:
            print("Survived", g, metric, key, reason, old.strip("|").split("|")[0].strip())
    for g, (found, total) in sorted(counts.items()):
        print(f"{g} detected {found}/{total} public mutations")
    return all(found == total > 0 for found, total in counts.values())
