# Setting up the clearing service

Research draft · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

[[Clearing-Settlement]] says what the ordinary service does with a payment. It does not say who runs the service, how it starts, who may join and what happens if its store is lost. It also leaves open how a bank notices a payment that it never heard of, and how two banks can rehearse before they open. These rules propose an answer for the first release only: one ordinary service, BE and FR. Nothing here is approved. Nothing here changes a sentence of an approved rule, but the statement adds a message to what the approved [[Clearing-Settlement]] lets the service send. BOK-06 in [[Bank-Day]] already has the statement of midnight. Whoever approves this note approves the one after each pass. Public cases are in [[Service-Setup-Cases]].

**Words.** The *service* is the ordinary service. A *run* is one use of the lab from its start to the end of its follow-up. The *statement* is a list that the service sends to a bank about its own position.

| Rule | Condition | Proposed decision |
|---|---|---|
| SVC-01 | The service is about to start for the first time in a run | Stay closed until every item in **The start** is confirmed. Name each missing item. |
| SVC-02 | A bank wants to take part, or an item names one that does not | Go by one list, which the service keeps. Follow **Who takes part**. |
| SVC-03 | The service starts again, or its store is lost | Let one copy act. Never go on from an older copy. Follow **The store**. |
| SVC-04 | A finding on an isolated message is due | Two people of the service decide it in time, or a deputy does. Follow **The people**. |
| SVC-05 | Somebody wants to change the release of the service, or the run ends | Do not change it within a run. End it as **The end** says. |
| SVC-06 | A pass has ended, or a calendar day has ended | Send each bank its statement, also if nothing has changed. Follow **The statement**. |
| SVC-07 | A bank gets a statement, or one does not come | Compare each line at once and ask for what is missing. Follow **What a bank does with it**. |
| SVC-08 | Banks and service want to show that payments work before they open | Rehearse in a run of its own. Follow **The rehearsal**. |

## The people

1. The run names at least three people for the service. They work for no bank and hold no right at one. In a run by software alone each of them is a declared role with a login of its own.
2. Two of them do together what [[Clearing-Settlement]] and [[Bank-Keys]] leave to two people. Nobody confirms their own proposal.
3. When a message is isolated, they are alerted at once. If no finding is confirmed one hour before the last window of the item, the third person is called. If less than an hour is left when it is isolated, or it names no window, the third person is called at once.
4. If the last window comes without a finding, [[Clearing-Settlement]] decides what becomes of the item. The record says that the finding was late, and why. Nobody guesses a finding to meet the time.

## The start

The service opens only if all of these are recorded:

- its people, and the contact at each bank for the second path of [[Bank-Keys]]
- one release and one version of its settings, with the calendar of open days and the three windows
- the list of the banks that take part
- a store that is empty, with a new number for this run that every record carries
- for each bank the opening position, which that bank has confirmed with the same amount, currency and time. This confirms the declaration. The bank books the money only from the notice of BOK-03
- its key for each bank, and that of each bank, confirmed under KEY-02
- the link check of KEY-07 with each bank, and the rehearsal under SVC-08

Two people of the service confirm the opening. Before it the service gives no receipt for an item, and no pass runs. The first pass is that of the first window after the opening.

## Who takes part

1. The service keeps the list. An entry names the bank, the direction, the message version and the time from which it counts. Both banks and the service confirm the same time under SYS-09. As long as one of them names another time, the entry does not count.
2. The list is where the service finds what CFG-02 asks about a bank. A bank without an entry has no flag there, and **Which items are accepted** in [[Clearing-Settlement]] says what happens to an item with a missing flag. A genuine key does not make a bank a member.
3. MA has no entry. To stop new originals of a bank, two people switch its flag off and leave the entry. The service then rejects them at once. Money that goes back is still accepted as long as the link is on, as the same part says.

## The store

