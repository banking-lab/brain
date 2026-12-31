# When another bank fails

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note says what the living banks and the two clearing services do when one bank stops and nobody there answers any more. It covers BE, FR and MA as the bank that stopped, and FR also as the bank that carries payments between BE and MA. Sources and limits are in [[Failed-Bank-Evidence]]. Public cases are in [[Failed-Bank-Cases]].

**What it leaves to others.** A bank that closes and says so follows **While a bank is closed** in [[Bank-Installation]]. A bank that leaves by plan is question 75 in [[Owner-Choices]], and money paid to customers from a deposit guarantee is outside the first version, see [[Decision-Log]]. The rules of each product still say how a payment is booked. This note decides only what changes because the other bank is gone. The approved rules of the services in [[Clearing-Settlement]] stay as they are.

**Words.**

- A bank is *silent* when **Finding out** records it. That is a finding of one living bank or service about what it sees. It says nothing about the reason and proves no failure.
- A bank has *failed* when an authenticated *declaration* says so. In the lab this is a simulated message from the authority of the country of that bank, or from the court that decided. It names the bank, the time from which it takes effect and the *office holder*, the only person who can act for the bank from then on. That is a simplification, because real law can name several people or leave the bank's own directors in place under supervision. No silence turns a silent bank into a failed one, however long it lasts.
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

1. *Signs.* The bank sends a status question by the normal link and another by the second path that both confirmed under SYS-09. BE and MA have no payment link. They agree beforehand on one contact channel for the questions in this note. It carries no payment and no order. The bank repeats its questions every ten minutes. A payee check without an answer, a missing advice or one unanswered message is a reason to ask and nothing more. The payee check alone never closes a route (VOP-04).
2. *Silent.* If no authenticated answer has come by either path for 60 minutes, two operators record the bank as silent, with the time of the last authenticated message, the questions sent and who else was asked. They first ask the other living bank and, for BE and FR, the service. If one of these still hears the bank, the fault is in the own link. CFG-03 and CFG-04 then apply and the bank is not silent.
3. *A closed bank is not silent.* If the bank has sent an authenticated notice that it is closed until a stated time, the hour begins at that time. An upgrade that takes longer than announced therefore looks like silence, and that is right.
4. *Three states, three results.* Silent stops new risk and can be lifted. Failed also decides who may speak for the bank. Neither proves what happened to any single payment.
5. *A declaration* goes to both living banks and both services. Whoever learns of it tells the others, and each checks it for itself. It is checked through the published address or number of the authority, never through one that it contains. Two operators record it with the time of receipt and the time at which it takes effect. The check starts at once. Until it is done the message changes nothing: a bank that is already silent stays silent, and one that answers is treated as before. An administrator can suspend the route meanwhile, which takes no new orders and cancels nothing. If the declaration is false, there was none, and an incident is opened.
6. *Which time counts.* What a bank or a service had recorded before it learned of the silence or the declaration stands as recorded. From the moment of knowledge this note applies. If the declaration names an earlier time, items between the two times are listed for the office holder. Nobody reverses them alone.
7. *Nobody declares anything.* On every fifth business day two operators look at the bank again and ask the authority. After 20 business days the management decides what to tell customers. The state stays silent, and each item ends or waits as its own part of this note says.

The ten minutes, the 60 minutes and the 20 days are proposals.

## Not settled yet

