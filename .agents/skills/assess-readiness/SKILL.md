---
name: assess-readiness
description: Check the evidence and approvals for a proposed builder handoff.
---

# Assess readiness in Banking Lab

Read the [shared instructions](../../../AGENTS.md) and [Readiness criteria](../../../09-Research-Governance/Definition-Of-Ready.md). Work within the requested scope.

Run python3 scripts/research.py --ready ID from the root or inspect the full dependency set manually. Report unresolved sources, cases, contradictions, review and approval separately. Verify the actual owner decision before release. Never copy the vault or private evaluation material into a builder workspace.

Before recommending policy or escalating an open question follow [decision research](../../../09-Research-Governance/Decision-Research.md). Compare the evidence layers and bank examples, check conflicts and run the decision check. Keep incomplete research with the researcher.

Report the evidence checked and any limits. For edits follow the vault checks and handoff rules.

Run `python3 -B scripts/research.py --controls RULE` for the proposed scope. Follow [draft review](../../../09-Research-Governance/Draft-Review.md) to inspect logging, monitoring, audit, tracing, privacy and independent proof for every participating boundary. Record omissions even when cases exist.

Use [Specification verification](../../../09-Research-Governance/Specification-Verification.md) for modeled scopes. Record denominators, omissions, surviving mutations and boundary failures separately from the three readiness dimensions. Distinguish an unmodeled scope from a passing one.

A technically unresolved capability may require a deferred simulation. Preserve legal UNASSESSED where no separate legal determination exists. Require an independent build-specific observation to promote any technical claim.

Use [shift-left](../shift-left/SKILL.md) at entry and on a missed finding. Resume the original task after checking the method.
