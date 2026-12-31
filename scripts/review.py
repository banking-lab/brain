"""Draft review prompts. Text matches suggest questions, never legal conclusions."""
import re

# Include questions about omissions even when the draft describes only the happy path.
QUESTIONS = {
    "comparison": "Search by business effect across products, rails and settlement models. Which actors, authority, finality and clocks differ? Give a counterexample to reuse.",
    "sequence": "Who decides, sends, receives and books? Delay each across the deadline. Distinguish a hold release from recredit after debit and replay after a remedy.",
    "priority": "Which gate wins two simultaneous failures? Try equality and adjacent units, invalid precision and a retry under changed inputs.",
    "outcome": "Who acts, under what authority, and what observable result distinguishes refusal from success?",
    "authority": "Which clause requires each action? Separate optional choices and show what happens without them. For a scan or amending text, was the page image checked for struck-through words?",
    "deadline": "Whose clock and receipt govern? Compare one unit before, at and after, early impossibility and restart.",
    "proof": "Which issuer and event prove each state? Separate acceptance, settlement and availability. Try conflicting evidence.",
    "capacity": "Is this a fresh debit or consumption of this order’s own hold? Replay at zero available. Can a second order proceed while unresolved, after either result and across rollover? Check concurrent reservations.",
    "inquiry": "Trace non-delivery, a cached answer, forwarding and silence. Can a query delay restoration or duplicate dispatch?",
    "recovery": "Reverse result and posting order. Replay after restart. What proves an error, a debt and the right to collect by this method? What prevents double booking? If a sentence gives money back, find every other sentence in any note that can do so for the same payment, and run each pair in both orders with amounts. What if the money is already back?",
    "consent": "Change the payee, limit or route between verification, authorization, receipt and dispatch. When must consent be renewed? Vary the channel, accepted terms and communicated revocation window.",
}
CONTROLS = {
    "logging": "Which events and fields must be captured? How are lost events detected?",
    "monitoring": "Who detects stalled work and failed monitoring? What triggers an alert?",
    "tracing": "Can one request be followed across retries, queues, banks and restarts?",
    "audit": "Who decided what and why? Can a reviewer detect alteration and replay the decision?",
    "privacy": "Which data and readers are allowed? How are access and expiry enforced?",
    "proof": QUESTIONS["proof"],
}
QUESTIONS.update(CONTROLS)
CUES = {
    "comparison": r"recalls?|recredit\w*|reimburs\w*|refund\w*|reversals?|compensat\w*|chargebacks?|clawbacks?|restore|returns? of funds|pacs\.004",
    "sequence": r"queue[ds]?|overdue|recredit\w*|reject(?:s|ed|ion)? before settlement|before dispatch|after settlement",
    "priority": r"fractional digits|decimal places|field range|first blocking reason|refusal priority",
    "deadline": r"overdue|windows?|end of (?:the )?(?:open |business )?day|\d{1,2}:\d{2}|deadline|time[ -]?out|expir\w*|cut-off|\d[\d,.]*\s*(?:ms|seconds?|minutes?|hours?|days?|months?)",
    "proof": r"confirm\w*|accept\w*|settl\w*|availability|proof|evidence|result|finality",
    "capacity": r"limits?|capacity|daily|ceiling|restor\w*|quota",
    "inquiry": r"inquir\w*|quer(?:y|ies)|investigat\w*|pacs\.028|unresolved",
    "recovery": r"recalls?|returns? of funds|recredit\w*|late|belated|recovery|exposure|discrepancy|revers\w*|set[- ]off|re-?debit\w*|restitution|refund\w*|restor\w*",
    "consent": r"authori[sz]\w*|consent|revok(?:e[ds]?|ing)|(?:ir)?revocab(?:le|ility)|revocations?|eligib\w*|route|verification|payee check",
}
PATTERNS = {key: re.compile(r"\b(?:" + pattern + r")\b", re.I) for key, pattern in CUES.items()}
UNSEARCHED = ("Root files, Templates, skills and scripts are not searched, nor prose that "
              "describes a rule without its ID.")
