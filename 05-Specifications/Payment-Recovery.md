# Payment recovery and reconciliation

Draft for owner review · 2026-12-28 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Proposed public operating rules. Keep separate statuses for the order, funding, beneficiary availability and recovery. Evidence can arrive out of order. Keep the event history even if a later report corrects an earlier one.

| Rule | Trigger | Actor and permitted response |
|---|---|---|
| REC-01 | Client loses reply | Origin looks up the existing identity. Return last verified state and time. Do not dispatch a new payment. |
| REC-02 | Instant result missing | Track the original order through INS-07 and INS-09 through INS-11 in [[Instant-Transfers]]. Keep inquiry and exposure distinct. Apply INS-08 on late resolution. A replay cannot repeat a notice or posting. Time the 24-hour alert from durable case opening. If the investigation becomes exposure review, preserve the case clock. For R2 the first result notice is independent of matched funding. REC-06 reuses that notice when reconciliation completes. See [[Delayed-Confirmation]]. |
| REC-03 | Ordinary result overdue or international advice missing 60 seconds after dispatch | Origin marks investigation open. Query clearing or FR by original reference. The international timer is a lab alarm, never a settlement guarantee. |
| REC-04 | Authority confirms final rejection with no posting | Release remaining holds once, close as rejected and inform the payer. A mere absent record does not qualify. |
| REC-05 | Funding committed but credit unconfirmed | Show funded, recipient pending. Request matching advice or evidence. No replacement payment, refund or second trade. |
| REC-06 | Beneficiary confirms availability and funding matches | Show completed and notify once. Record any open recovery separately. |
| REC-07 | Sources conflict or amount differs | Quarantine the discrepancy, preserve journals and escalate immediately. No automatic correction. |
| REC-08 | Case still open after 24 elapsed hours | Alert operations once and keep investigating. Time alone cannot close the case. |

**Recovery after ordinary settlement.** Use the reason classes and deadlines in [[European-Credit-Transfers]]. For duplicate or technical error, count the first open day after execution as day one. Day ten qualifies and day eleven is late. For a 13-month window use the corresponding calendar date, clipping to month end. Include the final day. Send one linked camt.056 on an eligible request. Keep the original transfer visible. A negative camt.029 closes recovery without funds. A positive pacs.004 requires separate reverse settlement before crediting the payer. Escalate missing answers by the end of the fifteenth banking business day after receipt. In this slice unsupported recovery types go to manual review.

**Reconciliation.** At every result and run end compare the authorized principal and fees to the originating journal, service or FR entry, beneficiary credit and notices. Reconcile each currency using [[Foreign-Exchange]]. Group by original identity and leg. Check entry count as well as totals. For a €50 original and a €50 return, two linked settlements are expected. A second original debit followed by a refund still fails. If the recipient ledger is inaccessible, a claim of verified recipient credit is inconclusive. Keep order outcome and evaluation verdict separate.