1. The service keeps the number of its last start and the number of its last record also in a second place outside its store. It writes them there before it tells anybody a result. At each start it compares both places. If the second place shows a higher number than the store, or one of them cannot be read, the store counts as lost. An older copy is thereby noticed although it looks healthy. If the store shows the higher number, the service stopped before it told anybody of these records. It enters the number in the second place and goes on.
2. Every start of the service gets the next number. Only the start with the highest number can run a pass, answer or send. An older one that wakes up is refused by every exit.
3. After a restart with the undamaged newest store the approved rules on a restart apply.
4. If that store is lost or damaged, the service stays closed. It does not start from an older copy, because that copy could show a payment as waiting that has already settled, and could settle it again. The positions would still add up, so nobody would notice.
5. Two people of the service then declare the loss with the last time that is proven. The banks are told by the second path. What a bank already has from the service, such as a settlement ID or a statement, still counts.
6. A payment without a proven result stays without one. The payer's bank follows SCT-21 and SCT-07 and does not send it again. The run takes no more payments, and every check that needs the lost records is inconclusive.

A later release can let the service recover. The first release only has to stop safely.

## Repeated questions

If a bank sends a question again with the same ID, the service answers with what it knows at that moment and not with its first answer. SCT-21 already counts on this. A question is no payment message, so the duplicate rule of [[Message-Contracts]], by which an identical message gets the earlier response, is not meant for it. The answer has its own ID and time.

## The end

1. Within a run the service keeps its release and its settings, apart from the list of banks, the funding, and the changes of flags and links that the run declared or that **Who takes part** allows. A new release needs a new run with a rehearsal of its own.
2. The service goes on until the end of the follow-up, as **Records** in [[Clearing-Settlement]] says. No order and no person ends it earlier, also if no payment has come for days.
3. At that end it sends the last statement. Two people confirm it. Items that still wait are named as open.
4. Then nothing moves any more. The store stays readable for the judge for the time that the run declares under OPS-05.

## The statement

1. The service makes one for each bank after each pass, also after an empty one and one that it ran late, and one at midnight in Brussels at the end of each calendar day, which it sends by 00:15. That of midnight shows the position for the cut of BOK-06 in [[Bank-Day]].
2. For each bank the statements are numbered from 1 without a gap. Each names the time up to which it reaches and starts where the one before ended.
3. It holds the first position, every change since then and the last position. A change shows its settlement ID or funding ID, its amount, whether it came or went, its time and, for a payment or Return, the references of the item and of the original, as BOK-06 asks. It holds no name and no account number.
4. The service stores it in one step with the pass or the end of the day, and sends it until the delivery is proven. A repeat has the same number and content.
5. It is an addition to the notices in [[Clearing-Settlement]] and replaces none of them. It is no answer under MSG-04 and moves no money.

## What a bank does with it

