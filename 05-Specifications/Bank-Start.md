# Opening a bank and its link

Research draft · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These rules say what BE and FR need before they serve a customer, how they join the ordinary service, how everybody shows beforehand that payments work, and what a bank does while it is closed or when it starts again. They are short rules for an ordinary payment in euros between two banks, and stand in for the longer drafts SYS-03 and SYS-09 in [[Bank-Installation]]. LAU-03 and LAU-04 are the part of KEY-07 for this payment that [[Signing-Keys]] asks for before a payment can leave. LAU-05 is the part of **While a bank is closed** that this payment needs. Public cases are in [[Bank-Start-Cases]], sources in [[Bank-Start-Evidence]]. Everything is simulated. Where another rule of the first release names SYS-03, SYS-09, KEY-07 or **While a bank is closed**, the rules of this note count for this payment.

**What this set leaves to others.** These points are drafts in other notes and not part of an approval of this set:

- MA, instant payments, an account at FR for another bank, and a bank that joins while others already work, in [[Bank-Installation]]
- a change of the identity provider, another release, the access of the vendor and work with a restored copy, in [[Bank-Installation]]
- a new key before an old one ends, and a stolen key, in [[Bank-Keys]]
- a bank that stays silent or leaves, in [[Failed-Banks]]
- a report to an authority or to customers about a lost store or a long closing, in [[Data-Leaks]]
- how the service itself is set up, in [[Service-Setup]], and the link on which banks check names with each other, in [[Name-Check-Link]]. A bank that sends needs this link, see point 9 of **What must be there**.

If such a point occurs and its draft is not approved, the case goes to REVIEW, and every time limit goes on running.

**Words used here.**

- *Installation*, *administrator*, *reserve approver*, *last decision maker*, *auditor*, *two people* and *outside record* mean what [[Bank-Administrators]] says. *Link*, *second path*, *fingerprint* and *current key* mean what [[Signing-Keys]] says. The *service* is the ordinary service of [[Clearing-Settlement]].
- A bank is *open* from the instant that was confirmed and tested under LAU-01. At every other time it is *closed*.
- A *start* is every time that the software of a bank begins to run on its store. Each start gets the next number.
- A *link check* is a signed question without money and its signed answer, recorded as an envelope under MSG-01. It is no payment message and names no order.
- The *follow-up* is the time after the last order of a run in which open items still come to their end.

| Rule | Condition | Action and result |
|---|---|---|
| LAU-01 | A bank wants to serve its first customer | Stay closed until every item in **What must be there** is recorded and the opening is confirmed. **Who confirms** says by whom. Name each missing item. |
| LAU-02 | A bank wants to send or receive payments through the service | The three sides confirm the same facts first. Follow **Joining the service**. |
| LAU-03 | The banks and the service want to show that payments work | Rehearse in a run of its own before the opening. Follow **Rehearsal**. |
| LAU-04 | A link is new, or a key, an address or the release on one of its sides is new | Check the link in both directions before the first other message. Follow **Link check**. |
| LAU-05 | A bank is not open yet, or was open and is closed again | Take no new order and send none. Duties and time limits go on. Follow **While a bank is closed**. |
| LAU-06 | The software of a bank starts | Compare the store with the outside record before anything else. Never work with an older copy. Follow **Starting again**. |

## What must be there

The bank opens only if all of these are recorded:

