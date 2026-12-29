# Harness findings

Sanitized retrospective, 2026-12-29. These are failure classes from prior work. No private conversations or hidden fixtures are required to reproduce the public checks.

| ID | Earlier miss | Earliest intervention | Transfer probe | Evidence |
|---|---|---|---|---|
| HF01 | An indexed example hid incomplete evidence | Demand an outcome with a forbidden effect and uncertainty | Replace the negative example with another success | [[Draft-Review]], [[Book-Review]] |
| HF02 | Daily usage analysis overlooked an existing reservation | Distinguish consumption of a hold from a fresh debit | Book at zero available after a hold | [[Payment-Control-Evidence]], G002 |
| HF03 | A shared default was assumed too early | Separate external rules from bank configuration | Compare two settings with all other facts fixed | [[Configuration-Review]], [[Simulation-Review]] |
| HF04 | Equivalent remedies had different names | Search by business effect and challenge the analogy | Refund before settlement versus return after settlement | [[Exception-Comparison]] |
| HF05 | A process review ended before all accessible work was done | Keep the original question active through a harness change | A second unresolved jurisdiction after a source is found | [[Resolution-Attempts]], G014 |
| HF06 | Message presence was mistaken for authority | Vary issuer, stage or original reference independently | Keep a receipt while changing its issuer | [[Message-Audit]] |
| HF07 | Matching totals hid a wrong posting | Reconcile independent populations by identity | Swap references while keeping the net fixed | [[Book-Review]] |

## Shift-left records

- Task: Account lifecycle preflight. Counterexample: Freeze an account with a pending reservation, then reverse the order of the events. Disposition: Reusable method weakness. Evidence: Earlier draft prompts lacked a specific lifecycle question. The focused controls exercise freeze, closure and an unrelated draft. Resume: Audit actual account rules and the authority to act on outstanding obligations. No new bank policy.
- Task: Verify impact scope. Counterexample: One wildcard gap covers two independent rules. Disposition: Indexing defect. Evidence: Independent review found empty scope. The regression checks both rules and flags. Resume: Recheck indexed and fresh output.
- Task: Permit autonomous delivery of reviewed work. Counterexample: A different repository supplies a task branch or the reviewed commit changes. Disposition: Reject both. Evidence: Delivery tests cover foreign heads, drafts and stale revisions. Resume: Merge scoped work only after review and required CI.
- Task: Refresh sources flagged for review. Counterexample: A scanned amendment prints *effectif* in struck-through type, and quick viewing or OCR can present deleted words as current law. Disposition: Reusable method weakness, recorded without a skill change. Evidence: [[Moroccan-Vigilance]] read the struck words in Article 27 as added. Viewing S251 p. 8 enlarged showed the strike in all three places. Resume: Inspect amending scans as enlarged images before recording wording. Authenticate S251 under G003.
- Task: Audit account lifecycle, entitlement and closing records. Counterexample: Freeze the payer after sending but before the final debit, then repeat with an attachment, a card block and a lost signatory. Disposition: Draft omission, with a missing legal source kept open as G015. The lifecycle question in pull request 15 already asks for this change of state, so no checker changed here. Evidence: [[Lifecycle-Audit]] lists fourteen counterexamples against the earlier drafts. Resume: Look for authority on the payer's own transfer in progress under Q022.
- Task: Independent review of OPS-01 to OPS-09. Counterexample: Lose a refusal in a crash before its event is written, or end a clock interval exactly at the deadline. Disposition: Isolated draft error. Evidence: [[Evidence-Control-Review]] lists the ambiguous rules although the scoped automated review was clean. The existing blind derivation step exposed them, so no harness change was made. Resume: Put the settings and the exact reviewed revision to the owner. No approval recorded.
