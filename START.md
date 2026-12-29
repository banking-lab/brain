# Start a session

For tools that do not discover repository instructions, paste this prompt with your task.

> Read AGENTS.md and README.md at the repository root. Read the current handoff in START.md and the decision log. Follow the links for my task. Tell me which decisions are settled and what you still need to verify. Work only on my request.

## Current handoff · 2026-12-29

This page holds only the present state. Finished work is in [[Handoff-Archive]].

- **Stage** — Research and specification. No application or judge has been built. [[Evidence-Control-Review]] records an independent documentary review by agents of OPS-01 to OPS-09. [[Decision-Log]] holds the review attestation for that exact revision. Owner approval is pending, no rule has it and no handoff to builders is authorised.
- **Next task** — `account-lifecycle` in the [work queue](09-Research-Governance/Work-Queue.json). Run `python3 -B scripts/shift_left.py next`. Start from ACC-01 and inspect the unlinked rules it lists, especially ACC-05 and ACC-06. Determine who may act when an account freezes or closes while a hold, return or correction is outstanding. That is a review question, not an approved rule.
- **Owner priorities · 2026-12-29** — After the harness work: the queued account lifecycle, entitlement and reconciliation audits, then source refresh with the stale G002 and G014 review records (first pass merged in PR 16), then a first independent review of a small rule set (documentary review merged in PR 18). These may run in parallel. Reviewed task pull requests may merge under [the delivery rules](AGENTS.md#finish-every-editing-task). Only the owner approves banking requirements.
- **Decisions** — [Decision log](07-Decisions/Decision-Log.md). Both Banking Lab repositories are public under MIT. Private evaluation material stays separate.
- **Open gaps** — [[Knowledge-Gaps]] and [[Blocker-Register]] cover G002, G003, G004, G007 and G014. Run `python3 -B scripts/research.py --work G002` with the actual ID. Check [[Resolution-Attempts]] for stopping points before repeating searches. [[Belgian-Update-Check]] found no relevant change in unofficial copies of Belgian payment law. Official confirmation is outstanding.
- **Drafts** — [Linked business specifications](05-Specifications/Business-Specifications.md) cover local transfers and all six interbank directions. Run `python3 -B scripts/research.py --status BKS-04` and --ready with the relevant rule. Results are public documentary checks, never executed payments.
- **Harness** — [[Harness-Improvement]] and [[Harness-Findings]]. The latest change addresses silence being read as clearance. Banking Lab evals compared the first correction with the version before it. The resolved findings and remaining limits are in the records there. Any effect on agent behavior is unmeasured.
- **Still open** — policy approval, late-success recovery, Moroccan eligibility beyond fictional scenarios, wire profiles, ledger reuse, technology and the [simulator comparison](01-Research/Research-Plan.md).

## Finding your way

Use the [index](README.md) to find a note without Obsidian. A link such as [[Decision-Log]] refers to the unique file named Decision-Log.md. Every task should be possible from a fresh checkout and an explicit request. No previous chat or vendor account is needed to read the vault.