1. *New orders.* From the recorded silence the bank takes no new order to a customer of the stopped bank, by any product. It says that the other bank cannot be reached and that no money has moved. Orders to other banks go on. Its setting for the route changes in a new version under SYS-02, and an administrator can suspend the route alone and at once.
2. *Accepted, not sent.* The bank does not send the order. If the silence ends and new orders are allowed again under **If the bank comes back** before the **Time limit** in [[Stopped-Payments]], it is sent. This is no lost route under CFG-04, so nothing is cancelled before that. If the time limit comes first, or the bank is declared failed, the bank ends the order once, lifts its hold once and tells the payer why. An ordinary order then ends as not executed under **When an order can no longer be sent** in [[Ordinary-Transfers]], also if it ends early because of a declaration, and the review of what the bank owes the payer opens at once. Only a refusal that SCT-13 allows needs none. An international order is refused under UNF-02. An opposition or a restriction keeps the money under its own rule.
3. *Sent, and still waiting at the ordinary service.* The bank asks the service at once to cancel its original. If the service confirms it before the settlement, the payer gets the money back under SCT-04, with a text that the bank had the payment cancelled before it settled, why, and that the amount is back. This is no refusal under INF-06, because the money had already left the account. If the service does not know the item yet, the request has changed nothing. The bank finds out whether the item can still arrive and asks again as soon as it has. If the payment settled first, **Settled, but nobody answers** applies. The bank does not send the order again by itself. Money going back cannot be cancelled there, so a Return that waits runs on.
4. *Instant.* The service asks the payee's bank before it settles. Without an answer in time it rejects the payment, and the payer's hold ends as always (INS-17). This needs no change.
5. *International, ordered at BE or MA.* If the payee's bank has stopped, FR rejects what is not booked, see **At FR as the bank between**. Its rejection ends the order and the hold. An order of FR's own customer to a stopped BE or MA follows points 1 and 2.
6. *Orders with a later date and repeated orders* are not deleted. Each is tested on its day. If the bank is still stopped, it is refused on that day with the notice, and the customer learns how to end the whole series.

Not sending a received order can be a breach of the duty to execute it if the payee's bank could still have received the money. The review above decides about that. The bank accepts this risk for a silent bank, because money that has settled there may be lost for the customer. The contract names the ground beforehand, as INF-01 asks for other grounds.

## Settled, but nobody answers

The payee's bank has the money, and nobody can say whether the payee has it.

1. *The debit stands.* Silence proves neither a credit nor a failure. The law on payments in euros makes the payer's bank answer only until the payee's bank has the money (S077 Article 89, as SCT-14 says). At MA the payer's bank answers for mistakes of the banks that it uses, and a failure alone is not proven to be one. REVIEW decides there as UNF-04 says.
2. *Tell the payer* on the next business day after the silence was recorded, if the bank is still silent, for each payment of the last ten business days whose credit is not proven, and at once on request. The text gives the day and time at which the other bank got the money, says that this bank does not answer, that the payee may or may not have the money, and that a second payment could pay twice.
3. *After a declaration* the bank tells the payer once who the office holder is and until when a claim can be made, as far as the declaration says so. It gives the payer a proof of the settlement. It asks the office holder once for each payment whether the payee was credited. It gives no advice on who has the better claim.
4. *An end.* The payer's case closes when the office holder proves a credit, sends the money back, or states that there is no record of a credit. In the last case the payer gets this statement for the claim. If no answer has come 60 business days after the question, two operators close the search with the reason “no answer from the failed bank”. The payer is told. This is no proof of anything, and a later answer opens the case again.
5. *The bank carries the amount.* If the payer already has the money back under INS-18, SCT-18, UNF-03 or EXC-07, the bank has the exposure. A refund that is due for a payment that the customer did not order is never delayed because the money is with a failed bank. Under a declaration the bank claims its exposure from the office holder in time. The decision under EXC-13 or step 6 of **Booked but not credited** in [[Unfinished-Payments]] falls at the latest ten business days after the claim. No later answer or silence of the office holder starts these days again. At MA the amount stays an exposure until G004 is decided. A loss that is booked does not end the claim.
6. *Money that comes later.* It is used once. If the payer was debited, it is credited to the payer. If the bank carried the amount, it lowers the exposure or the loss.

## Money that should go back

This covers a Return, a positive answer to a recall, unmatched money that EXC-02 or EXC-03 sends back, an international return, and money that a bank received from a stopped bank and may not credit.

