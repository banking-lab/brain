# Supplement to the first release

Accepted by the owner on 31 December 2026, see [[Decision-Log]]. This note adds to the functional specification that the owner accepted on 31 December 2026: [[First-Release-Behaviour]], [[First-Release-Screens]] and [[First-Release-Parts]], with the texts in [[First-Release-Contracts]], [[First-Release-Notices]] and [[First-Release-Agreements]]. It approves no rule and lets nobody build. A rule comes before this note. If the two differ, this note is wrong.

**What the owner accepted.** The added rows of the screens, the added duties of the parts and the texts N26 to N29 in this note. In [[First-Release-Agreements]] the sentences W17 to W30, the changed words of W08 and W14 and the added lines of V01. The choices and the legal risks at the end of this note belong to it. Three questions stay out of this release.

**Why it is needed.** STK-01 in [[Stolen-Key-Stop]] was approved after that text was written, so no screen and no part carried it out. A second reading also found that nobody asks the service for a cancellation, and that four texts and some small actions were missing. The four runs do not change. None of them has a stolen key, a cancellation or one of the new texts.

**What STK-01 means in one sentence.** After one report about a key, also a false one, the bank concerned sends no payment for the rest of the run, unless both proofs show that the key was safe.

**How to read it.** Where a row here says something else than a row of the accepted notes, this note counts. Every other row stays.

## A reported key at the service

These rows add to V3 in [[First-Release-Screens]], the screen on which the three people of the service look at isolated messages. Whoever a report suspects gives no proof under **How the stop ends** in [[Stolen-Key-Stop]] and does not end the stop. The other steps are done by somebody else, if there is anybody. Otherwise the suspected person does them, and the record says so. If such a person of a bank calls an isolated item genuine, this counts as *cannot say*, and the item stays isolated.

**V3, second part. Reported key**

| Sees | Does | Then | Rules |
|---|---|---|---|
| A form: which key, who reports it, whom the report suspects, how and when | One person records it, without a proof. The software does so if the report comes to it | The key is stopped from the recorded time on. What arrives with it from then on is isolated and not rejected. While the key is stopped, another report joins the case and changes no time. After the end of a stop it begins a new stop with its own time and its own lists | STK-01 |
| Whether the owner of the key has been told, or for a key of the service the bank on that link, with the recorded contact | One person calls this contact at once, also if the report came from the owner | The call and its time are recorded. A number that the reporter gave is never used | STK-01 |
| *For a key of a bank:* the list of each item with this key since the start of the run and of each cancellation that it asked for. Items that wait stand first, in the order of their next window. For an item: its ID, amount, account number of the payee, time of receipt, and whether it waits, is isolated, has settled, was rejected or was cancelled | Two people read it to two operators of the bank over the second path with W21, within 30 minutes of the report and if possible before the next window | An item that is isolated later is added at once | STK-01 |
| For each line what the two operators of the bank say after a call back: genuine, forged or cannot say. For a key of the service: the same, or not received, and what its list lacks. For an item it is named by its time of receipt and its ID. Also a message that the list lacks, a request to cancel, and a question about a payment or a statement | One person of the service enters it while the call lasts, the second confirms it | The time of this confirmation counts as the receipt of the request. A request at the time of a window or earlier counts before that pass. The state after each word stands in the table below | STK-01, CLR-05 |
| *For a key of the service:* everything that it sent to this bank since the start of the run, and after each pass and each funding event what this bank must learn. Also each line that the bank says it did not receive, and each question of the bank | Two people read it to two operators of the bank: the first list with W21 within 30 minutes of the report, the results with W25 within 30 minutes of the pass or event, an answer with W28 | This call takes the place of the notice, and after a pass of the statement | STK-01 |
| The statement of midnight: its number and date, first and last position, and each line with its time and its references | Two people read it with W26 by 10:00 of the next open day, or at the end of the run if that comes first. If nobody has, they get an alert | Until then the cut of the bank is not proven | STK-01, SVC-06, OPS-03 |
| *The first proof:* why the key was in nobody else's hands, said by two people of its owner. *The second proof:* every message on the list was found genuine, by two operators of the bank, and for a key of the service by them together with two people of the service | Two people end the stop with a time, only with both proofs, and tell the other side with W24 | The owner can sign with the key again only after this word, and what arrives from this time on counts again. Without both proofs the key stays stopped until the end of the run | STK-01 |
| Reports, confirmations and requests that were written down while the service was closed or could not read its store | One person enters each with the time that was written down. A second one confirms each confirmation and request | The time that was written down counts. This comes before the service opens, uses a message that arrived after the report or runs a pass | STK-01, SVC-03 |