HEADER = ["Checks", "Rules", "Trigger", "Expected evidence", "Forbidden", "Inconclusive if"]


def cues(text):
    return {key for key, pattern in PATTERNS.items() if pattern.search(text)}


def example_notes(cell):
    """Name the notes with public cases in an index cell such as [[One]] or [[One]] [[Two]]."""
    names = re.findall(r"\[\[([^\[\]|]+)\]\]", cell)
    exact = " ".join(f"[[{name}]]" for name in names) == cell and len(names) == len(set(names))
    return names if exact else []


def case_rows(body):
    # A heading or prose mention cannot satisfy an evidence requirement.
    active = False
    for n, line in enumerate(body.splitlines(), 1):
        if not line.startswith("|"):
            active = False
            continue
        cells = [v.strip() for v in line.strip().strip("|").split("|")]
        if cells == HEADER:
            active = True
        elif active and not re.fullmatch(r":?-+:?", cells[0]):
            yield n, cells


def incomplete(cells):
    return len(cells) != len(HEADER) or any(
        cell.lower() in {"", "-", "?", "tbd", "todo", "n/a", "unknown"} for cell in cells)


# Shared by drafts and indexed review. Matches locate leads. They never settle relevance.
# For claims that a text has no rule on a point.
LEGAL_TEXT = r"(?:texts?|laws?|codes?|articles?|decrees?|circulars?|dahir|statutes|directives?|guidelines?|regulations?|sources?|S\d{3})"
CONTAINS = "say|name|mention|state|cover|set|speak|define|give|fix|contain|answer|address|regulate|order"
MONEY = r"(?:money|funds?|holds?|amounts?|sums?|balances?|payable|debits?|bookings?|postings?|reserv\w*|cover|dirhams?|(?:[€$]|\bEUR|\bMAD) ?\d|\d+ (?:euros?|dirhams?))"
# Words such as release, restore and back also describe software, copies and people, so they need money near them.
MONEY_BACK = (r"\b(?:refund\w*|re-?credit\w*|repa(?:y|id|ys|ying|yments?)|reimburs\w*|charge-?backs?|return(?:s|ed|ing)?|reversals?)\b"
              r"|\b(?:revers(?:e|es|ed|ing)|undo(?:es|ne|ing)?|restor(?:e|es|ed|ing|ation)|releas(?:e|es|ed|ing)|cancel(?:s|led|ling)?|lift(?:s|ed|ing)?|compensat\w*)\b[^.|]{0,40}" + MONEY +
              r"|\b(?:revers(?:e|es|ed|ing)|undo(?:es|ne|ing)?) (?:the|a|an|this|that|its|each) (?:\w+ )?(?:payment|transfer|credit)\b"
              r"|" + MONEY + r"[^.|]{0,40}\b(?:revers(?:ed|es)|undone|restored|released|lifted|cancelled)\b"
              r"|\b(?:gives?|given|giving|goes|go|went|gone|gets?|got|comes?|came|pays?|paid|paying|sends?|sent|books?|booked|puts?|has|have|takes?)\b[^.|]{0,40}\bback\b(?=[^|]*" + MONEY + ")"
              r"|" + MONEY + r"[^.|]{0,60}\bback\b"
              r"|\bcredits? the (?:[^.|]{1,20} to the )?(?:payer|payee|customer|account|deposit|estate)\b")