1. *While the bank is silent* the rule of the product goes on for ordinary and instant payments. A Return that was sent before stays sent. One that is not sent yet goes out in time, because the other bank may only be closed off and the scheme sets the last day. The bank waits for the last window that is allowed. This differs from SCT-06, which uses the next one, and gives time for a declaration. A positive answer to an instant recall has no window and waits until the last day for that answer. An international return cannot go out, because FR rejects it. It stays in suspense, and the bank tries again when the silence ends.
2. *After the declaration* nothing is sent back by itself any more. The bank keeps each amount in suspense as an item with the names of the payer and the payee, the original and the reason. It tells the office holder about each and does what an authenticated written instruction of the office holder or a decision of a court says. It never pays the payer directly without one, also if the payer proves the payment, because somebody else may have a right to the money. The bank records that the last day of the scheme passed for this reason.
3. *A positive answer to a recall.* This is an exception to EXC-06, where the debit ends the choice. If the payee agreed, was debited and the money has not left when the declaration comes, the bank tells the payee that the other bank has failed and asks whether the agreement still stands. Without a new yes within ten business days the outgoing payable is cleared and the payee gets the money back once. If the payee already has it back because the agreement was denied, the payable clears that exposure instead. With a yes the amount moves once from the payable to suspense, and point 2 applies. If the payee agreed but was not debited yet, nothing is debited, and the same question comes first. If the payee has no right to the money because a court or a decision of an authority says so, only that decision counts.
4. *Unmatched money.* The question in [[Payment-Exception-Basics]] goes to the bank that sent it. After a declaration the office holder answers for that bank. The holding period does not end by a return but goes over into point 2.
5. *Nobody takes the money.* The item has an owner, is looked at once a month and never becomes income of the bank. An item that is a year old goes to the management.
6. *How money moves after a declaration.* The clearing services take no new item for or from the failed bank. Money that the office holder may receive, or pays to a living bank, moves outside the services. It leaves or enters the lab as OWN-03 books money to and from a public fund, once its receipt is proven. The item of the payment is named each time.
7. *Restrictions.* A freeze, an attachment or an opposition on the item comes first. A report of a suspicion is never mentioned to the office holder. **What stays secret** in [[Stopped-Payments]] applies to them as to anybody else outside. The same holds for a secret request in [[Authority-Questions]].

## At FR as the bank between

FR holds a deposit for BE and one for MA. The bank that stopped is the owner of one.

1. *From the silence* FR books nothing new against or in favour of this deposit. That includes money from the source under LIQ-05 in [[Settlement-Money]]. FR sends it back to the source unbooked, and neither bank counts it. An instruction of the stopped bank that has all its checks and was received before the silence was recorded, but is not booked, waits. One whose checks are not finished waits in the same way and is booked only if they pass by then. If the instruction or an earlier message shows when the agreed time ends, it waits until then, otherwise until the end of the day on which FR recorded the silence. If the owner has come back by then, FR goes on with it. If not, FR rejects it, and at a declaration at once.
2. *An instruction that arrives with the key of the stopped bank after the silence was recorded* is isolated and not booked. It may be a sign of life or a stolen key. **If the bank comes back** says how FR finds out. After a declaration a key of the failed bank proves nothing any more for a new message. What was accepted before keeps its result. For KEY-05 and KEY-06 the office holder then speaks for the owner of the key.
3. *An instruction of the living bank for a customer of the stopped bank* that is not booked is rejected at once with the true reason. The living bank then has its proof and ends the hold. It does not wait for the agreed time.
4. *What is booked stays booked.* FR never reverses an entry, also not one in the last minute. For money that was credited to the deposit of the stopped bank, **Settled, but nobody answers** applies at the payer's bank.
5. *The balance* belongs to the failed bank. From the declaration only the office holder can use it. FR checks the decision that appoints them, in a certified copy, and two operators and REVIEW confirm the right to act. A payout leaves the lab like money to a public fund (OWN-03).
6. *No set-off by FR alone.* If the failed bank owes FR something, FR does not take it from the deposit. It reports both amounts to the office holder and claims its own. Whether the law lets it net them needs counsel, because the countries differ.
7. *An attachment or a freeze* of this deposit is recorded with its time. FR pays neither the creditor nor the office holder until a decision names who comes first.

## When FR has stopped

There is no other route between BE and MA. That is a choice of the lab (CFG-03).

