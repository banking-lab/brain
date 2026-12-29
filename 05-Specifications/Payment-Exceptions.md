# Payment exceptions

Draft for owner review · 2026-12-29 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note covers three subjects that the other rules leave open. They are money that no rule can match to a payment, a request to give back an instant transfer, and a payment that the customer says they did not order. Sources and limits are in [[Payment-Exception-Evidence]]. Public cases are in [[Exception-Cases]]. The approved text in [[Message-Contracts]] is unchanged.

**Which rule comes first.** These rules apply only where no other rule decides. A restricted or closed account follows [[Account-Lifecycle]]. A dead holder or one who lost control follows [[Account-Holder-Events]]. Money that enters or leaves Morocco also needs [[Moroccan-Exchange-Controls]]. When an instruction is invalid but its money has arrived, [[Message-Contracts]] first gives the return rule of the product, such as SCT-12. These rules take over only where the product has none.

**Counting.** The first open day after the event is day 1, the last day is included, and a month count that has no matching date ends on the last day of that month. A step due on a day may be taken until that day ends. For a recall an open day is a T2 day, because S092 defines its banking business day that way. For everything else it is a business day of the bank that must act.

## Money that cannot be matched

| Rule | Condition | Proposed decision |
|---|---|---|
| EXC-01 | Money is proven, stands in suspense under **Unmatched money** in [[Message-Contracts]], and no other rule can apply it or send it back | Name an owner at once. On the same business day send the bank that the money came from one inquiry that quotes the settlement reference, amount and currency and asks what it is for. Ask nobody else about it. Give no customer the money or a promise of it. Mark whether the money arrived as a new payment or as the return of one. |
| EXC-02 | The item is still in suspense and evidence arrives, or the holding period ends | Decide by the list below. Every change of an item is one recorded step, so a match and a return can never both succeed. |
| EXC-03 | EXC-02 allows the return | Two authorised operators approve it. Reserve the whole item first. Check restrictions and suspicion again in the step that sends it. If that check fails, lift the reservation and decide again. Send the full booked amount once, in the same currency, without a fee, only to the bank it came from, on the path it came by unless that bank authenticates another. Use a linked pacs.004 if the original payment is known, its profile allows a return and its period for one is still open, otherwise a new transfer that quotes the settlement reference. Follow the postings below. |

**Deciding an item.** Look at all facts recorded so far, in this order. Do it again whenever a new fact arrives or a return fails.

1. **Restriction or suspicion.** The item stays and compliance decides. The inquiry must not disclose the reason.
2. **Asked back, with no match.** The sending bank authenticates a request for the money, or states that it was not meant for this bank. EXC-03 applies.
3. **Match, not asked back.** The other bank's authenticated answer or other authentic evidence names one payment, payer, payee, amount and currency agree with it, and that payment can still take this money. A payment that was already carried out, refused or returned cannot. Money that arrived as a return matches a payment that this bank sent and settled, up to the part that has not yet come back. Its amount may be smaller. Any excess stays in suspense. The item leaves suspense at once and the rule of that payment applies, with its own checks and clocks.
4. **Both a match and a request.** The item stays, however long it takes. Two operators ask the sending bank what it wants, and its next clear answer decides. They escalate when the holding period ends.
5. **Anything else.** This includes no answer, an answer that explains another amount and one that contradicts an earlier one. Ask again if an answer is unclear. When the holding period has ended, two operators decide whether to return the item. This does not apply to money that arrived as a return, which goes back only under 2. Otherwise two banks could send the same money back and forth. The holding period is a setting that the owner has not chosen. The suggestion is ten business days after the booking day. While it is not set, nothing goes back under this step.

A bank in Morocco returns nothing before MAD-06 and MAD-09 allow it. If the period in MAD-15 ends first, the item stays and is escalated.

An item with no decision stays listed with its owner, age and last answer. At the end of a run it is an open item, not an error. An item that has left suspense never comes back under these rules. A later request for it is a recall of the matched payment.

