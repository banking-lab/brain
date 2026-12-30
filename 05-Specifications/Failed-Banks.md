# When another bank fails

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note says what the living banks and the two clearing services do when one bank stops and nobody there answers any more. It covers BE, FR and MA as the bank that stopped, and FR also as the bank that carries payments between BE and MA. Sources and limits are in [[Failed-Bank-Evidence]]. Public cases are in [[Failed-Bank-Cases]].

**What it leaves to others.** A bank that closes and says so follows **While a bank is closed** in [[Bank-Installation]]. A bank that leaves by plan is question 75 in [[Owner-Choices]], and money paid to customers from a deposit guarantee is question 2. The rules of each product still say how a payment is booked. This note decides only what changes because the other bank is gone. The approved rules of the services in [[Clearing-Settlement]] stay as they are.

**Words.**

- A bank is *silent* when **Finding out** records it. That is a finding of one living bank or service about what it sees. It says nothing about the reason and proves no failure.
- A bank has *failed* when an authenticated *declaration* says so. In the lab this is a simulated message from the authority of the country of that bank, or from the court that decided. It names the bank, the time from which it takes effect and the *office holder*, the only person who can act for the bank from then on. No silence turns a silent bank into a failed one, however long it lasts.
- A *stopped* bank is one that is silent or has failed. The *others* are the living banks.
- An *item* is one payment, return, question or debt between a stopped bank and another bank.

| Rule | Condition | Proposed decision |
|---|---|---|
| FBK-01 | A bank or a service gets no answer from another bank, or gets a declaration | Follow **Finding out**. |
| FBK-02 | A customer orders, or has ordered, a payment to a customer of a stopped bank, and it has not settled | Follow **Not settled yet**. |
| FBK-03 | A payment to a customer of a stopped bank has settled, and no credit of the payee is proven | Follow **Settled, but nobody answers**. |
| FBK-04 | A bank holds money that another rule wants to send to a stopped bank | Follow **Money that should go back**. |
| FBK-05 | BE or MA has stopped, and FR holds its deposit or an instruction from it or for it | Follow **At FR as the bank between**. |
| FBK-06 | FR has stopped, and BE or MA has an account or a payment there | Follow **When FR has stopped**. |
| FBK-07 | A clearing service has a position or items of a stopped bank | Follow **At the clearing services**. |
| FBK-08 | Another rule waits for a fact, an answer or a second book that only the stopped bank has | Follow **Questions without an answer**. |
| FBK-09 | A silent bank answers again, or a declaration is withdrawn | Follow **If the bank comes back**. |

## Finding out

1. *Signs.* The bank sends a status question by the normal link and another by the second path that both confirmed under SYS-09. It repeats both every ten minutes. A payee check without an answer, a missing advice or one unanswered message is a reason to ask and nothing more. The payee check alone never closes a route (VOP-04).
2. *Silent.* If no authenticated answer has come by either path for 60 minutes, two operators record the bank as silent, with the time of the last authenticated message, the questions sent and who else was asked. They first ask the other living bank and, for BE and FR, the service. If one of these still hears the bank, the fault is in the own link. CFG-03 and CFG-04 then apply and the bank is not silent.
3. *A closed bank is not silent.* If the bank has sent an authenticated notice that it is closed until a stated time, the hour begins at that time. An upgrade that takes longer than announced therefore looks like silence, and that is right.
4. *Three states, three results.* Silent stops new risk and can be lifted. Failed also decides who may speak for the bank. Neither proves what happened to any single payment.
5. *A declaration* is checked through the published address or number of the authority, never through one that it contains. Two operators record it with the time of receipt and the time at which it takes effect. Until the check is done the bank counts as silent. If it is false, there was no declaration, and an incident is opened.
6. *Which time counts.* What a bank or a service had recorded before it learned of the silence or the declaration stands as recorded. From the moment of knowledge this note applies. If the declaration names an earlier time, items between the two times are listed for the office holder. Nobody reverses them alone.
7. *Nobody declares anything.* On every fifth business day two operators look at the bank again and ask the authority. After 20 business days the management decides what to tell customers. The state stays silent, and each item ends or waits as its own part of this note says.

The ten minutes, the 60 minutes and the 20 days are proposals.

## Not settled yet

