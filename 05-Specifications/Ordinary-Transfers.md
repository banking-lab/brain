# Ordinary euro transfers

Draft for owner review · 2026-12-28 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Applies to R1 in [[Payment-Rules]]. External timing and recovery rules come from [[European-Credit-Transfers]]. Proposed hours and holiday examples below belong to the simulation.

| Rule | Condition | Action and result |
|---|---|---|
| SCT-01 | Accepted before 16:00 payer local time on an open day | Deem received that day. Reserve at authorization. |
| SCT-02 | At or after 16:00 or on a closed day | Deem received at 09:00 next open day. Show scheduled processing and keep the single hold. |
| SCT-03 | Eligible and due | Submit one pacs.008 for the first window at or after effective receipt. Record the item receipt. A file acknowledgment leaves the customer order pending. |
| SCT-04 | Clearing rejects before settlement | Record pacs.002 RJCT with reason, release the hold and notify the payer. No settlement. |
| SCT-05 | Clearing settles | Apply [[Clearing-Settlement]]. Receiving bank immediately makes funds available on credit to the bank for an eligible account. Record credit value date that day. |
| SCT-06 | Settled but recipient account cannot accept | Credit incoming suspense instead of customer deposit. Send a linked pacs.004 at the next available window. Monitor the three-banking-business-day return deadline. |
| SCT-07 | No bank credit evidenced by end of the open day following deemed receipt | Flag overdue, query clearing and alert operations. Absence alone releases no funds. |

Use a shared fictional calendar for these two banks and the ordinary CSM. Monday through Friday are open except dates explicitly closed in the run. Require the calendar through potential recovery deadlines. A missing date range yields REVIEW. End of day is the next local midnight, exclusive. Public holiday examples are synthetic.

**Examples.** Friday 15:59:59.999 enters Friday's 16:00 window. At 16:00:00.000 receipt moves to Monday and execution is due by Tuesday's end. Mark Monday closed and these dates move to Tuesday and Wednesday. A €50 rejection restores the €50 hold. A €50 return after settlement creates a second settlement in reverse, then a distinct €50 payer credit. Never delete the original debit.

For a return debit receiving-bank suspense and credit its settlement asset. At the original payer bank debit its settlement asset and credit the payer deposit. If that account cannot be credited, use suspense and escalate. Match both settlement IDs and the original item. A missed return deadline is a breach even if returned later.