**Postings of a return.** Reserving posts nothing. When the return is proven to be settled, debit suspense and credit the asset that had received the money. If the money came to FR over a correspondent account, credit the deposit of that bank instead. When the return has definitively failed, lift the reservation and decide the item again. While its result is unknown, keep the reservation, investigate and send nothing else. A match that arrives while the item is reserved waits for that result, and if the return failed the facts are judged together. If the return settled, a payment instruction that arrives later finds no money, is answered with the return reference and credits nobody.

**At the bank that gets the money back.** If the return names a payment it knows, the rule of that payment and **Returned payments** in [[Account-Lifecycle]] apply. If not, EXC-01 applies and the item is marked as a return.

## Recall of an instant transfer

| Rule | Condition | Decision |
|---|---|---|
| EXC-04 | The payer bank wants a settled instant transfer back because it was sent twice, by technical error or by fraud | The scheme allows one Recall per transfer, on the original path. It must be sent within ten banking business days after execution for the first two reasons and within 13 months for fraud. Each party in between forwards it immediately. The payee bank must answer within 15 banking business days after receipt. If it awaits the payee's answer and none came, it must refuse for that reason. After that period the payer bank may ask for the status, but may never send a second Recall. |
| EXC-05 | The payer asks for a settled instant transfer back for any other reason | The scheme allows one customer request per transfer. The payer gives a reason, and the debit lies within the 13 months before the payer bank received the request. Otherwise the bank may decline it. The bank tells the payer that there is no guarantee. The payee must agree. The same path, forwarding, answer period and status request as in EXC-04 apply. |
| EXC-06 | A Recall or customer request for an instant transfer is prepared, received or answered in this lab | Apply the choices below at each bank. The seconds of the payment clock never apply to this case. |

**Payer bank.** Send a Recall or customer request only when settlement of the original is proven. While the result is unknown, INS-10 applies and nothing is asked back. Record the reason and who gave it. Recheck the period just before the first sending. Resend under the same ID as described under **Outgoing inquiry sequence** in [[Message-Contracts]]. The payer bank counts the 15 days from proven delivery to the payee bank. Without such proof it first finds out whether the request arrived, as described there. On the next T2 day without an answer, send one status request, alert operations and keep the case open. A valid answer still counts when it is late.

**Payee bank.** Record the request and its time of receipt, then match it to the original.

1. If the original is unknown or was rejected, refuse with the reason that applies.
2. If the payment has settled but the payee has not been credited, finish the original under its own rules first. The answer period keeps running.
3. Ask the payee on the day of receipt. This lab always seeks the payee's agreement, also where the law or the contract would allow a debit without it. The payee can agree until the end of day 14, so that the bank can still answer in time.
4. Once the payee has agreed and has enough spendable money, debit the payee once for the full amount and open a payable, in one step. If the money is not there yet, look again until the end of day 14.
5. Without that debit, refuse on day 15 with a true and permitted reason. If the payee refuses, do so at once.
6. A restricted payee account is not debited without the decision that its own rule requires. Without it, step 5 applies and the restriction is not disclosed.

The debit or the refusal ends the choice, whichever is recorded first. A later agreement or refusal by the payee changes nothing. A payee who still wants to give the money back can make a payment of their own. The banks treat it as a new payment without a link to this case.

**Sending a positive answer.** Send one pacs.004 with the reason for a positive answer, without a fee. Never use a new transfer for this answer. Check restrictions again in the step that sends it. The payable stays until settlement is proven and is then cleared. While the result is unknown, investigate and do not pay again. If the check fails or the answer has definitively failed, clear the payable, credit the payee once and refuse the request, even if day 15 has passed. The credit follows the restriction rules of the account. The old agreement never supports a second debit.

**When the money reaches the payer bank.** It follows **Returned payments** in [[Account-Lifecycle]] on every account, also one without a restriction. So it first clears an open exposure for the same payment. The payer then gets at most what was debited and not yet given back. The same holds for a part of the amount. Anything more is put in suspense under EXC-01, marked as a return. A positive message without proven money changes no balance. A refusal closes the request without a posting, and the payer is told.

