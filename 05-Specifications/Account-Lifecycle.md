# Account lifecycle during outstanding payments

Draft for owner review · 2026-12-29 · Apply the shared evidence and failure rules in [[Business-Specifications]]. Sources and limits are in [[Lifecycle-Evidence]]. Public examples are in [[Lifecycle-Cases]].

These rules cover an account or a person's authority that changes while a hold, dispatched order, booked debit, incoming credit, return or correction is outstanding. [[Customer-Accounts]] still owns new orders and applies the restricted amounts below. Everything below is a local proposal for the fictional banks. It grants no legal clearance.

## Kinds of change

Record the kind. Never store a bare “frozen” flag.

| Kind | New customer debit | Incoming credit | Outstanding order |
|---|---|---|---|
| Session or payment instrument blocked | Refused through that instrument only | Normal | Continues |
| Bank's own debit block, with its contractual or legal ground recorded | Refused | Normal | Unsent goes to review, sent continues |
| Creditor attachment | Refused from the restricted amount | Credited, reach needs a decision | Depends on the amount covered |
| Asset freeze | Refused without an authority's release | BE and FR credit and restrict, MA restricted suspense | Unsent stops, sent is contested |
| Blocked for any transaction | Refused | Refused before acceptance, returned after settlement if the cause permits | As the underlying cause requires |
| Closing at the holder's request | Allowed until closing takes effect, unless the holder agreed to stop earlier | Accepted until closed | Continues to its result |
| Closed | Refused | Refused or returned if no freeze applies | Only items still in liquidation and named open items |

**Several at once.** Apply the strictest applicable kind to each decision separately. A restriction follows the money and the person into suspense, named open items and closed accounts.

**Restricted amount.** Each restriction carries the amount it covers and any amount protected by law. For a French attachment the first 15 working days cover all money left on the account except the protected amount. The attached amount is the part assigned to the creditor, at most the debt, and only that part stays restricted afterwards. A Belgian attachment covers the whole balance except any protected amount, whatever the debt, until a release or a recorded limit such as a court deposit narrows it. For a Moroccan one the draft uses at most the debt, on commentary alone. Any attachment reaches only what the bank owed the holder when it took effect, plus any later credit that a recorded decision places under it. A missing amount covers the whole balance until decided. An order is uncovered only if its full amount fits in the booked balance less the restricted amount and every earlier hold or contested amount, in durable order.

**Sending.** An order counts as sent at the durable release in SCT-03, the instant or MA dispatch, and the FR booking when an FR customer pays MA directly. Before that point ACC-09 applies.

Death, incapacity, insolvency and closure by the bank are outside this slice. Record the event, stop new orders and unsent work, and send the case to REVIEW.

## Accounts

