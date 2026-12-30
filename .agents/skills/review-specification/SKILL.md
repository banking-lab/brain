---
name: review-specification
description: Challenge a proposed Banking Lab specification before owner review.
---

# Review specification in Banking Lab

Read the [shared instructions](../../../AGENTS.md) and [Review protocol](../../../09-Research-Governance/Research-Methodology.md). Work within the requested scope.

Derive the expected result from original evidence before comparing the draft. Test equality, conflicting events, replay and unavailable history. Identify the exact conflicting rules or missing decision. Distinguish self-review from independent review and record the reviewer and scope only if actually known.

Follow [draft review](../../../09-Research-Governance/Draft-Review.md) while drafting and after indexing. Challenge the evidence even when the gap register is empty.

Before recommending policy or escalating an open question follow [decision research](../../../09-Research-Governance/Decision-Research.md). Compare the evidence layers and bank examples, check conflicts and run the decision check. Keep incomplete research with the researcher.

Report the evidence checked and any limits. For edits follow the vault checks and handoff rules.

Before indexing, draw the posting sequence from the governing procedure. At each boundary record the deciding actor, send time, receipt time, booked balance, availability and outstanding duty. Move one event across the clock, replay after a compensating entry and test two failures together. Trace operative prose to a numbered rule and its public evidence even where no cue fires. See [[Draft-Review]].

Where amounts depend on the order of events, list every event that moves, restricts, pays out, returns or releases money, including a second one of the same kind. For each event list every rule that applies when it happens. Then write a small throwaway program outside the vault that runs up to about six events in every order. Transcribe each step from the rule text and name its rule. Have someone who did not write the program compare the lists and steps with the text, or report that nobody did, because a sum that adds up cannot show a misread rule. Where the text gives no answer or two, stop that order and report a gap instead of choosing one. After each step check that the money adds up and that every part of it has one status. Report the shortest failing order for each gap and check it against the text by hand. Count the gaps that the text does answer as false gaps and report how many true and false gaps you found, so that the value of this step can be judged. When editing is in scope, register an open answer in [[Knowledge-Gaps]] and add the order to the public cases once the rule gives one result. Delete the program. Keep the event list, the rule behind each step and the number of orders run in the review record. List what the program left out and read those rules by hand.

After a change to a rule on amounts, put every public case of that rule in the reviewer's scope, including cases that the change does not mention. Ask which cases the final text contradicts and how many the reviewer worked out.

For every rule of the draft, name the person or bank that acts and the step. Then search the rules that already passed a review or that the owner has approved, both recorded in [[Decision-Log]], for that same actor or step, including the tables and prose that they own. Report every place where the draft and that rule lead to a different result, also when each is correct alone. The log names many of them only as a range such as MSG-01 to MSG-09, so read the notes it links and not only the IDs. An approved rule stands, so the draft changes or the owner decides. If the other rule only passed a review, say which of the two the evidence supports, or that it does not decide. If the draft says that a fact, a record or a silence may no longer be trusted, search all notes with rules, cases, requirements or architecture, drafts included, for a rule that still acts on it. Look for other words too, such as "missing", "not there" or "does not hold it". Report it if the two lead to a different result, unless the texts clearly and consistently say which comes first. A rule that only answers with REVIEW or "inconclusive" is no conflict by itself.

Before narrowing scope, search by business effect across products, rails and ledger models. Compare actors, authority, commitment, evidence and clocks. Test a failed analogy and record the transferable invariant and exclusions under [[Draft-Review]]. Keep comparison evidence separate from authority.

For legal questions follow [legal scope](../../../09-Research-Governance/Legal-Scope.md). Run `python3 -B scripts/research.py --legal GAP` with the actual ID. Check shared and local primary texts per issue, effective dates, conflicting readings, access alternatives and contractual fit. Challenge omissions independently. Keep qualified interpretation open.

Run `python3 -B scripts/research.py --controls RULE` for the proposed scope. Follow [draft review](../../../09-Research-Governance/Draft-Review.md) to inspect logging, monitoring, audit, tracing, privacy and independent proof for every participating boundary. Record omissions even when cases exist.

Before seeing the draft, ask an independent reviewer to derive obligations, counterexamples and uncertainty from primary evidence alone. Preserve the result before comparison. Map critical paths to separate expectations and observations. Run both checks in [Specification verification](../../../09-Research-Governance/Specification-Verification.md). Remove a high-value example while preserving aggregate coverage and check the named failure.

Run `python3 -B scripts/research.py --interactions RULE` with the actual rule. Inspect missed interactions before selecting cases. Use [history review](../../../09-Research-Governance/History-Review.md) to enumerate competing writers, independent evidence and crash cuts. Keep authoritative order, eligibility and legal effect separate.

For each consequential observation name the precise fact it supports. Hold the type fixed and swap issuer, authority, purpose, original reference, stage or leg one at a time. Require an affirmative witness, a misleading near match and an unknown. Verify that controls and readiness detect a promoted counterexample. See [Message audit](../../../09-Research-Governance/Message-Audit.md).

For each critical counterexample record the dimensions that must conflict and those that must be missing. Replace the entire example with an internally consistent success. Require a named diagnostic even before comparing review fingerprints. Check whether a failed reconciliation remains visible through controls and readiness. See [Book review](../../../09-Research-Governance/Book-Review.md).

After any change to a rule or its operative prose, treat the correction as new and unreviewed text. Rerun the earlier fault traces on it first. Then ask a reader who proposed none of its wording to write the expected behavior for several faults before reading, and to read the whole set, not only the edits. Report a trace on which two implementers would reach different verdicts. Describe the property that is missing and leave the wording to the author. Prefer removing or simplifying text when a correction adds conditions. A clean automated review cannot show that two sentences agree. One clean reading does not prove completeness.

Use [shift-left](../shift-left/SKILL.md) at entry and on a missed finding. Resume the original task after checking the method.
