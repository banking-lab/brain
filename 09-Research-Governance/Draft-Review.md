# Reviewing a draft before approval

## What the first audit missed

The original inventory could flag a mixed rule, missing link or recorded gap. The first audit already flagged mixed obligations and the daily counter in G002. The checker accepted a rule ID anywhere in the example note, followed only declared dependencies and had no way to ask what the draft left out. The review instructions asked people to challenge boundaries but the checker accepted no evidence of that work beyond a link and later attestations. This explains how the inventory could pass while the first SCT Inst review still found G009–G013. Handoff was already blocked.

The word “route” triggered consent review in a deferral rule. Revocation alone was missed. A linked case could mention withdrawal without testing the contract. Hold the facts constant and vary channel, accepted edition and evidence of the communicated window. Compare an absent window with a lost record. For a later collection, remove the error or the collection authority independently. The consent and recovery cues prompt this review. They cannot determine contractual fit.

## Before numbering rules

Run `python3 -B scripts/research.py --draft 05-Specifications/Instant-Transfers.md` with the path of the note being written. This reads the draft alone, including prose and tables. It prints questions even before a matrix or gap register exists. Exit zero means the prompts were generated. Matched wording only locates leads. The shared review questions print every time and the command lists checks with no matching words. Decide whether each applies. Work through the following questions against the primary sources before drafting answers. Use this list manually without Python.

| Check | Challenge |
|---|---|
| comparison | Identify the same business effect under another product, rail or ledger model. What would break if its rule were copied? |
| sequence | Vary decision, send, receipt and posting independently. Reconcile before and after compensation. Does resolving an alert erase a missed duty? |
| priority | Fail two gates simultaneously, vary precision and replay the original identity. Identify the first visible refusal and effects already allowed. |
| outcome | Identify the actor and authority, initial state, refusal, success and evidence unavailable to the observer. |
| authority | For each action find the applicable clause, exceptions and effective dates. Remove an optional step and check whether the duty still holds. Split local policy from the external duty. For a scan or amending text, was an enlarged page image checked for struck-through words? |
| deadline | Name the receiving actor and clock. Try one unit before, at and after the boundary, known impossibility before expiry and restart. |
| proof | Separate acceptance, settlement and actual availability. Identify which actor can attest to each. Try contradictory results in both orders. |
| capacity | Trace another order during uncertainty, after each result and over rollover. Include concurrency and unrelated holds. At booking distinguish fresh capacity from this order’s own reservation. With exactly the principal available before reservation, book once and replay after available funds reach zero. Lookup must precede any new funding test. |
| inquiry | Trace the original path, non-delivery, cached response, forwarding, silence and retries. Check which actions cannot wait. |
| recovery | Reverse the order of result and posting. Replay after restart. Distinguish correction of error, existence of a claim and authority for the collection method. Replay after spending and check for duplicate effects. If a sentence gives money back, by a refund, the end of a hold, a payable that goes back or a denied agreement, list every other sentence in any note that can give money back for the same payment. Run each pair in both orders with amounts. The text must say what happens if the money is already back. |
| consent | Change terms, payee, limits and route between verification, authorization, receipt and dispatch. Identify when consent must be renewed. |

## After indexing

Run `python3 -B scripts/research.py --review RULE` with a rule ID, or omit the ID for all drafts. The scoped check includes prerequisites. It reports source, gap and mixed-rule blockers before sign-off, flags explicit rule references missing from the dependency closure and locates prose for inspection. The delivery check names each rule that a change leaves without a kind of case that its own words ask for. Verify each reference. Add real prerequisites to [[Coverage-Matrix]]. For comparisons or exclusions, explain them outside the behavior row so they do not create artificial dependencies.

For each rule use the exact table in [[Business-Rule-Template]] in the public example note linked by the matrix. Upgrade existing examples in place where possible. One row may exercise several checks or rules only when the evidence actually covers each one. Use space-separated IDs and check names. Write concrete inputs, observable evidence, prohibited side effects and what missing history would prevent a verdict. For authority include mapped source IDs and the exact clause supporting each obligation. Keep local choices in their own rule. Register unanswered questions in [[Knowledge-Gaps]] instead of inventing expected outcomes.

