# Payment exceptions

Draft for owner review · 2026-12-29 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note covers three subjects that the other rules leave open. They are money that no rule can match to a payment, a request to give back an instant transfer, and a payment that the customer says they did not order. Sources and limits are in [[Payment-Exception-Evidence]]. Public cases are in [[Exception-Cases]]. The approved text in [[Message-Contracts]] is unchanged.

**Which rule comes first.** These rules apply only where no other rule decides. A restricted or closed account follows [[Account-Lifecycle]]. A dead holder or one who lost control follows [[Account-Holder-Events]]. On a joint account [[Joint-Account-Events]] first settles whose order it is. Money that enters or leaves Morocco also needs [[Moroccan-Exchange-Controls]]. If the facts still allow more than one result, **When the rules leave a doubt** in [[Account-Lifecycle]] applies. When an instruction is invalid but its money has arrived, [[Message-Contracts]] first gives the return rule of the product, such as SCT-12. These rules take over only where the product has none.

**Counting.** The first open day after the event is day 1, the last day is included, and a month count that has no matching date ends on the last day of that month. A step due on a day may be taken until that day ends. For a recall an open day is a T2 day, because S092 defines its banking business day that way. For everything else it is a business day of the bank that must act.

## Money that cannot be matched

| Rule | Condition | Proposed decision |
|---|---|---|
| EXC-01 | Money is proven, stands in suspense under **Unmatched money** in [[Message-Contracts]], and no other rule can apply it or send it back | Name an owner at once. On the same business day send the bank that the money came from one inquiry that quotes the settlement reference, amount and currency and asks what it is for. Ask nobody else about it. Give no customer the money or a promise of it. Mark whether the money arrived as a new payment or as the return of one. |
| EXC-02 | The item is still in suspense and evidence arrives, or the holding period ends | Decide by the list below. Every change of an item is one recorded step, so a match and a return can never both succeed. |
| EXC-03 | EXC-02 allows the return | Two authorised operators approve it. Reserve the whole item first. Check restrictions and suspicion again in the step that sends it. If that check fails, lift the reservation and decide again. Send the full booked amount once, in the same currency, without a fee, only to the bank it came from, on the path it came by unless that bank authenticates another. Use a linked pacs.004 if the original payment is known, its profile allows a return and its period for one is still open, otherwise a new transfer that quotes the settlement reference. Follow the postings below. |

**Deciding an item.** Look at all facts recorded so far, in this order. Do it again whenever a new fact arrives or a return fails.

1. **Freeze or suspicion.** An asset freeze, a restriction of unknown kind or a recorded suspicion could reach the money or a person named in it. The item stays, also when it is asked back, and compliance decides. The inquiry must not disclose the reason.
2. **Match, not asked back.** The other bank's authenticated answer or other authentic evidence names one payment, payer, payee, amount and currency agree with it, and that payment can still take this money. A payment that was already carried out, refused or returned cannot. Money that arrived as a return matches a payment that this bank sent and settled, up to the part that has not yet come back. Its amount may be smaller. Any excess stays in suspense. The item leaves suspense at once and the rule of that payment applies, with its own checks and clocks. That includes ACC-12 for a restricted payee.
3. **Restricted customer.** The money names a payee, or for a return the original payer, whose account at this bank is under any other legal restriction, and point 2 does not apply. The item stays and compliance decides. Neither a request nor silence sends it back.
4. **Asked back, with no match.** The sending bank authenticates a request for the money, or states that it was not meant for this bank. EXC-03 applies.
5. **Both a match and a request.** The item stays, however long it takes. Two operators ask the sending bank what it wants, and its next clear answer decides. They escalate when the holding period ends.
6. **Anything else.** This includes no answer, an answer that explains another amount and one that contradicts an earlier one. Ask again if an answer is unclear. When the holding period has ended, two operators decide whether to return the item. This does not apply to money that arrived as a return, which goes back only when it is asked back. Otherwise two banks could send the same money back and forth. The holding period is ten business days after the booking day, as the owner chose. No source sets it.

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
3. Ask the payee on the day of receipt. The owner chose always to ask, also where the law or the contract would allow a debit without it. This draft applies that choice so that nothing is debited without the payee's agreement. The payee can agree until the end of day 14, so that the bank can still answer in time.
4. Once the payee has agreed and has enough spendable money, debit the payee once for the full amount and open a payable, in one step. If the money is not there yet, look again until the end of day 14.
5. Without that debit, refuse on day 15 with a true and permitted reason. If the payee refuses, do so at once.
6. If the payee account is restricted, or its holder has died or lost control, it is not debited without the decision that its own rule requires. Without it, step 5 applies. The refusal does not disclose the restriction, death or insolvency. If no permitted reason is both true and safe to give, the assigned operator settles the wording with the other bank. If that is not done by day 15, the operator tells that bank over the agreed contact channel that the answer is negative. On a joint account the agreement must come from everyone whose signature the account needs.

