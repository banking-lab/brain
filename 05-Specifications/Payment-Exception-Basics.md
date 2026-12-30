# Payment exception basics

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These five rules are the part of the exception rules that touches no open gap. They say who looks after money that cannot be matched, what the scheme allows when an instant transfer is asked back, and what Belgian and French law says about a payment that the payer did not authorise. [[Payment-Exceptions]] builds on them and holds the other exception rules, which are drafts of their own. Sources and limits are in [[Payment-Exception-Evidence]]. Public cases are in [[Exception-Basics-Cases]].

**What these rules leave open.** They stand without the other exception rules. Until those are approved the subjects below have no approved rule. Such a case stays open with a named owner, goes to REVIEW and moves no money that these five rules do not require to move.

- When money that the approved rules in [[Message-Contracts]] cannot match is applied or sent back. This includes money that only a draft product rule, such as SCT-12, would send back.
- How each bank prepares, answers and books a Recall or customer request.
- Whether a payment lacked consent if somebody other than the payer reports it or the payer blames an agent with authority, see **Who reports it** below.
- When the customer may be debited after a refund, and how money that comes back is shared.
- How a refund that is held back ends if the suspicion proves right.
- Whose knowledge, negligence or fraud counts if the order used the login of an agent or director, or if a joint account has another holder.
- The interest that French law adds to a late refund, and other financial consequences under Belgian law, see [[Payment-Exception-Evidence]].
- An order that is not yet sent, or sent and not yet debited, the block of a login after a report, and a payment reported to the bank in Morocco.

The drafts on a restricted or closed account, a dead holder or one who lost control, and a joint account after such an event or without a proved agreement come first where they apply. They are not approved either, so a case that they govern also goes to REVIEW, with any possible refund deadline recorded.

**Counting.** The first open day after the event is day 1, the last day is included, and a month count that has no matching date ends on the last day of that month. A step due on a day may be taken until that day ends. For a recall an open day is a T2 day, because S092 defines its banking business day that way. For everything else it is a business day of the bank that must act. Apart from the T2 day this way of counting is a local choice.

**Records.** OPS-01 to OPS-09 in [[Operational-Evidence]] apply to every step here. That covers each report, inquiry, Recall, customer request, answer and refund, and each refusal of one. A refund that was due and not made, an EXC-01 inquiry that was not sent on its day, a missed check of a refund that is held back, and a Recall or customer request without an answer when its period has ended are overdue items under OPS-03. So are an unfinished check of who reported a payment, a possible refund deadline that passes without a decision in REVIEW, and an EXC-01 item that is still in suspense ten business days after its booking day, or at the end of the day on which its inquiry is due if that is later. An unanswered request ends when a valid answer arrives or two operators record why nothing more can come of it. The others end when the step is done or a recorded decision shows that it is no longer due. This list is a local choice. The time comes from the protected record of the bank and never from a trace. Account data, names and reasons for a suspicion stay out of telemetry.

## Money that cannot be matched

| Rule | Condition | Decision |
|---|---|---|
| EXC-01 | Money is proven, stands in suspense under **Unmatched money** in [[Message-Contracts]], and no other approved rule can apply it or send it back | Name an owner at once. On the business day on which this is established, or on the next one if that day is closed, send the bank that the money came from one inquiry that quotes the settlement reference, amount and currency and asks what it is for. Ask nobody else about it. Give no customer the money or a promise of it. Mark whether the money arrived as a new payment, as the return of one or in a way that is not known. |

Everything in this row is a local choice. The ten business days for the alert follow the holding period that the owner chose on 29 December 2026, see [[Decision-Log]]. S470, a practice guide, describes such an inquiry as “unable to apply”. It asks for the reference, date, currency and amount of the payment and sets no legal period.

## Recall of an instant transfer

| Rule | Condition | Decision |
|---|---|---|
| EXC-04 | The payer bank wants a settled instant transfer back because it was sent twice, by technical error or by fraud | The scheme allows one Recall per transfer, on the original path. It must be sent within ten banking business days after execution for the first two reasons and within 13 months for fraud. Each party in between forwards it immediately. The payee bank must answer within 15 banking business days after receipt. If it awaits the payee's answer and none came, it must refuse for that reason. After that period the payer bank may ask for the status, but may never send a second Recall. |
| EXC-05 | The payer asks for a settled instant transfer back for any other reason | The scheme allows one customer request per transfer. The payer gives a reason, and the debit lies within the 13 months before the payer bank received the request. Otherwise the bank may decline it. The bank tells the payer that there is no guarantee. The payee must agree. The same path, forwarding, answer period and status request as in EXC-04 apply. |