| What the key signed | The bank says *genuine* | The bank says *forged* | The bank cannot say |
|---|---|---|---|
| An original that waits | It stays and settles in its pass | It is cancelled, if the word comes in time | It stays and settles in its pass, because a report cancels nothing |
| An isolated item | The service finds *Valid*, or that it repeats an item that it has | The service finds *Not a new item*, or that it repeats an item that it has | It stays isolated |
| A Return that waits | It stays and settles in its pass if it has cover | Both sides record it as forged at once. It cannot be cancelled and settles if it has cover | As for *genuine* |
| An item that has settled | Nothing changes | Nothing is reversed. The bank opens a discrepancy | Nothing changes, and the stop cannot end |
| A cancellation | Nothing changes | The item stays cancelled | Nothing changes, and the stop cannot end |

A rejected or cancelled item needs nothing more. The stop can end only if every line is genuine, or for a key of the service *the same* on both sides. A line that the bank did not receive does not prevent this, if two people of the service confirm that they gave it.

The word of the bank about an isolated item is entered here. The finding itself is made in the first part of V3 by two people, as for every isolated message. The second part shows no more of an item than the rows above name, and what a bank needs to book and check a payment, such as the name of the payer.

A forged item can carry the ID of a genuine one. The one that arrives later is then isolated as a conflict and never settles, also if it is the genuine one. The payer of it gets the money back under the rules for a payment without a result or for one that ended without settlement.

## A reported key at a bank

These rows add to B6, for two operators who are assigned to the case. The report itself is entered in B5, and what it stops stands in [[Handed-Over-Cases]]. For a person whom a report suspects the same holds as at the service. A mark *genuine* of such a person is no proof. A request to cancel that this person takes part in counts.

**B6, second part. Reported key of the link with the service**

| Sees | Does | Then | Rules |
|---|---|---|---|
| Which key was reported, when, by whom, and whether the service has been told | An operator calls the recorded contact of the service at once, unless the word came from there | Until the service has ended the stop, the bank signs nothing with an own key that was reported, sends no payment over this link apart from an instruction that P9 below still delivers, and acts on no message with a reported key that it receives after the report | HND-01, STK-01 |
| A form for the lines of W21: kind, ID, amount, account number, time, state and settlement ID, and for a statement its number, date, first and last position | Both operators enter each line on their own while it is read, items that wait first | A line stands ready for the comparison as soon as both entries agree. If they differ, the operators ask for the line again | STK-01 |
| *For an own key:* each line beside the stored instruction with this ID, or that there is none. Also each instruction and cancellation that the bank stored and the list lacks | One operator marks each line as *genuine*, *forged* or *cannot say*, the other confirms it, and they say it with W22 | *Forged* and waiting: with W22 the bank asks at once for the cancellation, unless it is a Return. *Forged* and settled, also a Return: a discrepancy with an owner opens, no customer is debited, and the bank asks the other bank once for the money with W29. *A forged cancellation:* the item stays cancelled, and SCT-04 gives the payer the money back once with a notice | STK-01, HND-02, REC-07, SCT-04 |
| *For a key of the service:* each line beside what the bank received and booked, and each result, funding event and statement that the bank received and the list lacks | One operator marks each as *the same*, *never given by the service* or *not received here*, the other confirms it, and they say it with W22. If only the content differs, what the bank has is *never given*, and the line of the service is *not received here* | For *never given* the case follows point 5 of **A key of the service** in [[Stolen-Key-Stop]]. The software asks for a cancellation or opens the discrepancy. A correction of an entry needs two people in B8. For *not received here* the service reads the result with W25, and it is booked once | STK-01, BOK-02, REC-07 |
| A form for a result or funding event that the service gives by telephone: *settled*, *rejected*, *cancelled* or *money entered*, the time, the amount, the original references, for *settled* the settlement ID, for *rejected* the reason or the code. For money that arrives also the account number of the payee, the name and account number of the payer, and for a Return what it sends back and why | Both operators enter it on their own. If the two entries differ, nothing counts, and they call again | The software books it once under its own rule, with the value date of that rule. A notice that turns up later books nothing more | STK-01, HND-02 |
| A form for the statement of midnight: number, date, first and last position, and for each line the ID, amount, direction, time and references | Both enter it in the same way | The comparison of the cut is made with it | STK-01, BOK-06, BOK-07 |
| A due question about a payment or a statement that cannot go over the link | Two operators ask it with W27 and enter the answer in one of the forms above, or record *waiting*, *isolated* or *not known* with the time | The question counts as asked. The last three words book nothing | STK-01, SCT-21, SVC-07 |
| The request to the other bank for the money of a forged item, and its answer | Two operators say W29 once and record both | The answer is no. The amount stays an open item with an owner | STK-01, HND-02 |
| *At the bank that got the money:* the word of the other bank that an item which credited a customer was forged | An operator records it with its time, says W30 and gives it to compliance at once | Nothing is taken back because of this word | STK-01, HND-02 |

