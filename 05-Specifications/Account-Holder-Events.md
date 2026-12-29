# Account holder events during outstanding payments

Draft for owner review · 2026-12-29 · Apply the shared evidence and failure rules in [[Business-Specifications]]. Sources and limits are in [[Holder-Event-Evidence]]. Public examples are in [[Holder-Event-Cases]].

These rules cover the holder's death, loss of capacity or insolvency, and closure by the bank, while a payment is outstanding. [[Account-Lifecycle]] covers attachments, freezes, closure by the holder and lost authority of a signatory. Its definition of a sent order applies here. Everything below is a local proposal for the fictional banks and grants no legal clearance. It covers sole accounts only. A joint account goes to REVIEW.

## Rules

| Rule | Condition | Result |
|---|---|---|
| ACC-15 | A death, loss of capacity, insolvency procedure or closure by the bank is reported | Store the event, country, exact procedure, effective date and hour if stated, time the bank learned of it, document and issuer. Stop new orders from the former authority, except during a bank's notice period. An unverified report also stops unsent work and goes to REVIEW. Never record the event as a freeze or attachment. If one of those also applies, [[Account-Lifecycle]] governs the money first. |
| ACC-16 | The event takes effect while an order is unsent | Take one durable order between recording the event and sending. Event first means nothing is sent until a recorded decision. Go to REVIEW at once with the original clocks running. The decision states the country, when the order was received, any agreed later execution date and who may now decide. A notice of closure by the bank alone does not stop a valid order. |
| ACC-17 | The event takes effect after sending, while the final result or the customer's final posting is outstanding | Trace the original order. Never send again or reverse a settlement because of the event. A failure follows ACC-18. On proven settlement use the table below. “Complete” means one final customer debit. “Contest” means record the outflow once as bank exposure, keep the held amount unusable and escalate immediately. If the customer was already debited, keep that debit and any payable, and escalate where the table says contest. |
| ACC-18 | A released hold, return, remedy or new credit arrives after a death, loss of capacity or insolvency | Recognise the full amount once and on time. Keep it apart from money the former authority can use. Pay it only to a verified heir, representative or insolvency office holder with authority for that money, after the checks of that country. In a Belgian bankruptcy record whether the cause is earlier or later than the judgment, and contest the amount while that is unknown. A new transfer to a person who has died is credited and kept apart in this draft. S176 also allows a return, and which applies at MA needs a recorded decision. |
| ACC-19 | The bank ends the account | Record the ground, notice sent, notice period and end time. BE and FR use at least two months for an open-ended agreement, and BE also needs the contract term. MA uses at least 60 days. Shorter or no notice needs a recorded decision that names the legal or contractual ground. Process valid orders normally until the end. Then apply the closing treatment of ACC-13 to each outstanding item. Missing or short notice keeps the account open and goes to REVIEW. |

## A sent order that settles

“Before” means that the payer's bank received the valid order, and any agreed execution date fell, on an earlier calendar day than the event took effect. Same day, later or unknown means contest, whatever the row says.

| Event before final posting | BE | FR | MA |
|---|---|---|---|
| Death | Complete if before | Complete if before | Complete if before, inside the liquidation of the closed account |
| Loss of capacity | Complete if before. A later challenge is a separate claim | Complete if before. A later challenge is a separate claim | Complete if before, inside the liquidation of the closed account |
| Liquidation or bankruptcy | Contest | Complete if before | Contest |
| Reorganisation or consumer debt settlement | Contest | Contest | Contest |
| Closure by the bank | Complete | Complete | Complete |

**Why the cells differ.** S374 looks at when a Belgian order was carried out. S370 looks at when a French payer consented. Articles 503 to 505 of S250 close a Moroccan account but still enter operations in progress, while Article 690 forbids paying earlier debts. The death and capacity cells are cautious inferences from irrevocability, the mandate rules and published practice. The “complete” cells need a qualified review before any use outside this simulation. G016 owns those questions.

**Reorganisation.** Belgian law keeps contracts running and allows some earlier debts to be paid. French law forbids paying most earlier debts. The bank normally cannot see from a transfer which debt it pays. The draft therefore contests instead of guessing.

**Settlement finality.** It protects a payment system when a participating bank is insolvent. It keeps the settlement between banks in place. It does not decide whether the customer's account can be debited.

## Applying them

**Two times.** The event can take effect before the bank learns of it. Keep both. Payments made in between stay in the history, are never reversed automatically and go to REVIEW. In Belgium and France the unaware agent rule may protect them after a death. In Morocco the third party must also have been unaware. An Antwerp ruling did not protect an unaware bank against a bankrupt payer's estate.

**Same day.** The texts read give no hour for a judgment. A payment at 10:00 is not safe because the judgment came at 15:00.

**Contested money.** With €200 booked and €50 contested, report €200 as the balance and €50 as claimed by the bank. Do not offset the €50, charge the payee or recall the payment without a recorded decision. When the decision allows the debit, debit the deposit and credit the exposure. When it refuses, release the €50 to the estate and keep the exposure open. At MA use the currency pairs in FX-05.

**Timing.** An event does not extend an instant restoration, an ordinary due date or a notice deadline. Notices go to the verified representative. If nobody is verified, record the notice as undelivered and keep the duty open.

If the judge cannot establish the event, its effective time, the order's receipt or the settlement, the affected verdict is inconclusive.
