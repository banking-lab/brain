"""Offline Banking Lab research inventory and scoped readiness checks."""
import argparse
from collections import Counter, defaultdict
from datetime import date, timedelta
from hashlib import sha256
from pathlib import Path
import re
import sys

if __package__:
    from . import spec_checks, spec_mutations
    from .blockers import Blockers, COMMANDS
    from .decision_research import DecisionResearch, RULE
    from .careful import Careful, MARK
    from .dimensions import Dimensions
    from .review import CONTROLS, QUESTIONS, UNSEARCHED, case_rows, cues, draft_questions, example_notes, incomplete, print_prompts
else:
    import spec_checks, spec_mutations
    from blockers import Blockers, COMMANDS
    from decision_research import DecisionResearch, RULE
    from careful import Careful, MARK
    from dimensions import Dimensions
    from review import CONTROLS, QUESTIONS, UNSEARCHED, case_rows, cues, draft_questions, example_notes, incomplete, print_prompts

ROOT = Path(__file__).resolve().parents[1]
URL = re.compile(r"\]\((https?://[^)]+)\)")
AREAS = ("00-Vision", "01-Research", "02-Domain-Knowledge", "03-Product-Requirements",
         "04-Architecture", "05-Specifications", "06-Evaluation-Strategy", "08-Roadmap")
SKILLS = "ingest-directive manage-product shift-left research-law interpret-law review-contracts challenge-legal-opinion assess-legal-risk research-technology solution-architect technical-architect security-architect backend-architect data-architect frontend-architect developer-experience research-domain verify-sources extract-business-rules review-specification analyze-gaps analyze-impact assess-readiness classify-uncertainty assess-evidence-sufficiency research-implementations design-experiment challenge-hypotheses resolve-blocker".split()

# Shaped like rule IDs in these notes but naming something else.
NON_RULES = {
    "European-Credit-Transfers": {"CT-01", "R2026"},
    "Payment-Messages": {"INV-42"},
    "Bank-Adapter-Contract": {"BE-42"},
}
# These two indexes list every ID, so naming one there says nothing.
INDEXES = {"Coverage-Matrix", "Source-Registry"}
ID = re.compile(r"\b(?:" + RULE + r"|[SG][0-9]{3,})\b")


def items(cell):
    return set() if cell == "-" else set(cell.split())


def widest(roots):
    """Name the rules that most others depend on. A rule can wait for several, so freeing one of them may free nothing."""
    count = Counter(rule for group in roots for rule in group)
    top = sorted(count, key=lambda rule: (-count[rule], rule))[:3]
    return f" Most depend on {', '.join(f'{rule} ({count[rule]})' for rule in top)}." if top else ""


def closure(seeds, edges):
    result = set(seeds)
    pending = list(result)
    while pending:
        for target in edges.get(pending.pop(), ()):
            if target not in result:
                result.add(target)
                pending.append(target)
    return result


def rows(text):
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("|"):
            yield number, [v.strip() for v in line.strip().strip("|").split("|")]


