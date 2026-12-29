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
| HF08 | An impact list that followed one relation read as complete | Report each relation separately and list related rules without a declared link | Look up a source that is cited but supports no rule | [[Harness-Improvement]], ACC-01, S091 |
| HF09 | Prompts keyed on known words stayed silent for the same event in other words | Ask standing questions regardless of wording and name what did not match | Describe a frozen account without using freeze, close or block | [[Draft-Review]] |
| HF10 | A template, copied record or stale handoff satisfied a check on form | Compare the record with what it represents and cover new paths by default | Add a folder no check has heard of | [[Harness-Improvement]] |
| HF11 | A disposable index could stop or decide an answer | Verify it on read, replace it whole and fall back to the source | Alter one stored row and keep it valid JSON | scripts/shift_left.py |
| HF12 | Tests asserted the weak behavior or passed on a broken tool | Break the tool deliberately and require a named failure | Ignore the --fresh or --staged option | scripts/test_shift_left.py |

## Shift-left records

- Task: Account lifecycle preflight. Counterexample: Freeze an account with a pending reservation, then reverse the order of the events. Disposition: Reusable method weakness. Evidence: Earlier draft prompts lacked a specific lifecycle question. The focused controls exercise freeze, closure and an unrelated draft. Resume: Audit actual account rules and the authority to act on outstanding obligations. No new bank policy.
- Task: Verify impact scope. Counterexample: One wildcard gap covers two independent rules. Disposition: Indexing defect. Evidence: Independent review found empty scope. The regression checks both rules and flags. Resume: Recheck indexed and fresh output.
- Task: Permit autonomous delivery of reviewed work. Counterexample: A different repository supplies a task branch or the reviewed commit changes. Disposition: Reject both. Evidence: Delivery tests cover foreign heads, drafts and stale revisions. Resume: Merge scoped work only after review and required CI.
- Task: Apply shift-left to the shift-left capability. Counterexample: Look up ACC-01 and miss hold release, submit the unfilled record template and corrupt the index. An independent reader added S091, copied records, altered rows and tests that passed on a broken tool. Disposition: Reusable method weakness. The common cause is silence or form accepted as clearance. Evidence: scripts/test_shift_left.py reproduces each failure on revision 9448c70 and passes after the correction. HF08 to HF12 give transfer probes. Resume: Audit the account lifecycle from the queue. Behavioral effect on researchers awaits independent evaluation.
- Task: Weigh the first Banking Lab evals findings on lifecycle wording. Counterexample: A signatory removed between approval and dispatch raised no prompt, while closing a settings dialog did. Disposition: Reusable method weakness. More trigger words would trade misses for false alarms. Evidence: scripts/test_shift_left.py checks that the question appears once for any draft and that wording only suggests lines. HF09 records the class. Unrelated lines can still be suggested and an irrelevant draft now gets the question too. Resume: Compare misses, misleading line suggestions and reading cost on unseen cases.
