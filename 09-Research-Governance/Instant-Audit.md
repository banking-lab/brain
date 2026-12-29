# SEPA Instant Payments audit

2026-12-28 · Documentary self-review of R2 in both directions, all eight original INS rules, their proposed splits, LIM-01 and REC-02. **Blocked for builder handoff.** No payment execution, independent review or owner approval. See [[Decision-Log]] for the approved topology. Morocco, ordinary clearing, non-bank providers and one-leg-out payments are outside this review.

2026-12-29 update — [[Simulation-Review]] supersedes the single retention proposal below for fictional comparisons. G002 remains open for the legal interpretation.

## Updated draft · 2026-12-28

**Builder handoff remains blocked.** The initial findings below are historical. [[Knowledge-Gaps]] records the draft resolutions for G009–G013 and the instant part of G008. The review covered direct individual EUR orders at the fictional Belgian and French banks only.

- [[Payment-Rules]] now separates the external amount, verification and user-limit constraints from the simulated refusal order, consent, authority and retry model. [[Message-Contracts]] distinguishes the external instant profile from the simulator’s local records.
- [[Instant-Transfers]] distinguishes the five- and nine-second objectives, seven-second expiry and ten-second restoration. INS-06 covers the scheme’s timely branch. INS-14 explicitly proposes treatment of the interval after nine seconds through ten seconds. INS-07 now depends on both. INS-12 and INS-13 separate delivery certainty, commitment and usable credit.
- [[Delayed-Confirmation]] includes 57 structured public cases for the 56-rule REC-02 scope. All required case categories are indexed. Inspection of [[Coverage-Matrix]] and the impact reports shows that CLR-01 reaches ordinary settlement only, CLR-03 reaches the instant path, and CLR-04 reaches both. Shared message changes still require review across products.
- Arithmetic checks covered the 12 combinations of capacity policy, outcome and day, the example positions and the unrelated hold. Local time conversion checked 23-, 24- and 25-hour days in both bank zones. These checks do not execute payment behavior.

The remaining scoped research blocker is G002 on daily capacity. [[Shared-Control-Review]] records the G005 and G006 draft closures after cross-product review. See [[Payment-Control-Evidence]] for the limits of the comparison. No independent review, owner approval or real payment was recorded. Reproduce with the commands in [[Draft-Review]] and [[Research-Methodology]] using REC-02 as the full scope.

## Initial evidence and findings

Reconstructed the decision points from [[European-Credit-Transfers]] and compared [[Payment-Mesh]], [[Payment-Rules]], [[Instant-Transfers]], [[Delayed-Confirmation]], [[Customer-Accounts]], [[Clearing-Settlement]], [[Message-Contracts]] and [[Payment-Recovery]]. Use [[Source-Registry]] for the checked editions. S039, S050, S051, S068 and S069 were inspected for the bounded claims recorded there and in the research notes. The S040 landing page gave no useful text. The official S051 PDF supplied the provision. Recheck amendments, shared dependencies and product exclusions before release.

| Stage | Review result | Unresolved evidence or choice |
|---|---|---|
| Entry and refusal | R2 separates reachability from customer eligibility. Amount precision and range match S068 p. 18. The €500 equality and concurrent €50 cases in [[Payment-Rules]] exercise different limits. | G005, G006, G008 and G013 cover identity, authority, unnumbered precedence and changes before dispatch. Field validity alone cannot authorize an order. |
| Receipt and dispatch | INS-01 assumes simultaneous authorization and receipt. INS-02 uses a fictional prefunded service. | Capture both events and the active configuration. Split external duties from the proposed clock and reservation model. |
| Service decision | INS-03 and INS-05 measure different payer-bank targets. INS-04 combines the beneficiary service deadline with local settlement. | G010 covers known inability to deliver. G009 covers the missing proof between service acceptance and recipient availability. Check the payee ten-second obligation even when the payer hears nothing. |
| Payer outcome | INS-06 and INS-07 branch on what reached the payer bank. Client reply loss, rejection and absent confirmation yield different histories. | G009 also affects what counts as confirmation. A positive at 10,000 ms passes the proposed arrival ordering only if authoritative. Missing history cannot establish silence. |
| Restoration | INS-07 now isolates the account and notice duties. INS-09 applies the hold model. INS-10 selects an optional query. INS-11 separates late notices from INS-08 accounting. | G011 covers investigation responses. MSG-05 remains too general. Restoration cannot depend on the inquiry succeeding. |
| Next order | LIM-01 makes the existing retention proposal visible. The second-order table in [[Delayed-Confirmation]] shows how the choice changes customer access. | G002 stays open. Retention can block a customer indefinitely. Releasing can admit two successful orders over the limit. Neither choice is approved. |
| Reconciliation | REC-02 now links the inquiry, outcome, discrepancy and escalation paths. The late-success example balances only when no earlier asset entry exists. | G012 requires both journal orderings and an explicit recovery boundary. Neither a settlement record nor a timeout authorizes collecting again. |

## Initial harness result

S051 reaches R2, INS-01 through INS-11, LIM-01 and REC-02. Changes to INS-07 propagate to the late and local branches and REC-02. Review the client lookup in REC-01 and the reverse-direction example in [[Business-Specifications]] manually too. The matrix records one example link per rule. Inspect the public cases for partial coverage and forbidden effects.

All fourteen named scopes remain blocked. REC-02 pulls in shared message, configuration, account, clearing and recovery rules. Its CLR-04 link also brings in ordinary CLR-01 because the matrix cannot distinguish alternative product branches. Check that dependency before treating an ordinary window as an instant prerequisite. Imported citations, missing prerequisite examples, mixed rules and the gaps in [[Knowledge-Gaps]] remain separate from the missing independent review and approval.

The follow-up above supersedes this initial dependency and blocker inventory.
