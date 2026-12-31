"""Let a rule move on for design with a careful result that the owner picked. Never confirm it legally."""
from collections import defaultdict, namedtuple
from datetime import date
from hashlib import sha256
import json
import re

if __package__:
    from .decision_research import blank, same_name
else:
    from decision_research import blank, same_name

NOTE = "Careful-Results"
Result = namedtuple("Result", "gap question rules result careful overturned author")
KEY = r"LR[0-9]{3,}"
REASON = "careful result, not legally confirmed"
MARK = re.compile(r"Not legally confirmed \((" + KEY + r"(?: " + KEY + r")*)\)")
PICK = re.compile(r"^- Owner picked (" + KEY + r") for ([A-Z][A-Z0-9-]*(?: [A-Z][A-Z0-9-]*)*) ([0-9a-f]{64})$", re.M)
# The reason stands before the old line, as in "- Withdrawn 2026-01-01, a ruling answers the question. Owner picked ...".
WITHDRAWN = re.compile(r"^- Withdrawn(.*?)Owner picked (" + KEY + r") for (.*?) ([0-9a-f]{64})", re.M)
# Readers do not see a comment, take a code block for an example and see a formula for lines between two $$, but a search for record lines finds both.
HIDDEN = re.compile(r"^ {0,3}(?:```|~~~|<[!?/a-zA-Z])|<(?:!--|/?[a-zA-Z][^>\n]*>)|%%|\$\$", re.M)
# A written position that rests on read law and leaves the question open.
UNSETTLED = {"reasoned", "qualified-review", "contract-dependent"}


