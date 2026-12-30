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

## Dispatch and stop evidence

Draft controls for G007. Run as paper comparisons now. External execution awaits separate approval. In each direction reset the €100 fixture, hold only at the origin and compare conventional and passive baselines with the proposed shared and independent preparation modes. Compare ordinary behavior only where the same guard exists. Do not attach a preparation deadline to an uncoordinated bank.

| Checks | Rules | Trigger | Expected evidence | Forbidden | Inconclusive if |
|---|---|---|---|---|---|
| outcome consent deadline capacity sequence | DLT-06 DLT-07 | Bind one version at T and change quote, route, limit or mandate before final approval | One order hold, invalidate stale approval and recheck all three actors. FR liquidity remains indicative. At expiry suppress undecided work once | Reuse approvals or reserve again on restart | No version, original T or hold ownership |
| outcome consent proof deadline sequence priority capacity | DLT-08 DLT-09 DLT-10 | Race dispatch, effective stop and expiry with restart at every cut | Dispatch first preserves intent and work. Stop first seals every exit. Expiry first seals every exit. Require ordered durable evidence, one terminal decision and one disposition per reservation | Send on stale authority, double release or replace unknown dispatch | Winner, release identity or cross-channel intake missing |
| outcome consent deadline sequence proof | DLT-08 DLT-09 | Final approval at 29,999 ms then commit at 29,999, 30,000 or 30,001 | Only first can commit. Equality and later block dispatch and release eligible reservations once on proven suppression. Uncertain interval requires inquiry | Order by queue arrival or extend T on restart | Missing clock error bound or commit time |
| outcome consent inquiry sequence proof recovery | DLT-08 ADP-04 | Pause worker with copied payload, revoke generation and acknowledge effective cancellation, then resume stale worker and lose reply | Zero egress across original and backup sender, no FR movement. Reject stale generation before send, record denial and query independent egress history. Proven rollback has no relay event | Dispatch a copied payload or repeat the hold | No independent egress roster, original decision or receiver history |
| outcome consent deadline sequence inquiry recovery proof | DLT-10 ADP-02 ADP-05 | Commit at 29,999 then crash before reply and read stale negative after expiry | Preserve outstanding position, query original by stable ID. Reconcile committed entry before retry. Stop automatic retry if dedup or lookup is absent | Treat silence as suppression, release by timeout or initiate another payment | Primary journal or dedup horizon missing |
| outcome consent sequence proof recovery | DLT-09 DLT-10 DLT-13 | Withdrawal between dispatch decision and payer debit, vary actual transmission and FR booking then replay late advice | Preserve intake. Fence unsent work. Seek stop if sent. On effective MA withdrawal after FR funding isolate €100 exposure, no customer conversion. Late advice preserves exposure and reconciles the recipient separately. If effectiveness is unknown keep authority review open | Infer legal cutoff from dispatch or reverse FR without authority | Effectiveness, debit order or FR proof missing |
| outcome proof inquiry monitoring deadline recovery | DLT-14 DLT-10 | Lose advice and alarm worker, restore at 59,999, 60,000 or 60,001 ms from dispatch | At threshold open one inquiry. Recover a missed alarm with original due time. Escalate once at 24 hours open and keep owner assigned | Reset clock, refund on silence or silently close | Protected timer history or case owner missing |
| outcome logging monitoring tracing audit privacy proof recovery | DLT-08 DLT-10 ADP-04 | Lose every span during failover, replay an agent tool request and deny access to the raw order | Rebuild one decision from independent protected records. Observe monitor-loss alert, denial, original outcome and separate attempts | Log raw payload, count a span as proof or permit agent override | Observer heartbeat, actor or durable audit sequence missing |
| outcome sequence proof recovery | ADP-02 ADP-05 | Same opaque identity on a second channel with changed amount, then exact replay after read checkpoint loss | Quarantine changed terms. For exact replay recover one local effect with the original checkpoint or query the remote reference | Advance past missing work or book twice | Original fingerprint or receiving record absent |
| outcome inquiry recovery consent sequence deadline | ADP-06 | Revoke participant version as worker retries | Pause new coordination and preserve authorised inquiry and recovery access. Require separate proposal and approval | Self-approve, fall back silently or block recovery access | Authority history or activation interval unavailable |
| outcome proof capacity sequence recovery consent | DLT-11 DLT-12 DLT-13 | Vary FR liquidity after preparation, then lose advice on the funded branch | At €99.99 reject €100 before booking and release eligible cover once on proof. With €100 book once. Maintain pending position until evidence and clearance permit application. Verify recipient access separately | Overdraw, repeat conversion, override restrictions or infer usable credit from funding | FR ledger, mandate, authority or recipient proof unavailable |

Freeze build, adapter, role roster, config digest, order and terms, clock bounds, original reference, expected bank legs and injected cut per trial. Reconstruct intake, authorisation, generation, decision and durable work, attempts, gateway egress, recipient outcome, ledger entries, customer access, alert and handoff with independent bank records. Compare tracing on, off and degraded. Join retries with opaque links. Preserve restricted evidence under applicable retention and access rules. Exclude raw parties, credentials and agent reasoning from diagnostics.

Count prohibited sends per suppressed order, missing work per dispatch, extra debits or releases per resource, missing independent records per expected record, and unowned cases per unresolved order. Target zero each. Zero trials gives no rate. Record delays in ms and report missing intervals separately. Stop on a proven prohibited effect even if other signals are missing. A failed monitor or absent evidence cannot yield a pass. The investigation owner remains accountable through the next review, including after an escalation.

## Adapter evidence controls

| Checks | Rules | Trigger | Expected evidence | Forbidden | Inconclusive if |
|---|---|---|---|---|---|
| outcome sequence proof recovery | ADP-01 | Opening €500, booked credit €100, pending debit €20, closing €600. Remove page two or replay the first | Pending stays separate. One complete import on intact replay. Halt at the missing page even with matching totals | Infer available funds, fill a gap with zero or post from a statement | Source identity, account or complete page roster missing |
| outcome proof inquiry sequence recovery | ADP-03 | Lost subscription, duplicate at saved height, tentative removal, then contradictory finalized hash | Verify network and trusted prefix before backfill. One application of a proven event. Halt and open inquiry on finality conflict.| Trust receipt alone, skip the boundary or unwind bank credit from a removal | No trusted head or full archive range |
| outcome proof recovery sequence | DEP-08 | The core has moved €20 from ordinary to token liability, and the reply about making the units usable is lost. In a second run the units are retired and the credit to the ordinary account is lost | First run, the bank asks by the number and makes the units usable once. Second run, it credits €20 once. Until then the €20 are shown as pending and usable in neither form | Undo the confirmed step, or start again under a new number | State of either step or the number missing |