1. *Administration.* SYS-01 is complete. Two administrators and two reserve approvers can act, and the last decision maker has checked their identifiers. Each step that the first administrator did alone has its approval. An auditor is named.
2. *Settings.* One version is in force under CFG-01. It holds the name of the bank, its country, EUR, its time zone, the calendar and the windows of the service, the flags for sending and receiving, the message version, the setting for a store failure, and the limit for one order or the statement that there is none. It also holds every other value without which an order would go to REVIEW.
3. *Signing in.* The link to the identity provider was tested with one right sign-in, one wrong one and one with a login of the other bank. Only the first gave access.
4. *People.* [[Bank-Day]] names the lists for the daily work. For each kind of case that the bank has declared there are one operator who works on it and another who confirms the finding. Somebody from compliance and a substitute are named. Each alert has a first and a next recipient, and one test alert has reached both.
5. *Accounts.* The accounts of [[Bank-Day]] exist. All are at zero, apart from the settlement account and simulated funding, which hold the opening position of the service under BOK-03, or zero as long as the bank has not joined. A low mark is confirmed under BOK-10.
6. *Customers.* The contract of INF-01 with its ten items is ready. The freeze lists that the bank uses are there in a version that is known, so that SUS-01 can begin with the first customer.
7. *Outside record.* It holds every event so far. Its last number and count agree with the store.
8. *Starting again.* The bank has shown with a store and an outside record of the rehearsal that it notices an older copy and stays closed with it (LAU-06).
9. *Payments.* The bank has joined under LAU-02, the link check of LAU-04 has passed, and so has the rehearsal of LAU-03 for each direction that the bank wants to use. To send, the bank has also shown in the rehearsal that it can ask the other bank for the check of a name, and the link check of that link has passed, because ENT-07 asks for a check before each order. Until then its flag for sending stays off. A failure after that is no loss under this list and closes nothing. VOP-04 says what the payer sees.

**Who confirms.** Two administrators confirm the opening. A reserve approver takes the place of one only if no second administrator can act (SYS-05). The same holds at a bank for every confirmation under LAU-01 to LAU-04. At the service its two people do it whom [[Signing-Keys]] names.

They confirm the opening for an instant that is not in the past. At that instant the software tests all nine points again. If one is missing, the bank stays closed, operations are alerted, and a new instant is confirmed once it is there. The same holds if the software does not run at that instant. Customers are admitted, and their first money is booked, only after the opening. This is narrower than BOK-03, which allows the money before it as well.

If only the name check of point 9 is missing, the bank has joined, opens and receives, and only its flag for sending stays off. The contract tells its customers that payments to the other bank are not offered yet.

If more of point 9 is missing but nothing else, a bank can open without payments. Its flags for sending and receiving are then off, and an order to the other bank gets ROUTE_UNAVAILABLE. Its settlement account and its low mark are then zero, so BOK-10 gives no alert. It confirms another low mark when it joins. The contract tells its customers that payments to the other bank are not offered yet. It joins later under LAU-02.

If something in this list is lost after the opening, the bank stays open, and only what needs the lost item stops. SYS-05 replaces an administrator, and the last decision maker names a new person for a list of point 4 when nobody on it can act. A missing item is an open case with an owner. Points 7 and 8 have rules of their own, the setting for a store failure and LAU-06.

## The order of the steps

Several of these steps wait for one another across the three sides. This order has no circle:

1. Each bank and the service set themselves up alone, up to point 7 above without the opening position. The rehearsal of LAU-03 and point 8 belong here too, in their own run with the same order of steps.
2. They make their keys known under KEY-02 and check each link under LAU-04. A side that is closed can do both.
3. The three sides confirm the facts of LAU-02 with one time for the start.
4. The service opens and tells each bank its opening position. The bank books it under BOK-03 while it is still closed.
5. Each bank opens and tells the others, as **Telling the others** says. Its flags count from its opening on, and never before the confirmed start.

A payment can leave only when BE, FR and the service are all open and the start has come. In a rehearsal the same order holds.

## Joining the service

