---
name: assess-evidence-sufficiency
description: Decide whether further documentary research is useful for a Banking Lab gap.
---

# Assess evidence sufficiency

Read [shared instructions](../../../AGENTS.md) and [blocker resolution](../../../09-Research-Governance/Blocker-Resolution.md). Work only on the requested scope.

Before stopping a bank comparison run `python3 -B scripts/research.py --expand GAP` with the actual gap. Follow [the expansion procedure](../../../09-Research-Governance/Blocker-Resolution.md) and [record each stage](../../../09-Research-Governance/Research-Expansion.md). When initial banks leave the trigger unanswered, widen to peers and the relevant scheme footprint without waiting for a prompt. Generate local terminology from issuer texts, run the suggested searches, check editions and pursue new mechanisms across banks, vendors and authorities. Distinguish screens from inspected terms. Keep open leads active and explain any scope limits. Offline checks cannot establish exhaustion or permission.

Inspect each original source against jurisdiction, product, actor and event. Complete Evidence-Search under Decision-Research. Distinguish an unanswered question after a bounded search from unavailable documents, contradictions and explicit discretion. State what new evidence would change the route. Never infer permission from silence.

Run `python3 -B scripts/research.py --sufficiency GAP` with the real gap ID or follow the manual checks in the workflow. Report evidence, limits and the next warranted step. For edits update the handoff and run the vault checks.

For legal questions follow [legal scope](../../../09-Research-Governance/Legal-Scope.md). Run `python3 -B scripts/research.py --legal GAP` with the actual ID. Check shared and local primary texts per issue, effective dates, conflicting readings, access alternatives and contractual fit. Challenge omissions independently. Keep qualified interpretation open.

After changing the harness, resume the original question in the same task. Use Q targets in Resolution-Attempts for investigate and qualified questions. Pursue viable alternatives before recording an external dependency, update drafts and cases, then rerun --work. A PR or passing regression alone cannot end the investigation.
