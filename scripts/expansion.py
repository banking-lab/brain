"""Offline checks for bounded research beyond the initial bank comparison."""
from collections import Counter, defaultdict, namedtuple
from datetime import date
import re

if __package__:
    from .decision_research import blank
else:
    from decision_research import blank

Step = namedtuple("Step", "stage target evidence checked search finding state")
STAGES = {
    "domestic": "check applicable institutions and terms",
    "peers": "compare other jurisdictions under comparable rules",
    "language": "collect local product names and contractual aliases for new searches",
    "footprint": "map the scheme list to dated searches by area and language",
    "mechanism": "search for equivalent controls at other institutions and vendors",
    "history": "compare editions and investigate changes against regulatory dates",
    "authority": "check regulators, model terms, courts and ombudsmen",
    "stop": "explain diminishing returns, residual uncertainty and reopening evidence",
}


class Expansion:
    def __init__(self, blockers):
        self.b = blockers
        self.audit = blockers.audit
        self.steps = defaultdict(dict)
        for key, (gap, *fields) in self.audit.table("Research-Expansion", "Step", 9).items():
            row = Step(*fields)
            try:
                checked = date.fromisoformat(row.checked)
            except ValueError:
                checked = None
            if (not re.fullmatch(r"P\d{3,}", key) or gap not in self.audit.gaps
                    or row.stage not in STAGES or any(map(blank, fields))
                    or row.state not in {"checked", "open", "bounded"}
                    or (row.state == "bounded" and row.stage != "footprint")
                    or not checked or checked > self.audit.today
                    or not set(row.evidence.split()) <= self.audit.decisions.records[gap].keys()):
                self.audit.errors.append(f"{key} invalid expansion step, date or evidence")
                continue
            self.steps[gap][key] = row
        for gap in self.steps:
            for sid in self.snapshot(gap)[2]:
                self.audit.decisions.by_source[sid].add(gap)

    def snapshot(self, gap):
        notes = {}
        for row in self.steps[gap].values():
            if row.stage == "footprint" and row.state == "checked":
                name = row.target.split("/")[0]
                notes[name] = self.audit.notes.get(name, "")
        sources = {sid: self.audit.sources.get(sid) for body in notes.values()
                   for sid in re.findall(r"\) (S\d+) \|", body)}
        return [self.steps[gap], notes, sources]

    def footprint(self, row):
        match = re.fullmatch(r"([^/]+)/(\d+)/(\d+)", row.target)
        if not match or not int(match[2]):
            return ["use Note/country-count/territory-count for the footprint"], {}
        areas, issues = {}, []
        active = False
        for line in self.audit.notes.get(match[1], "").splitlines():
            if not line.startswith("|"):
                active = False
                continue
            cells = [part.strip() for part in line.strip().strip("|").split("|")]
            if cells[0] == "Area":
                active = cells[-3:] == ["Kind", "Language", "Depth"]
                continue
            if not active or cells[0].startswith("-"):
                continue
            area = cells[0].casefold()
            if (len(cells) != 8 or area in areas or cells[5] not in {"country", "territory"}
                    or not re.fullmatch("[a-z]{2,3}", cells[6])
                    or cells[7] not in {"screen", "terms", "fallback"}
                    or any(blank(cells[i]) for i in (0, 2, 3, 4))):
                issues.append(f"invalid or duplicate area {area}")
                continue
            source = re.search(r"\]\((https?://[^)]+)\) (S\d+)$", cells[2])
            if (not source or source[2] not in self.audit.sources
                    or source[2] in self.audit.source_issues
                    or f"]({source[1]})" not in self.audit.sources[source[2]][0]):
                issues.append(f"verify source for {area}")
            areas[area] = cells[4:]
        for kind, expected in zip(("country", "territory"), map(int, match.groups()[1:])):
            count = sum(data[1] == kind for data in areas.values())
            if count != expected:
                issues.append(f"{kind} coverage {count}/{expected}")
        return issues, areas

    def tasks(self, gap):
        config = self.b.configuration
        primary = [k for k, s in config.settings[gap].items() if s.role == "primary"]
        plan = self.b.register.get(gap)
        if not plan or plan[3] == "binding":
            return []
        steps = self.steps[gap]
        compared = any(config.banks(gap, k) >= 2 for k in primary)
        direct = any(config.banks(gap, k, direct=True) for k in primary)
        needs = (compared or plan[3] in {"silent", "explicit"}) and not direct
        if not needs and not steps:
            return []
        issues, mechanisms, history = [], set(), set()
        assessed = set()
        stages = {r.stage for r in steps.values()}
        for stage, action in STAGES.items():
            if stage not in stages:
                issues.append(f"expand {stage} — {action}")
        records = self.audit.decisions.records[gap]
        leads = {k: d.topic for k, d in self.b.discovery.entries[gap].items()
                 if d.stage == "mechanism" and d.state != "excluded"}
        leads.update({k: s.scope for k, s in config.settings[gap].items()
                      if s.kind in {"contract", "implementation"}})
        markets = {"domestic": set(), "peers": set()}
        languages, geography = set(), set()
        for key, row in steps.items():
            if row.state == "open":
                issues.append(f"{key} follow up {row.target} — {row.finding}")
            if (self.audit.today - date.fromisoformat(row.checked)).days >= 90:
                issues.append(f"{key} repeat dated expansion search")
            refs = row.evidence.split()
            layers = {records[e][1] for e in refs}
            for ref in refs:
                if records[ref][3] in self.audit.source_issues or records[ref][2] in {"pending", "unavailable"}:
                    issues.append(f"{key} verify expansion evidence {ref}")
            if row.stage != "stop":
                assessed.update(refs)
            if row.state == "bounded" and not row.target.startswith("Scope "):
                issues.append(f"{key} document the scope restriction")
            if row.stage == "stop" and not any(records[e][2] in {"context", "discretion"} for e in refs):
                issues.append(f"{key} ground the stop in substantive evidence")
            if row.stage in markets:
                banks = {" ".join(records[e][5].casefold().split()) for e in refs
                         if records[e][1:3] == ["bank", "context"]}
                if not banks:
                    issues.append(f"{key} cite bank evidence")
                markets[row.stage].update(banks)
            if row.stage == "language":
                if not re.fullmatch("[a-z]{2,3}", row.target) or not self.queries(row):
                    issues.append(f"{key} provide a language code, product and local aliases")
                languages.add(row.target)
            if row.stage == "authority" and not layers.intersection({"law", "guidance", "scheme"}):
                issues.append(f"{key} cite applicable authority")
            if row.stage == "footprint" and row.state == "checked":
                problems, areas = self.footprint(row)
                issues.extend(problems)
                geography.update(data[2] for data in areas.values())
                if "scheme" not in layers:
                    issues.append(f"{key} cite the geographic scope")
            if row.stage == "stop" and any(r.checked > row.checked for r in steps.values()):
                issues.append(f"{key} reassess stop after later searches")
            if row.stage == "mechanism":
                if not leads and row.target == "alternatives":
                    continue
                for lead in row.target.split():
                    if lead not in leads:
                        issues.append(f"{key} unknown mechanism {lead}")
                    mechanisms.add(lead)
            if row.stage == "history":
                history.update(refs)
        if markets["peers"] and not markets["peers"] - markets["domestic"]:
            issues.append("compare an independent peer institution")
        if len(geography) > 1 and len(languages & geography) < 2:
            issues.append("include local aliases for multiple languages in the footprint")
        for lead in sorted(leads.keys() - mechanisms):
            issues.append(f"expand mechanism {lead} — {leads[lead]}")
        issuers = defaultdict(set)
        for e, record in records.items():
            if record[1:3] == ["bank", "context"]:
                issuers[" ".join(record[5].casefold().split())].add(e)
                if e not in assessed:
                    issues.append(f"{e} assess the new bank lead in the expansion record")
        for issuer, refs in issuers.items():
            if len(refs) > 1 and not refs <= history:
                issues.append(f"compare editions or distinguish products for {issuer}: {' '.join(sorted(refs))}")
        return issues

    @staticmethod
    def queries(row):
        product, *aliases = [part.strip() for part in row.search.split("/")]
        if not aliases or any(map(blank, [product, *aliases])):
            return []
        return [f'"{product}" "{alias}"' for alias in aliases]

    def report(self, gap):
        self.b.configuration.summary(gap)
        for key, row in self.steps[gap].items():
            print(key, row.stage, row.state, row.target, "—", row.finding)
            if row.stage == "language":
                for query in self.queries(row):
                    print("  Candidate query", row.target, query)
            if row.stage == "footprint" and row.state == "checked":
                areas = self.footprint(row)[1]
                print("Areas:", len(areas), dict(Counter(v[1] for v in areas.values())), "languages:", len({v[2] for v in areas.values()}),
                      "depth:", dict(Counter(v[3] for v in areas.values())))
        issues = self.tasks(gap)
        plan = self.b.register[gap]
        if plan[3] != "binding" and not self.steps[gap] and not issues:
            print("No expansion record. Reassess after the primary comparison or a new lead.")
        for issue in issues:
            print(" -", issue)
        print("Offline coverage only. No legal conclusion or approval.")
        return not issues
