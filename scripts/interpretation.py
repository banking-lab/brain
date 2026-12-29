"""Review competing readings without turning a research view into permission."""
from collections import defaultdict, namedtuple
from datetime import date
from hashlib import sha256
import json
import re

if __package__:
    from .decision_research import blank, same_name
else:
    from decision_research import blank, same_name

Opinion = namedtuple("Opinion", "issues state author facts reasoning rival test contract risk referral")
Challenge = namedtuple("Challenge", "reviewer checked result revision objection response")
DIRECT = {"mandatory": "binding", "prohibited": "binding", "permitted-discretion": "discretion"}
RESERVED = {"contract-dependent", "reasoned", "qualified-review", "evidence-unavailable"}


class Interpretation:
    def __init__(self, blockers):
        self.b = blockers
        audit = blockers.audit
        self.rows = defaultdict(dict)
        self.challenges = defaultdict(dict)
        for key, (gap, *values) in audit.table("Legal-Opinions", "Question/area", 12).items():
            row = Opinion(*values)
            if (key not in self.expected(gap) or any(map(blank, values))
                    or row.state not in DIRECT.keys() | RESERVED
                    or sorted(row.issues.split()) != sorted(self.expected(gap)[key])
                    or row.reasoning.casefold() == row.rival.casefold()):
                audit.errors.append(f"{key} invalid interpretation, issues or alternative")
                continue
            qid, area = key.split("/")
            refs = {ref for issue in row.issues.split()
                    if (finding := blockers.legal.findings[gap].get(f"{qid}/{issue}/{area}"))
                    for ref in finding.refs.split()}
            cited = set(re.findall(r"\bE[0-9]{3,}\b", " ".join(values)))
            if not cited <= refs:
                audit.errors.append(f"{key} opinion cites evidence outside its findings")
                continue
            self.rows[gap][key] = row
        for key, (gap, *values) in audit.table("Opinion-Challenges", "Review", 8).items():
            row = Challenge(*values)
            try:
                checked = date.fromisoformat(row.checked)
            except ValueError:
                checked = None
            if (gap not in blockers.legal.scope or any(map(blank, values))
                    or not checked or checked > audit.today or row.result not in {"challenged", "revise"}
                    or not re.fullmatch("[a-f0-9]{64}", row.revision)
                    or row.revision in self.challenges[gap]):
                audit.errors.append(f"{key} invalid or duplicate opinion challenge")
                continue
            self.challenges[gap][row.revision] = row

    def expected(self, gap):
        groups = defaultdict(list)
        if gap in self.b.legal.scope:
            for key in self.b.legal.expected(gap):
                qid, issue, area = key.split("/")
                groups[f"{qid}/{area}"].append(issue)
        return groups

    def revision(self, gap):
        # Decision revision includes the scenario, legal findings, evidence and affected drafts.
        data = [self.b.audit.decisions.revision(gap), self.b.investigations.questions[gap],
                self.rows[gap], self.b.simulation.snapshot(gap)]
        return sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()

    def tasks(self, gap):
        if gap not in self.b.legal.scope:
            return []
        tasks = []
        for key in self.expected(gap):
            row = self.rows[gap].get(key)
            if not row:
                tasks.append(f"{key} missing interpretation")
                continue
            if row.state in RESERVED:
                tasks.append(f"{key} {row.state} — {row.referral}")
                continue
            qid, area = key.split("/")
            for issue in row.issues.split():
                finding = self.b.legal.findings[gap].get(f"{qid}/{issue}/{area}")
                refs = self.b.legal.authorities[gap]
                records = self.b.audit.decisions.records[gap]
                if not (finding and finding.state == "supported" and any(
                        ref in refs and refs[ref].area == area and records[ref][2] == DIRECT[row.state]
                        for ref in finding.refs.split())):
                    tasks.append(f"{key} {issue} lacks matching direct support for {row.state}")
        review = self.challenges[gap].get(self.revision(gap))
        if not review:
            tasks.append("missing or stale independent legal challenge")
        elif any(same_name(o.author, review.reviewer) for o in self.rows[gap].values()):
            tasks.append("author cannot challenge own interpretation")
        elif review.result == "revise":
            tasks.append("independent objection remains open")
        return tasks

    def summary(self, gap):
        print(gap, "research positions:", ", ".join(
            f"{key} {row.state}" for key, row in sorted(self.rows[gap].items())) or "missing")
        sim = self.b.simulation.rows.get(gap)
        print("Simulation design:", f"{sim.setting} {sim.disposition} {sim.variants}" if sim
              else "no recorded setting", "| no execution or legal authority inferred")

    def report(self, gap):
        if gap not in self.b.legal.scope:
            print("No declared legal scope")
            return False
        self.summary(gap)
        for key, row in sorted(self.rows[gap].items()):
            print(key, row.issues, "|", row.facts)
            qid, area = key.split("/")
            for issue in row.issues.split():
                finding = self.b.legal.findings[gap].get(f"{qid}/{issue}/{area}")
                if finding:
                    print(" ", issue, finding.state, finding.refs)
            for field in ("reasoning", "rival", "test", "contract", "risk", "referral"):
                print(" ", field, getattr(row, field))
        revision = self.revision(gap)
        print("Opinion revision:", revision)
        review = self.challenges[gap].get(revision)
        if review:
            print("Independent research challenge:", review.result, review.objection, "|", review.response)
        flags = self.b.legal.tasks(gap, deciding=True) + self.tasks(gap)
        for flag in flags:
            print(" -", flag)
        print("Research only. No qualified sign-off, policy choice or release.")
        return not flags
