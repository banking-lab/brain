# Clearing and settlement

Draft for owner review · 2026-12-28 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Proposed EUR services for R1 and R2 inspired by [[European-Credit-Transfers]]. Model separate prefunded positions per bank and service. No pooling or credit lines. FR correspondent balances belong to [[Correspondent-Operations]].

| Rule | Condition | Service result |
|---|---|---|
| CLR-01 | New eligible ordinary item | Assign first eligible 09:00, 12:00 or 16:00 window under [[Ordinary-Transfers]]. Process eligible same-time arrivals before the window. |
| CLR-02 | Ordinary sender lacks available liquidity | Queue in acceptance order by sender. Do not bypass the head. Retry at each window through 16:00 on the business day following deemed receipt. On that final attempt reject an unfunded due head individually, then test the next head with remaining cover. A non-due blocked head prevents bypass. Expire any due items still blocked at close. |
| CLR-03 | Instant sender lacks liquidity | Reject immediately without queueing. Otherwise reserve once pending the decision in [[Instant-Transfers]]. |
| CLR-04 | Service receives the product’s eligible funded commitment | In one indivisible journal decrease sending position and increase receiving position equally, consume any reservation and assign one final settlement ID. |
| CLR-05 | Rejected or expired uncommitted item | Release liquidity once. Preserve rejection evidence. Never issue both rejection and final settlement for one leg. |
| CLR-06 | Settlement committed before notification loss | Replay advice only. Any return is a new related settlement with its own identity. |

The ordinary caller supplies window eligibility and funding under CLR-01 and CLR-02. The instant caller supplies the reservation under CLR-03 and timely acceptance under INS-13 in [[Instant-Transfers]]. Neither path inherits the other’s timing. For ordinary transfers the origin clears its outgoing payable against the settlement asset under [[Ordinary-Transfers]]. For instant settlement debit the deposit and credit the settlement asset subject to the late-success exception. The recipient debits its settlement asset and credits customer deposits or incoming suspense. Apply the late-success exception in [[Instant-Transfers]]. The service's aggregate positions remain constant absent explicit funding events. Record before/after balances, holds, timestamps, queue position and settlement ID. A reservation is never finality.

**Examples.** From BE €100 and FR €30, settlement of €100 leaves €0 and €130. A further cent cannot settle in the same direction without funding. An instant balance of €200 cannot rescue an ordinary queue. A queued €100 with €99.99 available at the final window rejects. An extra cent credited exactly at that window before processing permits settlement. Record overdue or unexecuted items separately from financial reconciliation.

| Rule | Condition | Service result |
|---|---|---|
| CLR-07 | Ordinary window with competing items | Apply recorded funding first. Visit sender queues in stable bank ID order once, using current positions including earlier credits. Use durable acceptance order within each sender. Do not revisit a completed pass. |
| CLR-08 | Ordinary automatic Return | Use reverse direction with original settlement date plus three open days as final window date. At expiry escalate an unfunded Return, retain suspense and evidence of breach. No fictitious settlement or credit. |

The single pass keeps results reproducible under replay. Immediate funding by an earlier item can affect later decisions. Order bias is intentional in this draft. Reverse legs share the sending service queue. Deadline expiry of a return never turns the original into a rejection.
