# Recalls, inquiries and open questions of ordinary transfers

Research draft · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These rules begin where [[Ordinary-Transfers]] ends. They say how a bank asks for money back, how it answers such a request and an inquiry, how a run is reconciled, and who decides the three questions that the law leaves open. D, B and the other words mean the same as in [[Ordinary-Transfers]]. Public cases are in [[Ordinary-Cases]] and [[First-Payment-Cases]], sources in [[Ordinary-Evidence]] and [[Ordinary-Liability]].

## External constraints

| Rule | Trigger | Required result within scope |
|---|---|---|
| SCT-15 | Originator PSP Recall | One per transfer. Duplicate or technical error within ten banking business days or fraudulent origination within 13 months following execution. Before settlement use service cancellation procedures. After settlement respond within 15 banking business days of receipt, including negative on beneficiary silence. |
| SCT-16 | Other originator recovery request | One Request for Recall by the Originator per transfer within 13 months of debit. Seek beneficiary agreement. Respond within 15 banking business days of receipt, negative on silence. |
| SCT-17 | Originator raises non-receipt or value date inquiry | Check claimed debit within 13 months preceding submission. One original per claim on original path. Respond within ten banking business days of receipt. Status reminder possible after deadline. |

## Proposed rules

| Rule | Condition | Action and result |
|---|---|---|
| SCT-19 | Recovery request or inquiry | Apply the purpose and dates below. Log each request, authority, receipt and answer. Escalate missing answers at expiry. Use separate reverse settlement for a positive recovery and close a negative without money. |
| SCT-20 | At each decision and run end | Reconcile order, debit, clearing, availability, remedy, return, recovery and notice histories by identity and role. Keep timing verdicts separate. Report missing proof as inconclusive and escalate actual discrepancies. |
| SCT-22 | One of the three questions in **What stays open** decides what a bank must do or may do | Give no automatic answer. The case is in REVIEW from the first moment, and the assigned decision maker decides and records country, whether and when the payer reported it, what the bank had told the payer, the facts known at that time, grounds and time. SCT-02, SCT-07, SCT-14 and SCT-18 go on in full, with all their clocks. Decide again at once when a material fact changes. A report by the payer is one. |

## What stays open

This is SCT-22. Three questions have no safe answer in the law that was read. They are G014 in [[Knowledge-Gaps]], and [[Ordinary-Liability]] holds the arguments. The other rules need only the decision, not the general answer. They take it as an input, in the same way whichever way it goes.

| Question | When it comes up | What holds until the decision |
|---|---|---|
| Does the withdrawal count? | The payer withdraws an order that was placed after the cut-off or on a closed day, before it counts as received or is sent, and the record and the terms do not settle whether the payer still could | Not sent yet: SCT-02. Nothing is sent, the hold is looked at again at once, and D and B do not move. If nobody has decided by the last window, **When an order can no longer be sent** in [[Ordinary-Transfers]] ends the order and lifts the hold. Already sent when the withdrawal is recorded: SCT-03. The original stays, and the request is reviewed at once against the time at which it really arrived. If the decision is then that it counts, the payment had no consent, and EXC-07 applies, as BRO-04 already says for a call |
| Must the payer's bank give the money back already? | At B the money is debited, or a restored copy still shows its hold, and neither timely receipt by the payee's bank nor a failure is proven | SCT-07. One overdue case, one question to the service, one alert and the assessment start at once |
| May the bank claim the money back? | The bank gave the money back, and later proof shows that the payee's bank received it, in time or late | SCT-18. The payer keeps the money, and the bank carries the exposure. UNF-06 proposes how the bank asks and never debits without agreement |

- The open question gives nobody a right. A bank may not read it as permission to wait, to keep the money or to collect it. It may not read an alert or its own silence as a decision either.
- A failure that is proven is not in this table. Neither is a duty that is established in another way. Both are acted on at once.
- A judge of a run without a recorded decision tests everything in the last column and calls only the question itself inconclusive. A bank that opened no case, raised no alert or stopped a clock fails.
- A rule names SCT-22 if it gives an answer to one of these questions itself or tells a customer the answer. A rule that acts on a decision that was made does not.

## Cancelling and asking back

**A wrong payment that still waits.** This applies to an ordinary payment that has not settled and that was sent to another number or for another amount than ordered, that is the second sending of one order, that a verified person who may do so denies, or that falls under **Orders without valid consent** in [[Account-Holder-Events]]. It does not apply if the bank sent exactly what was ordered and only the debit was wrong. If the person is not verified yet, the bank starts the check at once and tries to end it before the next window. For a second sending the bank asks only if that sending has a message ID of its own, and the request names that ID, because the service takes a known ID for the first item. A repeat with the same ID is left to the service. If the second sending had no debit of its own, the cancellation is recorded and nothing is credited. The payer's bank asks the service at once to cancel it (SCT-15) and does not wait for the result first. If the service proves the cancellation, the bank books it like a rejection under SCT-04, also when the payer's account is restricted or closed. If the payer already has the money back, it books it like a later rejection under SCT-18, so nobody is paid twice. If the payment settles first, one Recall follows within the times of SCT-15, if EXC-10 or WAP-05 allows it. A payer's own mistake gives no such right, and SCT-16 waits for the settlement. As long as G015 in [[Knowledge-Gaps]] is open, the bank does not cancel for a legal restriction alone. This decides nothing about the law.

For SCT-19 send the applicable message in PRF-02. For an incorrect identifier initiate reasonable recovery efforts with the other bank and review mandatory disclosure on written request if unsuccessful. For a proven late payment request value correction on the payer’s behalf. For SCT-19 count from the first subsequent open day, include the last day and clip calendar months to month end in this model. Record execution towards clearing independently of settlement. Use one original path and separate case IDs. For pre-settlement Recall serialize cancellation with commit, reverse the payable only on proven cancellation, otherwise forward the existing case on settlement. For post-credit recovery require verified authority and available funds before debiting the beneficiary against reverse funding. Seek agreement in this model. Reject insufficient funds, denied consent or a since closed account with reason. Never reuse the automatic Return deadline for a recall response. Crossed recovery requests use one recovery balance capped at original principal. Block a second payout and escalate collisions. Send a status request for missing responses, never repeat a Recall. A valid earlier answer remains effective. Refer disputed identifiers, sanctions blocks, compensation, interest and fees for immediate specialist handling. Preserve trace and correction duties even outside the scheme inquiry window.