Two rows belong to other screens.

| Screen | Sees | Does | Then | Rules |
|---|---|---|---|---|
| B1, for administrators | That an own key was reported, and nothing about an item. A form for who said why it was safe, and when | Two of them say with W23 to the service why the key was in nobody else's hands | Only the service ends the stop | STK-01 |
| B7, for compliance | The word of the other bank about a forged item that credited a customer | Decides by the end of the next business day whether there is a suspicion | The money can be used until a suspicion is recorded. W30 and every other answer name no check | CHK-12, STK-01 |

A customer whose order waits because of a key reads “Not executed yet”, as for every other reason. No text names the key.

## Asking the service to cancel

HND-02 makes the bank ask. These rows belong to the first part of B6 in [[First-Release-Screens]].

| Sees | Does | Then | Rules |
|---|---|---|---|
| An own original without a proven result that has left the bank or may have, and one of these grounds: the payer denied the payment and is verified, the bank sent it twice, there is no order for it, or the bank gave the money back after a rejection or cancellation that the service never gave | The assigned operator records the ground with its evidence. The software records it by itself if it finds a second sending or an item without an order | The software sends one request at once. If the ground is a second sending, it names the ID of the second item. If both have the same ID, it asks for nothing. If a key of this link was reported, the bank's own or that of the service, it sends nothing, and two operators ask over the second path, with W14 or for a line of the list with W22 | HND-02, STK-01 |
| The request, whether its arrival is proven, and the answer | Reads | *Cancelled* or *rejected* is booked under SCT-04. If the payer already has the money, it ends the exposure and pays nothing twice. If the payer was never debited, nothing is credited. *Settled* is booked under SCT-05. If there is no order for it, or no debit of its own as after a second sending, a discrepancy opens instead. After every other answer the questions of SCT-21 go on | SCT-04, SCT-05, SCT-18, SCT-21, REC-07 |

If the item has settled, [[Handed-Over-Cases]] says whether and by when the bank asks the other bank for the money. A Return cannot be cancelled. The refund to a payer who denied the payment never waits for an answer.

## Small actions that the accepted texts need

| Screen | Sees | Does | Then | Rules |
|---|---|---|---|---|
| B6 | A payer who denied a payment, the payment, and whether the bank has checked who reports | The assigned operator records that the holder is verified and denies it | An order that was not sent ends. If the instruction is proven not to have left the bank, it is never delivered, and the money goes from the payable back to the account at once. This is the refund. Otherwise the software gives the money back at once, at the latest by the end of the next business day, once, with a value date no later than the debit and against an exposure. A report later than 13 months after the debit goes to REVIEW, unless the bank neither gave the payment information nor made it available, or another exception in [[Payment-Exception-Basics]] applies. This record is no button to give money back: the software acts because the rule asks for it | EXC-07, HND-02 |
| B7 | The same denied payment, before the refund is due | Compliance records reasonable grounds to suspect a fraud by the payer, only with the proof that it told them in writing to the FPS Economy at BE or to the Banque de France at FR | The refund waits. The operator sees only that it does not go ahead yet. If the grounds fall away, the money goes back at once | EXC-07 |
| B7 | An order with a sign of crime money at FR that is unusually complex or large or shows no economic reason or no lawful purpose | Asks for the question N26. Reads the answer and the papers and decides | The order waits as before. The operator who is assigned sees only the order and the four questions, and not the reason | CHK-05 |
| B5 | A question N26 that is due | An operator telephones the customer, reads N26 and enters the answer or adds the papers. The mailbox gets the text at the same time | The answer goes to compliance at once | CHK-05 |
| B9 | A closing whose declared time has passed | The last decision maker or the deputy enters the time of the closing and either a time of opening or that none is known, and sends N28. After the opening one of them sends N29 | Each new decision on an open day that changes a fact of N28 goes out as a new N28 | LAU-05 |
| B6, B8, B9 | A text that needs a sentence of a person: N04, N20, N23 and N27 | The person whom [[First-Release-Notices]] names writes it, for N27 the operator of the case. A second person reads it, looks for a word about a check, a report or somebody else, and lets it go or sends it back | It goes out only after the second person. The time limit of the notice does not wait | NTC-02, NTC-03, NTC-06 |
| B5 | A notice that was wrong or that never went out, and why | An operator asks for the correction N23, or for the missing notice with the line *late* | The wrong one stays in the mailbox | NTC-06 |
| B5 | A text that could not be made because a field has no value | An operator finds the value in the records or hands the case on | The change of state and the money do not wait for the text | NTC-05, OPS-03 |
| B4 | After a report about a login: the time of the report and the case number | The operator tells both to the reporter. Before the caller is verified, the words of P01 count, and nothing is said on whether the login exists | The holder gets the proof L07 on request, with the same time and number | CUS-06 |
| B5 | A customer who tells the bank a new address, e-mail address or telephone number | An operator records it as a report with its time | The case goes to a person. The software does not use the new data in this release, also not an e-mail address for which a notice asked. If the old address is reported as wrong, or a text reached somebody else there, nothing more goes to it before a person has decided. The texts stay in the mailbox, and for a customer without a login a person looks for another way. After a report about a login nobody uses data that were given since the time in question | NTC-06, HND-02 |

