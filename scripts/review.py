"""Draft review prompts. Text matches suggest questions, never legal conclusions."""
import re

# Include questions about omissions even when the draft describes only the happy path.
QUESTIONS = {
    "comparison": "Search by business effect across products, rails and settlement models. Which actors, authority, finality and clocks differ? Give a counterexample to reuse.",
    "sequence": "Who decides, sends, receives and books? Delay each across the deadline. Distinguish a hold release from recredit after debit and replay after a remedy.",
    "priority": "Which gate wins two simultaneous failures? Try equality and adjacent units, invalid precision and a retry under changed inputs.",
    "outcome": "Who acts, under what authority, and what observable result distinguishes refusal from success?",
    "authority": "Which clause requires each action? Separate optional choices and show what happens without them.",
    "deadline": "Whose clock and receipt govern? Compare one unit before, at and after, early impossibility and restart.",
    "proof": "Which issuer and event prove each state? Separate acceptance, settlement and availability. Try conflicting evidence.",
    "capacity": "Is this a fresh debit or consumption of this order’s own hold? Replay at zero available. Can a second order proceed while unresolved, after either result and across rollover? Check concurrent reservations.",
    "inquiry": "Trace non-delivery, a cached answer, forwarding and silence. Can a query delay restoration or duplicate dispatch?",
    "recovery": "Reverse result and posting order. Replay after restart. What proves an error, a debt and the right to collect by this method? What prevents double booking?",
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
HEADER = ["Checks", "Rules", "Trigger", "Expected evidence", "Forbidden", "Inconclusive if"]


def cues(text):
    return {key for key, pattern in PATTERNS.items() if pattern.search(text)}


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


def draft_questions(path):
    """Read one note before IDs, sources or even the vault indexes exist."""
    pending = {"outcome", "authority", "comparison", *CONTROLS}
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith(("#", "Draft for owner review")):
            continue
        flags = cues(line)
        if (re.search(r"\b(account|mandate|access|entitlement)s?\b", line, re.I)
                and re.search(r"\b(freez\w*|froz\w*|close[ds]?|closing|closure|revok\w*|suspend\w*|block\w*)\b", line, re.I)):
            print("Lifecycle review: move the state change across a hold, return or correction. "
                  "Who may act before and after it? Test replay, revoked access and missing history.")
        if re.search(r"balance|journal|nostro|suspense|statement|posting|quote|rounding", line, re.I):
            print("Compare independent openings, movements and closes. Keep totals fixed "
                  "while swapping references or adding offsetting items. Check the rate, "
                  "cut, outstanding obligations and recovery authority separately.")
        if re.search(r"issuer|profile|message|status|acknowledg|receipt|notification|statement", line, re.I):
            print("Evidence review: keep the payload fixed and change the issuer, role, "
                  "direction, release, original, purpose, stage or authority. Which precise "
                  "claim survives? Remove one binding and repeat with a proven conflict.")
        if re.search(r"dispatch|withdraw|cancel|revok|expir|outbox|replay|retry", line, re.I):
            print("Race review: swap durable decisions and insert a crash at every cut. "
                  "Test stale workers, lost replies, changed identity, missing capabilities "
                  "and repeated recovery. Which proof excludes a competing effect?")
        # Capacity at reservation and at booking can refer to the same funds.
        if re.search(r"\b(?:available (?:[A-Z]{3} |customer )?(?:below|balance|funds|amount)|"
                     r"(?:existing|outstanding|matching|intact) hold)\b", line, re.I):
            flags.add("capacity")
        if flags:
            print(f"{path.name}:{n} [{', '.join(sorted(flags))}] {line[:90]}")
            pending.update(flags)
    for check in sorted(pending):
        print(f"[{check}]", QUESTIONS[check])
    print("Draft prompts only. Recheck against the primary evidence and run --review after indexing.")