1. *New orders.* From the recorded silence the bank takes no new order to a customer of the stopped bank, by any product. It says that the other bank cannot be reached and that no money has moved. Orders to other banks go on. Its setting for the route changes in a new version under SYS-02, and an administrator can suspend the route alone and at once.
2. *Accepted, not sent.* The bank does not send the order. If the silence ends before the **Time limit** in [[Stopped-Payments]], it is sent. If the time limit comes first, or the bank is declared failed, the bank refuses the order once, lifts its hold once and gives the notice of the refusal. An opposition or a restriction keeps the money under its own rule.
3. *Sent, and still waiting at the ordinary service.* The bank asks the service at once to cancel its original. If the service confirms it before the settlement, the payer gets the money back under SCT-04, and the notice of the refusal. If the payment settled first, **Settled, but nobody answers** applies. The bank does not send the order again by itself. Money going back cannot be cancelled there, so a Return that waits runs on.
4. *Instant.* The service asks the payee's bank before it settles. Without an answer in time it rejects the payment, and the payer's hold ends as always (INS-06). This needs no change.
5. *International.* If the payee's bank has stopped, FR books nothing any more, see **At FR as the bank between**. Its rejection ends the order and the hold.
6. *Orders with a later date and repeated orders* are not deleted. Each is tested on its day. If the bank is still stopped, it is refused on that day with the notice, and the customer learns how to end the whole series.

Refusing a received order can be a breach of the duty to execute it if the payee's bank could still have received the money. The bank accepts this risk for a silent bank, because money that has settled there may be lost for the customer. The contract names the ground beforehand, as INF-01 asks for other grounds.

## Settled, but nobody answers

The payee's bank has the money, and nobody can say whether the payee has it.

1. *The debit stands.* Silence proves neither a credit nor a failure. The law on payments in euros makes the payer's bank answer only until the payee's bank has the money (S077 Article 89, as SCT-14 says). At MA the payer's bank answers for mistakes of the banks that it uses, and a failure alone is not proven to be one. REVIEW decides there as UNF-04 says.
2. *Tell the payer* on the next business day after the silence was recorded, for each payment of the last ten business days whose credit is not proven, and at once on request. The text gives the day and time at which the other bank got the money, says that this bank does not answer, that the payee may or may not have the money, and that a second payment could pay twice.
3. *After a declaration* the bank tells the payer once who the office holder is and until when a claim can be made, as far as the declaration says so. It gives the payer a proof of the settlement. It asks the office holder once for each payment whether the payee was credited. It gives no advice on who has the better claim.
4. *An end.* The payer's case closes when the office holder proves a credit, sends the money back, or states that there is no record of a credit. In the last case the payer gets this statement for the claim. If no answer has come 60 business days after the question, two operators close the search with the reason “no answer from the failed bank”. The payer is told. This is no proof of anything, and a later answer opens the case again.
5. *The bank carries the amount.* If the payer already has the money back under INS-07, SCT-18, UNF-03 or EXC-07, the bank has the exposure. A refund that is due for a payment that the customer did not order is never delayed because the money is with a failed bank. Under a declaration the bank claims its exposure from the office holder in time. The decision under EXC-13 or step 6 of **Booked but not credited** in [[Unfinished-Payments]] falls at the latest ten business days after the claim. A loss that is booked does not end the claim.
6. *Money that comes later.* It is used once. If the payer was debited, it is credited to the payer. If the bank carried the amount, it lowers the exposure or the loss.

## Money that should go back

This covers a Return, a positive answer to a recall, unmatched money that EXC-02 or EXC-03 sends back, an international return, and money that a bank received from a stopped bank and may not credit.

1. *While the bank is silent* the rule of the product goes on. A Return that is due goes out in time, because the other bank may only be closed off and the scheme sets the last day. The bank waits for the last window that is allowed. This differs from SCT-06, which uses the next one, and gives time for a declaration.
2. *After the declaration* nothing is sent back by itself any more. The bank keeps each amount in suspense as an item with the names of the payer and the payee, the original and the reason. It tells the office holder about each and does what an authenticated written instruction of the office holder or a decision of a court says. It never pays the payer directly without one, also if the payer proves the payment, because somebody else may have a right to the money. The bank records that the last day of the scheme passed for this reason.
3. *A positive answer to a recall.* If the payee agreed and the money has not left, the bank tells the payee that the other bank has failed and asks whether the agreement still stands. Without a new yes within ten business days the payee gets the money back once. With a yes, point 2 applies. If the payee has no right to the money because a court or a decision of an authority says so, only that decision counts.
4. *Unmatched money.* The question in [[Payment-Exception-Basics]] goes to the bank that sent it. After a declaration the office holder answers for that bank. The holding period does not end by a return but goes over into point 2.
5. *Nobody takes the money.* The item has an owner, is looked at once a month and never becomes income of the bank. An item that is a year old goes to the management.
6. *Restrictions.* A freeze, an attachment or an opposition on the item comes first. A report of a suspicion is never mentioned to the office holder. **What stays secret** in [[Stopped-Payments]] applies to them as to anybody else outside.

