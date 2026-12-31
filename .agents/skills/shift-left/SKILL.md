---
name: shift-left
description: Use before an audit, after a missed finding or owner correction, before handoff, and before you give a person a page, list, report or question that binds the owner. Test whether the result answers what the person asked and whether the method would catch the same mistake elsewhere.
---

# Shift left

Read [shared rules](../../../AGENTS.md) and [method](../../../09-Research-Governance/Harness-Improvement.md). Keep the original deliverable active.

**If a person will read or use the result,** such as a page, a list, a report or a question to the owner, start with the words in which they asked for it. Write down the questions that they want to answer from the result, and what they would have to see. If the request reached you through somebody else, compare that summary with the original words. If you cannot reach those words, ask whoever passed the request on for them, and until then say that you work from a summary. This does not apply to work whose result only a check or another tool reads, such as a script fix.

1. Run `python3 -B scripts/shift_left.py next` for unassigned work. For a named task use `python3 -B scripts/shift_left.py assess ACC-01` with the relevant rule, source or gap ID. Use the affected list as leads. Inspect the unlinked rules, examples and citing notes it reports, then unindexed prose. An empty list is not clearance.
2. Before showing the proposed fix, ask an independent reviewer to derive a counterexample from primary material. If unavailable, say so. Compare the expected failure with what the current checks actually notice. Repeat when an owner supplies a missed concept, a review finds a late defect, a blocker appears exhausted or a clean report is misleading.
3. Classify the cause using the method. For a reusable weakness, demonstrate the miss and improve the earliest applicable skill, prompt or executable check. Run the named failure, an unrelated positive and a transfer case. Retain contrary evidence. If existing controls suffice, proceed without changing them.
4. Recheck affected work and resume the original investigation in this session. Record the evidence, disposition and remaining boundary. If a person reads the result, give an independent reader only that person's words and the finished result, not the diff or your description, and ask what they cannot answer from it. If no independent reader is available, answer the questions yourself from the result alone and say that nobody else read it. Send a question whose answer binds the owner only after every reader you asked has reported and their findings are settled. For an approval follow [Definition of ready](../../../09-Research-Governance/Definition-Of-Ready.md). A short question about a fact needs no reader. Do not call it done while a stated limit leaves out part of what was asked. Correct it or say first what is missing. Stop iterating when there is no new reproducible weakness. Never manufacture a policy or release decision.
