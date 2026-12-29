# Ledger trials

Public examples for owner review · 2026-12-28 · Proposed comparisons only. No software has executed these trials. See [[Ledger-Coordination]], [[Tokenised-Deposits]], [[Bank-Adapter-Contract]] and [[Independent-Judge]]. Keep private evaluation material separate.

## Control and comparison

Use identical starting snapshots and permissions. Reset between conventional R4, passive mirror, shared coordination and independent coordination. Only change the coordination mode. Use the same simulated clock and distinct run IDs. The sender and recipient must have no other activity except where stated.

| Direction | Start | Expected after one completed order |
|---|---|---|
| BE → MA, €100 | BE customer €200, MA customer MAD 20, BE and MA deposits at FR €500 and €300, permitted inward purpose | BE customer €100, MA customer MAD 1,100, deposits €400 and €400 |
| MA → BE, €100 | MA customer MAD 2,000, BE customer €200, same deposits, authorized €100 completed-service invoice | MA customer MAD 920, BE customer €300, deposits €600 and €200 |

The rate is 10.80 MAD per EUR, zero fees. Compare FR's two deposit liabilities to the banks' individual nostro assets. FR deposits sum to €800 before and after each run. Check movements, not only ending balances. One origin debit, one FR journal pair, one MA currency conversion and one destination credit. No French retail customer changes. Bank-owned mirrors do not enter the sum.

## Faults and boundaries

| Case | Perturbation | Expected observations and forbidden side effect |
|---|---|---|
| 01 | Replay an imported statement, then omit the next period | ADP-01 accepts the duplicate once and flags the missing period. No opening balance invented. |
| 02 | Passive mirror stalls for the whole run | Conventional order can finish. Mirror comparison stays unresolved. No second payment when it resumes. |
| 03 | Two of three banks approve with four validators online | DLT-08 blocks dispatch. Consensus cannot supply missing business consent. |
| 04 | Last approval and dispatch decision at 29,999 / 30,000 / 30,001 ms | First may dispatch. Second and third expire before dispatch, release once and never reach FR. |
| 05 | Dispatch recorded at 29,999 ms, relay crashes before acknowledgment | At expiry retain the pending order. Query by original identity and recover one dispatch. No time-based refund. |
| 06 | Two of four validators unavailable on the receiving private ledger before readiness | That ledger stalls. Independent mode cannot count an unfinalized event. No automatic mode switch. |
| 07 | Local contract call fails inside a finalized block | Preserve failure and withhold approval. Block inclusion alone cannot advance the payment. |
| 08 | FR has €100 at preparation, another authorized order consumes €0.01 before booking | FR checks €99.99 and rejects the €100. Release on definitive rejection. No overdraft. |
| 09 | FR books, destination loses advice and coordinator reports expiry | Verify F-9 through FR and recover only the missing advice. No refund or second journal. |
| 10 | Duplicate notification and overlapping historical log replay | ADP-03 and ADP-05 retain multiple attempts with one application. No extra credit. |
| 11 | Late event has the former terms version or a different contract | Quarantine mismatched evidence. No reinstatement of consent. |
| 12 | Issuance recorded but activation reply lost | DEP-08 checks issuer history before resuming. Combined spendable amounts cannot exceed the original claim. |
| 13 | Redemption retired €20, then core unavailable | Show a €20 outstanding redemption. Restore the ordinary balance once on recovery. Never recreate the retired units. |
| 14 | Conditional study has €100 locked and no credit sent, then expires | Obtain non-dispatch evidence and a linked return. Original funding and return remain visible. |
| 15 | Conditional credit sent but outcome missing at cut-off | Investigate the credit, prohibit automatic sweep and maintain exposure until authoritative evidence arrives. |
| 16 | Recipient credit visible but recipient journal unavailable to observer | Customer-visible success is evidence of a report. Mark the affected verification inconclusive. |
| 17 | Duplicate debit followed by a matching refund | Fail even though final balances agree. |
| 18 | Commitment at 23:59:59 UTC and FR journal after midnight | Preserve both dates, show open work at the first cut and reconcile it once in the next period. No duplicate opening position. |

## What to measure

Record customer authorization, readiness, dispatch, FR booking, beneficiary availability and reconciliation times separately. Use UTC midnight as the proposed comparison cut, preserving bank value dates. A matching observation requires the original identity, role, amount, currency and journal lineage. Compare delays, outstanding funds, missed updates, interventions and discrepancies across modes. A single run cannot establish throughput or production reliability.

A known prohibited effect fails. Missing evidence makes only the affected check inconclusive. A clean refusal can pass. Report service timing and financial correctness separately. Retain a coordination mode for further research only if the evidence shows a useful difference, such as detecting incompatible acceptance earlier or recovering an ambiguous payment with fewer interventions.
