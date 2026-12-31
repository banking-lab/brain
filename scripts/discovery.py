"""Find related vault passages before deciding a research question is exhausted."""
from collections import defaultdict, namedtuple
import re

if __package__:
    from .decision_research import RULE, blank
else:
    from decision_research import RULE, blank

# A search vocabulary, never an assertion that a control applies.
MECHANISMS = {
    "reservation": (r"reserv\w*|earmark\w*|holds?|capacity|available balance",
                    "Which resource is held, by whom, and what releases each hold?"),
    "identity": (r"duplicat\w*|replay\w*|retr(?:y|ies)|idempoten\w*",
                 "Is this the same instruction, a replay or a genuinely distinct order?"),
    "sequencing": (r"concurr\w*|atomic\w*|serializ\w*|simultaneous|race",
                   "Which event wins at equality, after restart or across channels?"),
    "limits": (r"limits?|thresholds?|ceiling|headroom|quotas?",
               "Where does the decision change if the amount, period or limit version varies?"),
    "investigation": (r"inquir\w*|investigat\w*|pacs\.028|non-delivery|status request",
                      "Can authoritative evidence change the decision before the next order?"),
    "settlement": (r"settle\w*|netting|liquidity|finality|prefund\w*",
                   "Separate the customer's position from interbank commitment and finality."),
    "reconciliation": (r"reconcil\w*|suspense|exposure|journal\w*",
                       "Which records prove the outcome and who bears any residual exposure?"),
    "authority": (r"consent|mandate\w*|entitlement\w*|authori[sz]\w*",
                  "What changes before and after consent, receipt or delegation?"),
}
STOP = set("with from will where when have that this then than into must only after before "
           "which what their would under same order payment bank evidence scope rule".split())
Lead = namedtuple("Lead", "stage topic note anchor evidence assumption finding state")


def words(text):
    return set(re.findall(r"[a-z]{4,}", text.casefold())) - STOP


# Search by the effect on value, including terms a sibling product may use.
EFFECTS = {
    "recover value": r"reject\w*|refund\w*|recall\w*|reimburs\w*|chargebacks?|clawbacks?|recredit\w*|reversal\w*|compensat\w*|returns? of funds|forced transfer\w*",
    "restrict access": r"freez\w*|frozen|earmark\w*|reservations?|locks?|encumber\w*|holds?",
    "commit value": r"finality|settles?|settlement|booked|irrevocable|retirement|redeem\w*",
}


# Only these exact forms. "Owner approved X001 on the build ..." also ends with a digest and permits a run.
RECORD = re.compile(r"^- (Withdrawn .*)?(?:(?:Owner approved|Independent review passed) " + RULE
                    + r"|Owner picked LR[0-9]{3,} for " + RULE + "(?: " + RULE + r")*) [0-9a-f]{64}[ \t]*$", re.M)


def without_records(log):
    """The log without the lines that approve a rule, pass a review or pick a result. None of them is evidence. A reason for a withdrawal and the line numbers stay."""
    return RECORD.sub(lambda line: line[1] or "", log)