The debit or the refusal ends the choice, whichever is recorded first. A later agreement or refusal by the payee changes nothing. A payee who still wants to give the money back can make a payment of their own. The banks treat it as a new payment without a link to this case.

**Sending a positive answer.** Send one pacs.004 with the reason for a positive answer, without a fee. Never use a new transfer for this answer. Check restrictions again in the step that sends it. A restriction, death or loss of control on the payee's side that is in force and known to the bank by then also makes this check fail, whenever it took effect, unless the decision that its own rule requires allows the payment. The payable stays until settlement is proven and is then cleared. While the result is unknown, investigate and do not pay again. If the check fails or the answer has definitively failed, clear the payable, credit the payee once and refuse the request, even if day 15 has passed. The credit follows the restriction rules of the account. The old agreement never supports a second debit.

**When the money reaches the payer bank.** It follows **Returned payments** in [[Account-Lifecycle]] on every account, also one without a restriction. So it first clears an open exposure for the same payment. The payer then gets at most what was debited and not yet given back. The same holds for a part of the amount. Anything more is put in suspense under EXC-01, marked as a return. A positive message without proven money changes no balance. A refusal closes the request without a posting, and the payer is told.

**Crossed requests.** A Recall, a customer request and a remedy for one payment share one recovery balance at each bank. It never exceeds the original amount. Block a second payout and escalate it.

## Payments that the customer did not order

**Orders without valid consent** in [[Account-Holder-Events]] already says how an account is restored when an order came from someone without authority. That covers a stranger who used the login of a living customer. This note applies the same paragraph to a payment that nobody ordered, such as a second execution by mistake. That paragraph gives the time limit, the postings, the treatment of a late report and what happens to money that comes back. This part adds only how the bank decides that a payment lacked consent, what the law allows it to charge the payer afterwards, and how it recovers the money.

| Rule | Condition | Decision |
|---|---|---|
| EXC-07 | The payer bank is in BE or FR, and it notices or is told that a debited payment was not authorised by the payer | The law requires an immediate refund, at the latest by the end of the next business day, that puts the account in the state it would have had, with a value date no later than the debit. The payer must report without undue delay after learning of the payment and within 13 months after the debit. Both time limits fall away if the bank did not give the required payment information. The bank may hold back the immediate refund only for reasonable grounds to suspect fraud, reported in writing to the national authority. Gross negligence is no such ground. To dispute the claim the bank must prove that the payment was authenticated, correctly recorded and booked, and not affected by a technical fault. A recorded login is not necessarily proof that the payer agreed. |
| EXC-08 | A bank in BE or FR wants the payer to bear a loss after the refund | The table **Who bears the loss** below states what the law allows. The bank must prove fraud, intent or gross negligence. |
| EXC-09 | Someone reports a payment as not ordered, or the bank suspects it | Settle whose order it was. After a denial, as defined below, do the intake and decide by the steps below whether the payment lacked consent. If it did, **Orders without valid consent** applies. This is one case per payment, however often it is reported. |
| EXC-10 | A settled payment falls under point 1 or 2 of **Whose order it was** | Start on that day to recover the money, and never let this delay the refund. Use SCT-15 or EXC-04 with the true reason, after checking the bank's own records of the execution. That is duplicate or technical error if the bank caused the payment or carried it out without a required signature or authority, and fraud if someone posed as the signer. That a missing signature counts as a technical error is a reading of this lab. While the bank holds evidence that the signer gave it with full authority, no Recall is sent. If the period for that reason has ended, recovery under the scheme ends. A customer request is no substitute, because the scheme keeps it for other reasons. For an international payment ask the next bank. After a refund debit the customer only under **After the refund** below. |
| EXC-11 | The customer's bank is in MA | No Moroccan deadline for the refund was found, so none is stated as law. A customer's complaint must be confirmed at once and answered within 40 working days (S491, Articles 3 and 4). REVIEW decides by the Moroccan steps below. |