**Crossed requests.** A Recall, a customer request and a remedy for one payment share one recovery balance at each bank. It never exceeds the original amount. Block a second payout and escalate it.

## Payments that the customer did not order

**Orders without valid consent** in [[Account-Holder-Events]] already says how an account is restored when an order came from someone without authority. That covers a stranger who used the login of a living customer. This note applies the same paragraph to a payment that nobody ordered, such as a second execution by mistake. That paragraph gives the time limit, the postings, the treatment of a late report and what happens to money that comes back. This part adds only how the bank decides that a payment lacked consent, what the law allows it to charge the payer afterwards, and how it recovers the money.

| Rule | Condition | Decision |
|---|---|---|
| EXC-07 | The payer bank is in BE or FR, and it notices or is told that a debited payment was not authorised by the payer | The law requires an immediate refund, at the latest by the end of the next business day, that puts the account in the state it would have had, with a value date no later than the debit. The payer must report without undue delay after learning of the payment and within 13 months after the debit. Both time limits fall away if the bank did not give the required payment information. The bank may hold back the immediate refund only for reasonable grounds to suspect fraud, reported in writing to the national authority. Gross negligence is no such ground. To dispute the claim the bank must prove that the payment was authenticated, correctly recorded and booked, and not affected by a technical fault. A recorded login is not necessarily proof that the payer agreed. |
| EXC-08 | A bank in BE or FR wants the payer to bear a loss after the refund | The table **Who bears the loss** below states what the law allows. The bank must prove fraud, intent or gross negligence. |
| EXC-09 | A customer reports a payment as not ordered by them, or the bank suspects it | Do the intake, then decide by the steps below whether the payment lacked consent. If it did, **Orders without valid consent** applies. This is one case per payment, however often it is reported. |
| EXC-10 | A settled payment was reported as not ordered | Start on the day of the report to recover the money, and never let this delay the refund. Use SCT-15 or EXC-04 with the true reason, after checking the bank's own records of the execution. That is duplicate or technical error if the bank caused the payment, and fraud if someone else gave the order. While the bank holds evidence that the customer gave it, no Recall is sent. If the period for that reason has ended, recovery under the scheme ends. A customer request is no substitute, because the scheme keeps it for other reasons. For an international payment ask the next bank. After a refund debit the customer only under **After the refund** below. |
| EXC-11 | The customer's bank is in MA | No Moroccan deadline for deciding or refunding was found, so none is stated as law. REVIEW decides by the Moroccan step below. |

**Scope.** The refund duty in EXC-07 also covers the part of a payment to Morocco that is carried out in the Union. Cards and payment initiation services are outside this lab, and other periods can apply to cards. A business customer can agree a different reporting period and give up the rules on proof and loss, but not the refund. As a local choice this lab treats every customer like a consumer.

**Whose fraud.** The French text names fraud by the user. The Belgian text and the directive say only fraud. The court speaks of fraud by the user in S190. This lab therefore accepts only suspected fraud by the customer in both countries. For Belgium that is a reading, not a settled rule.

**Intake in every country.**

1. Record the time of the report, who made it, the payment and what the bank then knew. If the bank finds the problem itself, that time starts the deadline. If it is both found and reported, the earlier time counts. A case is never treated as reported late if the bank finds it, or, as a local choice, if its own records show that it caused the payment.
2. Block the login or other means of ordering that was used, at once. Offer the customer another way to pay and to report.
3. If the customer reports an order that has not been sent, end it in the same durable step that would send it, and lift its hold once. This closes the case. If only the bank suspects it, CFG-06 stops it until the customer or REVIEW has answered.
4. If it was sent, trace the original. Never send it again and never reverse a settlement.

**Decision at BE and FR.** The payment counts as lacking consent from the time of the report. **Orders without valid consent** then gives the deadline for the refund and the treatment of a report after 13 months. For a report in time the bank may hold the refund back only on one of these facts:

- Reasonable grounds to suspect fraud by the customer, with proof that they reached the FPS Economy in Belgium or the Banque de France in France before the deadline.
- As a proposal of this lab and not a ground named in the law, evidence beyond the login record that the customer agreed. Two operators record it before the deadline. It comes first, because the other paragraph applies only to a payment that lacked consent.