## What the parts must do in addition

| Part in [[First-Release-Parts]] | Must do | Must never | Rules |
|---|---|---|---|
| P9. Sending, P19. Keys | From the report on, and until the service has ended the stop, sign and deliver nothing with an own reported key. Send no order and no Return either while the key of the service on this link is stopped. An instruction that the bank had stored before the report is still delivered then, because its own key is good, if its last window has not passed and no other rule holds it back | Use a new key in this release | HND-01, STK-01 |
| P10. Messages | Keep apart each message with a reported key that arrives after the bank has heard of the report. Keep the result of an earlier one until the comparison shows that it was false | Book from a message that is kept apart, or reject it | HND-02, STK-01 |
| P11. Result of a payment sent, P12. Money that arrives | Book once from a result that two people of the service gave to two operators. Ask for a cancellation in the cases above, once for each item, and repeat the request with the same ID until its arrival is proven | Cancel a genuine item only because of the report. Take money from a customer because of a forged item | HND-02, STK-01, SCT-04, SCT-05 |
| P14. Statement, cut and day | Compare what was read out in place of a statement. Keep a cut *not proven* until then | Ask over the link for a statement that cannot be signed | STK-01, BOK-06 |
| P16. Cases and alerts | Open one case for each stop and join each report to it that comes while the key is stopped. Alert if the list has not come after 30 minutes. Keep each open amount with an owner | Close the case because the stop has ended while an amount is open. Let an open case keep a new report from beginning a new stop | HND-01, REC-07, OPS-03, STK-01 |
| P19. Keys, at the service | Stop a reported key for new messages at the recorded time. Sign nothing with an own reported key until the stop has ended | End a stop because time has passed | STK-01 |
| Q2. Receipt | Isolate each message with a stopped key by the time of its receipt | Reject or answer it over the link | STK-01, KEY-03 |
| Q3. Pass | Go on as before, also with items that were received before the report | Stop a genuine item because of the report | STK-01, CLR-07 |
| Q4. Notices, Q6. Statement | Store each notice and statement as usual. While the own key on a link is stopped, send none of them there and show them in V3 to be read out. This comes before “until the delivery is proven” | Send one with a stopped key | STK-01, SVC-06 |
| Q5. Answers | Carry out a request that was made over the second path like one that came as a message | Take the word of the reporter as a request | STK-01, CLR-05 |
| Q8. Isolated messages | Record the report, call the people and give the lists in time. First look whether an isolated item repeats one that the service has. Close a forged one as *Not a new item* | Settle an isolated item of which the bank cannot say whether it is genuine | STK-01, SVC-04 |

To the row **Any two sides, over the second path** of **Messages between the parties** come: the two lists, a request to cancel, results, funding events, the statement of midnight, a question and its answer, the request for the money of a forged item with its answer, and the end of a stop. None of them moves money. A result that two people of the service gave proves a change that has happened.

## The words over the second path

The sentences are W21 to W30 in [[First-Release-Agreements]]. W22 answers a line of a list. For every other request to cancel W14 is used. That note also marks what else was added after the owner had accepted it.

## Four texts for customers

