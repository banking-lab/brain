"""Assess conditional drafts, simulation boundaries and legal coverage separately."""
from collections import namedtuple

if __package__:
    from .careful import REASON
    from .decision_research import blank
    from .review import case_rows, example_notes, incomplete
    from .simulation import EXPERIMENT
else:
    from careful import REASON
    from decision_research import blank
    from review import case_rows, example_notes, incomplete
    from simulation import EXPERIMENT


Boundary = namedtuple("Boundary", "questions mode anchor variable observation forbidden missing")


class Dimensions:
    def __init__(self, audit):
        self.audit = audit
        self.rows = {}
        b = audit.blockers
        for key, values in audit.table("Readiness-Dimensions", "Gap/rule", 8).items():
            gap, _, rid = key.partition("/")
            row = Boundary(*values)
            if (any(map(blank, values)) or row.mode not in {"fixed", "profile", "input"}
                    or rid not in audit.matrix or gap not in audit.blocks[rid]
                    or gap not in audit.gaps or gap not in b.register
                    or not set(row.questions.split()) <= b.investigations.questions[gap].keys()):
                audit.errors.append(f"{key} invalid readiness boundary or question")
                continue
            sim = b.simulation.rows.get(gap)
            selected = bool(sim and sim.disposition == EXPERIMENT and sim.rule == rid)
            if selected != (row.mode == "profile") or (
                    row.mode != "fixed" and audit.matrix[rid][1] != "policy"):
                audit.errors.append(f"{key} mode conflicts with rule or simulation assessment")
                continue
            matches = [n for note in example_notes(audit.matrix[rid][-1]) for n, cells in case_rows(audit.notes.get(note, ""))
                       if not incomplete(cells) and "outcome" in cells[0].split()
                       and rid in cells[1].split() and row.anchor in cells[2]]
            if len(matches) != 1:
                audit.errors.append(f"{key} identify one indexed public outcome trigger")
                continue
            self.rows[gap, rid] = row

    def report(self, rule, scope):
        a = self.audit
        b = a.blockers
        pairs = sorted((flag, rid) for rid in scope for flag in a.blocks[rid] if flag in a.gaps)
        gaps = sorted({gap for gap, _ in pairs})
        missing = [rid for rid in sorted(scope) if rid not in a.missing or a.missing[rid]]
        defects = sorted(f"{rid} {flag}" for rid in scope for flag in a.blocks[rid]
                         if flag not in a.gaps and flag.split()[0] not in a.source_issues
                         and not flag.endswith(REASON))
        absent = [f"{gap}/{rid}" for gap, rid in pairs if (gap, rid) not in self.rows]
        print("Specification completeness:", "INCOMPLETE" if missing or defects or absent else
              "CONDITIONAL" if pairs else "INDEXED")
        print(f"Required public case tags: {len(scope)-len(missing)}/{len(scope)} rules. Inspect prose separately.")
        for problem in defects:
            print(" -", problem)
        for rid in sorted(scope):
            for key in sorted(a.careful.marks.get(rid, ())):
                print(f"NOT LEGALLY CONFIRMED: {rid} follows {key} | --design", rule)
        for key in absent:
            print(" - unassessed boundary", key)

        issues = []
        for gap in gaps:
            issues.extend(f"{gap} {flag}" for flag in b.simulation.tasks(gap))
            if any(row.mode == "profile" for (g, rid), row in self.rows.items()
                   if g == gap and rid in scope):
                issues.extend(f"{gap} {flag}" for flag in b.comparison(gap))
        issues.extend(f"missing operational case {tag}" for tag, cases in a.control_cases(rule).items()
                      if not cases)
        modes = {self.rows[p].mode for p in pairs if p in self.rows}
        print("Simulation readiness:", "INCOMPLETE" if issues or absent or missing or defects else
              "DESIGN ONLY" if modes else "UNASSESSED")
        for pair in pairs:
            if pair in self.rows:
                row = self.rows[pair]
                print(" ", *pair, row.mode, "|", row.variable, "|", row.observation)
                print("  Forbidden:", row.forbidden, "| Inconclusive:", row.missing)
        for issue in issues:
            print(" -", issue)
        print("Execution authority and runtime results are not established by this report.")

        assessed = bool(gaps)
        if not gaps:
            print("Regulatory certainty: UNASSESSED here. Check applicable authorities manually.")
        for gap in gaps:
            if gap not in b.legal.scope:
                assessed = False
                print("Regulatory certainty:", gap, "UNASSESSED")
                continue
            if set(b.legal.expected(gap)) - b.legal.findings[gap].keys():
                assessed = False
            flags = b.legal.tasks(gap, deciding=True)
            # Include the additional opinion gate when the legal interpretation workflow is installed.
            if hasattr(b, "interpretation"):
                flags.extend(b.interpretation.tasks(gap))
            print("Regulatory certainty:", gap, "OPEN" if flags else "SUPPORTED IN RECORDS",
                  "| --legal", gap, "| --decision", gap)
            for flag in flags:
                print(" -", flag)
        _, reasons = a.readiness(rule)
        print("Release:", "BLOCKED" if reasons else "Check human authorization", "| --ready", rule)
        # A completed assessment can explicitly record open legal issues.
        complete = assessed and not (issues or absent or missing or defects)
        print("Assessment records:", "COMPLETE" if complete else "INCOMPLETE",
              "| report status only, never a release check")
        return complete