class Discovery:
    def __init__(self, b):
        self.b = b
        self.entries = defaultdict(dict)
        self.cache = {}
        self.notes = dict(b.audit.notes, **{"Decision-Log": without_records(b.audit.log)})
        for key, (gap, *fields) in b.audit.table("Discovery-Review", "Lead", 10).items():
            row = Lead(*fields)
            if (gap not in b.audit.gaps or not re.fullmatch(r"D[0-9]{3,}", key)
                    or any(map(blank, fields)) or row.stage not in {"internal", "mechanism", "reframe"}
                    or row.state not in {"assessed", "excluded", "investigate"}
                    or row.note not in self.notes
                    or not set(row.evidence.split()) <= b.audit.decisions.records[gap].keys()):
                b.audit.errors.append(f"{key} invalid discovery lead or evidence")
                continue
            self.entries[gap][key] = row

    def scan(self, gap):
        if gap in self.cache:
            return self.cache[gap]
        audit = self.b.audit
        rules, issue, _ = audit.gaps[gap]
        ids = set(rules.split()) if rules != "*" else set(audit.defs)
        scope = self.b.register[gap][2] if gap in self.b.register else ""
        terms = words(issue + " " + scope)
        # Prerequisites can implement the missing control under different terminology.
        pending = list(ids)
        while pending:
            for ref in audit.dependencies.get(pending.pop(), ()):
                if ref in audit.defs and ref not in ids:
                    ids.add(ref)
                    pending.append(ref)
        owners = {audit.defs.get(r) for r in ids}
        patterns = {key: re.compile(r"\b(?:" + expr + r")\b", re.I)
                    for key, (expr, _) in MECHANISMS.items()}
        matches = defaultdict(list)
        # Search beyond declared dependencies. Surface related vocabulary even
        # when a passage uses a mechanism outside the seed dictionary.
        for name, body in sorted(self.notes.items()):
            for number, line in enumerate(body.splitlines(), 1):
                clean = re.sub(r"https?://[^) ]+", "", line)
                common = terms & words(clean)
                linked = bool(ids.intersection(re.findall(r"\b[A-Z]+-\d+\b|\bR\d+\b", clean)))
                if not linked and len(common) < (1 if name in owners else 2):
                    continue
                score = 3 * len(common) + 2 * linked + (name in owners)
                topics = [key for key, pattern in patterns.items() if pattern.search(clean)]
                for topic in topics or ["related"]:
                    matches[topic].append((score, name, number, clean))
        self.cache[gap] = {topic: sorted(hits, reverse=True) for topic, hits in sorted(matches.items())}
        return self.cache[gap]

    def snapshot(self, gap):
        anchors = {key: [line for line in self.notes[row.note].splitlines() if row.anchor in line]
                   for key, row in self.entries[gap].items()}
        # A line that only moved down says nothing new, so its number stays out.
        passages = {topic: sorted((score, name, line) for score, name, _, line in hits) for topic, hits in self.scan(gap).items()}
        return [self.entries[gap], anchors, passages, MECHANISMS]

    def tasks(self, gap):
        rows = self.entries[gap]
        tasks = []
        covered = set()
        frames = set()
        for key, row in rows.items():
            if not any(row.anchor in line for line in self.notes[row.note].splitlines()):
                tasks.append(f"{key} relocate missing passage in {row.note}")
                continue
            if row.state == "investigate":
                tasks.append(f"{key} pursue {row.finding}")
                continue
            if row.stage == "reframe" and row.state == "assessed":
                frames.add(row.assumption.casefold())
            if row.stage == "mechanism":
                if row.topic in MECHANISMS and not any(
                        row.anchor in line and re.search(r"\b(?:" + MECHANISMS[row.topic][0] + r")\b", line, re.I)
                        for line in self.notes[row.note].splitlines()):
                    tasks.append(f"{key} cite a passage showing {row.topic}")
                    continue
                refs = self.b.audit.decisions.records[gap]
                if row.state == "assessed" and not any(refs[r][2] in {"context", "binding", "discretion"}
                                                       for r in row.evidence.split()):
                    tasks.append(f"{key} substantiate {row.topic} beyond exclusions or negative searches")
                    continue
                covered.add(row.topic)
        if not any(r.stage == "internal" and r.state == "assessed" for r in rows.values()):
            tasks.append("trace the existing rule, its dependencies and reusable internal controls")
        for topic in sorted(self.scan(gap).keys() - covered - {"related"}):
            tasks.append(f"assess {topic} — {MECHANISMS[topic][1]}")
        if not covered:
            tasks.append("investigate a banking mechanism using a cited passage and external evidence")
        if len(frames) < 2:
            tasks.append("challenge two distinct assumptions and record what changes")
        return tasks

    def comparisons(self, gap):
        """Advisory leads outside the affected owners, even with zero shared words."""
        rules, issue, _ = self.b.audit.gaps[gap]
        owners = {self.b.audit.defs.get(r) for r in rules.split()}
        seed = " ".join([issue, *(self.b.audit.drafts.get(r, (0, ""))[1]
                                  for r in rules.split())])
        for effect, expr in EFFECTS.items():
            pattern = re.compile(r"\b(?:" + expr + r")\b", re.I)
            if not pattern.search(seed):
                continue
            for name, body in sorted(self.notes.items()):
                if name in owners:
                    continue
                for n, line in enumerate(body.splitlines(), 1):
                    match = pattern.search(re.sub(r"https?://[^) ]+", "", line))
                    if match:
                        yield effect, name, n, match[0]
                        break

    def report(self, gap):
        print("Compare business effects across products and settlement models. "
              "Check authority, finality and failed analogies. Advisory leads only.")
        for effect, note, line, term in self.comparisons(gap):
            print(f"  {effect} — {note}:{line} ({term})")
        for topic, hits in self.scan(gap).items():
            print(topic, MECHANISMS[topic][1] if topic in MECHANISMS else "Inspect for additional mechanisms")
            print("  Matching notes:", ", ".join(sorted({hit[1] for hit in hits})))
            shown = set()
            for _, name, number, line in hits:
                if name not in shown:
                    print(f"  {name}:{number}", line[:210])
                    shown.add(name)
                if len(shown) == 3:
                    break
        for key, row in self.entries[gap].items():
            print(key, row.topic, row.state, row.assumption, "—", row.finding)
