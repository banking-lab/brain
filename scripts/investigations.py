"""Track independently answerable questions and analytical challenges."""
from collections import defaultdict, namedtuple
import re

if __package__:
    from .decision_research import blank
else:
    from decision_research import blank


Question = namedtuple("Question", "kind state evidence question outcome forbidden missing next_step")
Check = namedtuple("Check", "question plan option case invariant prediction consequence")


class Investigations:
    def __init__(self, blockers):
        self.blockers = blockers
        audit = blockers.audit
        # Shared prose may supply timing, assumptions and review scope outside the rows.
        self.context = [line for name in ("Resolution-Questions", "Counterexample-Checks")
                        for line in (audit.gov / (name + ".md")).read_text(encoding="utf-8").splitlines()
                        if line.strip() and not line.startswith("|")]
        self.questions = defaultdict(dict)
        self.checks = defaultdict(dict)
        for key, (gap, *fields) in audit.table("Resolution-Questions", "Question", 10).items():
            q = Question(*fields)
            refs = q.evidence.split()
            if (not re.fullmatch(r"Q[0-9]{3,}", key) or gap not in audit.gaps
                    or any(map(blank, fields)) or q.kind not in {"legal", "behavior", "financial",
                                                               "operational", "policy", "scheme", "regulation"}
                    or q.state not in {"investigate", "supported", "conditional", "qualified"}
                    or (q.state == "qualified" and q.kind != "legal")
                    or not set(refs) <= audit.decisions.records[gap].keys()):
                audit.errors.append(f"{key} invalid resolution question, state or evidence")
                continue
            self.questions[gap][key] = q
        seen = set()
        for key, (gap, *fields) in audit.table("Counterexample-Checks", "Check", 9).items():
            check = Check(*fields)
            plan = blockers.plans[gap].get(check.plan)
            identity = (gap, check.question, check.plan, check.option, check.case.casefold())
            if (not re.fullmatch(r"C[0-9]{3,}", key) or any(map(blank, fields))
                    or check.question not in self.questions[gap] or not plan
                    or check.option not in plan.options.split() or identity in seen):
                audit.errors.append(f"{key} invalid or duplicate analytical check")
                continue
            seen.add(identity)
            self.checks[gap][key] = check

    def tasks(self, gap):
        b = self.blockers
        tasks = b.legal.tasks(gap)
        review = b.reviews.get(gap)
        if review and review[2] == "objected":
            tasks.append(f"address independent objection and obtain recheck — {review[4]}")
        records = b.audit.decisions.records[gap]
        assigned = {ref for s in b.implementations[gap].values()
                    if s.method != "simulation" for ref in s.evidence.split()}
        for ref, row in sorted(records.items()):
            if row[1] == "implementation" and ref not in assigned:
                tasks.append(f"{ref} inspect and link to a study, including any exclusion")
        questions = self.questions[gap]
        for key, q in questions.items():
            if q.state == "investigate":
                # Both --questions and --work must reopen stale access limits.
                waits = []
                if q.kind == "behavior":
                    b.check_attempts(gap, {key}, [], waits)
                if not waits:
                    tasks.append(f"{key} {q.next_step}")
            if q.state == "supported" and not any(
                    records[ref][2] in {"binding", "context", "discretion"}
                    and (q.kind not in {"legal", "regulation", "scheme"}
                         or (records[ref][1] in {"law", "scheme", "guidance"}
                             and records[ref][2] in {"binding", "discretion"}))
                    for ref in q.evidence.split()):
                tasks.append(f"{key} provide applicable support or narrow the conclusion")
        if gap not in b.register or b.register[gap][3] != "silent":
            return tasks
        considered = assigned | {ref for q in questions.values() for ref in q.evidence.split()}
        for ref, row in sorted(records.items()):
            if (row[1] != "implementation" and row[2] in {"context", "binding", "discretion"}
                    and ref not in considered):
                tasks.append(f"{ref} assess relevance in a question or an external study")
        if len({q.question.casefold() for q in questions.values()}) < 2:
            tasks.append("separate the unresolved question from independently testable consequences")
        if b.register[gap][0] == "legal" and not any(
                q.state == "qualified" and any(records[ref][1] == "law" and
                records[ref][2] in {"binding", "context", "discretion"} for ref in q.evidence.split())
                for q in questions.values()):
            tasks.append("prepare the precise qualified review question with applicable law")
        if not any(q.state in {"supported", "conditional"} for q in questions.values()):
            tasks.append("identify independently supported or conditional outcomes")
        groups = defaultdict(set)
        for check in self.checks[gap].values():
            groups[check.question, check.plan, check.case, check.invariant].add(check.option)
        for key, plan in b.plans[gap].items():
            options = set(plan.options.split())
            comparisons = [(case, covered) for (_, p, case, _), covered in groups.items() if p == key]
            if not comparisons:
                tasks.append(f"{key} challenge every alternative on the same question, case and invariant")
            for case, covered in comparisons:
                if options - covered:
                    tasks.append(f"{key} {case} missing comparisons for {' '.join(sorted(options - covered))}")
        return tasks

    def report(self, gap):
        for key, q in sorted(self.questions[gap].items()):
            print(key, q.kind, q.state, q.question, "|", q.evidence)
            print("  Outcome:", q.outcome, "| Forbidden:", q.forbidden)
            print("  Inconclusive:", q.missing, "| Next:", q.next_step)
        for key, check in sorted(self.checks[gap].items()):
            print(key, " | ".join(check))
