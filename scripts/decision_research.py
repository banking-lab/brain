"""Check the evidence record before recommending policy or escalating a gap."""
from collections import defaultdict
from datetime import date, timedelta
from hashlib import sha256
import json
import re
import unicodedata

RULE = r"(?:[A-Z]{2,8}-[0-9]{2,}|R[1-9][0-9]*)"
LAYERS = ("law", "guidance", "scheme", "operator", "standard", "bank")
STATES = {"binding", "discretion", "context", "excluded", "searched", "unavailable", "pending"}
ROUTES = {"research", "conflict", "requirement", "choice"}


def blank(value):
    return value.strip().casefold() in {"", "-", "?", "tbd", "todo", "unknown", "n/a"}


def same_name(author, reviewer):
    """Compare names by words. Extra words around the same name do not make another person."""
    a, b = (set(re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", n).casefold())) for n in (author, reviewer))
    # A name without words identifies nobody, so it cannot show independence.
    return not a or not b or a <= b or b <= a


class DecisionResearch:
    def __init__(self, audit):
        self.audit = audit
        self.records = defaultdict(dict)
        self.by_source = defaultdict(set)
        self.assessments = audit.table("Decision-Research", "Gap", 7)
        self.flags = defaultdict(set)
        for key, row in audit.table("Evidence-Search", "Entry", 10).items():
            gap, layer, state, source, checked, issuer, locator, scope, finding = row
            if (not re.fullmatch(r"E[0-9]{3,}", key) or gap not in audit.gaps
                    or layer not in (*LAYERS, "implementation")
                    or (state not in STATES and not re.fullmatch(r"option:K[0-9]{3,}", state))):
                audit.errors.append(f"{key} invalid evidence ID, gap, layer or state")
                continue
            self.records[gap][key] = row
            if source != "-":
                if source not in audit.sources:
                    audit.errors.append(f"{key} unknown source {source}")
                    continue
                self.by_source[source].add(gap)
                if source in audit.source_issues:
                    self.flags[gap].add(f"{key} {source} {audit.source_issues[source]}")
                if checked != audit.sources[source][1]:
                    self.flags[gap].add(f"{key} recheck against current source date")
            elif state not in {"pending", "searched", "unavailable"}:
                audit.errors.append(f"{key} {state} needs a registered source")
            if state in {"pending", "unavailable"}:
                self.flags[gap].add(f"{key} {layer} {state}: {finding}")
                continue
            if any(blank(v) for v in (issuer, locator, scope, finding)):
                self.flags[gap].add(f"{key} incomplete search record")
            try:
                when = date.fromisoformat(checked)
                if when > audit.today:
                    raise ValueError
                if source == "-" and (audit.today - when) >= timedelta(days=90):
                    self.flags[gap].add(f"{key} repeat dated search")
            except ValueError:
                audit.errors.append(f"{key} invalid search date")
            if (state == "discretion" or state.startswith("option:")) and layer not in {"law", "guidance", "scheme", "operator", "standard"}:
                audit.errors.append(f"{key} invalid authority for discretion")
            if layer == "implementation" and state not in {"context", "excluded", "searched"}:
                audit.errors.append(f"{key} implementation material cannot establish authority")
            if state == "binding" and layer == "bank":
                audit.errors.append(f"{key} bank practice cannot establish an obligation or discretion")
        for gap, assessment in self.assessments.items():
            if gap not in audit.gaps or assessment[0] not in ROUTES:
                audit.errors.append(f"{gap} invalid decision research scope or route")

    def revision(self, gap):
        # Include the actual question, affected drafts, citations and dated search results.
        parts = [gap, *self.audit.gaps[gap]]
        legal = self.audit.blockers.legal.snapshot(gap)
        if legal:
            parts.append(json.dumps(legal, sort_keys=True))
        targets = self.audit.gaps[gap][0].split()
        for rid in sorted(self.audit.defs if "*" in targets else targets):
            parts.append(self.audit.revision(rid))
        if gap in self.assessments:
            route, _, *analysis = self.assessments[gap]
            parts.extend([route, *analysis])
        for key, row in sorted(self.records[gap].items()):
            parts.extend([key, *row])
            if row[3] != "-":
                parts.extend(self.audit.sources[row[3]])
        return sha256("\n".join(parts).encode()).hexdigest()

    def check(self, gap):
        route, flags = self.document_check(gap)
        flags.extend(self.audit.blockers.legal.tasks(gap, deciding=True))
        flags.extend(self.audit.blockers.interpretation.tasks(gap))
        if route == "choice":
            plan = self.audit.blockers.register.get(gap)
            if not plan or plan[0] != "policy" or plan[3] != "explicit":
                flags.append("classify a policy with explicit discretion before escalation")
            _, blockers = self.audit.blockers.resolution(gap)
            flags = sorted(set(flags + blockers))
        return route, flags

    def document_check(self, gap, *, coverage_only=False):
        flags = self.flags[gap].copy()
        records = list(self.records[gap].values())
        for layer in LAYERS:
            if not any(r[1] == layer for r in records):
                flags.add(f"missing {layer} investigation")
        banks = [r for r in records if r[1] == "bank" and r[2] == "context"]
        issuers = {" ".join(r[5].casefold().split()) for r in banks}
        if min(len(issuers), len({r[3] for r in banks})) < 2:
            flags.add("compare documented practices at two distinct banks")
        if not any(r[2] in {"binding", "discretion", "context"} and r[1] in LAYERS[:-1] for r in records):
            flags.add("missing applicable primary evidence beyond bank practice")
        for layer in LAYERS[:-1]:
            if any(r[1] == layer and r[2] == "searched" for r in records) and not any(
                    r[1] == layer and r[2] in {"binding", "discretion", "context", "excluded"} for r in records):
                flags.add(f"{layer} search alone does not establish scope or absence of a rule")
        binding = any(r[2] == "binding" for r in records)
        route, revision, constraints, conflicts, uncertainty, decision = self.assessments.get(
            gap, ["research"] + ["-"] * 5)
        if route == "conflict" or (route == "research" and not coverage_only):
            flags.add("resolve conflicting evidence" if route == "conflict" else "research incomplete")
        if route in {"choice", "requirement"}:
            if binding != (route == "requirement"):
                flags.add("binding answer must use requirement, split any residual choice")
            if any(blank(v) for v in (constraints, conflicts, uncertainty, decision)):
                flags.add("incomplete assessment of constraints, conflicts, uncertainty or disposition")
            if revision != self.revision(gap):
                flags.add("missing or stale evidence revision")
        return route, sorted(flags)

    def report(self, gap):
        route, flags = self.check(gap)
        print(gap, self.audit.gaps[gap][1])
        print("Evidence revision", self.revision(gap))
        for key, row in sorted(self.records[gap].items()):
            print(key, *row[1:4], row[-1])
        if flags:
            self.audit.blockers.report("work", gap)
            print("RESEARCH BLOCKED — no recommendation or owner escalation")
            for flag in flags:
                print(" -", flag)
        elif route == "requirement":
            print("EXTERNAL REQUIREMENT — apply the evidence, no owner choice")
        else:
            print("CHOICE DOCUMENTED — verify the evidence manually before escalation")
        if gap in self.assessments:
            for label, value in zip(("Constraints", "Conflicts", "Uncertainty", "Disposition"),
                                    self.assessments[gap][2:]):
                print(label, value)
        return not flags and route == "choice"