Suspected gross negligence, a slow report within the 13 months, a running recall or a missing answer from another bank is no reason to wait. As a local choice, whether the customer reported too slowly is examined after the refund. A delay on purpose or by gross negligence counts as a broken duty in the table below. Any other delay leads to no debit. While the refund is held back the payment follows its own rules. The bank tells the customer why, unless the law forbids that, and how to complain. REVIEW keeps the case with a named owner and a recorded date for the next check, and the bank refunds at once when the fact no longer holds. A French refund that is late is escalated, because the law adds interest that this lab does not calculate.

**Other costs at BE and FR.** The account must be as if the payment had never been made. Reverse any fee or interest that the payment caused, and give money that came back before the refund the value date of the debit. Belgian law also makes the bank pay other financial consequences, such as what it cost the customer to establish the damage. This lab has no fees or interest, so it records such a claim and escalates it.

**Decision at MA.** Until the decision the payment follows its own rules. REVIEW decides within a period that the owner has not chosen. The suggestion is ten business days. The payment counts as lacking consent unless the bank can show by more than its own login record that the holder or an agent ordered it. A late report alone is no reason to refuse. If the terms of the bank say otherwise, REVIEW records that and asks for legal advice. If the period ends without a decision, or while it is not set, escalate each business day. Money counts as given back only when it was credited to the customer in MAD. Euros that came back and wait in suspense do not reduce the refund. They stay under [[Moroccan-Exchange-Controls]], and the difference between both amounts stays open under G004.

**A customer who was deceived.** Someone who knew that they were ordering a payment, but was lied to about its purpose, has ordered it. That is the reading of this lab, and the sources do not settle every such case. The bank offers a customer request under EXC-05 or SCT-16. If it is unclear whether the customer knew that they were approving a payment, treat the payment as denied.

**After the refund.** The exposure stays open until money comes back or the loss is decided. Nothing is debited from the customer or booked as a loss before the payment has settled, or while money that came back for it waits in suspense. At MA that can last until G004 is decided, and the case is then escalated. After that two operators can decide that the bank bears the loss, which moves the open exposure to a loss of the bank. Money that comes back later, for any product, first gives the customer what was debited and not given back. The rest goes to suspense and two operators book it against that loss. A debit of the customer never exceeds the exposure still open. It needs a separate right to collect and one of these, recorded by two operators:

- At BE and FR, the share of the loss that the table below puts on the payer.
- In every country, proof beyond the login record that the customer did order the payment. This is proof of the original order and not a later approval. The debit is a reading of this lab, because the refund duty covers only payments without consent.
- At MA, a decision by REVIEW with legal advice that the customer must bear a loss.

**Who bears the loss at BE and FR.** The first row that fits decides. If none fits, the bank bears the loss.

| Case | Payer bears |
|---|---|
| Fraud by the payer | The whole loss |
| Use after the report, no strong authentication required by the bank, or no suitable way to report. The last one comes from the directive and was not found in the Belgian article | Nothing |
| A duty of the payer broken on purpose or by gross negligence | The whole loss |
| The payer could not have noticed the loss, theft or misuse before the payment, or the bank, its staff or its agents caused it | Nothing |
| Only FR. No personal security data were used, or the means of payment or its data were misused without the payer's knowledge, or it was counterfeited while the payer still had it | Nothing |
| Lost or stolen means of payment, at BE also other misuse | At most €50 |

## Choices left to the owner

- How long unmatched money is held before a return may be decided. Suggested ten business days.
- Whether to always ask the payee before giving an instant transfer back. Suggested yes, as for ordinary transfers.
- Whether evidence that the customer agreed may stop a refund at the deadline in BE and FR. The law names only suspected fraud.
- Whether a payment that the payee later makes of their own should count against the refund. Suggested no, so the customer can end up with both.
- How long REVIEW has for a Moroccan report. Suggested ten business days.

The new EU regulation will change the reporting period and the refund rules when it applies. Review EXC-07 to EXC-10 before that date.