Every rule needs outcome. External and mixed rules also need authority. Other checks follow wording in the rule row using [these patterns](../scripts/review.py). A match can be incidental. In that case show the boundary with a counterexample explaining why the effect is excluded. Unnumbered prose is advisory because the checker cannot reliably assign it to a rule. Index operative prose. Look for omissions even when no keyword matches.

The checker validates table fields, IDs and source mapping. It cannot verify that a clause entails a claim, that a case exercises every tagged branch or that the rule covers every relevant event. Human or independent agent review must still compare the cases with original evidence. The table records proposed expectations only. An edit changes the example note and therefore the revision used by [[Definition-Of-Ready]].

## Rollout · 2026-12-28

The first run found no structured case tables for the 112 existing rules. Existing links and narrative scenarios remain useful. Migrate them as each scope is reviewed. The scoped check also found that INS-07 refers to INS-06 outside its declared prerequisites. Review that edge before resuming [[Instant-Audit]]. The [synthetic regression tests](../scripts/test_research.py) exercise timeout, capacity, proof, recovery and consent prompts with an empty gap register, plus an unindexed draft and a missing dependency. No payment policy was changed.
## Ordering and competing failures · 2026-12-29

The earlier detector missed clocks written as 16:00, queues, overdue states and precision rules. A proof example could show only final balances and conceal the wrong posting order. Check intermediate balances against primary process steps. Split business deadlines from message deadlines and customer remedies. Map every gate in procedural prose and test paired failures. Synthetic regressions exercise these cues before and after indexing. Tags still require substantive review.
The scoped report also shows unnumbered tables across domain notes when they share a sequence, priority or comparison cue with the reviewed scope. Check the operator and account views even outside the rule owners. A stale hold-release checklist survived the initial ordinary review because it was outside those owners. The report is advisory. Confirm the product, phase and applicable posting before changing an example.

## Search by effect before selecting a mechanism

Discovery retrieved related words but a shared keyword did not force anyone to inspect the other system. The ordinary audit initially missed this comparison. Always ask the comparison question before indexing, even with no lexical match. For each material mechanism search the vault and primary documents for the same economic event under different names and the same name with different effects. Cover relevant sibling products, intermediated routes and alternative settlement models. Explain exclusions. Change the actor, authority, point of commitment, available information or clock while keeping the loss fixed. Record the reusable invariant, the incompatible rule and the observation distinguishing them.

For the compensation cues in scripts/review.py use a separate **comparison** public case. Put distinct mapped source IDs for the focal and contrasting evidence in Expected evidence. Include a failed analogy even if the answer is to exclude a product. Put imported effects that must never occur in Forbidden. Keep authority in another row. Comparison citations in the matrix are background only. Two identifiers check traceability, never independence or relevance. If evidence is missing keep the case outstanding. Review scope manually for omitted systems, ordinary words with other meanings and untriggered aliases. See [[Exception-Comparison]].
## Operational evidence

Run `python3 -B scripts/research.py --controls SCT-20` with the actual target. Use [[Operational-Evidence]] as a proposed reusable model. The command locates structured public cases tagged logging, monitoring, tracing, audit, privacy and proof within that target and its prerequisites. The readiness report flags missing categories. Without Python follow each dependency and check the six columns manually. Review individual hops and trust boundaries even if every tag appears. One tagged example cannot demonstrate coverage of the whole flow or actual operation. Check failure detection, access and retention, independent reconstruction, availability and recovery objectives, expected volumes and performance constraints. Keep unestablished service levels open. No operational implementation belongs in this vault.

## Cross-border controls before narrowing the example

For each endpoint and intermediary draw the customer mandate and the accounts that actually move. Test local payment to a foreign-status holder, currency held elsewhere, a documentary exception, changed status between consent and dispatch and earlier rights under an older edition. Separate the amount of the debt, amount permitted, amount sent and amount made available. Repeat with missing data before and after booking. Record what starts each clock, which restrictions override movement and which duties survive. Check both directions independently. In [[Legal-Scope]] apply shared layers only to the actors they govern. Keep citations visible in the inventory even when their URL contains a string shaped like a rule ID.