Both rows state the scheme rules in S092. This lab reads fraud in EXC-04 as an order by somebody who posed as the person whose login or signature it carries, or a payment that somebody made by manipulating the systems of the payer bank. The guidance on reason codes names the second case. For the first it says only that the payer claims to be the victim of a transaction carried out by fraud (S177, code FRAD). An agent who used their own login did not pose as anybody, even if their authority had ended. A payer who was deceived about the purpose of a payment gave the order, so only EXC-05 is open to them. The rulebook does not define fraud, and that wording can be read more widely. Another bank may therefore send a Recall for such a payment. As a local choice the payer bank declines a customer request that has no reason or comes too late.

## Payments that the customer did not authorise

| Rule | Condition | Decision |
|---|---|---|
| EXC-07 | The payer bank is in BE or FR, and it notices or is told that a debited payment was not authorised by the payer | The law requires an immediate refund, at the latest by the end of the next business day, that puts the account in the state it would have had, with a value date no later than the debit. The payer must report without undue delay after learning of the payment and within 13 months after the debit. Both time limits fall away if the bank neither gave the required payment information nor made it available. The bank may hold back the immediate refund only for reasonable grounds to suspect fraud, reported in writing to the national authority. Gross negligence is no such ground. To dispute the claim the bank must prove that the payment was authenticated, correctly recorded and booked, and not affected by a technical fault. A recorded login is not necessarily proof that the payer agreed. |
| EXC-08 | A bank in BE or FR wants the payer to bear a loss after the refund | The table **Who bears the loss at BE and FR** below states the most that the payer can bear, under the law and the readings given there. If the bank relies on fraud, intent or gross negligence, it must prove it. This rule alone allows no debit. |

**Scope.** EXC-07 also applies to a payment to Morocco, for the part that is carried out in the Union, and this lab reads that as a refund of the whole debit. Cards and payment initiation services are outside this lab, and other periods can apply to cards. A business customer can agree a different reporting period and give up the rules on proof and loss, but not the refund. As a local choice this lab treats every customer like a consumer.

**Who reports it.** EXC-07 applies when the payer says that they did not authorise the payment or do not recognise it, or when the bank itself finds that nobody with authority ordered it. Counting “I do not recognise it” is a local choice. This lab reads the payer as

- the holder whose login or signature the order carries, whether it was used by the holder, by somebody else or forged,
- each holder in whose name the order was given, if it carries the login or signature of somebody who is or was that holder's agent or director, whoever used it,
- the holder of the account, if no order at all stands behind the payment.

A company speaks through whoever may bind it under the recorded signing rules. If several people must bind it together, it has spoken when the last one needed has. No ruling on this reading was found. The refund is due by the deadline, even if the bank has evidence that the payer did agree or the agent confirms the order. The owner chose on 29 December 2026 that such evidence does not stop the refund, see [[Decision-Log]]. No source says what follows when consent itself is disputed. The evidence counts afterwards.

As a local choice a report by anybody else, such as another holder of a joint account or an agent or director who does not speak for the holder, does not start the refund by itself. The same holds if the payer says that an agent with authority acted against instructions. Under these five rules such a report goes to REVIEW on the same day, with an owner and the possible deadline recorded.

**After 13 months.** If the bank finds without a report that nobody with authority ordered a payment, the refund starts on that day, also after the 13 months. After a report that came too late this holds only if the bank's own records show that it caused the payment itself. If somebody else reported the payment within the 13 months, that report keeps the period. The refund then starts on the day on which the payer reports it or the bank finds it, also later. Any other late report goes to REVIEW without a refund, unless the bank had neither given the payment information nor made it available, as EXC-07 says. Apart from that exception these are local choices, because the law ties the claim to the report. No text read settles whether the time limits run if the information came late, or was only made available although the contract does not provide for that. S077 Article 57 speaks for the payer, because it asks the bank to provide the information and allows it to be made available only if the contract provides for that, see [[Customer-Information-Evidence]]. As a local choice such a report by the payer goes to REVIEW too, with that question and the possible refund deadline recorded.