1. The software compares each statement when it arrives. The number must be the next one, the first position must equal the last one before, and the changes must add up. If not, the bank asks for the missing or faulty statement at once and alerts operations. For the statements during the day this is earlier than BOK-06 asks.
2. If no statement has come 30 minutes after a window or after midnight, the bank asks for it and alerts operations. The question follows the **Outgoing inquiry sequence** in [[Message-Contracts]]: the same ID every 30 minutes until its delivery is proven, and after that the assigned operator decides on any further one. The 30 minutes are a proposed value.
3. Each change must have a booking with the same settlement ID, and each booking at the service a change. A booking without a change is a conflict under REC-07.
4. *A payment that arrived and that the bank never heard of.* A statement can overtake its item, so the bank waits one minute. Then it asks the service to deliver the stored item with this settlement ID again and books the money once to suspense under this ID, as **Unmatched money** in [[Message-Contracts]] and BOK-07 say. When the item arrives, it debits suspense and credits the payee under SCT-05 after the check of CHK-10, or goes on with SCT-06, with the day of the settlement as value date. It never debits its settlement asset a second time for this ID. EXC-01 does not start yet, because the item is on its way and names the payee. A Return follows BOK-07. If its amount and references match a payment whose settlement this bank has booked, SCT-06 applies at once from the line. If not, it waits in suspense. [[Bank-Day-Cases]] show a Return that matches and a payment whose item never comes.
5. *The item had arrived but was not used,* for example because it was isolated or the bank stopped before it stored it. The money stands in suspense meanwhile, as in point 4. If the item is isolated, the bank does not ask for it again. It finishes that case with its two people under MSG-09. A bank confirms the receipt of a notice only when it is stored for good, so that a confirmed notice is never lost with the memory of a machine.
6. If the item is not there 30 minutes after the question, a person gets the case. If the service says that it cannot deliver the item, or the item has not come by the end of the next open day after the statement, EXC-01 begins, as BOK-07 says. The case counts as overdue at the end of the day of settlement. What the bank owes the payee is SCT-10 and SCT-14.
7. As long as such a change is open, the bank tells the other bank, which quotes the references, that the money has settled and is not yet credited. It does not know the payee yet. A customer who asks for a missing payment therefore hears that a payment has arrived that is not assigned yet and that the bank is checking it, without a name or an amount. It never answers that nothing arrived.
8. The bank that sent a payment or a Return uses the same steps if it had no advice of the settlement. It asks for the stored advice and books SCT-05 or SCT-06 when advice and statement agree. If they do not agree, REC-07 applies.

## The rehearsal

1. A rehearsal is a run of its own. BE, FR and the service are set up in it with made-up customers, and in that run the banks open and take payments. Inside a rehearsal one condition falls away wherever a rule names it, namely that a rehearsal has passed. This concerns SYS-03, SYS-09, KEY-07, NCK-04 and **The start**. Link checks, confirmations and every other condition stay. Otherwise each rehearsal would need another one first.
2. It has its own installations, stores, addresses, keys, numbers and money. No key of a rehearsal is ever confirmed for real use, so a message that strays is isolated under KEY-03.
3. Nothing from it is carried over. The store of a rehearsal is never cleaned and used for the real run, which starts empty.
4. It uses the same release, message version and settings as the real run. If one of them changes after the rehearsal, the parts that it touches are rehearsed again before the opening.
5. It shows the steps in the table of KEY-07, the steps of **The link** in [[Name-Check-Link]], a login of the other bank that is refused, and a statement that does not arrive. The line on a change of keys in that table can be left out only if every key lasts until after the end of the follow-up. The report then says so, and nobody renews a key in that run.
6. Every try is recorded. A failed step can be tried again after its cause is written down. The report shows all tries and never only the last one.
7. The run declares its clock. A clock that runs faster is allowed if all parties use the same one and every due time and window is still passed through. If one is jumped over, the step that needs it is inconclusive.

**A payment that is rejected.** The rehearsal and one run in [[First-Payment]] need one. The simplest cause that the approved rules offer is this: BE has checked the way and sent the order, and the service then finds the flag of FR for receiving ordinary transfers off when the item arrives. It rejects the item at once. The run declares the times at which the flag goes off and on again. No bank needs too little money for it. The reason code is CNOR. S176, pp. 8 and 9, uses it in a rejection when the bank of the payee does not or no longer take part at the clearing service. That a flag that is off counts as no longer taking part is a reading of this lab.

## Limits and choices

Apart from the reason code, no outside source was used for these rules. They are choices of this lab, above all the three people, no recovery of the store, no change of release within a run, the second place for the numbers, a statement after each pass, the minute, the 30 minutes and the hour. The statement answers one part of what task `interval-list` in the [work queue](../09-Research-Governance/Work-Queue.json) asks for. A bank with a restored copy can use it, but this note does not say when a list is complete for a time in which the service itself was closed, and it does not change what [[Bank-Installation]] says on **Restored copy**. The instant service, a member that joins during a run, a price and a dispute between the banks are not covered.
