"""Offline uncertainty, comparison and resolution checks for open banking questions."""
from collections import defaultdict, namedtuple
from datetime import date
from hashlib import sha256
import json
import re

if __package__:
    from .decision_research import blank, same_name
    from .expansion import Expansion
    from .simulation import Simulation
    from .configuration import Configuration
    from .discovery import Discovery, without_records
    from .investigations import Investigations
    from .legal import LegalReview
    from .interpretation import Interpretation
else:
    from decision_research import blank, same_name
    from expansion import Expansion
    from simulation import Simulation
    from configuration import Configuration
    from discovery import Discovery, without_records
    from investigations import Investigations
    from legal import LegalReview
    from interpretation import Interpretation

# An entry can permit or stop a run without naming the plan.
EXPERIMENT = r"\b(?:experiment|trial|pilot|simulat(?:or|ion)|sandbox|test[\s-]+(?:run|bed))s?\b|\bexperimental" \
    r"|\b(?:dry[\s-]+run|proof[\s-]+of[\s-]+concept|prototype)s?\b" \
    r"|\b(?:(?:allow|halt|suspend)(?:s|ed|ing)?|permit(?:s|ted|ting)?|(?:authori[sz]|paus)(?:e|es|ed|ing)|stop(?:s|ped|ping)?|forb[ia]d(?:e|s|den|ding)?|ban(?:s|ned|ning)?)\s+(?:(?:every|all|any|each|an?|the|this|that|these|those|further|more)\s+){0,2}(?:(?!no\b)\w+\s+)?runs?\b"
# "G001 to G008" names each gap in it.
SPAN = re.compile(r"\b([GHIQX])([0-9]{3,})(?:\s*(?:[-–—]|\.\.+)\s*|\s+(?:up\s+)?(?:to|through|until)\s+)(?:\1)?([0-9]{1,4})\b", re.I)


def in_span(key, text):
    for letter, first, last in SPAN.findall(re.sub(r"[*`]", "", text)):
        end = int(first[:-len(last)] + last) if len(last) < len(first) else int(last)
        # A far larger second number is a year or an amount.
        if key[0] == letter.upper() and int(first) <= int(key[1:]) <= end < int(first) + 1000:
            return True
    return False


COMMANDS = {
    "interpret": "compare legal readings, challenge and remaining risks",
    "legal": "review national and shared authority by legal issue",
    "simulation": "assess isolation of unanswered questions for fictional comparisons",
    "expand": "check geographic coverage, new mechanisms and stopping evidence",
    "configuration": "check decision rights and bank comparisons by setting",
    "questions": "inspect independent questions and comparable counterexamples",
    "discover": "find banking mechanisms and challenge the framing",
    "work": "list remaining investigations and documented dependencies",
    "classify": "show uncertainty, blocked work and unaffected scope",
    "sufficiency": "check documentary coverage and stopping criteria",
    "implementations": "show implementation evidence and its limits",
    "hypotheses": "show competing hypotheses and counterexamples",
    "experiments": "inspect experiment designs, provenance and outcomes",
    "resolve": "evaluate resolution route and independent challenge",
}
Plan = namedtuple("Plan", "options study setup steps observe forbidden missing state when record")
Study = namedtuple("Study", "evidence method target capability limits")
RUN_HEADER = ["Run", "Study", "Date", "State", "Reproduced", "Build and scope",
              "Control trace", "Actual result", "Limits"]
KINDS = {"regulation", "scheme", "convention", "behavior", "policy", "legal"}
IMPACTS = {"research", "specification", "implementation", "validation", "compliance"}
STATES = {"unsearched", "incomplete", "silent", "explicit", "binding", "conflict", "inaccessible"}
METHODS = {"sandbox", "reference", "open-source", "integration-test", "support", "controlled", "simulation"}
NEXT = {
    "unsearched": "Start the source search",
    "incomplete": "Complete targeted research",
    "silent": "Pause repeated searches. Compare implementations or design a bounded experiment",
    "explicit": "Check the scope of discretion before recommending a choice",
    "binding": "Apply the external requirement within its scope",
    "conflict": "Reconcile conflicting authorities",
    "inaccessible": "Seek accessible primary evidence or document the access limit",
}


