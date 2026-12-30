"""Assess whether a residual uncertainty can be isolated in a fictional comparison."""
from collections import defaultdict, namedtuple
import re

if __package__:
    from .decision_research import blank
    from .review import case_rows, example_notes
else:
    from decision_research import blank
    from review import case_rows, example_notes

Assessment = namedtuple("Assessment", "setting disposition rule plan variants fixed boundary forbidden missing")
EXPERIMENT = "EXPERIMENTAL_CONFIGURABLE"


class Simulation:
    def __init__(self, blockers):
        self.b = blockers
        self.rows = {}
        self.profiles = defaultdict(list)
        audit = blockers.audit
        header = ["Setting", "Run", "Bank", "Profile version", "Scope", "Variant"]
        for name, body in audit.notes.items():
            active = False
            for line in body.splitlines():
                if not line.startswith("|"):
                    active = False
                    continue
                cells = [v.strip() for v in line.strip().strip("|").split("|")]
                if cells == header:
                    active = True
                elif active and not cells[0].startswith("-"):
                    if len(cells) != len(header) or any(map(blank, cells)):
                        audit.errors.append(f"{name} malformed experimental profile")
                    else:
                        self.profiles[cells[0]].append(cells[1:])
        for gap, fields in audit.table("Simulation-Review", "Gap", 10).items():
            row = Assessment(*fields)
            if (gap not in blockers.register or row.disposition not in {"DEFER", EXPERIMENT}
                    or any(map(blank, (row.boundary, row.forbidden, row.missing)))
                    or row.setting not in blockers.configuration.settings[gap]):
                audit.errors.append(f"{gap} invalid simulation assessment")
                continue
            self.rows[gap] = row

        selected = {r.setting for r in self.rows.values() if r.disposition == EXPERIMENT}
        for setting in self.profiles.keys() - selected:
            audit.errors.append(f"{setting} experimental profile without a simulation assessment")

    def snapshot(self, gap):
        row = self.rows.get(gap)
        return [row, self.profiles.get(row.setting, [])] if row else None

    def profile_tasks(self, setting, variants, cases):
        issues = []
        seen, versions = set(), set()
        groups = defaultdict(set)
        for run, bank, version, scope, variant in self.profiles.get(setting, []):
            if (run, bank) in seen or version in versions:
                issues.append(f"{setting} duplicate bank selection or profile version")
            seen.add((run, bank))
            versions.add(version)
            groups[bank, scope].add(variant)
            if not any(version in c[2].split() and set(c[3].split()) & variants.keys() == {variant}
                       for c in cases):
                issues.append(f"{version} needs its variant in a public case")
        if not groups or any(group != set(variants) for group in groups.values()):
            issues.append(f"{setting} compare every variant within the same bank and scope")
        return issues

    def tasks(self, gap):
        plan = self.b.register.get(gap)
        row = self.rows.get(gap)
        if not plan or plan[3] != "silent":
            return ["reassess the simulation after reclassification"] if row else []
        if not row:
            return ["assess isolation in Simulation-Review or document why to defer"]
        settings = self.b.configuration.settings[gap]
        setting = settings[row.setting]
        # A technical capability can remain unproved. Never make it selectable.
        deferred_capability = row.disposition == "DEFER" and setting.kind == "implementation"
        if setting.role != "primary" or (setting.kind != "unresolved" and not deferred_capability):
            return ["only the unresolved primary setting can be isolated"]
        if row.disposition == "DEFER":
            return [] if all(x == "-" for x in row[2:6]) else ["remove variants from deferred assessment"]

        issues = []
        protected = {k for k, s in settings.items() if s.kind in {"regulation", "scheme", "customer"}}
        if set(row.fixed.split()) != protected or not protected:
            issues.append("identify every fixed obligation and customer control")
        audit = self.b.audit
        rule = audit.matrix.get(row.rule)
        scope = audit.gaps[gap][0].split()
        if not rule or (row.rule not in scope and "*" not in scope) or rule[1] != "policy":
            return issues + ["link a scoped simulation policy without changing an external rule"]
        experiment = self.b.plans[gap].get(row.plan)
        if (not experiment or experiment.study not in self.b.implementations[gap]
                or self.b.implementations[gap][experiment.study].method != "simulation"):
            return issues + ["link an isolated simulation plan in this gap"]
        pairs = row.variants.split()
        if not all(re.fullmatch(r"[A-Z][A-Z_0-9]*=H[0-9]{3,}", pair) for pair in pairs):
            return issues + ["use NAME=Hypothesis pairs"]
        variants = dict(pair.split("=") for pair in pairs)
        if (len(pairs) < 2 or len(pairs) != len(variants) or len(set(variants.values())) != len(pairs)
                or set(variants) & {"DEFAULT", "AUTO", "LIVE", "PRODUCTION"}):
            issues.append("use distinct explicit alternatives without a default")
        cases = [cells for note in example_notes(rule[-1]) for _, cells in case_rows(audit.notes.get(note, ""))
                 if len(cells) == 6 and row.rule in cells[1].split() and "outcome" in cells[0].split()]
        issues.extend(self.profile_tasks(row.setting, variants, cases))
        for label, hypothesis in variants.items():
            if hypothesis not in experiment.options.split() or hypothesis not in self.b.options[gap]:
                issues.append(f"{label} is outside the comparison plan")
            token = r"\b" + re.escape(label) + r"\b"
            if not re.search(token, audit.drafts[row.rule][1]) or not any(
                    re.search(token, " ".join(c[2:4])) and not any(map(blank, c[2:])) for c in cases):
                issues.append(f"{label} needs a rule and public outcome with forbidden and inconclusive effects")
        return issues

    def summary(self, gap):
        row = self.rows.get(gap)
        if row:
            print("Simulation assessment:", row.setting, row.disposition, row.rule, row.variants)
            print("Boundary:", row.boundary)
            print("Forbidden:", row.forbidden)
            print("Inconclusive:", row.missing)

    def report(self, gap):
        self.summary(gap)
        tasks = self.b.documentary(gap) + self.b.configuration.tasks(gap) + self.tasks(gap)
        if gap in self.rows and self.rows[gap].disposition == EXPERIMENT:
            tasks.extend(self.b.comparison(gap))
            tasks.extend(self.b.investigations.tasks(gap))
            tasks.extend(self.b.discovery.tasks(gap))
        for issue in dict.fromkeys(tasks):
            print(" -", issue)
        print("Assessment only. No execution, production permission, compliance decision or builder approval.")
        return gap in self.rows and not tasks