1. *The facts.* The name and the ID of each bank and of the service, the address of each, the fingerprint of each key with its start and end, the contact for the second path, the message version, the calendar with its windows, which bank sends and which receives, the opening position of each bank with its amount and currency, and the time of the start as one instant in UTC.
2. *Comparing.* The people of **Who confirms** compare them over the second path. Each bank sees its own opening position and not that of the other. The service tells each bank that the other has confirmed, and which facts it has confirmed that concern both.
3. *When it counts.* Until all three sides have confirmed the same facts, the start does not count. A bank does not treat another one as reachable because it stands in its own list. The flags and the link in CFG-02 count for this payment only from the start on.
4. *A difference.* If one fact differs, or a side does not answer, nothing starts. All three sides are told. Nobody changes an own entry only to make it match before it is known which one is right.
5. *A later change.* If one of these facts changes, the three sides confirm it again for a later instant. The old fact counts until then. A new address or key also needs LAU-04. To stop is easier than to start. A bank can switch off its own flag for sending or receiving without the other two sides. This is a stop for a time and no way to withdraw ordinary payments. It follows SYS-02 for this and chooses an instant that is not in the past. It tells the service and the other bank beforehand, and the flag is off there from this instant, or from the word if that comes later. This adds to **Which items are accepted** in [[Clearing-Settlement]]. An item that a bank sent before it switched off its flag for sending is then rejected if it arrives later. A bank that suspends only ordinary transfers under SYS-02 follows **Telling the others** as for a closing. Only its flag for receiving then counts as off there, and the end of the suspension needs its word and the confirmation of this word by the service, not a new confirmation by all three sides. To switch a flag on again needs the confirmation of all three sides.

## Rehearsal

1. *A run of its own.* BE, FR and the service are set up in it with invented customers, and the banks open in it and take payments. It has its own installations, stores, addresses, keys, numbers and money. No key of a rehearsal is ever made known for the real run, so a message that strays is isolated under KEY-03. Nothing is carried over, and the real run starts with empty stores.
2. *Two conditions fall away.* Inside a rehearsal a bank opens without point 8 and without the passed rehearsal of point 9, because both are only shown there. The same holds for every other rule that asks for a passed rehearsal. Joining, the link check and all other conditions stay.
3. *The same parts.* It uses the release, the message version and the settings of the real run. If one of them changes later, the steps that the change can touch are rehearsed again before it is used.
4. *What must be shown.* The table lists the steps. Each side records what it sees from its own side. A step that only one side can show is not passed.
5. *Each try counts.* Every try is recorded with its cause if it failed. The report names all tries. When every step has passed, the people of **Who confirms** on each side do so for which direction, release and message version.
6. *The clock.* All sides use the same declared clock. It can run faster, but passes through every window and every due time.

| Step | What must be shown |
|---|---|
| A payment settles | One debit at the payer's bank, one settlement at the service, one credit at the payee's bank |
| The service rejects a payment, because the flag of the payee's bank for receiving goes off after the sending and before the item arrives | The payer has the money back once. The other bank has booked nothing |
| The payee's bank sends money back | One credit to the payer, linked to the original |
| The same item reaches the service twice | One settlement. The second one gets the recorded state |
| The result is held back | The questions of SCT-21 at their times, the answer, and no second payment |
| A message with a key that nobody made known, and one with the key of the payee's bank in the name of the payer's bank | Both are isolated. No money moves, and the sender is asked over the second path |
| A statement does not come | The question and the alert of BOK-06 |
| Names are checked over the link between the banks, before a bank may send | One answer in time, and one that comes after five seconds and does not count |
| A login of the other bank is used | No access, and a record of the attempt |
| A bank starts with an older copy | LAU-06 keeps it closed. This step comes last, because the bank does not open again in this run |

A direction that was not rehearsed stays off. The rehearsal says nothing about instant payments, another service or another message version.

## Link check

1. Each side sends one question over the real link, signed with its newest confirmed key. The other side checks it as KEY-03 says and answers with a signed message that names the question. The answer must come within ten minutes of the sending.
2. Each side also sends one question that is signed with a key made for this purpose and never made known. The other side must isolate it and say so over the second path within the same ten minutes. It never answers it over the link.
3. The check has passed when both sides have both results. On each side two people decide beforehand on the check and its time, and record the result with the keys, the addresses, the releases and the time.
4. If one result is missing or wrong, the check has failed, and nothing else is sent over this link. Both sides look for the cause, record it and check again. If an earlier key or address still works, it goes on until its end.
5. *The end of a key.* In this release no key is renewed. A key therefore runs until after the end of the follow-up, and a bank whose key would end earlier does not open for payments. If a side has no current key all the same, KEY-03 says what waits.

