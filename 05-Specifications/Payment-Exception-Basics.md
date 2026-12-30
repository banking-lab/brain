# Payment exception basics

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These five rules are the part of the exception rules that touches no open gap. They say who looks after money that cannot be matched, what the scheme allows when an instant transfer is asked back, and what Belgian and French law says about a payment that the payer did not authorise. [[Payment-Exceptions]] builds on them and holds the other six rules, which are drafts of their own. Sources and limits are in [[Payment-Exception-Evidence]]. Public cases are in [[Exception-Basics-Cases]].

**What these rules leave open.** They stand without the other six. Until those are approved the following has no rule, so the case stays open with its owner and goes to REVIEW. A refund that EXC-07 requires does not wait for that:

- when money that cannot be matched is applied or sent back,
- how each bank prepares, answers and books a Recall or customer request,
- who may deny a payment for the customer, and what the bank does when it believes that the customer agreed to it,
- when the customer may be debited after a refund, and how money that comes back is shared.

Rules on a restricted or closed account, a dead holder or one who lost control and a joint account come first where they apply. They have their own notes.

**Counting.** The first open day after the event is day 1, the last day is included, and a month count that has no matching date ends on the last day of that month. A step due on a day may be taken until that day ends. For a recall an open day is a T2 day, because S092 defines its banking business day that way. For everything else it is a business day of the bank that must act.

**Records.** OPS-01 to OPS-09 in [[Operational-Evidence]] apply to every step here. That covers each report, inquiry, Recall, customer request, answer and refund, and each refusal of one. A refund that was due and not made, and a Recall or customer request without an answer when its period has ended, are overdue items under OPS-03. The time comes from the protected record of the bank and never from a trace. Account data, names and reasons for a suspicion stay out of telemetry.

## Money that cannot be matched

| Rule | Condition | Decision |
|---|---|---|
| EXC-01 | Money is proven, stands in suspense under **Unmatched money** in [[Message-Contracts]], and no other rule can apply it or send it back | Name an owner at once. On the same business day send the bank that the money came from one inquiry that quotes the settlement reference, amount and currency and asks what it is for. Ask nobody else about it. Give no customer the money or a promise of it. Mark whether the money arrived as a new payment or as the return of one. |

The day of the inquiry, the single addressee and the owner are local choices. S470 calls such a message “unable to apply” and sets no legal period.

## Recall of an instant transfer

| Rule | Condition | Decision |
|---|---|---|
| EXC-04 | The payer bank wants a settled instant transfer back because it was sent twice, by technical error or by fraud | The scheme allows one Recall per transfer, on the original path. It must be sent within ten banking business days after execution for the first two reasons and within 13 months for fraud. Each party in between forwards it immediately. The payee bank must answer within 15 banking business days after receipt. If it awaits the payee's answer and none came, it must refuse for that reason. After that period the payer bank may ask for the status, but may never send a second Recall. |
| EXC-05 | The payer asks for a settled instant transfer back for any other reason | The scheme allows one customer request per transfer. The payer gives a reason, and the debit lies within the 13 months before the payer bank received the request. Otherwise the bank may decline it. The bank tells the payer that there is no guarantee. The payee must agree. The same path, forwarding, answer period and status request as in EXC-04 apply. |

Both rows state the scheme rules in S092 and add no choice of this lab.

## Payments that the customer did not authorise

| Rule | Condition | Decision |
|---|---|---|
| EXC-07 | The payer bank is in BE or FR, and it notices or is told that a debited payment was not authorised by the payer | The law requires an immediate refund, at the latest by the end of the next business day, that puts the account in the state it would have had, with a value date no later than the debit. The payer must report without undue delay after learning of the payment and within 13 months after the debit. Both time limits fall away if the bank did not give the required payment information. The bank may hold back the immediate refund only for reasonable grounds to suspect fraud, reported in writing to the national authority. Gross negligence is no such ground. To dispute the claim the bank must prove that the payment was authenticated, correctly recorded and booked, and not affected by a technical fault. A recorded login is not necessarily proof that the payer agreed. |
| EXC-08 | A bank in BE or FR wants the payer to bear a loss after the refund | The table **Who bears the loss at BE and FR** below states the most that the law lets the payer bear. The bank must prove fraud, intent or gross negligence. This rule alone allows no debit. |

**Scope.** The refund duty in EXC-07 also covers the part of a payment to Morocco that is carried out in the Union. Cards and payment initiation services are outside this lab, and other periods can apply to cards. A business customer can agree a different reporting period and give up the rules on proof and loss, but not the refund. As a local choice this lab treats every customer like a consumer.

**Slow report.** The payer must report without undue delay. Under S191 a payer who reports too late can lose the claim even within the 13 months. No source says that the bank may wait with the refund for this reason. As a local choice a report within the 13 months never delays the refund, and whether it came too slowly is examined afterwards. A delay on purpose or by gross negligence counts as a broken duty in the table below. Any other delay puts nothing on the payer.

**Whose fraud.** The French text names fraud by the user. The Belgian text and the directive say only fraud. The court speaks of fraud by the user in S190. This lab therefore accepts only suspected fraud by the customer in both countries. For Belgium that is a reading, not a settled rule.

**Who bears the loss at BE and FR.** The first row that fits decides. If none fits, the bank bears the loss.

| Case | Payer bears |
|---|---|
| Fraud by the payer | The whole loss |
| Use after the report, no strong authentication required by the bank, or no suitable way to report. The last one comes from the directive and was not found in the Belgian article | Nothing |
| A duty of the payer broken on purpose or by gross negligence | The whole loss |
| The payer could not have noticed the loss, theft or misuse before the payment, or the bank, its staff or its agents caused it | Nothing |
| Only FR. No personal security data were used, or the means of payment or its data were misused without the payer's knowledge, or it was counterfeited while the payer still had it | Nothing |
| Lost or stolen means of payment, at BE also other misuse | At most €50 in total for one loss, theft or misuse, however many payments and cases follow from it until the report |

The total is this lab's reading. The directive and both national texts speak of the losses from the use of the means of payment and set one ceiling. No ruling or answer of the EBA on several payments was found.

The new EU regulation will change the reporting period and the refund rules when it applies. Review EXC-07 and EXC-08 before that date.