They follow the reading rules at the top of [[First-Release-Notices]], with the head and the foot of each notice, and are version 1. {balance} is an amount with its sign, such as −€12.50.

**N26. A question about an order** (CHK-05). Only at FR, when compliance asks for it. It goes to the mailbox and by telephone.

> **We have a question about your order**
> *The payment*
> We need some more information before we can go on with this order. Please tell us:
> 1. Where does the money come from?
> 2. Who gets it, and does it go on to somebody else?
> 3. Why do you make this payment?
> 4. Who will have the benefit of it in the end?
> Please answer [there is time: by {time to answer}; there is less: as soon as you can] on {customer line}, by letter or at {address}, and give this case number: {case number}. You can also send or bring papers that show it.
> The order has not been executed yet. It can be sent only until {last time to send}. If your answer comes late, we may still be able to send the order. If we cannot send it in time, the order ends, and we tell you.
> We never ask for your secret.

{time to answer} is one hour before the last time to send. *There is less* if this time has passed or comes within an hour. If the customer asks why, the answer is: “The law asks us to put these questions for some payments. We need the answers to go on with your order.” Nobody says that a check is open or that something was or will be reported.

**N27. Below zero** (clause 5 of Contract FR).

> **Your account is below zero**
> Your account showed {balance} on {time}. The reason: {reason}.
> We charge nothing for this. You do not have to do anything now. One of our people will contact you to settle what is right.
> You cannot order a payment as long as the account is below zero.

It goes out on the day on which the account falls below zero. If the bank sees it only later, it goes out at once with the line *late*. The software of this release refuses each booking that would take an account below zero, so no run and no public case can show this text.

**N28. The bank is closed for a long time** (LAU-05). To all customers, after the time that the bank declared.

> **{bank} is closed at the moment**
> Since {time of the closing} we have taken no new orders.
> [a time is known: We expect to open again on {time}.]
> [no time is known: We do not know yet when we open again. We look at this again on every open day.]
> [the records can be used: Payments that we have sent go on. Money that arrives for you is credited. An order that we have accepted and not sent yet waits. If we cannot send it by 16:00 on the open day after its day of receipt, it ends, and we tell you.]
> [a loss is recorded: Our records are not complete since {last proven time}.]
> [a record cannot be read, and no loss is recorded: We cannot check our records just now.]
> [in both cases: We cannot show or change your account at the moment, and we cannot tell you now what happened to a payment. This does not change how much money you have with us. Please do not order a payment again at another bank before you know what happened to it.]
> You can report a lost or stolen login on {customer line} at any hour. The call is free. You can also report a payment there that you did not order, ask for the withdrawal of an order or ask for the end of a block.

If the records cannot be used, which is so in both cases, the people of the bank write it as a letter with these words. It has no notice number, and the letter says “without a number” in its place. It names no time of opening then.

**N29. The bank is open again.** Only after N28.

> **{bank} is open again**
> We opened again on {time of the opening}.
> [payments to {other bank} are open: You can order payments again. If an order has ended, you can give it again.]
> [they are not: You cannot order payments to {other bank} yet. Please try again later or ask us on {customer line}.]
> Look at your payments to see what happened to each of them, or ask us on {customer line}.

## What this release leaves out

| Question in [[Owner-Choices]] | In this release |
|---|---|
| A2, with **How a case ends** in [[Handed-Over-Cases]]. Who the last decision maker is, and who decides if neither this person nor the deputy acts | The run names both people for each bank. Nobody else decides. If neither acts, the case stays open with its alert, and the record says that the date was missed. No money moves on a guess. A refund or credit that a rule asks for is still made on time |
| 83. Who bears the loss after a stolen key | Not decided. The amount stays an open item at the bank that is short of it, as STK-01 says. No customer pays it |
| 115. Whether a payee who sends money back sees the account number of the payer | Not decided and not needed. No screen has a form to send money back. The notice of arriving money names the payer and shows no number. A payee who wants to send money back orders a new transfer and asks the payer for the number |

The three questions stay open in [[Owner-Choices]] for a later release.

## Two points of the contracts that the owner should know

For two questions the accepted contracts say something else than [[Owner-Choices]] suggests. The owner was told of the two months' notice, and [[First-Release-Contracts]] says that there is no monthly statement. Nobody told the owner that both depart from the suggestions. Nothing changes unless the owner asks for it.