**A payer who is not yet verified.** The deadline runs from the first statement of the payer. This is a reading, because the law counts from the day the bank is told. As a local choice nothing is refunded before the bank has verified who made it and that they may speak for the payer. That check has an owner and is due by the refund deadline. If it ends later, the refund is made on that day and recorded as late.

**A refund that is held back.** The bank must prove that the written grounds reached the FPS Economy in Belgium or the Banque de France in France before the refund deadline. Otherwise the refund is due. While it is held back the case has a named owner and a recorded date for the next check. The bank refunds at once when the grounds no longer hold. The laws ask only for written grounds to be sent. The proof of receipt by the deadline and the refund as soon as the grounds fall away are readings of this lab. The owner and the check are local choices.

**Slow report.** The payer must report without undue delay. S191 interprets the older directive. It lets a payer lose the claim for a slow report even within the 13 months. If a means of payment was lost, stolen or misused, that happens only after a delay on purpose or by gross negligence, only for the payments that the payer delayed to report, and the bank is then freed from the refund. In Belgium the law gives two examples of gross negligence. One is not reporting a loss or theft as soon as the payer knows of it, the other is keeping a code in recognisable form on or with the means of payment. The judge weighs all circumstances (S371, VII.44 §4). As a local choice this lab still refunds first and examines a slow report afterwards. Also as a local choice, only a delay on purpose or by gross negligence then counts as a broken duty in the table below, for every kind of payment. Any other delay adds nothing to what the table puts on the payer.

**Whose fraud.** The French text names fraud by the user. The Belgian text and Article 73(1) of the directive say only fraud. S190 points to a recital that speaks of fraud by the user. This lab therefore accepts only suspected fraud by the customer in both countries. For Belgium that is a reading, not a settled rule.

**Who bears the loss at BE and FR.** Look at each payment separately, except for the total in the last row. The first row that fits decides. If none fits, the bank bears the loss, because it had to refund.

| Case | Payer bears |
|---|---|
| Fraud by the payer | Every loss that results from it |
| Use after the report, no strong authentication required by the bank, or no suitable way to report. The last one comes from the directive and was not found in the Belgian article | Nothing |
| A duty of the payer broken on purpose or by gross negligence | Every loss that results from it. After a slow report these are the payments that a report in time would have stopped. The rows below decide the other payments |
| The payer could not have noticed the loss, theft or misuse before the payment, or the bank, its staff or its agents caused it | Nothing |
| Only FR. No personal security data were used, or nothing was lost or stolen and the means of payment or its data were misused without the payer's knowledge, or it was counterfeited while the payer still had it | Nothing |
| Lost or stolen means of payment, at BE also other misuse | At most €50 in total for one loss, theft or misuse, however many payments and cases follow from it until the report |

The total is this lab's reading. The directive and both national texts speak of the losses from the use of the means of payment and set one ceiling. No ruling or answer of the EBA on that total was found.

**Payments before a report was possible.** A payment that was made before the payer could have reported anything does not result from a slow report. As a local choice this lab therefore does not put it on the payer because of a slow report, even if the payer knew of it and stayed silent. Another broken duty that did cause it, such as a code kept with the phone, still puts it on the payer under the third row. S077 Article 74(1) and S371 VII.44 §1 speak of losses that result from the broken duty, and paragraphs 83 and 87 of S191 of a link between the conduct and the loss. Point 3 of that ruling can be read more strictly, because it takes away the refund for each payment that was reported late.

As a local choice the report in this table is the first one that tells the bank of the loss, theft or misuse, whoever makes it and even if the caller is verified only later.

The order of the rows is also a reading. So is the limit of the French row to cases without a loss or theft. L133-19 treats a loss or theft in its first part, with the €50, and misuse without the payer's knowledge in its second. S508 says that gross negligence removes the limit of €50, and no source was found on the order against the French row.

The new EU regulation will change the reporting period and the refund rules when it applies. Review EXC-07 and EXC-08 before that date.
