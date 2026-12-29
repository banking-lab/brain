# Start a session

For tools that do not discover repository instructions, paste this prompt with your task.

> Read AGENTS.md and README.md at the repository root. Read the current handoff in START.md and the decision log. Follow the links for my task. Tell me which decisions are settled and what you still need to verify. Work only on my request.

## Current handoff · 2026-12-29

This page holds only the present state. Finished work is in [[Handoff-Archive]].

- **Stage** — Research and specification. No application or judge has been built. [[Evidence-Control-Review]] records an independent documentary review by agents of OPS-01 to OPS-09. [[Decision-Log]] holds the renewed review attestation for the exact current revision. Owner approval is pending, no rule has it and no handoff to builders is authorised.
- **Next task** — `login-after-death` in the [work queue](09-Research-Governance/Work-Queue.json). Run `python3 -B scripts/shift_left.py next`. A fourth challenge on 29 December objected to G016 and G017 on four rule defects. [[Account-Holder-Events]] and [[Joint-Account-Events]] now correct them. The bank acts on a recorded decision for both sending and the debit, a petition alone stops nothing, a French safeguard leaves the debtor in control and an order without valid consent is refunded. They also say when one heir may be paid a share. Both gaps need a new independent challenge. Attempts A506 to A512 in [[Resolution-Attempts]] say when to reopen each question. G015 is answered in part and also needs a fresh challenge, see A482 and A483.
- **Owner priorities · 2026-12-29** — The account lifecycle, entitlement and reconciliation audits are drafted. The source refresh (PR 16) and the renewed reviews of five gaps are done. Document forms are recorded for most PDFs that could be opened. S079 waits because its mark would withdraw the OPS-09 attestation. Six sources stay flagged. Remaining is a first independent review of a small rule set (documentary review merged in PR 18). Reviewed task pull requests may merge under [the delivery rules](AGENTS.md#finish-every-editing-task). Only the owner approves banking requirements.
- **Decisions** — [Decision log](07-Decisions/Decision-Log.md). Both Banking Lab repositories are public under MIT. Private evaluation material stays separate.
- **Open gaps** — [[Knowledge-Gaps]] and [[Blocker-Register]] cover G002, G003, G004, G007, G014, G015, G016 and G017. All stay open. [[Independent-Challenges]] holds the latest results. G003, G004, G007 and G014 passed. G002, G015 and G016 were objected to. The G015 corrections are in [[Lifecycle-Audit]] and the G016 corrections in [[Account-Holder-Events]]. Both need a new challenge. The G002 objection is unanswered. G017 was objected to in a fourth challenge, whose record is still to be merged. Its corrections are in [[Joint-Account-Events]]. A review that goes stale blocks conclusions about its own gap and is renewed when that gap is next worked on. Run `python3 -B scripts/research.py --work G002` with the actual ID. Check [[Resolution-Attempts]] for stopping points before repeating searches. [[Belgian-Update-Check]] found no relevant change in unofficial copies of Belgian payment law. Official confirmation is outstanding.
- **Drafts** — [Linked business specifications](05-Specifications/Business-Specifications.md) cover local transfers and all six interbank directions. Run `python3 -B scripts/research.py --status BKS-04` and --ready with the relevant rule. Results are public documentary checks, never executed payments.
- **Harness** — [[Harness-Improvement]] and [[Harness-Findings]]. The latest change addresses silence being read as clearance. Banking Lab evals compared the first correction with the version before it. The resolved findings and remaining limits are in the records there. Any effect on agent behavior is unmeasured.
- **Still open** — policy approval, late-success recovery, Moroccan eligibility beyond fictional scenarios, wire profiles, ledger reuse, technology and the [simulator comparison](01-Research/Research-Plan.md).

## Finding your way

Use the [index](README.md) to find a note without Obsidian. A link such as [[Decision-Log]] refers to the unique file named Decision-Log.md. Every task should be possible from a fresh checkout and an explicit request. No previous chat or vendor account is needed to read the vault.