1. *New orders* between BE and MA, and to or from FR, are not taken. Payments between BE and MA that are not sent are refused under **Not settled yet**.
2. *Sent, and no proof of a booking.* UNF-03 ends the hold after day 4 of the agreed time. A stopped bank counts as open on every business day of its own calendar, so the days run on. The bank still sends the limit of day 4 by both paths, although nobody answers, and puts it first in the list for **If the bank comes back**. FR books no old instruction before both lists are exchanged. FR's later proof of a booking follows step 5 of **No proof of the booking** in [[Unfinished-Payments]].
3. *Booked for BE or MA before the stop, and proven.* The payee's bank had the money from that booking on, although it cannot use it now. It credits its payee as its own rules ask. The bank bears the failure of the bank that it chose for its account. Its claim on FR stays in the account *Account at FR* with the mark “claim on a failed bank”. This money covers no payment any more.
4. *Not proven at the payee's bank.* It credits nobody from an unproven booking. It asks the payer's bank by the contact channel whether it has the advice. A copy of an advice of FR that counts under point 5 proves the booking for both.
5. *A message with FR's key that arrives after the silence was recorded* is isolated, also if its signature is valid. It counts once FR has confirmed it by the second path or, after a declaration, once the office holder of FR has. An advice received before that time counts as KEY-03 says.
6. *Money that the payee's bank would have to send back through FR* stays with it under **Money that should go back**, with the other living bank in the place of the office holder. Both living banks confirm in writing whose customer it belongs to. Without a route it stays owed, and both look at it once a month. The customers on both sides are told. **What stays open** names this.
7. *The claim.* Each living bank claims its whole balance from the office holder of FR, with its own book and the last statement as proof. An unknown item is named as unknown and is not left out. **The daily comparison** says how the cuts go on. At BE a part that is found lost moves from *Account at FR* to an exposure and then to losses under OWN-05. At MA it stays in *Account at FR* with its mark until G004 is decided.
8. *Payments between BE and FR* at the clearing services do not need the deposit at FR. They follow the parts above.

## At the clearing services

1. *New items.* When a service has recorded a bank as failed, two of its operators turn off the link of this bank under CFG-02. New items from it and for it are then rejected. For a bank that is only silent the service changes nothing, because it cannot judge whom it hears less well than others. The banks decide themselves whether they send.
2. *Items that the service had accepted.* The approved rules go on. An item with cover settles, and that is final. The bank that receives the money credits its customer once. An original for the failed bank ends only if the sending bank has it cancelled in time.
3. *The position* of the failed bank stays where it is. No rule lets anybody take money out of a service, not even the office holder. The service states the position at the time of the declaration and after each later item to the office holder.
4. *Notices* to the failed bank go to the office holder. Delivery to them counts as delivery to the bank.
5. *A service that learns of the declaration late* has done nothing wrong with what it settled before. It lists these items with both times.

## Questions without an answer

1. *Who is asked.* After a declaration every question that goes to the failed bank goes to the office holder once, with all open items of the asking bank in one list. While the bank is silent, questions follow their own rules. The office holder acts for the failed bank. So what both sides ask and tell each other about an open item counts as a message between banks, and AUQ-01 does not apply. The bank gives only the data of that item. Any other question of the office holder or of an authority about a customer follows [[Authority-Questions]].
2. *What ends.* The search ends when the office holder answers, or 60 business days after the question to them. For a Recall or a customer request two operators then record why nothing more can come of it. An inquiry stays recorded as unanswered, and the bank asks nothing more by itself. None of them ends as a refusal or a proven failure. The list to the office holder names a Recall by its first ID and is never a second one.
3. *A name alert that needs a fact from the failed bank.* SUS-02, SUS-12 and their parts run on with their own days and people. The question to the office holder is one more source and delays none of it. **Money that should go back** applies only when no alert, freeze or stop keeps the money.
4. *The daily comparison.* *Compared on one side* is a mark on an account and no fourth result of DAY-02. If BE or MA has stopped, the cut of FR gets its result without the list of that bank, and the mark names what was not compared. If FR has stopped, the cuts of BE and MA are not proven at first. Once FR is declared failed, or at the latest with the decision after three business days in **If a close does not succeed** in [[Operating-Day]], the last decision maker can accept a balance for *Account at FR* with an independent check. It is the last statement of FR with the bookings since then that an advice proves. The advice must count under point 5 of **When FR has stopped**. This is an exception, because FR states no new balance. Nothing is booked to reach it, and a difference from the books stays a case. Later cuts compare with it, and the mark stays.
5. *A restore that needs records of the failed bank.* The office holder is asked for them. As long as they are missing, those facts count as not known, and step 12 of **Restored copy** in [[Bank-Installation]] applies.
6. *Records.* All records on open items are kept. A hold on evidence for the failed bank ends only under OPS-05, with the office holder as the one who asks.
7. *Customers of the failed bank* who ask FR or MA or BE get the name of the authority or the office holder, and nothing about their accounts there. The bank tells its own customers only about their own payments.