**Scope.** The refund duty in EXC-07 also covers the part of a payment to Morocco that is carried out in the Union. Cards and payment initiation services are outside this lab, and other periods can apply to cards. A business customer can agree a different reporting period and give up the rules on proof and loss, but not the refund. As a local choice this lab treats every customer like a consumer.

**Whose fraud.** The French text names fraud by the user. The Belgian text and the directive say only fraud. The court speaks of fraud by the user in S190. This lab therefore accepts only suspected fraud by the customer in both countries. For Belgium that is a reading, not a settled rule.

**Whose order it was.** The *signer* is each person whose login or signature the order used. Settle this from the record before anything is stopped, refunded or recalled. If a signer, or the holder for whom a signer acted, died or lost control over the account through an event of ACC-15, and the order is not proved to be older than the day of that event, **Orders given after an event** in [[Account-Holder-Events]] applies instead of this part. There is one way back. A denial under point 1 brings the payment under the points below, unless it is proved that the owner of the login or signature had died before the order. This includes an order on the day of death whose hour is not proved, because a stranger's order lacked consent whether the holder was then alive or dead. A denial says that somebody else gave the order. A mere report does not. If the login of a holder already proved dead was used, the other part decides. If it was that of an agent or director already proved dead, nobody with authority gave the order and point 2 applies. If somebody other than those named in point 1 says that a stranger used a login, ask its owner as under point 4. Until there is a denial, the other part decides and not point 4.

If proof beyond the login record then shows that the owner of the login did give the order, the way back ends and the other part decides again. No later debit is allowed unless the other part lets the payment stand.

Four things hold whichever part decides:

- At BE and FR a refund deadline that a denial has started never moves. The refund is made by then even if proof that the owner gave the order, or that the owner had died before it, is found earlier.
- If the bank had recorded as verified, before it accepted the order, an event that had ended the signer's power to order, the order lacked consent whoever gave it. **Orders without valid consent** applies at once in every country, and a denial adds only the intake below.
- At MA a contest that the other part requires stays in place until REVIEW has decided.
- If a reported event turns out not to have happened, a denial still counts. That news alone debits nothing again.

After a denial, and in every other case, use the first point that fits, on every account.

1. *Denial.* A signer denies the order, or the bank records signs that a signer's login was misused, or finds that it caused the payment itself. The steps below start, and their deadline runs from the first of these moments. As a local choice only the signer can deny, also after losing control of an account, because this is a statement about their own act. If the signer has died or lost control, the signer's own verified representative or heir can deny for them. A holder's heir or guardian cannot deny for a living agent or director. A denial gives nobody access to the money. If it is not yet verified who the person is or that they may speak for the signer, check that before the refund deadline. Nothing is refunded on an unverified statement, but until the check ends the login concerned is blocked and CFG-06 stops an order not yet sent. Once the person is verified, the denial counts from the day of the first statement in every country. If the refund deadline has then passed, refund on the day of the verification and record the refund as late. Escalate each business day while the check is open. If the check shows that the person may not speak for the signer, the statement is no denial.
2. *Missing consent.* A signature that the agreement requires is missing, or the signer had no authority. The payment lacked consent, whoever reports it. **Orders without valid consent** applies at once. No login is blocked for this reason alone.
3. *Unproved agreement.* The account is joint and no record shows who may order alone. **Unproved agreement** in [[Joint-Account-Events]] applies. ACC-20 says how the state of the agreement is recorded, also when no holder event has occurred.
4. *Question.* Somebody else reports the order, and it has every signature that it needed. The order, its hold, its normal time of sending and the logins stay as they are, and nothing is recalled. Ask every signer on the same day. By the end of the next business day two operators record whether there are signs that a login was misused. Signs found then or later make it a denial under point 1. Without signs the order stands until a signer denies it, also when a signer does not answer. Tell the reporter the result as far as disclosure is allowed.