## At FR as the bank between

FR holds a deposit for BE and one for MA. The bank that stopped is the owner of one.

1. *From the silence* FR books nothing new against or in favour of this deposit. An instruction that has all its checks and was received before the silence was recorded, but is not booked, waits. If the owner answers again before the agreed time ends, FR goes on with it. If not, FR rejects it at that time and at the latest at the declaration. FR knows the agreed time from the day of the order in the instruction and does not need a message of the stopped bank for it.
2. *An instruction that arrives with the key of the stopped bank after the silence was recorded* is isolated and not booked. It may be a sign of life or a stolen key. **If the bank comes back** says how FR finds out. After a declaration a key of the failed bank proves nothing any more.
3. *A payment to a customer of the stopped bank* that is not booked is rejected at once with the true reason. The living bank then has its proof and ends the hold. It does not wait for the agreed time.
4. *What is booked stays booked.* FR never reverses an entry, also not one in the last minute. For money that was credited to the deposit of the stopped bank, **Settled, but nobody answers** applies at the payer's bank.
5. *The balance* belongs to the failed bank. From the declaration only the office holder can use it. FR checks the decision that appoints them, in a certified copy, and two operators and REVIEW confirm the right to act. A payout leaves the lab like money to a public fund (OWN-03).
6. *No set-off by FR alone.* If the failed bank owes FR something, FR does not take it from the deposit. It reports both amounts to the office holder and claims its own. Whether the law lets it net them needs counsel, because the countries differ.
7. *An attachment or a freeze* of this deposit is recorded with its time. FR pays neither the creditor nor the office holder until a decision names who comes first.
8. *A payment of MA or BE that names the failed bank only as the one that must return money* follows **Money that should go back** at the bank that holds the money.

## When FR has stopped

There is no other route between BE and MA. That is a choice of the lab (CFG-03).

1. *New orders* between BE and MA, and to or from FR, are not taken. Payments between BE and MA that are not sent are refused under **Not settled yet**.
2. *Sent, and no proof of a booking.* UNF-03 ends the hold after day 4 of the agreed time. A stopped bank counts as open on every business day of its own calendar, so the days run on. The bank does not send the limit of day 4 to a bank that does not answer, but it records it. FR's later proof of a booking follows step 5 of **No proof of the booking** in [[Unfinished-Payments]].
3. *Booked for BE or MA before the stop, and proven.* The payee's bank had the money from that booking on, although it cannot use it now. It credits its payee as its own rules ask. The bank bears the failure of the bank that it chose for its account. Its claim on FR stays in the account *Account at FR* with the mark “claim on a failed bank”. This money covers no payment any more.
4. *Not proven at the payee's bank.* It credits nobody from an unproven booking. It asks the payer's bank whether it has the advice. A copy of an authenticated advice of FR proves the booking for both.
5. *Money that the payee's bank would have to send back through FR* stays with it under **Money that should go back**, with the other living bank in the place of the office holder. Both living banks confirm in writing whose customer it belongs to. Without a route it stays owed, and both look at it once a month. It is told to the customers on both sides.
6. *The claim.* Each living bank claims its whole balance from the office holder of FR, with its own book and the last statement as proof. An unknown item is named as unknown and is not left out. A loss is decided under OWN-05. At MA the amount stays in EUR as long as G004 is open.
7. *Payments between BE and FR* at the clearing services do not need the deposit at FR. They follow the parts above.

## At the clearing services

1. *New items.* When a service has recorded a bank as failed, two of its operators turn off the link of this bank under CFG-02. New items from it and for it are then rejected. For a bank that is only silent the service changes nothing, because it cannot judge whom it hears less well than others. The banks decide themselves whether they send.
2. *Items that the service had accepted.* The approved rules go on. An item with cover settles, and that is final. The bank that receives the money credits its customer once. An original for the failed bank ends only if the sending bank has it cancelled in time.
3. *The position* of the failed bank stays where it is. No rule lets anybody take money out of a service, not even the office holder. The service states the position at the time of the declaration and after each later item to the office holder.
4. *Notices* to the failed bank go to the office holder. Delivery to them counts as delivery to the bank.
5. *A service that learns of the declaration late* has done nothing wrong with what it settled before. It lists these items with both times.

