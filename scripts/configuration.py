"""Question-specific decision rights and public market comparisons."""
from collections import defaultdict, namedtuple
import re

if __package__:
    from .decision_research import blank
else:
    from decision_research import blank

Setting = namedtuple("Setting", "role kind scope evidence alternatives outcome forbidden missing")
Comparison = namedtuple("Comparison", "setting evidence market product trigger outcome finding")
KINDS = {"regulation", "scheme", "bank", "customer", "contract", "implementation", "unresolved"}
LAYERS = {"regulation": {"law"}, "scheme": {"scheme"},
          "customer": {"law", "guidance", "scheme"},
          "contract": {"law", "guidance", "bank", "operator"},
          "implementation": {"bank", "implementation", "operator", "standard", "scheme"}}


class Configuration:
    def __init__(self, audit):
        self.audit = audit
        self.settings = defaultdict(dict)
        self.market = defaultdict(dict)
        for key, (gap, *fields) in audit.table("Configuration-Review", "Setting", 10).items():
            s = Setting(*fields)
            if (not re.fullmatch(r"K[0-9]{3,}", key) or gap not in audit.gaps
                    or any(map(blank, fields)) or s.role not in {"primary", "related"}
                    or s.kind not in KINDS or not set(s.evidence.split()) <= audit.decisions.records[gap].keys()):
                audit.errors.append(f"{key} invalid configuration classification or evidence")
                continue
            self.settings[gap][key] = s
        seen = set()
        for key, (gap, *fields) in audit.table("Market-Comparison", "Comparison", 9).items():
            m = Comparison(*fields)
            record = audit.decisions.records[gap].get(m.evidence)
            pair = (m.setting, m.evidence)
            if (not re.fullmatch(r"M[0-9]{3,}", key) or m.setting not in self.settings[gap]
                    or not record or record[1] not in {"bank", "operator"} or record[2] != "context"
                    or any(map(blank, fields)) or pair in seen
                    or not {m.product, m.trigger} <= {"same", "different", "unclear"}
                    or m.outcome not in {"documented", "silent", "conflict", "investigate"}):
                audit.errors.append(f"{key} invalid or duplicate market comparison")
                continue
            seen.add(pair)
            self.market[gap][key] = m

    def snapshot(self, gap):
        return [self.settings[gap], self.market[gap]]

    def banks(self, gap, setting, direct=False):
        issuers, sources = set(), set()
        for m in self.market[gap].values():
            if m.setting != setting or m.outcome in {"investigate", "conflict"}:
                continue
            r = self.audit.decisions.records[gap][m.evidence]
            if r[1] != "bank" or r[3] in self.audit.source_issues:
                continue
            if direct and (m.product, m.trigger, m.outcome) != ("same", "same", "documented"):
                continue
            issuers.add(" ".join(r[5].casefold().split()))
            sources.add(r[3])
        return min(len(issuers), len(sources))

    def tasks(self, gap):
        issues = []
        settings = self.settings[gap]
        records = self.audit.decisions.records[gap]
        questions = self.audit.blockers.investigations.questions[gap]
        linked = set()
        primary = [k for k, row in settings.items() if row.role == "primary"]
        if len(primary) != 1:
            issues.append("classify exactly one primary setting in Configuration-Review")
        plan = self.audit.blockers.register.get(gap)
        for key, s in settings.items():
            refs = [records[r] for r in s.evidence.split()]
            for question in re.findall(r"\bQ[0-9]{3,}\b", s.scope):
                if question not in questions:
                    issues.append(f"{key} unknown question {question} in this gap")
                elif questions[question].state == "qualified" and s.kind != "unresolved":
                    issues.append(f"{key} qualified legal question {question} remains unresolved")
                linked.add(question)
            if s.kind == "bank":
                required = "discretion" if s.role == "primary" else "option:" + key
                if not any(r[2] == required for r in refs):
                    issues.append(f"{key} lacks bank discretion for this specific setting")
                if len({v.strip().casefold() for v in s.alternatives.split("/") if not blank(v)}) < 2:
                    issues.append(f"{key} compare at least two distinct bank options")
            if s.kind in LAYERS and not any(
                    r[1] in LAYERS[s.kind] and r[2] in {"context", "binding", "discretion"} for r in refs):
                issues.append(f"{key} provide applicable {s.kind} evidence")
            if s.role == "primary" and plan:
                if plan[3] == "silent" and s.kind not in {"unresolved", "implementation"}:
                    issues.append(f"{key} silent evidence cannot settle decision rights")
                if plan[3] == "explicit" and s.kind != "bank":
                    issues.append(f"{key} only bank discretion can reach the bank policy choice route")
                if plan[3] == "binding" and (s.kind not in {"regulation", "scheme", "customer", "contract"}
                                              or not any(r[2] == "binding" for r in refs)):
                    issues.append(f"{key} cite the binding requirement for this setting")
                if self.banks(gap, key) < 2:
                    issues.append(f"{key} compare this trigger at two distinct banks")
            if s.kind == "bank" and s.role == "related" and self.banks(gap, key) < 2:
                issues.append(f"{key} compare this bank option at two distinct banks")
        for qid, q in questions.items():
            if q.kind in {"policy", "legal"} and qid not in linked:
                issues.append(f"{qid} classify decision rights in Configuration-Review")
        for key, row in self.market[gap].items():
            if row.outcome in {"conflict", "investigate"}:
                issues.append(f"{key} investigate {row.finding}")
        covered = {m.evidence for m in self.market[gap].values() if m.setting in primary}
        for ref, r in records.items():
            if r[1:3] == ["bank", "context"] and ref not in covered:
                issues.append(f"{ref} assess comparability against the primary setting")
            if r[2].startswith("option:"):
                setting = settings.get(r[2].split(":")[1])
                if not setting or setting.role != "related" or setting.kind != "bank" or ref not in setting.evidence.split():
                    issues.append(f"{ref} link the permission to its named related setting")
        return issues

    def summary(self, gap):
        for key, s in self.settings[gap].items():
            if s.role == "primary" or s.kind == "bank":
                count = self.banks(gap, key)
                direct = self.banks(gap, key, True)
                print(f"{key} {s.role} {s.kind} | banks compared: {count} | direct matches: {direct}")
                if not direct:
                    print("  No direct bank answer recorded for this setting.")

    def report(self, gap):
        issues = self.tasks(gap) + self.audit.blockers.documentary(gap)
        self.summary(gap)
        for key, s in self.settings[gap].items():
            print(key, s.role, s.kind, "|", s.scope, "|", s.evidence)
            print("  Values:", s.alternatives, "| Test:", s.outcome)
            print("  Forbidden:", s.forbidden, "| Inconclusive:", s.missing)
            for mid, m in self.market[gap].items():
                if m.setting == key:
                    r = self.audit.decisions.records[gap][m.evidence]
                    print(" ", mid, r[5], r[4], *m[1:])
            if s.role == "primary" and s.kind == "unresolved":
                issues.append(f"{key} unresolved — no configuration authority")
        for issue in issues:
            print(" -", issue)
        print("Market evidence does not grant permission or approve a bank profile.")
        return not issues