A report under point 4 that comes within the 13 months keeps that period, even if a signer denies the order later. That a signer's silence leaves the order standing is a local choice with a risk. A login record alone does not prove consent, the reporter is also a holder, and a court could count the deadline from the first report. The risk is greatest when the only holder reports an order that an agent gave.

An objection to later orders of the other holder is a separate request under **Objection** in [[Joint-Account-Events]].

**Intake in every country.**

1. Record the time of every report, denial and finding, who made it, the payment and what the bank then knew. A case is never treated as reported late if the bank finds it, or, as a local choice, if its own records show that it caused the payment.
2. Block at once each login or other means of ordering whose owner denies the order or that shows signs of misuse. Block no other, and none if the bank caused the payment itself. Offer the customer another way to pay and to report.
3. If the denied order has not been sent, end it in the same durable step that would send it, and lift its hold once. This closes the case. If no signer has denied it and the bank only has signs of misuse, CFG-06 stops it until the signer or REVIEW has answered.
4. If it was sent, trace the original. Never send it again and never reverse a settlement.

**Decision at BE and FR.** The payment counts as lacking consent from the time of the denial. **Orders without valid consent** then gives the deadline for the refund and the treatment of a report after 13 months. For a report in time the bank may hold the refund back only on reasonable grounds to suspect fraud by the customer, with proof that they reached the FPS Economy in Belgium or the Banque de France in France before the deadline.

Evidence that the customer did order the payment does not stop the refund. This is a choice of the owner. The law names only suspected fraud as a ground to wait, but its duty covers only payments that were not authorised, and no source says what follows when consent itself is disputed. The evidence counts afterwards, see **After the refund**. Suspected gross negligence, a slow report within the 13 months, a running recall or a missing answer from another bank is no reason to wait. As a local choice, whether the customer reported too slowly is examined after the refund. A delay on purpose or by gross negligence counts as a broken duty in the table below. Any other delay leads to no debit. While the refund is held back the payment follows its own rules. The bank tells the customer why, unless the law forbids that, and how to complain. REVIEW keeps the case with a named owner and a recorded date for the next check, and the bank refunds at once when the fact no longer holds. A French refund that is late is escalated, because the law adds interest that this lab does not calculate.

**Other costs at BE and FR.** The account must be as if the payment had never been made. Reverse any fee or interest that the payment caused, and give money that came back before the refund the value date of the debit. Belgian law also makes the bank pay other financial consequences, such as what it cost the customer to establish the damage. This lab has no fees or interest, so it records such a claim and escalates it.

**Decision at MA.** Until the decision the payment follows its own rules. REVIEW decides within ten business days after the denial, which includes the bank's own finding. The project owner chose that period, see [[Decision-Log]]. No law sets it. The payment counts as lacking consent unless the bank can show by more than its own login record that the holder or an agent ordered it. A late report alone is no reason to refuse. Both are cautious local choices that other texts speak against. The model agreement of Bank Al-Maghrib gives the client at most 30 days from receipt of a statement to dispute an entry, and calls electronic records sufficient proof without saying whether the client can rebut them (S442, model Articles 40 and 43). The terms of two banks treat silence as approval, after 30 days (S473) and after six months (S492). REVIEW records which of these the bank could rely on. Toward a consumer such a term may be unfair if it creates a significant imbalance, for example by hindering a claim in court through undue limits on proof, or by putting on the consumer a burden of proof that belongs to the bank (S487, Articles 15 and 18). If the terms of the bank say otherwise, REVIEW records that and asks for legal advice. If the period ends without a decision, escalate each business day. Money counts as given back only when it was credited to the customer in MAD. Euros that came back and wait in suspense do not reduce the refund. They stay under [[Moroccan-Exchange-Controls]], and the difference between both amounts stays open under G004.