| Rule | Condition | Result |
|---|---|---|
| ACC-08 | A restriction is recorded, changed or lifted | Store kind, issuer, amount covered, effective time, time the bank learned of it and release authority. Decide debits, credits and releases separately from the table above. An unknown kind stops new debits and sending and goes to REVIEW. Lifting changes future decisions only. It never revives a cancelled order. |
| ACC-09 | A restriction takes effect while a hold is unsent | Take one durable order between restriction and sending. Restriction first means nothing is sent until decided. An asset freeze ends the order and its hold once, and the money stays frozen. An attachment lets an uncovered order continue. Any other attachment or bank block goes to REVIEW with the original clocks running. Give the refusal notice or record why law prevents it. Sending first follows ACC-10. |
| ACC-10 | A restriction or closing request takes effect after sending, while the final result or the customer's final posting is still outstanding | Only the bank services act, on the original order. Never reverse settlement or send again. A failure follows ACC-11. A bank block, a closing request or an attachment that leaves the order uncovered changes nothing. If the account is blocked for any transaction, use the kind of its cause. Otherwise, with a hold still in place, on proven settlement record the outflow once as bank exposure, keep the held amount contested and unusable, and escalate immediately. Neither debit nor release it without a recorded legal decision. At FR an attachment that took effect before the customer debit bars an ordinary debit from the attached amount under S338, unless a qualified reviewer records why the ruling does not apply. Using the same treatment for an instant hold is a cautious local proposal. Whether unavailable money above the attached amount can bear the debit needs a recorded decision. Until then only the held amount is contested. If an ordinary debit was already booked, keep the debit and payable, escalate immediately whether cancellation must be sought, and let a settlement clear the payable. If durable evidence proves that nothing can still leave, end the item and follow ACC-11. Otherwise trace it. |
| ACC-11 | A released hold, rejected debit, return or remedy is due to a restricted or closed payer account | Recognise the full amount once and on time. Under an asset freeze it joins the frozen balance. Under an attachment a released hold returns to the balance and only the recorded amount stays restricted. A new credit, return or remedy stays contested while its reach is undecided. Spendable money rises only by an amount the recorded restriction leaves free. On a closed account credit a named obligation to the former holder. Never reopen the account, keep the money as income or offset it. Paying it out needs a verified instruction and a fresh check of restrictions on the person and the money. |
| ACC-12 | Money arrives for a restricted payee | Asset freeze in BE or FR means credit once, restrict the addition and record the notice to the authority. MA uses restricted suspense. An attachment means credit once, record the interbank settlement and attachment times, and obtain an immediate recorded decision on its reach. At FR also record when the payer's bank sent the transfer, because S339 covers one made before the attachment. A bank debit block has no effect on the credit. Blocked for any transaction follows the return path only if its cause permits. Never send frozen money back automatically. |
| ACC-13 | The holder asks to close with items outstanding | Record the request and the time closing takes effect. Pay out at most the spendable balance. A Moroccan closure without notice takes effect at once, so the account is closed, in liquidation, and only its outstanding items may post. Otherwise close after every item has a result. If the notice period, or the liquidation period, ends first, move each remaining item to a named open item with its restrictions and end the account. A later success settles against that item, a failure makes it payable under ACC-11. As a cautious local extension of S340, at FR do not end an account under an asset freeze without the authority's authorisation. Elsewhere obtain a recorded decision before ending one. Never pay out held money early or debit the former holder beyond it. |
| ACC-14 | A wrong posting is found on a restricted, closing or closed account | Quarantine it under REC-07. A correction in the holder's favour follows ACC-11. A correction against the holder needs an independent approver and a recorded right to debit despite the restriction. Without both, keep a bank discrepancy open. Never use other money, create an overdraft or reopen a closed account. |

## People and tasks

| Rule | Condition | Result |
|---|---|---|
| CFG-06 | A person loses customer authority after giving a valid order | Judge the order by the authority in force when it was given. Later loss is not a withdrawal and does not cancel it. Refuse that person any further view, change or withdrawal. Current holders take over questions and receive notices. If authority was already missing when the order was given, or misuse is suspected, stop unsent work, go to REVIEW and preserve the original clocks. After sending, investigate the original. |
| CFG-07 | An employee, agent or service loses its grant with a task open | The bank's duty and its clocks continue. Deny any action not durably decided before the loss, including retries. Keep effects already decided. An approval that has not been used lapses with its approver's grant and needs a fresh one. Reassign to one currently authorised owner. If nobody qualifies, escalate immediately. Automatic hold releases, notices and alerts still run through the service. |

## Applying them

**Two times.** A restriction can take effect before the bank learns of it. If €50 was sent in between, keep the history, treat the order as sent, open an incident and assess reporting. Never backdate a refusal.

**Balance.** Spendable money is the booked balance less holds, less contested amounts, less restricted amounts, never below zero. Count each euro in one category. An unrelated hold keeps its own identity.

**Instant payment to a frozen payee.** FR or BE credits and restricts the money, then reports “credited, access restricted by law” to the other bank as protected evidence without the reason. Whether that counts as confirmed availability is part of G015. With a recorded decision that it does, the payer's hold becomes the debit. Without one, INS-07 restores the payer on time and the settled amount stays as bank exposure. Known restrictions are never a reason to skip the credit silently.

**Timing.** A restriction does not extend an instant restoration, an ordinary due date or a notice deadline. If law forbids telling the customer, record why the notice was withheld.

**Contested outflow.** For €50 debit the exposure account and credit the settlement asset once. If a decision later allows the customer debit, debit the deposit and credit the exposure. At MA use the currency pairs in FX-05, with the unresolved EUR outflow in place of the exposure account. If the decision refuses the debit, clear the contested mark, leave the €50 restricted and keep the bank's exposure open. G015 owns the legal question. With success known but settlement unproved, record a pending exposure without posting.

If the judge cannot establish the order of restriction, sending and result, the affected verdict is inconclusive.