A check moves no money and creates no order, so a closed bank can do it.

## While a bank is closed

A bank is closed before its opening, when an administrator has suspended the whole bank under SYS-02, and when LAU-06 keeps it closed. If a suspension has ended but a point of the list is missing, the bank is closed as before its opening.

1. *What stops.* A new order gets ROUTE_UNAVAILABLE and no hold. An accepted order that is not sent waits under SCT-03 and ends at its last window. No customer is admitted. In a suspended bank administrators can take only the steps that SYS-02 names for it. Before the opening they go on with the set-up.
2. *What goes on.* The bank receives messages, applications, withdrawals, reports, denials and complaints, by another way if the software cannot take them. It makes every block and freeze at once. An instruction whose sending under SCT-03 was recorded before the closing, and that is proven not to have left, is still delivered as **After a crash** in [[Ordinary-Transfers]] says. The bank asks for a missing result under SCT-21. It books what the service has settled, credits the payee, sends back money that is due, gives refunds and lifts holds on the day that their rule names. It sends notices, answers questions, keeps to the steps on keys and goes on with alerts, cuts and cases.
3. *No time limit stops* because a bank is closed.
4. *After an older copy, and while one of the records cannot be read,* point 2 holds only for what does not need the records that are lost or cannot be read. **Starting again** says the rest. A block, a report of a stolen login and a denial are then kept in a list beside the independent outage record of OPS-01, with their time, and are entered once the bank works again, before it delivers any stored instruction or sends an order. The login is blocked at the identity provider.
5. *How long.* Every closing after the opening is an open case with an owner and an alert at once. The bank declares beforehand how long it can last without a decision. After that time the last decision maker decides what happens next, tells the customers and looks at it again at least on every open day.
6. *Opening again.* A bank that was suspended opens when the suspension has ended under SYS-02 and points 1 to 4, 6 and 7, the low mark of point 5 and the link check still hold. If the release or an address has changed, LAU-04 comes first. If something is missing, the bank stays closed but is no longer suspended. Its administrators repair the gap, and a new instant is confirmed as for the first opening. At that instant the software tests only what this step names, because the accounts are no longer at zero.

**Telling the others.** A bank tells the service and the other bank when it has opened, when it closes and when it is open again, each time at once, by the link or over the second path. The word says only this and the time, not the reason. Until the first word, the flags of this bank for sending and receiving count as off at the service and at the other bank, although the version in force says that they are on. From the word that it is closed, only its flag for receiving counts as off. CFG-02 then refuses new orders and new items to this bank. The closed bank stops its own new payments itself, so an item that it sends was recorded before the closing, and the service accepts it as usual. Items that were already accepted go on, and money going back is not touched. This adds to **Which items are accepted** in [[Clearing-Settlement]]. A word over the second path counts only if it comes from the recorded contact. A report under [[Data-Leaks]] stays possible. If a word does not come through, an operator of the bank asks for a confirmation over the second path. The bank sends no new payment before the service has confirmed this word.

## Starting again