**Answer at MA.** The answer to the customer has its own legal period. It is longer than the ten business days for REVIEW and does not extend them.

- *What starts it.* A complaint is any statement by a customer that disputes a product or service of the bank, sent directly or through Bank Al-Maghrib (S491, Article 1). Every report by a customer that a payment was not ordered is one, also when it comes late, when another holder makes it or when the order was not yet sent. As a local choice a representative or heir counts as a customer. Also as a local choice, each person who complains has a period of their own and repeating a complaint starts no new one. If the bank finds the payment itself, no such period starts and only the period for REVIEW applies.
- *Receipt.* Confirm it at once. As a local choice also tell the customer how the bank handles complaints.
- *Answer.* It is due within 40 working days after receipt of that person's complaint. The result told to a holder under point 4 of **Whose order it was** is the answer to that holder. If signs of misuse were found, that result is not yet the answer, and the same holder still gets the decision within their 40 days. A later denial by the signer is a new complaint. The signed text does not name the starting day, but the published one does. Neither says what a working day is. As a local choice the bank counts the days on which it is open.
- *More time.* If special circumstances prevent an answer, tell the customer so and give the new date. As a local choice this happens on the last of the 40 days at the latest, with the circumstances recorded. A missing decision is no such circumstance by itself. Escalate the case on the day before. If there is still no decision on day 40, answer that there is none and when it will come, and record that the bank is late.
- *Inadmissible.* The bank has ten working days after receipt to say with reasons that it will not examine a complaint, and it must name the ways to appeal. This is not the period for REVIEW. As a local choice a late report is never refused in this way. A complaint refused for another reason does not end the case, and REVIEW still decides.

The bank must also set its own times by kind of complaint (Article 7), which may be shorter. As a local choice the answer states the decision and the refund, or the reasons against it and the ways to appeal. Sending an answer is not a refund, and a passed date is neither a refusal nor a proof that the customer ordered the payment. A refund that REVIEW has decided does not wait for the answer.

**A customer who was deceived.** Someone who knew that they were ordering a payment, but was lied to about its purpose, has ordered it. That is the reading of this lab, and the sources do not settle every such case. The bank offers a customer request under EXC-05 or SCT-16. If it is unclear whether the customer knew that they were approving a payment, treat the payment as denied.

**After the refund.** The exposure stays open until money comes back or the loss is decided. Nothing is debited from the customer or booked as a loss before the payment has settled, or while money that came back for it waits in suspense. At MA that can last until G004 is decided, and the case is then escalated. After that two operators can decide that the bank bears the loss, which moves the open exposure to a loss of the bank. Money that comes back later, for any product, first gives the customer what was debited and not given back. The rest goes to suspense and two operators book it against that loss. A debit of the customer never exceeds the exposure still open. It needs a separate right to collect and one of these, recorded by two operators:

- At BE and FR, the share of the loss that the table below puts on the payer.
- In every country, proof beyond the login record that the customer did order the payment. This is proof of the original order and not a later approval. If **Orders given after an event** covers the order, that part must also let the payment stand. The debit is a reading of this lab, because the refund duty covers only payments without consent.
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

## Choices of the owner

On 29 December 2026 the owner chose the following. [[Decision-Log]] records it. The rules themselves are not approved.

- Unmatched money that nobody asks back is held for ten business days before a return may be decided.
- The payee is always asked before an instant transfer is given back.
- At BE and FR a refund is made at the legal deadline, even if the bank has evidence that the customer agreed.
- REVIEW has ten business days to decide on a Moroccan report.
- A payment that the payee later makes of their own does not count against the refund, so the customer can end up with both.

One choice is still open:

- Whether the silence of the person whose login was used leaves the order standing when another holder reports it, or when the only holder reports an order of an agent, and there are no signs of misuse. Suggested yes.

The new EU regulation will change the reporting period and the refund rules when it applies. Review EXC-07 to EXC-10 before that date.