| Question | Suggested there | What the contracts say | What the law says |
|---|---|---|---|
| 20. May a bank end an ordinary account without one of six listed reasons? | No | Clause 10: the bank can end it with two months' notice, and the contract asks for no reason | BE and FR allow this for an ordinary account (S371 Article VII.25, S335 Article L. 312-1-1). A basic account needs a listed ground (S371 Article VII.59, S335 Article L. 312-1) |
| 36. Does every customer get a statement each month, a free paper copy at BE and a yearly overview? | Yes | Clause 9: no monthly statement. The balance and all entries of five years are online. Notices come on paper on request | The payer can ask for this information once a month free of charge, and at BE the contract must say so (S077 Article 57(2), S371 Article VII.27, S335 Article L. 314-14). Both also ask for a yearly overview of charges, BE by the end of February (S371 Article VII.4/2) and FR in January (S335 Article L. 314-7). The contracts do not offer this. **A real bank would break the law here** |

The contracts hold for the invented customers of this release. In the rehearsal, the four runs and the two variants no customer has an account at the end of a month or on the last day for a yearly overview. Some later case runs last longer, and they show no statement either. The two questions stay open for the lab as a whole.

## Trace

| Where | Rule | Public cases |
|---|---|---|
| V3, B1, B6, B7, P9 to P12, P14, P16, P19, Q2 to Q6, Q8 | STK-01 | [[Stolen-Key-Cases]] |
| B6, P11 | HND-01, HND-02, for a cancellation and a denied payment, with EXC-07 | [[Handed-Over-Examples]] |
| B5, B7, N26 | CHK-05, for the question at FR | *A customer of FR orders an unusually large payment* in [[Payment-Check-Cases]] |
| B9, N28, N29 | LAU-05, for a long closing | [[Bank-Start-Cases]] |

With STK-01 the trace of [[First-Release-Behaviour]] covers all 131 rules that [[First-Release]] needs in full.

## What this note chooses

No approved rule fixes these points.

1. *One operator is enough to ask for a cancellation,* and the software asks by itself after a second sending or for an item without an order, because HND-02 wants it at once. The service still tests whether the item can be cancelled.
2. *Both operators enter what they hear on their own,* and only equal entries count.
3. *A word of the bank counts from the confirmation of the second person of the service,* who confirms it while the call lasts.
4. *A suspected person still does the other steps if nobody else is there.* Otherwise a false report could keep a forged item from being cancelled.
5. *The statement of midnight is read by 10:00* of the next open day.
6. *The customer has until one hour before the last time to send* to answer N26. Compliance decides 30 minutes before that time. An operator telephones and does not learn the reason.
7. *N28 names no reason for the closing,* and N29 follows it.
8. *While only the key of the service is stopped, a Return waits like a payment,* and its money stays in suspense. An instruction stored before the report is delivered.
9. *New contact data are only recorded* and not used by the software.
10. *The words of the four texts and of the calls,* also the fixed answer to the question why.

## Legal risks for a real bank

The lab has invented customers. A real bank could not copy these points as they are.

- *Statements.* Row 36 above: the contracts lack the monthly statement and the yearly overview of charges that the law gives the customer.
- *A document on charges.* At BE and FR a consumer must get a separate document on charges before the contract (Directive 2014/92/EU Article 4, S371 Article VII.4/1). The release has none. No exception for charges of zero was found. The French order of 5 September 2018 on this was not read in the original.
- *Contact data.* A notice to an old address may not count as provided (S077 Article 57), can reach a stranger, and personal data must be kept correct (S660 Article 5(1)(d)).
- *A long closing.* N28 names no reason and comes only after the declared time. After a major incident that touches the money of customers a bank must tell them of it and of what it does without undue delay (S613 Article 19(3)).
- *Account numbers and the name of a payer read out by telephone.* The law on personal data (S660) was not compared for this.
- *A stolen key.* After one report, also a false one, accepted orders can end unpaid, and the payer's bank may have to answer for that (S077 Articles 83(1) and 89). A payee waits until a settlement is confirmed by telephone. There is no new key, and no authority is told. A suspected person who is the only one left can have a genuine item cancelled or closed. While the key of the service is stopped, a Return waits too, can miss the time of SCT-12, and the payer gets the money back later. [[Stolen-Key-Stop]] names each risk.
- *A closed bank.* Orders are refused, and refunds or credits can come late. [[Bank-Start]] names the risk.
- *N26.* The questions follow S335 Article L. 561-10-2. The words name no report, because Article L. 561-18 forbids to reveal one. If the answer comes late, a valid order can end unpaid (S077 Articles 79(2), 83(1) and 89).
