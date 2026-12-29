# Reviewing a draft before approval

## What the first audit missed

The original inventory could flag a mixed rule, missing link or recorded gap. The first audit already flagged mixed obligations and the daily counter in G002. The checker accepted a rule ID anywhere in the example note, followed only declared dependencies and had no way to ask what the draft left out. The review instructions asked people to challenge boundaries but the checker accepted no evidence of that work beyond a link and later attestations. This explains how the inventory could pass while the first SCT Inst review still found G009–G013. Handoff was already blocked.

## Before numbering rules

Run `python3 -B scripts/research.py --draft 05-Specifications/Instant-Transfers.md` with the path of the note being written. This reads the draft alone, including prose and tables. It prints questions even before a matrix or gap register exists. Exit zero means the prompts were generated. Work through the following questions against the primary sources before drafting answers. Use this list manually without Python.

| Check | Challenge |
|---|---|
| outcome | Identify the actor and authority, initial state, refusal, success and evidence unavailable to the observer. |
| authority | For each action find the applicable clause, exceptions and effective dates. Remove an optional step and check whether the duty still holds. Split local policy from the external duty. |
| deadline | Name the receiving actor and clock. Try one unit before, at and after the boundary, known impossibility before expiry and restart. |
| proof | Separate acceptance, settlement and actual availability. Identify which actor can attest to each. Try contradictory results in both orders. |
| capacity | Trace another order during uncertainty, after each result and over rollover. Include concurrency and unrelated holds. |
| inquiry | Trace the original path, non-delivery, cached response, forwarding, silence and retries. Check which actions cannot wait. |
| recovery | Reverse the order of result and posting. Replay after restart. Identify authority to collect and check journals for duplicate effects. |
| consent | Change terms, payee, limits and route between verification, authorization, receipt and dispatch. Identify when consent must be renewed. |

## After indexing

Run `python3 -B scripts/research.py --review RULE` with a rule ID, or omit the ID for all drafts. The scoped check includes prerequisites. It reports source, gap and mixed-rule blockers before sign-off, flags explicit rule references missing from the dependency closure and locates prose for inspection. Verify each reference. Add real prerequisites to [[Coverage-Matrix]]. For comparisons or exclusions, explain them outside the behavior row so they do not create artificial dependencies.

For each rule use the exact table in [[Business-Rule-Template]] in the public example note linked by the matrix. Upgrade existing examples in place where possible. One row may exercise several checks or rules only when the evidence actually covers each one. Use space-separated IDs and check names. Write concrete inputs, observable evidence, prohibited side effects and what missing history would prevent a verdict. For authority include mapped source IDs and the exact clause supporting each obligation. Keep local choices in their own rule. Register unanswered questions in [[Knowledge-Gaps]] instead of inventing expected outcomes.

Every rule needs outcome. External and mixed rules also need authority. Other checks follow wording in the rule row using [these patterns](../scripts/review.py). A match can be incidental. In that case show the boundary with a counterexample explaining why the effect is excluded. Unnumbered prose is advisory because the checker cannot reliably assign it to a rule. Index operative prose. Look for omissions even when no keyword matches.

The checker validates table fields, IDs and source mapping. It cannot verify that a clause entails a claim, that a case exercises every tagged branch or that the rule covers every relevant event. Human or independent agent review must still compare the cases with original evidence. The table records proposed expectations only. An edit changes the example note and therefore the revision used by [[Definition-Of-Ready]].

## Rollout · 2026-12-28

The first run found no structured case tables for the 112 existing rules. Existing links and narrative scenarios remain useful. Migrate them as each scope is reviewed. The scoped check also found that INS-07 refers to INS-06 outside its declared prerequisites. Review that edge before resuming [[Instant-Audit]]. The [synthetic regression tests](../scripts/test_research.py) exercise timeout, capacity, proof, recovery and consent prompts with an empty gap register, plus an unindexed draft and a missing dependency. No payment policy was changed.