## Questions without an answer

1. *Who is asked.* After a declaration every question that goes to the failed bank goes to the office holder once, with all open items of the asking bank in one list. While the bank is silent, questions follow their own rules.
2. *What ends.* An open Recall, inquiry or request ends when the office holder answers, or 60 business days after the question to them. It ends as “no answer” and never as a refusal or a proven failure. The day also counts as the end of the recovery in EXC-13.
3. *A name alert or suspicion that needs a fact from the failed bank.* The alert never ends because of time. If the office holder has not given the fact after ten business days, compliance decides on what is there. If the match is disproved, the payee gets the money once. If not, the money stays in suspense, and **Money that should go back** applies only when nothing else keeps it.
4. *The daily comparison.* FR cannot compare a deposit with a second book that does not exist. It records the account as *compared on one side* with its own list of entries. That is a known state with an owner. It is not a clean comparison, and it does not stop the close of the day for other accounts. BE and MA do the same with their account at a failed FR.
5. *A restore that needs records of the failed bank.* The office holder is asked for them. As long as they are missing, those facts count as not known, and step 12 of **Restored copy** in [[Bank-Installation]] applies.
6. *Records.* All records on open items are kept. A hold on evidence for the failed bank ends only under OPS-05, with the office holder as the one who asks.
7. *Customers of the failed bank* who ask FR or MA or BE get the name of the authority or the office holder, and nothing about their accounts there. The bank tells its own customers only about their own payments.

## If the bank comes back

1. *Sign of life.* The other bank confirms by the second path that it is the same bank, since when it was away, and whether its keys may have been in other hands. Only then does the silent state end. For a stolen key **Joining the other banks** in [[Bank-Installation]] applies.
2. *Both lists.* Before the first new payment both sides exchange a list of all items since the last common comparison. Each item that differs is a case with an owner. A bank that started from an old copy follows SYS-08 first.
3. *Decided stays decided.* A refused, cancelled or rejected order is not revived. A message that was sent or signed during the silence is judged by its product's times and not by its arrival now. A money movement that is too late is not carried out.
4. *Late news.* If the payee was credited although the payer already has the money back, SCT-18 and UNF-06 apply. The bank asks the payer and debits nothing alone. A Return that waited goes out in the next window if the bank was only silent. Both banks decide on one that is past its last day.
5. *New orders* are taken when two operators have recorded points 1 and 2. The products can start one by one.
6. *A declaration that the authority withdraws* ends the failed state at the time that the withdrawal names. The office holder's acts until then stand. A bank that starts again after a declaration that was right joins as a new bank under SYS-09.

## Questions for the owner

[[Owner-Choices]] holds them with a suggestion each, numbers 90 to 93. They concern a simulated authority, the stop of payments to a bank that is only silent, money that should go back to a failed bank, and who bears a failure of FR.

## What stays open

- **Queued orders at a service.** French law ends the effect of an order that was not irrevocable yet when the operator learned of the opening (S335 Article L330-1). Under CLR-01 and **Cancelling** in [[Clearing-Settlement]] an original can be cancelled until it settles, yet the service still settles it after a declaration. The approved rule does not say which law governs the two invented services. A change needs a new review and approval.
- **Money in a position.** Nobody can take it out, see **At the clearing services**. The rule that forbids it is approved.
- **Set-off.** The union directive keeps a right to set off if the law of the failed bank's claim allows it. France allows it after the opening for connected claims. The Belgian and Moroccan rules for this case were not read.
- **Whose money is a Return?** No text read says whether an amount in suspense for a named payer belongs to the failed bank or to the payer. FBK-04 therefore pays nobody without a decision.
- **A pause of payments.** An authority of the Union can suspend payments of a failing bank for one or two days. The lab treats such a bank as silent as long as its declaration says so. Whether payments to it must then wait or be refused was not settled.
- **Undoing payments made shortly before.** A Moroccan liquidator can ask a court to undo unusual payments of the last six months. Belgian and French law have rules of this kind too. The lab simulates no such claim.
- **The customers of the failed bank.** Their accounts, their orders that never left and a payout to them are not covered. The deposit guarantee is question 2.