1. *At every start* the software compares three things in the store and in the outside record: the ID of the installation, the number and content of the last event, with one check value over all events before it, and the number of the last start. Until this is done, nothing is booked, sent, answered or shown, apart from the answer of step 5 and what **While a bank is closed** allows without the records.
2. *Both are the same.* The start gets a number above both numbers of the last start. It is entered in the outside record first and then in the store. The outside record takes each number only once, so two starts at the same moment never share one. If only these two numbers differ, because the software stopped between the two entries, that is no finding. The bank goes on. If it was open, it is open again. The approved rules on a restart apply.
3. *The store holds more events, and all that the outside record holds are in it.* The outside record lacks the last events. The bank enters them in the outside record first and then goes on as in step 2.
4. *Anything else.* The store lacks an event that the outside record holds, an event differs, or the ID is another one, or it is certain that the store or the outside record is lost. The store then counts as an older copy or as damaged, although it may look healthy. The bank stays closed.
5. *One of them cannot be read at the moment.* The bank stays closed and says that it cannot check its records just now. It tries again, and begins with step 1 as soon as both can be read. This is no finding under step 4. The closing is an open case as **While a bank is closed** says, and the others hear of it as of any other closing.
6. *One copy acts.* Every exit for money and messages, and the outside record too, refuses a start whose number is not the highest. An older one that wakes up therefore does nothing.
7. *After step 4* two people record the finding with the last time up to which the store is proven, and the last decision maker is told at once. The service and the other bank hear over the second path that the bank is closed, and **Telling the others** says what follows. If the undamaged newest store is found, the bank starts with it from step 1. Otherwise the bank does not open again in this run. It sends no payment, no Return and no question from the older copy, and it books nothing in it.
8. *What it says then.* The software sends no answer over a link. To any question the people of the bank answer, over the second path or in person, that its records are not complete since the last proven time. It never answers that a payment does not exist or was not received.
9. *What is still owed.* Money of customers and amounts that are due stay owed. What the bank cannot do in time is recorded as missed, with its date. Other banks and the service go on under their own rules. Each check of the run that needs the lost records is inconclusive, and a missed time limit is still a missed one.

## Sources and choices

The Union asks a bank to test and approve every system before its first use and after maintenance (S614 Article 16(2)). Test systems stay apart from those in real use, and a test in real use needs a reason, an approval and an end (S614 Article 8(2)). Backup and recovery are tested at intervals (S613 Article 12(2)). The central banks of the euro area ask a new participant of their payment system to pass their tests first (S753), and one part of it does this with a series of cases in a separate environment (S633, S634). A real bank also needs a licence before it starts (S754). The nine points do not replace it. No text that was read asks a bank to rehearse with the other banks, or gives a full list for opening. These points are choices of this lab:

- a bank opens only with a complete list, and two people decide it
- the same facts are confirmed by three sides, with one instant for the start
- a rehearsal in a run of its own, with a list of steps that all sides must show, and whose result each side confirms for itself. S613 Article 24(4) asks for independent testers
- one silent side holds up the start of payments for all
- a link check with a wrong key as well as a right one, and ten minutes for the answer
- no renewal of a key in this release
- a bank with an older copy stays closed and is not brought back. This has a legal risk for a real bank, because S613 Article 12 asks it to recover its data and to test this. The release only shows that the bank notices the older copy. [[Bank-Installation]] has the draft for a recovery
- a suspended bank refuses every new order, and one that waits can end unpaid. This has a legal risk, because S077 Article 79(2) forbids to refuse a valid order unless other law forbids the payment, and Articles 83(1) and 89 make the payer's bank answer for one that is late
- a bank can switch off its own flag for sending or receiving alone, or suspend only ordinary transfers, and no longest time is set for this. This has a legal risk. S077 Article 79(2) forbids to refuse a valid order unless other law forbids the payment, and S356 Article 3(1) wants a bank that can be reached for transfers at home to be reachable from the whole Union. [[Withdrawn-Products]] has the draft on why ordinary payments cannot be withdrawn
- while one bank is closed, the other refuses new orders to it, although some could still arrive in time. This has the same legal risk under S077 Article 79(2), unless the contract says that such payments are not offered during that time
- a bank with an older copy cannot refund, credit or trace in time. This has a legal risk, because S077 Articles 73(1), 87(2) and 89 set these duties. For a lost store Article 93 excuses only what was unforeseeable and could not be avoided despite all efforts
- customers are admitted only after the opening.

The bank declares how long a closing can last without a decision. No value is proposed for it here. A test that needs one is inconclusive until the bank declares it. What the Moroccan supervisor asks was not looked at, because MA takes no part.