class Audit:
    def __init__(self, root, today):
        self.today = today
        self.errors = []
        self.blocks = defaultdict(set)
        self.notes = {p.stem: p.read_text(encoding="utf-8")
                      for area in AREAS for p in (root / area).rglob("*.md")}
        self.gov = root / "09-Research-Governance"
        self.defs = {}
        self.drafts = {}
        self.missing = {}
        self.controls = defaultdict(lambda: defaultdict(list))
        self.shared = defaultdict(set)
        self.mentions = defaultdict(set)
        self.prose = defaultdict(list)
        self.urls = defaultdict(set)
        self.dependencies = {}
        self.reverse = defaultdict(set)
        self.evidence = {}
        self.source_issues = {}
        self.forms = {}
        self.governance = defaultdict(set)
        for folder in (self.gov, root / "07-Decisions"):
            for path in folder.glob("*.md"):
                if path.stem not in INDEXES:
                    for ref in ID.findall(URL.sub("]", path.read_text(encoding="utf-8"))):
                        self.governance[ref].add(path.stem)
        self.log = (root / "07-Decisions/Decision-Log.md").read_text(encoding="utf-8")
        for name in SKILLS:
            if not (root / ".agents/skills" / name / "SKILL.md").is_file():
                self.errors.append(f"missing skill {name}")
        self.inventory()
        self.sources = self.table("Source-Registry", "Source", 6)
        self.matrix = self.table("Coverage-Matrix", "Rule", 6)
        self.gaps = self.table("Knowledge-Gaps", "Gap", 4)
        self.check_sources()
        self.check_rules()
        self.check_gaps()
        self.check_cases()
        self.decisions = DecisionResearch(self)
        self.blockers = Blockers(self)
        self.dimensions = Dimensions(self)
        self.careful = Careful(self)
        self.verification = None
        if not self.errors and (self.defs.keys() & spec_checks.ROOTS.keys()
                                or (self.gov / "Verification-Model.md").exists()):
            try:
                self.verification = spec_checks.load(self)
                for rid in spec_checks.ROOTS:
                    if rid not in self.defs:
                        self.errors.append(f"missing verification root {rid}")
                    for failure in self.verification.failures(spec_checks.scope_for(rid)):
                        self.blocks[rid].add("verification " + failure)
            except (OSError, ValueError, KeyError, IndexError, TypeError, AttributeError) as exc:
                self.errors.append(f"Invalid public verification inputs: {exc}")

    def inventory(self):
        references = defaultdict(set)
        for name, body in sorted(self.notes.items()):
            for link in URL.findall(body):
                self.urls[link.split("#")[0]].add(name)
            # Ignore URLs, whose paths can contain something shaped like an ID.
            for ref in ID.findall(URL.sub("]", body)):
                self.mentions[ref].add(name)
            for n, cells in rows(body):
                rid = cells[0]
                if re.fullmatch(RULE, rid):
                    if rid in self.defs:
                        self.errors.append(f"{name}:{n} duplicate {rid} in {self.defs[rid]}")
                    if len(cells) < 3 or not all(cells):
                        self.errors.append(f"{name}:{n} incomplete rule {rid}")
                    self.defs[rid] = name
                    self.drafts[rid] = (n, " ".join(cells[1:]))
            for ref in re.findall(r"\b" + RULE + r"\b", URL.sub("]", body)):
                if ref not in NON_RULES.get(name, set()):
                    references[ref].add(name)
        for ref in sorted(references.keys() - self.defs.keys()):
            self.errors.append(f"undefined {ref} in {sorted(references[ref])}")
        if not self.defs:
            self.errors.append("no rules found")

    def table(self, name, header, width):
        data = {}
        body = (self.gov / (name + ".md")).read_text(encoding="utf-8")
        for n, cells in rows(body):
            key = cells[0]
            if key == header or re.fullmatch("-+", key):
                continue
            if len(cells) != width or not all(cells) or key in data:
                self.errors.append(f"{name}:{n} malformed or duplicate row {key}")
                continue
            data[key] = cells[1:]
        return data

    def source_revision(self, key):
        """Name the present row of a source. A recheck counts only for the row that its reader compared."""
        return sha256("\n".join([key, *self.sources[key]]).encode()).hexdigest()

    def rechecks(self):
        """Read who opened a source again without a reason to change its row. Rows of earlier texts stay as history.

        A doubtful record must never leave a changed source in use, so only an unchanged result needs the exact row."""
        confirmed, changed = {}, {}
        # Files from before this table have none. The vault check stops its removal, and approvals.py the removal of a row.
        path = self.gov / "Source-Rechecks.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        table = self.table("Source-Rechecks", "Recheck", 6) if text else {}
        for number, line in enumerate(text.splitlines(), 1):
            if not line.startswith("|") and "|" in line and re.search(r"\bS\d+ +\d{4}-\d\d?-\d\d?\b", line) or (
                    re.search(r"[0-9a-f]{64}", line) and line.strip("| ").split("|")[0].strip() not in table):
                self.errors.append(f"Source-Rechecks:{number} looks like a record but is no row of the table")
        present = {self.source_revision(key): key for key in self.sources} if table else {}
        self.old_rechecks = []
        for key, (reader, result, revision, compared, finding) in table.items():
            source, _, day = key.partition(" ")
            try:
                when = date.fromisoformat(day)
                if when > self.today or source not in self.sources or day != when.isoformat():
                    raise ValueError
            except ValueError:
                self.errors.append(f"Source-Rechecks {key} needs a registered source and a date that has come, as in S001 2027-01-28")
                continue
            if result not in {"unchanged", "changed", "unavailable", "withdrawn"} or not re.fullmatch("[0-9a-f]{64}", revision):
                self.errors.append(f"Source-Rechecks {key} invalid result or revision")
                continue
            if "-" in (reader, compared, finding):
                self.errors.append(f"Source-Rechecks {key} must name the reader, the passages compared and the finding")
                continue
            if present.get(revision, source) != source:
                self.errors.append(f"Source-Rechecks {key} holds the revision of {present[revision]}")
                continue
            exact = revision in present
            if not exact:
                self.old_rechecks.append(key)
            if result == "changed" and (exact or self.sources[source][1] < day):
                changed[source] = max(when, changed.get(source, when))
            elif result == "unchanged" and exact:
                confirmed[source] = max(when, confirmed.get(source, when))
        return confirmed, changed

    def check_sources(self):
        registered = set()
        confirmed, changed = self.rechecks()
        self.due = {}
        for key, (label, checked, days, status, scope) in self.sources.items():
            link = URL.findall(label)
            if not re.fullmatch(r"S[0-9]{3,}", key) or len(link) != 1:
                self.errors.append(f"{key} invalid source ID or URL")
                continue
            form = re.search(r"(?:^|[ .])Form: (scan|amending|scan amending|text)$", scope)
            rest = scope[:form.start()] if form else scope
            # One exact mark at the end. Refuse a label that opens a sentence or precedes a mark word with punctuation between,
            # so ordinary wording such as a claim form stays valid.
            stray = re.search(r"(?:^|[.;(\]*-]\s*)forms?\s*[:;=].{0,20}|\b(?:forms?|from)\s*[^\w\s]\W*(?:scan|amending|text)\w*",
                              rest, re.I)
            if stray:
                self.errors.append(f"{key} source form must end the scope once as Form: scan, amending, "
                                   f"scan amending or text. Found: {stray[0].strip()}")
            elif form:
                self.forms[key] = set(form[1].split())
            url = link[0].split("#")[0]
            if url in registered:
                self.errors.append(f"{key} duplicate URL")
            registered.add(url)
            try:
                if not 1 <= int(days) <= 3650:
                    raise ValueError
                if checked == "-" and status in {"imported", "unavailable"}:
                    self.source_issues[key] = "unknown check date"
                    continue
                when = date.fromisoformat(checked)
                if when > self.today:
                    raise ValueError
                due = max(when, confirmed.get(key, when)) + timedelta(days=int(days))
                self.due[key] = f"{due}, last recheck {confirmed.get(key, 'none')}"
            except (ValueError, OverflowError):
                self.errors.append(f"{key} invalid checked date or review interval")
                continue
            if status not in {"imported", "verified", "superseded", "unavailable"}:
                self.errors.append(f"{key} invalid source status")
            if status != "verified":
                self.source_issues[key] = status
            if self.today >= due:
                self.source_issues[key] = f"review due {due}"
            # Only a new row answers this. A later look that finds nothing new does not.
            if key in changed:
                self.source_issues[key] = f"content changed, found {changed[key]}"
            if status == "verified" and (scope == "-" or checked == "-"):
                self.errors.append(f"{key} verified without scope")
        for url in sorted(self.urls.keys() - registered):
            self.errors.append(f"unregistered citation {url} in {sorted(self.urls[url])}")

    def check_rules(self):
        for rid in sorted(self.defs.keys() ^ self.matrix.keys()):
            self.errors.append(f"{rid} missing definition or coverage row")
        for rid, (owner, kind, sources, deps, example) in self.matrix.items():
            if owner != f"[[{self.defs.get(rid)}]]":
                self.errors.append(f"{rid} incorrect owner {owner}")
            if kind not in {"policy", "external", "mixed"}:
                self.errors.append(f"{rid} invalid classification")
            self.evidence[rid] = items(sources)
            self.dependencies[rid] = items(deps)
            if kind != "policy" and not self.evidence[rid]:
                self.errors.append(f"{rid} missing source")
            if kind == "mixed":
                self.blocks[rid].add("separate external and local obligations")
            for src in self.evidence[rid]:
                if src not in self.sources:
                    self.errors.append(f"{rid} unknown source {src}")
                if src in self.source_issues:
                    self.blocks[rid].add(f"{src} {self.source_issues[src]}")
                self.reverse[src].add(rid)
            for dep in self.dependencies[rid]:
                if dep not in self.defs or dep == rid:
                    self.errors.append(f"{rid} bad dependency {dep}")
                self.reverse[dep].add(rid)
            if example == "-":
                self.blocks[rid].add("no indexed public example")
            elif not (example_notes(example) and all(
                      any(re.search(r"\b" + re.escape(rid) + r"\b", line)
                          for line in self.notes.get(note, "").splitlines()
                          if not re.match(r"^\|\s*" + re.escape(rid) + r"\s*\|", line))
                      for note in example_notes(example))):
                self.errors.append(f"{rid} invalid example reference {example}")

    def check_cases(self):
        covered = defaultdict(set)
        for name, body in self.notes.items():
            for n, cells in case_rows(body):
                if incomplete(cells):
                    self.errors.append(f"{name}:{n} incomplete review case")
                    continue
                checks, ids = map(items, cells[:2])
                if not checks <= QUESTIONS.keys() or not ids <= self.matrix.keys():
                    self.errors.append(f"{name}:{n} unknown review rule or check")
                    continue
                for rid in ids:
                    self.shared[rid] |= ids - {rid}
                    if name not in example_notes(self.matrix[rid][-1]):
                        self.errors.append(f"{name}:{n} {rid} case outside indexed example")
                    if "comparison" in checks:
                        refs = set(re.findall(r"\bS[0-9]{3,}\b", cells[3]))
                        if len(refs) < 2 or not refs <= self.evidence[rid]:
                            self.errors.append(f"{name}:{n} {rid} comparison needs two distinct mapped sources")
                        if "authority" in checks:
                            self.errors.append(f"{name}:{n} separate comparison from authority")
                    if "authority" in checks:
                        cited = set(re.findall(r"\bS[0-9]{3,}\b", " ".join(cells[2:])))
                        if not cited or not cited <= self.evidence[rid]:
                            self.errors.append(f"{name}:{n} {rid} authority needs mapped source IDs")
                    covered[rid].update(checks)
                    for check in checks & CONTROLS.keys():
                        self.controls[rid][check].append(f"{rid} {name}:{n}")

        for rid in sorted(self.drafts.keys() & self.matrix.keys()):
            _, text = self.drafts[rid]
            required = cues(MARK.sub("", text)) | {"outcome"}
            if self.matrix[rid][1] in {"external", "mixed"}:
                required.add("authority")
            self.missing[rid] = required - covered[rid]
            for check in self.missing[rid]:
                self.blocks[rid].add(f"missing review case [{check}]")
            refs = set(re.findall(r"\b" + RULE + r"\b", URL.sub("]", text))) & self.defs.keys()
            for ref in refs - closure([rid], self.dependencies):
                self.blocks[rid].add(f"check undeclared rule reference {ref}")

        # Do not attribute a whole note's prose to every rule it contains.
        for name in set(self.defs.values()):
            for n, line in enumerate(self.notes[name].splitlines(), 1):
                if line.startswith(("#", "|", "Draft for owner review")):
                    continue
                flags = cues(line)
                if flags:
                    self.prose[name].append((n, sorted(flags)))

    def review(self, scope):
        pending = set()
        for rid in sorted(scope):
            if self.blocks[rid]:
                print(f"{self.defs[rid]}:{self.drafts[rid][0]} {rid}")
                if self.missing[rid]:
                    print("  Missing cases:", ", ".join(sorted(self.missing[rid])))
                for reason in sorted(self.blocks[rid]):
                    if not reason.startswith("missing review case"):
                        print(" ", reason)
            pending.update(self.missing[rid])
        for check in sorted(pending):
            print(f"[{check}]", QUESTIONS[check])
        for name in sorted({self.defs[r] for r in scope}):
            for n, flags in self.prose[name]:
                excerpt = self.notes[name].splitlines()[n - 1][:90]
                print(f"{name}:{n} inspect prose [{', '.join(flags)}] {excerpt}")
        # Operator checklists and walkthroughs may live outside every rule owner.
        # Surface matching control questions without adding artificial dependencies.
        active = set().union(*(cues(self.drafts[r][1]) for r in scope))
        for name, body in sorted(self.notes.items()):
            cases = {n for n, _ in case_rows(body)}
            for n, cells in rows(body):
                if n in cases or re.fullmatch(RULE, cells[0]):
                    continue
                flags = active & cues(" ".join(cells)) & {"sequence", "priority", "comparison"}
                if flags:
                    print(f"{name}:{n} inspect related table [{', '.join(sorted(flags))}] {cells[0][:90]}")
        places = [((self.defs[r], self.drafts[r][0]), self.drafts[r][1]) for r in sorted(scope)]
        places += [((name, n), self.notes[name].splitlines()[n - 1])
                   for name in sorted({self.defs[r] for r in scope}) for n, _ in self.prose[name]]
        print_prompts(places)
        self.print_forms(set().union(*(self.evidence[r] for r in scope)))
        return any(self.blocks[r] for r in scope)

    def check_gaps(self):
        for key, (affected, issue, resolution) in self.gaps.items():
            if not re.fullmatch(r"G[0-9]{3,}", key) or not items(affected):
                self.errors.append(f"{key} invalid gap or scope")
            for rid in items(affected):
                if rid != "*" and rid not in self.defs:
                    self.errors.append(f"{key} unknown affected rule {rid}")
                for target in self.defs if rid == "*" else [rid]:
                    self.blocks[target].add(key)

    def links(self, key):
        """Return each relation separately. An empty one never means that nothing is affected."""
        seeds = items(self.gaps[key][0]) if key in self.gaps else {key}
        if "*" in seeds:
            seeds = set(self.defs)
        affected = closure(seeds, self.reverse) & self.defs.keys()
        rules = seeds & self.defs.keys()
        needed = closure(rules, self.dependencies) - rules
        known = affected | needed
        siblings = {r for r in self.defs if self.defs[r] in {self.defs[s] for s in rules}}
        cased = set().union(*(self.shared[r] for r in rules))
        named = set(self.mentions[key])
        direct, sources = set(rules), set()
        if key in self.sources:
            named |= self.urls[URL.search(self.sources[key][0])[1].split("#")[0]]
            sources = self.decisions.by_source.get(key, set())
            direct = self.reverse[key] & self.defs.keys()
        near = {b for r in direct for b in self.blocks[r]} & self.gaps.keys()
        if key in self.gaps:
            near.add(key)
        via = defaultdict(list)
        for r in sorted(closure(direct, self.dependencies) - direct):
            for gap in self.blocks[r] & self.gaps.keys() - near:
                via[gap].append(r)
        # Expansion surveys cite whole notes, so a source there is background, not evidence on the gap.
        recorded = {gap for gap in sources if any(row[3] == key for row in self.decisions.records[gap].values())}
        return {"impact": sorted(affected),
                "notes": sorted({self.defs[r] for r in affected}),
                "direct_flags": {r: sorted(self.blocks[r]) for r in sorted(seeds) if self.blocks[r]},
                "prerequisites": sorted(needed),
                "unlinked_same_case": sorted(cased - known),
                "unlinked_same_note": sorted(siblings - cased - known),
                "examples": sorted({note for r in rules for note in example_notes(self.matrix[r][-1])}),
                "named_or_cited_in": sorted(named),
                "governance_notes": sorted(self.governance[key]),
                "open_gaps": {"direct": sorted(near), "only_via_prerequisites": dict(sorted(via.items())),
                              "evidence_records": sorted(recorded), "survey_background": sorted(sources - recorded)}}

    def waiting(self):
        """Return the rules that no open gap names but that depend on one it names, each with those rules.

        They count as blocked too. A total per gap that leaves them out looks small while most of the rules wait."""
        named = {r for r in self.defs if self.blocks[r] & self.gaps.keys()}
        found = {r: closure([r], self.dependencies) & named for r in self.defs.keys() - named}
        return {r: roots for r, roots in found.items() if roots}

    def print_forms(self, sources):
        """Ask by source form. The rule's wording cannot show that its source is a scan."""
        marked = sorted(s for s in sources if self.forms.get(s, set()) & {"scan", "amending"})
        unknown = sorted(s for s in sources if s not in self.forms
                         and "pdf" in URL.search(self.sources[s][0])[1].lower())
        if marked:
            print("Page image check:", ", ".join(f"{s} ({' '.join(sorted(self.forms[s]))})" for s in marked) +
                  ". View enlarged pages for struck-through words before relying on the wording.")
        if unknown:
            print("PDF links with no recorded form:", ", ".join(unknown) + ". Check whether each is a scan or amending text.")

    def inputs(self, rid):
        """List what a review or approval of this rule set rests on, as file, reason and text."""
        parts = []
        for key in sorted(closure([rid], self.dependencies)):
            row = self.matrix[key]
            parts.append(("Coverage-Matrix.md", "row " + key, [key, *row]))
            parts.append((self.defs[key] + ".md", "defines " + key, [self.notes[self.defs[key]]]))
            for note in example_notes(row[-1]):
                parts.append((note + ".md", "examples for " + key, [self.notes[note]]))
            for src in sorted(self.evidence[key]):
                parts.append(("Source-Registry.md", "row " + src, [src, *self.sources[src]]))
                url = URL.search(self.sources[src][0])[1].split("#")[0]
                for note in sorted(self.urls[url]):
                    parts.append((note + ".md", "cites " + src, [note, self.notes[note]]))
        return parts

    def verified_inputs(self, rid):
        """List what the verification part of an attested revision rests on."""
        return [part for groups in [self.verified_groups(rid)] if groups
                for part in self.verification.parts(groups, closure([rid], self.dependencies))]

    def revision(self, rid):
        return sha256("\n".join(text for *_, texts in self.inputs(rid) for text in texts).encode()).hexdigest()

    def verified_groups(self, rid):
        groups = set().union(*(spec_checks.scope_for(r) for r in closure([rid], self.dependencies)))
        return groups if self.verification else set()

    def attested(self, rid):
        """Return the revision that a review or approval names."""
        revision, groups = self.revision(rid), self.verified_groups(rid)
        return spec_checks.digest(revision + self.verification.fingerprint(groups, closure([rid], self.dependencies))) if groups else revision

    def control_cases(self, rid):
        scope = sorted(closure([rid], self.dependencies))
        return {check: [case for key in scope for case in self.controls[key].get(check, [])]
                for check in CONTROLS}

    def readiness(self, rid):
        revision = self.attested(rid)
        reasons = [f"{r} {why}" for r in sorted(closure([rid], self.dependencies))
                   for why in sorted(self.blocks[r])]
        for gap in sorted({flag for r in closure([rid], self.dependencies)
                           for flag in self.blocks[r]} & self.gaps.keys()):
            route, flags = self.decisions.check(gap)
            if flags:
                reasons.append(f"{gap} research incomplete — run --decision {gap}")
            elif route == "requirement":
                reasons.append(f"{gap} apply external requirement without escalation")
        for check, cases in self.control_cases(rid).items():
            if not cases:
                reasons.append(f"missing operational case [{check}] in scope")
        # Attestations refer to the whole dependency set, never to an entire module by name.
        for label in ("Independent review passed", "Owner approved"):
            record = f"- {label} {rid} {revision}"
            if record not in self.log.splitlines():
                reasons.append(f"missing {label.lower()} for this revision")
        return revision, reasons

    def ready(self):
        """Return the rules that pass. Without an approval line none can, and working out every other revision takes minutes."""
        named = {line.split()[3] for line in self.log.splitlines() if re.match(r"- Owner approved \S+ ", line)}
        return [rid for rid in self.defs if rid in named and not self.readiness(rid)[1]]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.today())
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--draft", type=Path, metavar="NOTE",
                      help="suggest review questions before indexing a Markdown note")
    for command, help_text in COMMANDS.items():
        mode.add_argument("--" + command, metavar="GAP", help=help_text)
    mode.add_argument("--decision", metavar="GAP",
                      help="check research before recommending a policy or escalating an open question")
    mode.add_argument("--status", metavar="RULE", help="separate specification, simulation and legal status")
    mode.add_argument("--impact", metavar="ID")
    mode.add_argument("--controls", metavar="RULE",
                      help="locate operational cases within one rule and its prerequisites")
    mode.add_argument("--ready", metavar="RULE")
    mode.add_argument("--design", metavar="RULE",
                      help="check whether a rule can move on with careful results that are not legally confirmed")
    mode.add_argument("--review", nargs="?", const="*", metavar="RULE",
                      help="review all drafts or one rule and its prerequisites before approval")
    for flag in ("invariants", "mutations"):
        mode.add_argument("--" + flag, nargs="?", const="*", metavar="RULE",
                          help="check public " + flag + " globally or at a modeled end-to-end rule")
    mode.add_argument("--interactions", metavar="RULE",
                      help="find public triggers with interacting events outside the named sample")
    mode.add_argument("--amended", action="store_true",
                      help="list citations of an article that a newer source changes, in notes that do not name it")
    mode.add_argument("--ask", metavar="QUESTION",
                      help="print a question for the owner once every named reader has passed its text")
    mode.add_argument("--details", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.draft:
            draft_questions(args.draft)
            return 0
        audit = Audit(ROOT, args.as_of)
    except (OSError, UnicodeError) as exc:
        print(exc, file=sys.stderr)
        return 1
    if audit.errors:
        print("\n".join(audit.errors), file=sys.stderr)
        return 1
    print(f"{args.as_of} | {len(audit.defs)} rules | {len(audit.sources)} sources | "
          f"{len(audit.gaps)} open gaps | structural checks passed")
    if args.amended:
        import amended
        look = amended.Citations(ROOT, audit)
        lines = amended.describe(look.found)
        print("\n".join(look.problems + lines))
        print(f"{len(lines)} places to check. A listed one may still be right, and a citation without a source ID is not listed.")
        if look.unsorted:
            print("Amending sources without a row in Source-Changes:", ", ".join(look.unsorted))
        return 1 if look.problems else 2 if lines or look.unsorted else 0
    verification = audit.verification
    if args.ask:
        import asking
        return 0 if asking.report(args.ask, ROOT, audit) else 2
    if args.interactions:
        if args.interactions not in audit.defs:
            parser.error("unknown rule")
        if not verification:
            return 2
        scope = closure([args.interactions], audit.dependencies)
        leads = list(spec_checks.history_checks.unmodeled(verification, scope))
        print(f"{len(leads)} possible interactions outside the selected paths. Inspect manually.")
        for lead in leads:
            print(lead)
        return 0
    selected = args.invariants or args.mutations
    if selected is not None:
        if selected != "*" and selected not in audit.defs:
            parser.error("unknown rule")
        groups = spec_checks.scope_for(selected)
        if not verification or not verification.report(groups):
            return 2
        if args.mutations:
            try:
                return 0 if spec_mutations.run(verification, groups) else 2
            except (ValueError, KeyError, IndexError, TypeError, RuntimeError) as exc:
                print("Inconclusive mutation suite", exc)
                return 2
        return 0
    rule = args.review or args.status or args.controls or args.ready
    groups = spec_checks.scope_for(rule)
    if verification and groups:
        verification.report(groups)
    for command in COMMANDS:
        gap = getattr(args, command)
        if gap is not None:
            if gap not in audit.gaps:
                parser.error("unknown open gap")
            return 0 if audit.blockers.report(command, gap) else 2
    if args.decision is not None:
        if args.decision not in audit.gaps:
            parser.error("unknown open gap")
        return 0 if audit.decisions.report(args.decision) else 2
    if args.status is not None:
        if args.status not in audit.defs:
            parser.error("unknown rule")
        return 0 if audit.dimensions.report(args.status, closure([args.status], audit.dependencies)) else 2
    if args.controls is not None:
        if args.controls not in audit.defs:
            parser.error("unknown rule")
        cases = audit.control_cases(args.controls)
        for check, locations in cases.items():
            print(check, ", ".join(locations) if locations else "MISSING — " + CONTROLS[check])
        print("Scoped examples only. Inspect coverage and evidence independently.")
        missing = verification and any(
            any(verification.results[g]["faults"].values())
            or any(verification.results[g]["contracts"].values())
            or any(verification.results[g]["evidence"].values())
            or any(verification.results[g]["contrasts"].values())
            or any(any(verification.results[g][k].values()) for k in ("statements", "pricing", "exceptions"))
            or verification.results[g].get("inventory")
            for g in groups)
        return 0 if all(cases.values()) and not missing else 2
    if args.review is not None:
        if args.review == "*":
            scope = set(audit.defs)
        elif args.review in audit.defs:
            scope = closure([args.review], audit.dependencies)
        else:
            parser.error("unknown rule")
        for gap in sorted({flag for rid in scope for flag in audit.blocks[rid]} & audit.gaps.keys()):
            route, flags = audit.decisions.check(gap)
            audit.blockers.report("work", gap)
            print(f"{gap} research: {route}, {len(flags)} blockers. Inspect --decision {gap}")
        blocked = audit.review(scope)
        if args.review != "*":
            links = audit.links(args.review)
            for name in ("unlinked_same_case", "unlinked_same_note"):
                print(f"Outside this scope, {name}:", ", ".join(links[name]) or "none found")
        print("Draft review blocked" if blocked else "No automated draft blockers. Inspect prose and evidence manually.")
        return 2 if blocked else 0
    if args.impact:
        key = args.impact
        if key not in audit.sources and key not in audit.defs:
            parser.error(f"unknown rule or source {key}")
        links = audit.links(key)
        if verification and key in audit.sources:
            verification.impact(key)
        gaps = links["open_gaps"]
        print("Open gaps on rules this source supports:" if key in audit.sources else "Open gaps on this rule:", ", ".join(gaps["direct"]) or "none found")
        print("Further open gaps, only through prerequisites:", ", ".join(
            f"{gap} via {' '.join(rules)}" for gap, rules in gaps["only_via_prerequisites"].items()) or "none found")
        if key in audit.sources:
            print("Open gaps with an Evidence-Search record of it:", ", ".join(gaps["evidence_records"]) or "none found")
            print("Background in a survey for open gaps:", ", ".join(gaps["survey_background"]) or "none found")
            audit.print_forms({key})
            print("Next check due:", audit.due.get(key, "unknown"))
            print("Revision of this row for Source-Rechecks:", audit.source_revision(key))
        for rid, flags in links["direct_flags"].items():
            print(f"Direct flags {rid}:", ", ".join(flags))
        print("Named or cited in domain notes:", ", ".join(links["named_or_cited_in"]) or "none found")
        print("Named in governance or decision notes:", ", ".join(links["governance_notes"]) or "none found")
        print("Declared impact:", ", ".join(links["impact"]) or "no rule links")
        for name in links["notes"]:
            print(name)
        for name in ("prerequisites", "examples", "unlinked_same_case", "unlinked_same_note"):
            print(f"{name}:", ", ".join(links[name]) or "none found")
        print("Unlinked rules are leads, not dependencies. " + UNSEARCHED)
        return 0
    if args.design:
        if args.design not in audit.defs:
            parser.error("unknown rule")
        return 0 if audit.careful.report(args.design, closure([args.design], audit.dependencies)) else 2
    if args.ready:
        if args.ready not in audit.defs:
            parser.error("unknown rule")
        rev, reasons = audit.readiness(args.ready)
        print(args.ready, rev)
        scope = closure([args.ready], audit.dependencies)
        print("Included:", ", ".join(sorted(scope)))
        covered = sum(r in audit.missing and not audit.missing[r] for r in scope)
        print(f"Required public case tags covered for {covered}/{len(scope)} rules. Execution unverified.")
        for gap in sorted({flag for r in scope for flag in audit.blocks[r]} & audit.gaps.keys()):
            if gap not in audit.blockers.legal.scope:
                if audit.blockers.legal.tasks(gap):
                    print(gap, "legal scope missing | --legal", gap)
                continue
            audit.blockers.interpretation.summary(gap)
            print("Legal review:", "open" if audit.blockers.legal.tasks(gap, deciding=True)
                  or audit.blockers.interpretation.tasks(gap) else "recorded", "| --interpret", gap)
        print("BLOCKED\n" + "\n".join(reasons) if reasons else "Recorded checks passed. Confirm human authorization before handoff.")
        return 2 if reasons else 0
    waiting = audit.waiting()
    for gap in sorted(audit.gaps):
        route, flags = audit.decisions.check(gap)
        status = audit.blockers.register[gap][3] if gap in audit.blockers.register else "unclassified"
        tasks, waits = audit.blockers.work(gap)
        challenge = "pending" if gap not in audit.blockers.register or audit.blockers.review_flags(gap) else "recorded"
        named = {r for r in audit.defs if gap in audit.blocks[r]}
        through = sum(bool(roots & named) for roots in waiting.values())
        print(f"{gap} {route} / {status} | challenge: {challenge} | research blockers: {len(flags)} | work: {len(tasks)} | dependencies: {len(waits)} | rules: {len(named)} and {through} through them | --work {gap} | --resolve {gap}")
    if args.details:
        for key, problem in sorted(audit.source_issues.items()):
            print(key, problem)
        for key in sorted(audit.defs):
            print(key, ", ".join(sorted(audit.blocks[key])) or "no direct evidence flags")
    print(f"Rules named by an open gap: {sum(bool(audit.blocks[r] & audit.gaps.keys()) for r in audit.defs)}. "
          f"Rules that wait only because they depend on one of these: {len(waiting)}.{widest(waiting.values())}")
    if audit.old_rechecks:
        print("Source-Rechecks of an earlier registry row:", ", ".join(audit.old_rechecks) + ". Correct a new one that stands here.")
    print(f"{sum(bool(v) for v in audit.missing.values())} rules lack structured review evidence. "
          "Run --review for draft questions and prose locations.")
    print(f"{len(audit.source_issues)} sources need review, "
          f"{sum(row[-1] == '-' for row in audit.matrix.values())} rules lack indexed examples, "
          f"{len(audit.ready())} rule scopes pass recorded readiness checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