## If the bank comes back

1. *Sign of life.* The other bank confirms by the second path that it is the same bank, since when it was away, and whether its keys may have been in other hands. Only then does the silent state end. For a stolen key KEY-05 and KEY-06 in [[Bank-Keys]] apply, and KEY-08 after a restore.
2. *Both lists.* Before the first new payment both sides exchange a list of all items since the last common comparison. Each item that differs is a case with an owner. A bank that started from an old copy follows SYS-08 first.
3. *Decided stays decided.* A refused, cancelled or rejected order is not revived. A message that was sent or signed during the silence is judged by its product's times and not by its arrival now. A money movement that is too late is not carried out.
4. *Late news.* If the payee was credited although the payer already has the money back, SCT-18 and UNF-06 apply. The bank asks the payer and debits nothing alone. A Return or a positive answer that waited goes out at the next possible time if the bank was only silent. Both banks decide on one that is past its last day.
5. *New orders* are taken, and waiting ones sent, when two operators have recorded points 1 and 2 and each link check that KEY-07 asks for has passed. The products can start one by one.
6. *A withdrawal of a declaration* is checked like the declaration. It ends the failed state at the time that it names, and points 1 to 5 still apply. The office holder's acts until then stand. A bank that starts again after a declaration that was right joins as a new bank under SYS-09.

## Questions for the owner

[[Owner-Choices]] holds them with a suggestion each, numbers 96 to 99. They concern a simulated authority, the stop of payments to a bank that is only silent, money that should go back to a failed bank, and who bears a failure of FR.

## What stays open

- **Queued orders at a service.** French law ends the effect of an order that was not irrevocable yet when the operator learned of the opening (S335 Article L330-1). Under CLR-01 and **Cancelling** in [[Clearing-Settlement]] an original can be cancelled until it settles, yet the service still settles it after a declaration. The approved rule does not say which law governs the two invented services. A change needs a new review and approval.
- **Money in a position.** Nobody can take it out, see **At the clearing services**. The rule that forbids it is approved.
- **Set-off.** The union directive keeps a right to set off if the law of the failed bank's claim allows it. France allows it after the opening for connected claims. The Belgian and Moroccan rules for this case were not read.
- **Whose money is a Return?** No text read says whether an amount in suspense for a named payer belongs to the failed bank or to the payer. FBK-04 therefore pays nobody without a decision.
- **A pause of payments.** An authority in the Union can suspend payments of a failing bank until the end of the business day after the notice. The lab does not simulate the pause itself. [[Stopped-For-A-Time]] covers a living bank that an authority or a service stops for a time.
- **Undoing payments made shortly before.** A Moroccan liquidator can ask a court to undo unusual payments of the last six months. Belgian and French law have rules of this kind too. The lab simulates no such claim.
- **Money between BE and MA after FR has failed.** Both banks can agree whose it is, but the lab has no way to move it. The customer waits until the owner allows a payment outside the lab for this case or another route.
- **The customers of the failed bank.** Their accounts, their orders that never left and a payout to them are not covered. The deposit guarantee is outside the first version, see [[Decision-Log]].
