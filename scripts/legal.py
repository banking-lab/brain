"""Check declared legal questions, jurisdictions and source limits offline."""
from collections import defaultdict, namedtuple
from datetime import date
import re

if __package__:
    from .decision_research import blank
else:
    from decision_research import blank


Authority = namedtuple("Authority", "area provenance currency period primary fallback")
Finding = namedtuple("Finding", "state refs conclusion reconciliation reopen")


class LegalReview:
    def __init__(self, blockers):
        self.b = blockers
        audit = blockers.audit
        self.scope = audit.table("Legal-Scope", "Gap", 5)
        self.authorities = defaultdict(dict)
        self.findings = defaultdict(dict)
        self.layers = {}
        for gap, (areas, common, issues, when) in list(self.scope.items()):
            # A shared instrument may govern only some legs of a corridor.
            names = areas.split()
            layers = self.layers[gap] = {area: [] for area in names}
            valid = True
            for token in ([] if common == "-" else common.split()):
                layer, scoped, targets = token.partition("@")
                members = targets.split(",") if scoped else list(layers)
                if len(set(members)) != len(members) or not set(members) <= layers.keys():
                    valid = False
                    break
                names.append(layer)
                for area in members:
                    layers[area].append(layer)
            if (not valid or gap not in audit.gaps or blank(areas) or blank(issues)
                    or len(set(names)) != len(names)
                    or not all(re.fullmatch("[A-Z][A-Z0-9-]+", name) for name in names)
                    or not all(re.fullmatch("Q[0-9]{3,}/[a-z][a-z-]*", i) for i in issues.split())
                    or len(set(issues.split())) != len(issues.split())):
                audit.errors.append(f"{gap} invalid legal coverage scope")
                del self.scope[gap]
                continue
            try:
                date.fromisoformat(when)
            except ValueError:
                audit.errors.append(f"{gap} invalid legal scenario date")

        source_areas = {}
        for ref, (gap, *values) in audit.table("Legal-Authorities", "Entry", 8).items():
            row = Authority(*values)
            e = audit.decisions.records[gap].get(ref)
            if (gap not in self.scope or not e or e[1] != "law"
                    or not re.fullmatch("[A-Z][A-Z0-9-]+", row.area)
                    or (row.area not in self.areas(gap) and e[2] != "excluded")
                    or row.provenance not in {"official", "reproduction", "index", "unavailable"}
                    or row.currency not in {"applicable", "historical", "unconfirmed"}
                    or blank(row.period) or blank(row.primary)):
                audit.errors.append(f"{ref} invalid legal authority or unrelated evidence")
                continue
            if e[3] != "-" and source_areas.setdefault(e[3], row.area) != row.area:
                audit.errors.append(f"{ref} same legal source assigned to different jurisdictions")
            if row.currency == "applicable" and row.period != self.scope[gap][3]:
                audit.errors.append(f"{ref} confirm applicability on legal scenario date")
            self.authorities[gap][ref] = row

        for key, (gap, *values) in audit.table("Legal-Findings", "Finding", 7).items():
            row = Finding(*values)
            if (gap not in self.scope or key not in self.expected(gap)
                    or any(map(blank, values))
                    or row.state not in {"open", "conflict", "qualified", "supported"}
                    or not set(row.refs.split()) <= audit.decisions.records[gap].keys()):
                audit.errors.append(f"{key} invalid legal finding or cross-gap reference")
                continue
            self.findings[gap][key] = row

    def areas(self, gap):
        areas, common, *_ = self.scope[gap]
        return areas.split() + list(dict.fromkeys(
            layer for layers in self.layers[gap].values() for layer in layers))

    def expected(self, gap):
        areas, _, issues, _ = self.scope[gap]
        return [f"{issue}/{area}" for issue in issues.split() for area in areas.split()]

    def snapshot(self, gap):
        if gap in self.scope:
            return [self.scope[gap], self.authorities[gap], self.findings[gap]]

    def tasks(self, gap, *, deciding=False):
        plan = self.b.register.get(gap)
        questions = self.b.investigations.questions[gap]
        legal = {k for k, q in questions.items() if q.kind in {"legal", "regulation"}}
        if gap not in self.scope:
            return ["declare legal jurisdictions and issues"] if legal or (plan and plan[0] in {"legal", "regulation"}) else []
        audit = self.b.audit
        records = audit.decisions.records[gap]
        _, common, issues, _ = self.scope[gap]
        tasks = []
        if deciding or (plan and plan[3] in {"binding", "explicit"}):
            for qid in sorted(legal):
                if questions[qid].state != "supported":
                    tasks.append(f"{qid} parent legal question remains unresolved")
        for qid in sorted(legal - {i.split("/")[0] for i in issues.split()}):
            tasks.append(f"{qid} declare independent legal issues")
        verified = {}
        for ref, e in records.items():
            if e[1] != "law":
                continue
            row = self.authorities[gap].get(ref)
            if not row:
                tasks.append(f"{ref} record legal provenance and applicability")
                continue
            source = audit.sources.get(e[3])
            option = e[2].startswith("option:")
            complete = not any(map(blank, e[5:]))
            if not complete and (option or e[2] in {"context", "binding", "discretion"}):
                tasks.append(f"{ref} complete legal issuer, locator, scope and finding")
            usable = (complete and row.provenance == "official"
                      and row.currency == "applicable"
                      and row.period == self.scope[gap][3]
                      and (option or e[2] in {"context", "binding", "discretion"})
                      and source and e[3] not in audit.source_issues and source[1] == e[4])
            if usable:
                # A named permission cannot support the parent legal question.
                if not option:
                    verified[ref] = row.area
            else:
                if option or e[2] in {"binding", "discretion"}:
                    tasks.append(f"{ref} cannot establish binding authority or discretion")
                if blank(row.fallback) or row.primary.casefold() == row.fallback.casefold():
                    tasks.append(f"{ref} document distinct alternative access and outcome")

        for key in self.expected(gap):
            qid, _, area = key.split("/")
            if qid not in legal:
                tasks.append(f"{key} missing legal question")
                continue
            q = questions[qid]
            row = self.findings[gap].get(key)
            if not row:
                tasks.append(f"{key} assess separately")
                continue
            refs = set(row.refs.split())
            if not refs <= set(q.evidence.split()):
                tasks.append(f"{key} link finding evidence in {qid}")
            for needed in [area] + self.layers[gap][area]:
                local = [ref for ref in refs if verified.get(ref) == needed]
                if not local:
                    tasks.append(f"{key} verify applicable official authority for {needed}")
                elif needed == area and row.state == "supported" and not any(
                        records[r][2] in {"binding", "discretion"} for r in local):
                    tasks.append(f"{key} needs direct authority beyond context")
            if row.state in {"open", "conflict"}:
                tasks.append(f"{key} {row.state} — {row.reopen}")
            if row.state != "supported" and (deciding or q.state == "supported"):
                tasks.append(f"{key} unresolved legal conclusion")
        return tasks

    def report(self, gap):
        if gap in self.scope:
            print("Legal scenario:", self.scope[gap][3])
            for ref, row in self.authorities[gap].items():
                print(ref, *row)
            for key, row in self.findings[gap].items():
                print(key, row.state, row.refs, row.conclusion, "|", row.reconciliation, "|", row.reopen)