PROMPTS = {
    "Money given back": (
        (MONEY_BACK,),
        "For each sentence that gives money back, find every other sentence in any note that can do so for "
        "the same payment. Run each pair in both orders with amounts. What if the money is already back?"),
    "Lifecycle review": (
        (r"\b(account|mandate|access|entitlement)s?\b",
         r"\b(freez\w*|froz\w*|close[ds]?|closing|closure|revok\w*|suspend\w*|block\w*)\b"),
        "Move any change to a party, account, permission or mandate across a hold, return or "
        "correction. Who may act before and after it? Test replay, revoked access and missing history."),
    "Reconciliation review": (
        (r"balance|journal|nostro|suspense|statement|posting|quote|rounding",),
        "Compare independent openings, movements and closes. Keep totals fixed "
        "while swapping references or adding offsetting items. Check the rate, "
        "cut, outstanding obligations and recovery authority separately."),
    "Evidence review": (
        (r"issuer|profile|message|status|acknowledg|receipt|notification|statement",),
        "Keep the payload fixed and change the issuer, role, "
        "direction, release, original, purpose, stage or authority. Which precise "
        "claim survives? Remove one binding and repeat with a proven conflict."),
    "Race review": (
        (r"dispatch|withdraw|cancel|revok|expir|outbox|replay|retry",),
        "Swap durable decisions and insert a crash at every cut. "
        "Test stale workers, lost replies, changed identity, missing capabilities "
        "and repeated recovery. Which proof excludes a competing effect?"),
    "Absence review": (
        (r"\b(?:no (?:(?!by )\w+ ){0,3}(?:text|laws?|rules?|articles?|dut(?:y|ies)|provisions?|rulings?|source|case law|decrees?|circulars?)"
         r"|(?:not|nothing)(?: \w+){0,2} found|could not find"
         r"|(?:is|are|was|were) not (?:\w+ )?(?:mentioned|named|addressed|defined|stated|said|regulated)"
         r"|(?:it|they) (?:says? nothing|do(?:es)? not (?:\w+ )?(?:say|name|mention|state|define|address|regulate|speak))"
         rf"|{LEGAL_TEXT}(?: [\w§./()-]+){{0,3}} (?:silent|says? nothing|do(?:es)? not (?:{CONTAINS}))"
         rf"|{LEGAL_TEXT}(?: [\w§./()-]+){{0,3}} (?:{CONTAINS})s?(?: [\w-]+){{0,4}} (?:no|none|nothing)"
         rf"|(?:neither|none)(?: [\w-]+){{0,4}} {LEGAL_TEXT}(?: \w+){{0,2}} (?:{CONTAINS})s?)\b",),
        "For each claim that a text has no rule, name every text and part searched and the words "
        "used. Include the decree part of a code, the general code and other paragraphs of each "
        "article the vault already cites. Have the reviewer search again."),
}
PROMPT_PATTERNS = {name: [re.compile(p, re.I) for p in patterns]
                   for name, (patterns, _) in PROMPTS.items()}


def print_prompts(lines):
    """Ask every shared question once. Wording only decides which lines to list."""
    lines = list(lines)
    for name, (_, question) in PROMPTS.items():
        found = {}
        for (note, n), text in lines:
            if all(p.search(text) for p in PROMPT_PATTERNS[name]):
                found.setdefault(note, set()).add(n)
        # List every line. A cut-off list can hide the only relevant one.
        leads = "; ".join(f"{note}:{','.join(map(str, sorted(ns)))}" for note, ns in found.items())
        print(f"{name} [{'possible lines ' + leads if leads else 'no wording match, still ask'}] {question}")


def draft_questions(path):
    """Read one note before IDs, sources or even the vault indexes exist."""
    pending = {"outcome", "authority", "comparison", *CONTROLS}
    lines = []
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith(("#", "Draft for owner review")):
            continue
        lines.append(((path.name, n), line))
        flags = cues(line)
        # Capacity at reservation and at booking can refer to the same funds.
        if re.search(r"\b(?:available (?:[A-Z]{3} |customer )?(?:below|balance|funds|amount)|"
                     r"(?:existing|outstanding|matching|intact) hold)\b", line, re.I):
            flags.add("capacity")
        if flags:
            print(f"{path.name}:{n} [{', '.join(sorted(flags))}] {line[:90]}")
            pending.update(flags)
    print_prompts(lines)
    for check in sorted(pending):
        print(f"[{check}]", QUESTIONS[check])
    if QUESTIONS.keys() - pending:
        print("No wording matched for:", ", ".join(sorted(QUESTIONS.keys() - pending)) +
              ". Absence of a match is not clearance. Decide whether each applies.")
    print("Draft prompts only. Recheck against the primary evidence and run --review after indexing.")
