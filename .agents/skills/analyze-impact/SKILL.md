---
name: analyze-impact
description: Trace a changed banking source or rule through dependent specifications.
---

# Analyze impact in Banking Lab

Read the [shared instructions](../../../AGENTS.md) and [Coverage matrix](../../../09-Research-Governance/Coverage-Matrix.md). Work within the requested scope.

Run python3 scripts/research.py --impact ID from the root or follow source and dependency cells in reverse. Treat rules listed as unlinked as possible missing dependencies. Add an edge only when the behavior depends on it. If the other rule waits for an open question, first ask whether you need its open part. If not, depend on the rule that holds only its settled part, or split that part off if no such rule exists. Check linked examples, decisions and unnumbered prose too. Explain the effect on each affected group. Preserve existing approvals as history and request renewed review for changed scope.

Report the evidence checked and any limits. For edits follow the vault checks and handoff rules.

Use [shift-left](../shift-left/SKILL.md) at entry and on a missed finding. Resume the original task after checking the method.
