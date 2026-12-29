---
name: shift-left
description: Before an audit, after a missed finding or owner correction, and before handoff, test whether the research method would catch the same mistake elsewhere.
---

# Shift left

Read [shared rules](../../../AGENTS.md) and [method](../../../09-Research-Governance/Harness-Improvement.md). Keep the original deliverable active.

1. Run `python3 -B scripts/shift_left.py next` for unassigned work. For a named task use `python3 -B scripts/shift_left.py assess ACC-01` with the relevant rule, source or gap ID. Use the affected list as leads. Inspect the unlinked rules, examples and citing notes it reports, then unindexed prose. An empty list is not clearance.
2. Before showing the proposed fix, ask an independent reviewer to derive a counterexample from primary material. If unavailable, say so. Compare the expected failure with what the current checks actually notice. Repeat when an owner supplies a missed concept, a review finds a late defect, a blocker appears exhausted or a clean report is misleading.
3. Classify the cause using the method. For a reusable weakness, demonstrate the miss and improve the earliest applicable skill, prompt or executable check. Run the named failure, an unrelated positive and a transfer case. Retain contrary evidence. If existing controls suffice, proceed without changing them.
4. Recheck affected work and resume the original investigation in this session. Record the evidence, disposition and remaining boundary. Stop iterating when there is no new reproducible weakness. Never manufacture a policy or release decision.
