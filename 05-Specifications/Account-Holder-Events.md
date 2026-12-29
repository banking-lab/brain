# Account holder events during outstanding payments

Draft for owner review · 2026-12-29 · Apply the shared evidence and failure rules in [[Business-Specifications]]. Sources and limits are in [[Holder-Event-Evidence]]. Public examples are in [[Holder-Event-Cases]].

These rules cover the holder's death, loss of capacity or insolvency, and closure by the bank, while a payment is outstanding. [[Account-Lifecycle]] covers attachments, freezes, closure by the holder and lost authority of a signatory. Its definition of a sent order applies here. Everything below is a local proposal for the fictional banks and grants no legal clearance. It covers sole accounts only. A joint account goes to REVIEW.

## Rules

| Rule | Condition | Result |
|---|---|---|
| ACC-15 | A death, loss of capacity, insolvency procedure or closure by the bank is reported | Store the event, country, exact procedure, effective date and hour if stated, time the bank learned of it, document and issuer. Stop new orders from the former authority, except during a bank's notice period. An unverified report also stops unsent work and goes to REVIEW. Never record the event as a freeze or attachment. If one of those also applies, [[Account-Lifecycle]] governs the money first. |
| ACC-16 | The event is recorded while an order is unsent, whenever it took effect | Take one durable order between recording the event and sending. Event first means nothing is sent until a recorded decision. Go to REVIEW at once with the original clocks running. The decision states the country, when the order was received, any agreed later execution date and who may now decide. A notice of closure by the bank alone does not stop a valid order. |
| ACC-17 | The event is recorded after sending, whenever it took effect, while the final result or the customer's final posting is outstanding | Trace the original order. Never send again or reverse a settlement because of the event. A failure follows ACC-18. On proven settlement use the table below. “Complete” means one final customer debit and applies only while the original hold is intact. After an instant restoration or an ordinary remedy, INS-08 or SCT-18 applies and the customer is not debited again. “Contest” means record the outflow once as bank exposure, keep the held amount unusable and escalate immediately. If the customer was already debited, keep that debit and any payable, and escalate where the table says contest. |
| ACC-18 | A released hold, return, remedy or new credit arrives after a death, loss of capacity or insolvency | Recognise the full amount once and on time. Keep it apart from money the former authority can use. Pay it only to a verified heir, representative or insolvency office holder with authority for that money, after the checks of that country. In a Belgian bankruptcy record whether the cause is earlier or later than the judgment, and contest the amount while that is unknown. Once a later cause is verified, the bankrupt holder may dispose of that money. A new transfer after a death is credited and kept apart at BE and FR in this draft. At MA death, incapacity, reorganisation and liquidation each close the account, so credit every such amount to restricted suspense as a named obligation until a recorded decision. Here this replaces the refusal or return of the closed row in [[Account-Lifecycle]] and SCT-06. |
| ACC-19 | The bank ends the account | Record the ground, notice sent, notice period and end time. BE and FR use at least two months for an open-ended agreement, and BE also needs the contract term. MA uses at least 60 days. Shorter or no notice needs a recorded decision that names the legal or contractual ground. Process valid orders normally until the end. Then apply the closing treatment of ACC-13 to each outstanding item. Missing or short notice keeps the account open and goes to REVIEW. |

## A sent order that settles

The table uses the time the event took effect, not the time the bank learned of it. “Before” means that the actual intake of the valid order, its deemed receipt under SCT-02 and any agreed execution date all fall on an earlier calendar day than the event. Use the payer bank's local date. If any of them falls on the same day or later, or is unknown, contest. This test does not apply to closure by the bank, where the event is the end of the agreement and every order validly received until then is completed.

| Event before final posting | BE | FR | MA |
|---|---|---|---|
| Death | Complete if before | Complete if before | Complete if before, inside the liquidation of the closed account |
| Loss of capacity | Complete if before. A later challenge is a separate claim | Complete if before. A later challenge is a separate claim | Complete if before, inside the liquidation of the closed account |
| Any insolvency or debt settlement procedure, including an unknown one | Contest | Contest | Contest |
| Closure by the bank | Complete | Complete | Complete |

**Why insolvency is contested.** The countries give the same draft result for different reasons. S374 looks at when a Belgian order was carried out, which points to the bank bearing it. S370 looks at when a French payer consented, which points to the customer debit. It was read only in summary, and L641-3 of S377 also applies the ban on paying earlier debts to liquidation. Articles 503 to 505 of S250 close a Moroccan account but still enter operations in progress, while Article 690 forbids paying earlier debts. A decision in one country does not settle another.

**Death and capacity.** These cells are cautious inferences from irrevocability, the mandate rules and published practice. The “complete” cells need a qualified review before any use outside this simulation. G016 owns those questions.

**Reorganisation.** Belgian law keeps contracts running and allows some earlier debts to be paid. French law forbids paying most earlier debts, as it does in liquidation. The bank normally cannot see from a transfer which debt it pays. The draft therefore contests instead of guessing.

**Settlement finality.** It protects a payment system when a participating bank is insolvent. It keeps the settlement between banks in place. It does not decide whether the customer's account can be debited.

## Applying them

**Two times.** The event can take effect before the bank learns of it. Keep both. Payments made in between stay in the history, are never reversed automatically and go to REVIEW. In Belgium and France the unaware agent rule may protect them after a death. In Morocco the third party must also have been unaware. For a Belgian bankruptcy, S375 reports a Ghent ruling, not read here and about a bill of exchange, that put bankruptcy law above the protection of an unaware agent.

**Same day.** The texts read give no hour for a judgment. An order at 10:00 is not safe because the judgment came at 15:00. An order placed on Monday after the cutoff is deemed received on Tuesday, so an event on Tuesday contests it.

**Contested money.** With €200 booked and €50 contested, report €200 as the balance and €50 as claimed by the bank. Do not offset the €50, charge the payee or recall the payment without a recorded decision. When the decision allows the debit, debit the deposit and credit the exposure. When it refuses, release the €50 to the estate and keep the exposure open. At MA use the currency pairs in FX-05.

**Timing.** An event does not extend an instant restoration, an ordinary due date or a notice deadline. Notices go to the verified representative. If nobody is verified, record the notice as undelivered and keep the duty open.

If the judge cannot establish the event, its effective time, the order's receipt or the settlement, the affected verdict is inconclusive.