class Blockers:
    def __init__(self, audit):
        self.audit = audit
        self.protocols = (audit.gov / "Experiment-Plans.md").read_text(encoding="utf-8")
        self.register = audit.table("Blocker-Register", "Gap", 9)
        self.reviews = audit.table("Independent-Challenges", "Gap", 7)
        self.options = defaultdict(dict)
        self.plans = defaultdict(dict)
        self.implementations = defaultdict(dict)
        for gap in self.register.keys() | self.reviews.keys():
            if gap not in audit.gaps:
                audit.errors.append(f"{gap} unknown open gap in blocker workflow")
        for gap, row in self.register.items():
            kind, impacts, scope, state, stop, reopen, allowed, author = row
            if (kind not in KINDS or state not in STATES or not set(impacts.split()) <= IMPACTS
                    or any(map(blank, row))):
                audit.errors.append(f"{gap} invalid blocker classification or missing boundary")
        for gap, (reviewer, when, result, revision, challenge, response) in self.reviews.items():
            if (result not in {"passed", "objected"} or not self.valid_date(when)
                    or any(map(blank, (reviewer, challenge, response)))
                    or not re.fullmatch("[a-f0-9]{64}", revision)):
                audit.errors.append(f"{gap} invalid challenge record")
        for name, header, width, prefix, target in (
            ("Competing-Hypotheses", "Hypothesis", 10, "H", self.options),
            ("Implementation-Evidence", "Study", 7, "I", self.implementations),
            ("Experiment-Plans", "Experiment", 12, "X", self.plans),
        ):
            for key, row in audit.table(name, header, width).items():
                gap, *fields = row
                if gap not in audit.gaps or not re.fullmatch(prefix + r"[0-9]{3,}", key):
                    audit.errors.append(f"{key} invalid {header} ID or gap")
                    continue
                if prefix == "X":
                    fields = Plan(*fields)
                elif prefix == "I":
                    fields = Study(*fields)
                target[gap][key] = fields
                if prefix == "X":
                    self.validate_plan(gap, key, fields)
                else:
                    refs = set(fields[0].split())
                    if any(map(blank, fields)) or not refs <= audit.decisions.records[gap].keys():
                        audit.errors.append(f"{key} incomplete or unrelated evidence")
                    if prefix == "I" and fields[1] not in METHODS:
                        audit.errors.append(f"{key} unknown implementation method")

        self.investigations = Investigations(self)
        self.legal = LegalReview(self)
        self.discovery = Discovery(self)
        self.configuration = Configuration(audit)
        self.expansion = Expansion(self)
        self.simulation = Simulation(self)
        self.interpretation = Interpretation(self)
        self.attempts = defaultdict(dict)
        for key, row in audit.table("Resolution-Attempts", "Attempt", 10).items():
            gap, target, when, status, result, fallback, refs, reopen, revision = row
            plan = self.plans[gap].get(target)
            study = self.implementations[gap].get(target)
            question = self.investigations.questions[gap].get(target)
            valid = {"available", "failed"}
            if question:
                valid.add("limited")
            if study and study.method != "simulation":
                valid.add("limited")
            if plan and plan.state == "planned":
                valid.add("authorization")
            if plan and plan.state == "inconclusive":
                valid.add("limited")
            evidence = set(refs.split())
            source = question or study or (plan and self.implementations[gap].get(plan.study))
            if (not re.fullmatch(r"A[0-9]{3,}", key) or any(map(blank, row))
                    or status not in valid or not self.valid_date(when)
                    or not re.fullmatch("[a-f0-9]{64}", revision)
                    or not evidence <= audit.decisions.records[gap].keys()
                    or not source or not evidence.intersection(source.evidence.split())
                    or (plan and plan.when != "-" and when < plan.when)
                    or result.casefold() == fallback.casefold()):
                audit.errors.append(f"{key} invalid resolution attempt, evidence or disposition")
                continue
            previous = self.attempts[gap].get(target)
            if previous and when < previous[0]:
                audit.errors.append(f"{key} attempts must be chronological for {target}")
            self.attempts[gap][target] = row[2:]

    def valid_date(self, value):
        try:
            return date.fromisoformat(value) <= self.audit.today
        except ValueError:
            return False

    def validate_plan(self, gap, key, fields):
        options, study, setup, steps, observe, forbid, inconclusive, state, when, record = fields
        if (any(map(blank, fields[:8])) or study not in self.implementations[gap]
                or not set(options.split()) <= self.options[gap].keys()):
            self.audit.errors.append(f"{key} incomplete plan or cross-gap reference")
        if state == "planned":
            if (when, record) != ("-", "-"):
                self.audit.errors.append(f"{key} planned experiment cannot claim results")
        elif (state not in {"observed", "inconclusive"} or not self.valid_date(when)
              or not re.fullmatch(r"\[\[[^\]]+\]\]", record)
              or blank(self.audit.notes.get(record[2:-2], ""))):
            self.audit.errors.append(f"{key} invalid experiment state, date or evidence note")

        else:
            self.validate_run(key, fields)

    def validate_run(self, key, plan):
        note = self.audit.notes[plan.record[2:-2]]
        runs = []
        active = False
        for line in note.splitlines():
            if not line.startswith("|"):
                active = False
                continue
            cells = [v.strip() for v in line.strip().strip("|").split("|")]
            if cells == RUN_HEADER:
                active = True
            elif active and cells[0] == key:
                runs.append(cells)
        if (len(runs) != 1 or len(runs[0]) != len(RUN_HEADER)
                or runs[0][1:4] != [plan.study, plan.when, plan.state]
                or any(map(blank, runs[0])) or runs[0][4] not in {"yes", "no"}
                or (plan.state == "observed" and runs[0][4] != "yes")):
            self.audit.errors.append(f"{key} needs one matching run record and fault reproduction status")

    def decided(self, gap):
        """Decisions that can permit, limit or stop an experiment for this question. Others leave its evidence alone."""
        keys = {gap, *self.plans[gap], *self.implementations[gap], *self.options[gap], *self.investigations.questions[gap]}
        named = re.compile(r"\b(?:" + "|".join(map(re.escape, sorted(keys))) + r")\b|" + EXPERIMENT, re.I)
        # "Gap 2" is G002.
        named = re.compile(rf"{named.pattern}|\bgap\s+0*{int(gap[1:])}\b", re.I)
        lines = "\n".join(line for line in without_records(self.audit.log).splitlines() if line.strip())
        return [entry for entry in re.split(r"^(?=## )", lines, flags=re.M) if named.search(entry) or any(in_span(key, entry) for key in keys)]

    def work_revision(self, gap):
        inputs = [self.audit.decisions.revision(gap), self.register.get(gap),
                  self.options[gap], self.implementations[gap], self.plans[gap],
                  self.investigations.questions[gap], self.investigations.checks[gap],
                  self.configuration.snapshot(gap), self.expansion.snapshot(gap),
                  self.simulation.snapshot(gap)]
        if gap in self.register and self.register[gap][3] != "binding":
            inputs.append(self.discovery.snapshot(gap))
        if self.investigations.questions[gap]:
            inputs.append(self.investigations.context)
        if self.plans[gap]:
            # Protocol details can live in prose beneath the plan table.
            inputs.extend([self.protocols, self.decided(gap)])
        for _, plan in sorted(self.plans[gap].items()):
            if plan.record != "-":
                inputs.append(self.audit.notes[plan.record[2:-2]])
        return sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()

    def revision(self, gap):
        inputs = [self.work_revision(gap), self.attempts[gap]]
        return sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()

    def work(self, gap):
        tasks = list(dict.fromkeys(self.documentary(gap) + self.investigations.tasks(gap)))
        tasks.extend(self.configuration.tasks(gap))
        tasks.extend(self.simulation.tasks(gap))
        waits = []
        if gap not in self.register:
            return tasks, waits
        kind, _, _, state, *_ = self.register[gap]
        if state == "binding":
            return tasks, waits
        tasks.extend(self.discovery.tasks(gap))
        if state in {"silent", "explicit"} or kind in {"behavior", "convention"}:
            tasks.extend(self.comparison(gap))
        if self.law_only(gap):
            # No program shows what the law says. The recorded reason for deferring a comparison stands for the searches.
            return self.check_attempts(gap, {key for key, q in self.investigations.questions[gap].items()
                                             if q.state in {"investigate", "qualified"}} | self.implementations[gap].keys(),
                                       tasks, waits)
        # A conclusive empirical record needs no speculative search for more targets.
        empirical = kind in {"behavior", "convention"}
        questions = {key for key, q in self.investigations.questions[gap].items()
                     if q.state in {"investigate", "qualified"}}
        if empirical and self.options[gap] and not self.empirical_flags(gap, kind):
            return self.check_attempts(gap, questions, tasks, waits)
        studies = self.implementations[gap]
        plans = self.plans[gap]
        if state == "silent" or empirical:
            for method in ("sandbox", "open-source", "integration-test"):
                if not any(s.method == method for s in studies.values()):
                    tasks.append(f"investigate {method} capability or record a bounded negative search")
        targets = {key for key, study in studies.items() if study.method != "simulation"}
        targets -= {p.study for p in plans.values() if p.state == "observed"}
        targets.update(key for key, plan in plans.items()
                       if plan.state == "inconclusive" or
                       (plan.state == "planned" and (state != "explicit" or empirical)))
        return self.check_attempts(gap, targets | questions, tasks, waits)

    def check_attempts(self, gap, targets, tasks, waits):
        revision = self.work_revision(gap)
        for key in sorted(targets):
            attempt = self.attempts[gap].get(key)
            if not attempt:
                question = self.investigations.questions[gap].get(key)
                if question:
                    action = f"pursue and record primary and alternative routes — {question.next_step}"
                elif key in self.implementations[gap]:
                    action = "check capability and alternatives"
                else:
                    action = "check run prerequisites and alternatives"
                tasks.append(f"{key} {action}")
                continue
            when, status, result, fallback, refs, reopen, digest = attempt
            if digest != revision or (self.audit.today - date.fromisoformat(when)).days >= 90:
                tasks.append(f"{key} reassess stale attempt")
            elif status in {"available", "failed"}:
                tasks.append(f"{key} {status} — pursue {fallback}")
            else:
                waits.append(f"{key} {status} — {result} ({refs}). Revisit when {reopen}")
        return tasks, waits

    def documentary(self, gap):
        records = list(self.audit.decisions.records[gap].values())
        route, flags = self.audit.decisions.document_check(gap, coverage_only=True)
        if gap not in self.register:
            return flags + ["classify the question first"]
        state = self.register[gap][3]
        if state in {"incomplete", "unsearched", "conflict", "inaccessible"}:
            flags.append(NEXT[state])
        if state != "binding" and any(r[2] == "binding" for r in records):
            flags.append("reconcile the binding answer before proceeding")
        if state == "binding" and route != "requirement":
            flags.append("record the applicable requirement")
        if state == "explicit" and not any(r[2] == "discretion" for r in records):
            flags.append("cite affirmative discretion for this question")
        if state == "binding" and any(r[2] == "discretion" for r in records):
            flags.append("split binding and discretionary questions")
        if state == "silent" and any(r[2] == "discretion" for r in records):
            flags.append("reconcile decisive evidence with the silence classification")
        flags.extend(self.legal.tasks(gap))
        flags.extend(self.expansion.tasks(gap))
        return flags

    def law_only(self, gap):
        """A legal question whose comparison was deferred with a reason, and for which nobody planned or tried anything.

        A document that was read before the question became one of law is no trial. Its attempt stays due.
        A question of the kind behavior in it still needs the searches."""
        row = self.simulation.rows.get(gap)
        return (self.register[gap][0] == "legal" and row is not None and row.disposition == "DEFER"
                and not self.simulation.tasks(gap) and not self.plans[gap]
                and all(s.method == "reference" for s in self.implementations[gap].values())
                and all(q.kind != "behavior" for q in self.investigations.questions[gap].values()))

    def comparison(self, gap):
        issues = []
        if len({r[1].casefold() for r in self.options[gap].values()}) < 2:
            issues.append("compare at least two distinct alternatives")
        if self.law_only(gap):
            return issues
        if not self.implementations[gap]:
            issues.append("document implementation evidence")
        covered = {h for plan in self.plans[gap].values() for h in plan.options.split()}
        if not self.plans[gap] or covered != self.options[gap].keys():
            issues.append("design comparable experiments covering every alternative")
        return issues

    def empirical_flags(self, gap, kind):
        # Each counted observation must reproduce the condition on an external
        # implementation. Repeating one institution cannot establish a convention.
        issuers = defaultdict(set)
        for plan in self.plans[gap].values():
            study = self.implementations[gap][plan.study]
            if plan.state != "observed" or study.method not in {"sandbox", "integration-test", "controlled"}:
                continue
            # One study represents one target, even if it cites several documents.
            targets = set()
            for ref in study.evidence.split():
                row = self.audit.decisions.records[gap][ref]
                if row[2] != "context" or row[1] not in {"bank", "operator"}:
                    continue
                targets.add(" ".join(row[5].casefold().split()))
            if len(targets) == 1:
                for hypothesis in plan.options.split():
                    issuers[hypothesis].update(targets)
        required = 2 if kind == "convention" else 1
        if any(len(issuers[h]) < required for h in self.options[gap]):
            return [f"need observations from {required} distinct implementation source(s) per alternative"]
        return []

    def resolution(self, gap):
        if gap not in self.register:
            return "Classify before proceeding", ["missing classification"]
        kind, _, _, state, *_ = self.register[gap]
        route, _ = self.audit.decisions.document_check(gap)
        flags, _ = self.work(gap)
        action = NEXT[state]
        if flags:
            action = "Continue the outstanding investigations before escalation"
        if state != "binding":
            if kind == "legal":
                if not flags:
                    action = "Seek qualified interpretation. Experiments cannot establish legality"
                flags.append("unresolved legal interpretation")
            elif kind in {"behavior", "convention"}:
                if not flags:
                    action = "Evaluate independent observations within their tested scope"
                flags.extend(self.empirical_flags(gap, kind))
            elif state == "silent":
                flags.append("silence cannot authorize a policy or a live experiment")
            elif kind != "policy" or route != "choice":
                flags.append("no documented discretionary policy choice")
        # Observed behavior can be established while legal application is reserved.
        if kind not in {"behavior", "convention"}:
            flags.extend(self.interpretation.tasks(gap))
            if state == "binding":
                flags.extend(self.legal.tasks(gap, deciding=True))
        flags.extend(self.review_flags(gap))
        return action, flags

    def review_flags(self, gap):
        flags = []
        review = self.reviews.get(gap)
        if not review or review[2] != "passed":
            flags.append("independent challenge outstanding")
        elif same_name(self.register[gap][-1], review[0]):
            flags.append("author cannot independently challenge their own work")
        elif any(row[0] > review[1] for row in self.attempts[gap].values()):
            flags.append("challenge predates resolution attempt")
        elif any(p.when > review[1] for p in self.plans[gap].values() if p.when != "-"):
            flags.append("challenge predates experiment")
        elif review[3] != self.revision(gap):
            flags.append("stale independent challenge")
        elif self.register[gap][3] != "binding":
            frames = {k for k, row in self.discovery.entries[gap].items() if row.stage == "reframe" and row.state == "assessed"}
            if not frames.intersection(re.findall(r"\bD[0-9]{3,}\b", review[4])):
                flags.append("independent challenge must test a recorded reframe by D ID")
        return flags

    def report(self, command, gap):
        print(gap, self.audit.gaps[gap][1])
        row = self.register.get(gap)
        if not row:
            print("Missing classification. Complete Blocker-Register first.")
            return False
        kind, impacts, scope, state, stop, reopen, allowed, author = row
        print("Class:", kind, "| Scope:", scope)
        print("Blocked work:", impacts)
        print("Can continue:", allowed)
        if command == "simulation":
            return self.simulation.report(gap)
        if command == "expand":
            return self.expansion.report(gap)
        if command == "configuration":
            return self.configuration.report(gap)
        if command == "discover":
            self.discovery.report(gap)
            flags = self.review_flags(gap)
            if state != "binding":
                flags.extend(self.discovery.tasks(gap))
            print("Challenge revision:", self.revision(gap))
            for flag in flags:
                print(" -", flag)
            return not flags
        if command == "interpret":
            return self.interpretation.report(gap)
        if command == "legal":
            self.legal.report(gap)
            flags = self.legal.tasks(gap, deciding=True)
            for flag in flags:
                print(" -", flag)
            return gap in self.legal.scope and not flags
        if command == "questions":
            self.investigations.report(gap)
            flags = self.investigations.tasks(gap)
            for flag in flags:
                print(" -", flag)
            return bool(self.investigations.questions[gap]) and not flags
        if command in {"work", "resolve"}:
            self.configuration.summary(gap)
            self.simulation.summary(gap)
            for key, q in self.investigations.questions[gap].items():
                if q.state == "qualified":
                    print("Interpretation reserved:", key, q.question, q.next_step)
            tasks, waits = self.work(gap)
            print("Work revision:", self.work_revision(gap))
            for wait in waits:
                print("Dependency:", wait)
            review = self.review_flags(gap)
            for flag in review:
                print("Review:", flag)
            print("CONTINUE" if tasks else "REVIEW REQUIRED" if review else
                  "Indexed investigation and challenge complete. Gap remains open.")
            if command == "work":
                for task in tasks:
                    print(" -", task)
                return not tasks and not review
        if command == "classify":
            print("Documentary status:", state)
            return True
        if command in {"sufficiency", "resolve"}:
            print("Documentary status:", state)
            print("Stop criterion:", stop)
            print("Reopen when:", reopen)
        if command == "sufficiency":
            flags = self.documentary(gap) + self.configuration.tasks(gap)
            if not flags:
                print(NEXT[state])
        elif command == "resolve":
            action, flags = self.resolution(gap)
            print("Next:", action)
            print("Challenge revision:", self.revision(gap))
            if gap in self.reviews:
                print("Challenge:", *self.reviews[gap])
            print("Gap remains open. This report grants no implementation or release authority.")
        else:
            groups = {"hypotheses": self.options, "experiments": self.plans,
                      "implementations": self.implementations}
            rows = groups[command][gap]
            flags = [] if rows else [f"missing {command}"]
            if command == "hypotheses" and len({r[1].casefold() for r in rows.values()}) < 2:
                flags.append("need two distinct alternatives")
            if command == "experiments":
                flags.extend(self.comparison(gap))
            for key, fields in sorted(rows.items()):
                print(key, " | ".join(fields))
                if command == "experiments":
                    method = self.implementations[gap][fields.study].method
                    print("Method:", method, "|", "model only" if method == "simulation" else fields.state)
            if command == "experiments" and rows:
                print("See Experiment-Plans.md for full protocols. A plan is not an observation.")
        for flag in flags:
            print(" -", flag)
        return not flags