class Careful:
    def __init__(self, audit):
        self.audit = audit
        self.rows = {}
        self.marks = {rid: set(" ".join(MARK.findall(text)).split()) for rid, (_, text) in audit.drafts.items()}
        found = audit.table(NOTE, "Result", 8) if (audit.gov / f"{NOTE}.md").exists() else {}
        for key, values in found.items():
            row = Result(*values)
            rules = row.rules.split()
            legal = audit.blockers.legal
            if (not re.fullmatch(KEY, key) or any(map(blank, values)) or row.gap not in audit.gaps
                    or row.gap not in legal.scope or row.question not in audit.blockers.interpretation.expected(row.gap)
                    or len(set(rules)) != len(rules) or not set(rules) <= audit.defs.keys()):
                audit.errors.append(f"{key} invalid careful result, open gap, legal question or rule")
                continue
            affected = set(audit.gaps[row.gap][0].split())
            if "*" not in affected and not set(rules) <= affected:
                audit.errors.append(f"{key} names a rule that {row.gap} does not affect")
                continue
            if any(o.question == row.question and set(o.rules.split()) & set(rules) for o in self.rows.values()):
                audit.errors.append(f"{key} gives a rule a second careful result for {row.question}")
                continue
            self.rows[key] = row
        hidden = HIDDEN.search(re.sub(r"`[^`\n]+`", "", audit.log))
        if hidden:
            audit.errors.append(f"Decision-Log.md holds a code block, a formula, a comment, an HTML tag or a link in angle brackets ({hidden[0].strip()}). "
                                "A pick or an approval in it would count unseen, so write plain text")
        for reason, key, _, _ in WITHDRAWN.findall(audit.log):
            if len(re.findall(r"[^\W\d_]{2,}", reason)) < 2:
                audit.errors.append(f"The withdrawn pick of {key} gives no reason. Name the law or ruling that answers the question, "
                                    "or say what replaced the pick, before 'Owner picked'")
        lines = PICK.findall(audit.log)
        picks = [key for key, _, _ in lines]
        # Taking the row and the mark out must not make an unanswered question look answered.
        for key in sorted(set(picks) - self.rows.keys()):
            audit.errors.append(f"{key} was picked and has no valid row. Put the row and the mark back, or start the pick line "
                                "with '- Withdrawn' and name the law or ruling that answers the question")
        for key, rules, _ in lines:
            left = sorted(set(rules.split()) - set(self.rows[key].rules.split())) if key in self.rows else []
            if left:
                audit.errors.append(f"{key} was picked for {' '.join(left)}, which its row no longer names. Put the rule and its mark "
                                    "back, or withdraw the pick, name what answers the question for that rule and ask for a new pick")
        for key in sorted({k for k in picks if picks.count(k) > 1}):
            audit.errors.append(f"{key} has more than one pick. Start each older line with '- Withdrawn' and give the reason")
        for rid, marks in self.marks.items():
            carried = {key for key, row in self.rows.items() if rid in row.rules.split()}
            for key in sorted(marks ^ carried):
                audit.errors.append(f"{rid} must carry the mark Not legally confirmed ({key}) exactly when {key} names it")
            # The mark blocks a release by itself, so a gap that disappears cannot confirm the rule.
            for key in sorted(marks):
                audit.blocks[rid].add(self.reason(key))

    @staticmethod
    def reason(key):
        return f"{key} {REASON}"

    def revision(self, key):
        """Cover the picked text, its question and the law that was read for it."""
        row = self.rows[key]
        blockers = self.audit.blockers
        qid, area = row.question.split("/")
        findings = {k: v for k, v in blockers.legal.findings[row.gap].items()
                    if k.startswith(qid + "/") and k.endswith("/" + area)}
        question = blockers.investigations.questions[row.gap].get(qid)
        data = [key, row, question, findings, blockers.interpretation.rows[row.gap].get(row.question)]
        return sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()

    def shown(self, key):
        """The entry with the pick must quote the result, so that the owner saw these words."""
        words = "“" + " ".join(self.rows[key].result.split()) + "”"
        return any(words in " ".join(entry.split()) for entry in re.split(r"^(?=## )", self.audit.log, flags=re.M)
                   if key in {k for k, _, _ in PICK.findall(entry)})

    def picked(self, key):
        return (key, self.rows[key].rules, self.revision(key)) in PICK.findall(self.audit.log)

    def unfinished(self, gap, question):
        """Say why this question may not have a careful result. Only finished research without an answer may."""
        a, b = self.audit, self.audit.blockers
        qid, area = question.split("/")
        q = b.investigations.questions[gap].get(qid)
        kind, _, _, state, *_ = b.register.get(gap, ["-"] * 4)
        if not q or q.kind not in {"legal", "regulation"}:
            return ["is no open legal question"]
        if kind not in {"legal", "regulation"}:
            return [f"belongs to a gap of the class {kind}, so give the legal question a gap of its own"]
        flags = []
        if q.state == "supported" or state in {"binding", "explicit"} or a.decisions.assessments.get(gap, ["-"])[0] == "requirement":
            flags.append("the law gives an answer, so apply it")
        elif q.state != "qualified":
            flags.append(f"research is not finished, the question is {q.state}")
        if state not in {"silent", "binding", "explicit"}:
            flags.append(f"the search of documents is {state}")
        findings = {k: v for k, v in b.legal.findings[gap].items()
                    if k.startswith(qid + "/") and k.endswith("/" + area)}
        # One answered issue is enough, or the result could contradict clear law without anybody noticing.
        flags += [f"the law answers {k}, so apply it and split the question" for k, f in sorted(findings.items())
                  if f.state == "supported"]
        records = a.decisions.records[gap]
        for key, finding in sorted(findings.items()):
            if finding.state != "supported" and any(records[r][2] in {"binding", "discretion"} for r in finding.refs.split()):
                flags.append(f"{key} cites a deciding source, so reconcile it first")
        opinion = b.interpretation.rows[gap].get(question)
        if not opinion:
            flags.append("no written legal position")
        elif opinion.state not in UNSETTLED:
            flags.append(f"the legal position is {opinion.state}")
        # A gap in the search can hide the answer, whichever question or country it is filed under.
        flags.extend(b.documentary(gap) + b.investigations.tasks(gap))
        attempt = b.attempts[gap].get(qid)
        if not attempt or attempt[1] != "limited":
            flags.append("no recorded end of the search")
        elif attempt[-1] != b.work_revision(gap) or (a.today - date.fromisoformat(attempt[0])).days >= 90:
            flags.append("the recorded end of the search is stale")
        flags.extend(b.review_flags(gap))
        review = b.interpretation.challenges[gap].get(b.interpretation.revision(gap))
        if not review or review.result != "challenged":
            flags.append("no current independent challenge of the legal position")
        elif opinion and same_name(opinion.author, review.reviewer):
            flags.append("author cannot challenge own interpretation")
        return list(dict.fromkeys(flags))

    def open_questions(self, gap):
        """List what a rule of this gap needs. A question that is not legal can have no careful result.

        A conditional answer on behavior or money holds under its stated condition. A conditional policy
        or scheme question still waits for somebody's choice or proof.
        """
        b = self.audit.blockers
        needed = []
        for qid, q in sorted(b.investigations.questions[gap].items()):
            if q.kind in {"legal", "regulation"}:
                needed += [k for k in b.interpretation.expected(gap) if k.startswith(qid + "/")] or [qid]
            elif q.state in {"investigate", "qualified"} or q.state != "supported" and q.kind in {"policy", "scheme"}:
                needed.append(qid)
        return needed

    def check(self, rid, gap):
        """Return the results that carry one rule past one gap for design, and what is still missing."""
        results, missing = [], []
        needed = self.open_questions(gap)
        if not needed:
            missing.append("no recorded question")
        for question in needed:
            key = next((k for k, row in self.rows.items() if row.question == question and row.gap == gap
                        and rid in row.rules.split()), None)
            if not key:
                q = self.audit.blockers.investigations.questions[gap][question.split("/")[0]]
                if q.state != "supported":
                    missing.append(f"{question} has no careful result")
                continue
            results.append(key)
            missing += [f"{key} {question} {flag}" for flag in self.unfinished(gap, question)]
            row, b = self.rows[key], self.audit.blockers
            review = b.interpretation.challenges[gap].get(b.interpretation.revision(gap))
            challengers = {b.reviews[gap][0]} if gap in b.reviews else set()
            challengers |= {review.reviewer} if review else set()
            missing += [f"{key} was prepared by {name}, who challenged this gap" for name in sorted(challengers)
                        if same_name(row.author, name)]
            if not self.picked(key):
                missing.append(f"{key} not picked by the owner in its present text")
            elif not self.shown(key):
                missing.append(f"{key} was picked in an entry that does not quote its result word for word between “ and ”")
        if not results and not missing:
            missing.append("no careful result")
        return results, missing

    def design(self, rid, scope):
        """Take only the reasons away that a picked result covers. Every other release check still counts."""
        a = self.audit
        revision, reasons = a.readiness(rid)
        used, open_gaps, missing = defaultdict(set), set(), []
        pairs = sorted((gap, r) for r in scope for gap in a.blocks[r] & a.gaps.keys())
        for gap, r in pairs:
            results, flags = self.check(r, gap)
            if flags:
                open_gaps.add(gap)
                missing += [f"{r} {gap} {flag}" for flag in flags]
            else:
                for key in results:
                    used[key].add(r)
        covered = {f"{r} {gap}" for gap, r in pairs if not self.check(r, gap)[1]}
        covered |= {f"{r} {self.reason(key)}" for key, rules in used.items() for r in rules}
        covered |= {f"{gap} research incomplete — run --decision {gap}" for gap, _ in pairs if gap not in open_gaps}
        return revision, [r for r in reasons if r not in covered] + missing, sorted(used)

    def report(self, rid, scope):
        revision, reasons, used = self.design(rid, scope)
        print(rid, revision)
        for key in sorted(set().union(*(self.marks[r] for r in scope)) | set(used)):
            row = self.rows[key]
            print(f"NOT LEGALLY CONFIRMED: {key} for {row.question} ({row.gap}), used by {row.rules}. {row.result}")
            print(f"  Pick line: - Owner picked {key} for {row.rules} {self.revision(key)}", "| picked" if self.picked(key) else "| not picked")
            print("  Overturned by:", row.overturned)
        if reasons:
            print("DESIGN BLOCKED\n" + "\n".join(reasons))
        elif used:
            print("Design may use this set with the results above. Their questions stay open, and a lawyer checks them before any real use.")
        else:
            print("No careful result in this set. The release check applies.")
        print("This is no release check. Run --ready", rid)
        return not reasons
