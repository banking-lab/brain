# Setting up the clearing service

Research draft · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

[[Clearing-Settlement]] says what the ordinary service does with a payment. It does not say who runs the service, how it starts, who may take part and what happens if its store is lost. It also leaves open how a bank notices during the day that a payment settled of which it never heard. These rules answer this for the first release only: one ordinary service, BE and FR. They add one message to those that the service sends, a statement after each pass. BOK-06 in [[Bank-Day]] already has the one of midnight. [[Bank-Start]] says how a bank opens, joins the service and rehearses. Public cases are in [[Service-Setup-Cases]].

**What this set leaves to others.** These points are drafts in other notes and not part of an approval of this set:

- the instant service and payments with MA, in [[Instant-Transfers]] and [[Corridor-Basics]]
- a stolen or renewed key, in [[Bank-Keys]]. Until then [[Handed-Over-Cases]] says what a bank does after a report
- a service that recovers from a lost store, a price for its work and a dispute between the banks. No note has a draft for these.

If such a point occurs and its draft is not approved, the case goes to REVIEW, and every time limit goes on running.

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
| SVC-08 | The banks rehearse under LAU-03, or a run needs a payment that is rejected | Take part like in a real run, and cause the rejection as declared. Follow **The service in a rehearsal**. |

## The people

1. The run names at least three people for the service. They work for no bank and hold no right at one. In a run by software alone each of them is a declared role with a login of its own.
2. Two of them do together what [[Clearing-Settlement]], [[Signing-Keys]] and [[Bank-Start]] leave to two people of the service. The third is the substitute for either. Nobody confirms their own proposal.
3. When a message is isolated, they are alerted at once. If no finding is confirmed one hour before the last window of the item, the third person is called. If less than an hour is left when it is isolated, or it names no window, the third person is called at once.
4. If the last window comes without a finding, [[Clearing-Settlement]] decides what becomes of the item. The record says that the finding was late, and why. Nobody guesses a finding to meet the time.

## The start

The service opens only if all of these are recorded:

- its people, and the contact at each bank for the second path of [[Signing-Keys]]
- one release and one version of its settings, with the calendar of open days and the three windows
- the list of the banks that take part, with the facts that all three sides have confirmed under LAU-02
- a store that is empty, with a new number for this run that every record carries
- for each bank the opening position, which that bank has confirmed with the same amount, currency and time. This confirms the declaration. The bank books the money only from the notice of BOK-03
- its key for each bank, and that of each bank, confirmed under KEY-02
- the link check of LAU-04 with each bank, and the rehearsal of LAU-03

Two people of the service confirm the opening. It comes before that of the banks, as **The order of the steps** in [[Bank-Start]] says, because a bank opens only with its opening position booked. The service therefore sends the notices of the opening positions in the step in which it opens. Before the opening it gives no receipt for an item, and no pass runs. The first pass is that of the first window after it. Until a bank has said that it is open, LAU-05 says that both of its flags count as off.

## Who takes part

1. The service keeps the list. An entry names the bank, the direction, the message version and the time from which it counts. Both banks and the service confirm the same time under LAU-02. As long as one of them names another time, the entry does not count.
2. The list is where the service finds what CFG-02 asks about a bank. A bank without an entry has no flag there, and **Which items are accepted** in [[Clearing-Settlement]] says what happens to an item with a missing flag. A genuine key does not make a bank a member.
3. MA has no entry. When a bank tells the service that it closes, opens or switches one of its own flags off, LAU-05 and LAU-02 say what counts from then on. The software of the service enters it at once, or one of its people does. If the service has a reason of security of its own, two of its people can switch a flag of a bank off without such a word. They record the reason, leave the entry and tell both banks at once over the second path. From this word both banks count the flag as off too, and only a confirmation by all three sides switches it on again. This comes before step 5 of **Joining the service** in [[Bank-Start]]. The service then rejects new originals of that direction at once. Money that goes back is still accepted as long as the link is on, as the same part says.

## The store

1. The service keeps the number of its last start and the number of its last record also in a second place outside its store. It writes them there before it tells anybody a result. At each start it compares the two numbers of the last record. If both are equal, it goes on. If the store shows the higher one, the service stopped before it told anybody of these records. It enters the number in the second place and goes on. If the second place shows the higher one, the store is an older copy or damaged, although it may look healthy, and counts as lost.
2. Every start takes a number above both numbers of the last start. It is entered in the second place first and then in the store. The second place takes each number only once, so two starts at the same moment never share one. If only the numbers of the start differ, that is no loss. The store, the second place and every exit refuse a start that is not the newest, so only the newest one can run a pass, answer or send.
3. If the store or the second place cannot be read at the moment, the service stays closed, alerts its people and tries again. It is a loss only when two of them record that it cannot be read any more. The loss of either place counts as a loss of the store. If the undamaged newest store is found before they record this, the service starts with it. The approved rules on a restart then apply.
4. If the store is lost or damaged, the service stays closed. It does not start from an older copy, because that copy could show a payment as waiting that has already settled, and could settle it again. The positions would still add up, so nobody would notice.
5. Two people of the service then declare the loss with the last time that is proven. The banks are told by the second path. From this word on both banks count the link to the service as off under CFG-02, and a new order gets ROUTE_UNAVAILABLE. What a bank already has from the service, such as a settlement ID or a statement, still counts.
6. A payment without a proven result stays without one. The payer's bank follows SCT-21 and SCT-07 and does not send it again. The service opens no more in this run, and every check that needs the lost records is inconclusive.

A later release can let the service recover. The first release only has to stop safely.

## Repeated questions

If a bank sends a question again with the same ID, the service answers with what it knows at that moment and not with its first answer. SCT-21 already counts on this. A question is no payment message, so the duplicate rule of [[Message-Contracts]], by which an identical message gets the earlier response, is not meant for it. The answer has its own ID and time.

## The end

1. Within a run the service keeps its release and its settings, apart from the list of banks, the funding, a fact that all three sides changed under LAU-02, and the changes of flags and links that the run declared or that **Who takes part** allows. A new release needs a new run with a rehearsal of its own.
2. The service goes on until the end of the follow-up, as **Records** in [[Clearing-Settlement]] says. No order and no person ends it earlier, also if no payment has come for days.
3. At that end it sends the last statement. Two people confirm it. Items that still wait are named as open.
4. Then no money moves any more. Only the delivery of the last statement may still be finished. The store stays readable for the judge for the time that the run declares under OPS-05.

## The statement

1. The service makes one for each bank after each pass, also after an empty one and one that it ran late, and one at midnight in Brussels at the end of each calendar day, which it sends by 00:15. That of midnight shows the position for the cut of BOK-06 in [[Bank-Day]].
2. For each bank the statements are numbered from 1 without a gap. Each names the time up to which it reaches and starts where the one before ended. The first one starts at zero, before the opening position is added, and shows this position as a change with its funding ID.
3. It holds the first position, every change since then and the last position. A change shows its settlement ID or funding ID, its amount, whether it came or went, its time and, for a payment or Return, the references of the item and of the original, as BOK-06 asks. It holds no name and no account number.
4. The service stores it in one step with the recorded end of the pass or of the day, and sends it until the delivery is proven. A repeat has the same number and content.
5. It is an addition to the notices in [[Clearing-Settlement]] and replaces none of them. It is no answer under MSG-04 and moves no money.
6. If a window was missed and its pass was never run, there is no statement for it. The service says so when a bank asks, and the next statement covers the time. This ends the question.

## What a bank does with it

1. The software compares each statement when it arrives. The number must be the next one, the first position must equal the last one before, and the changes must add up. If not, the bank asks for the missing or faulty statement at once and alerts operations. For the statements during the day this is earlier than BOK-06 asks.
2. If no statement has come 30 minutes after a window or after midnight, the bank asks for it and alerts operations. The question follows the **Outgoing inquiry sequence** in [[Message-Contracts]]: the same ID every 30 minutes until its delivery is proven, and after that the assigned operator decides on any further one. The 30 minutes are a proposed value.
3. Each change must have a booking with the same settlement ID or funding ID, and each booking at the service a change. A booking without a change is a conflict under REC-07.
4. *A statement and a report about a key.* If the statement arrived after a report that the key which signed it may be stolen, HND-02 comes first, and nothing is booked from it.
5. *A payment that arrived and that the bank never heard of.* A statement can overtake its item, so the bank waits one minute. Then it asks the service to deliver the stored item with this settlement ID again and books the money once to suspense under this ID, as **Unmatched money** in [[Message-Contracts]] and BOK-07 say. When the item arrives, it debits suspense and credits the payee under SCT-05 after the check of CHK-10, or goes on with SCT-06, with the day of the settlement as value date. It never debits its settlement asset a second time for this ID. EXC-01 does not start yet, because the item is on its way and names the payee. A Return follows BOK-07. If its amount and references match a payment whose settlement this bank has booked, SCT-06 applies at once from the line. If not, it waits in suspense. [[Bank-Day-Cases]] show a Return that matches and a payment whose item never comes.
6. *The item had arrived but was not used,* for example because it was isolated or the bank stopped before it stored it. The money stands in suspense meanwhile, as in point 5. If the item is isolated, the bank does not ask for it again. It finishes that case with its two people under MSG-09. A bank confirms the receipt of a notice only when it is stored for good, so that a confirmed notice is never lost with the memory of a machine.
7. If the item is not there 30 minutes after the question, a person gets the case. If the service says that it cannot deliver the item, or the item has not come by the end of the next open day after the statement, EXC-01 begins, as BOK-07 says. The case counts as overdue at the end of the day of settlement. What the bank owes the payee is SCT-10 and SCT-14.
8. As long as such a change is open, the bank tells the other bank, which quotes the references, that the money has settled and is not yet credited. It does not know the payee yet. A customer who asks for a missing payment therefore hears that the bank is looking for it and will answer, and nothing about a payment that may belong to somebody else. The bank does not say that nothing has arrived, as long as such a change is open.
9. If the bank that sent a payment or a Return had no advice of the settlement, the line alone books nothing. It asks for the stored advice as BOK-07 says, so the assigned operator does it if an earlier question is proven to have arrived. The bank books SCT-05 or SCT-06 when advice and statement agree. If they do not agree, REC-07 applies.

## The service in a rehearsal

LAU-03 in [[Bank-Start]] owns the rehearsal, its steps and what falls away in it. For the service this means:

1. It is set up in that run like in a real one, with a store, a number, keys and people of its own. Of **The start** only the passed rehearsal is missing, because it is shown there.
2. It holds a result back, enters the same received item a second time or leaves out a statement only at the times that the run declares. It records that it did so on purpose.
3. It uses the release and the settings of the real run. If one of them changes afterwards, LAU-03 says what is rehearsed again before the service opens.
4. The store of a rehearsal is never cleaned and used for the real run.
5. If the clock of a run, also of a rehearsal, jumps over the time of a step, this step is inconclusive.

**A payment that is rejected.** The rehearsal and one run need one. The cause is this. BE has checked the way and sent the order. FR has told the service and BE beforehand that it switches off its own flag for receiving ordinary transfers, as LAU-02 asks, and the flag goes off after the sending. When the item arrives, the service finds the flag off and rejects the item at once. The run declares the time of the sending, the time from which the flag is off and the time at which the item arrives. To switch the flag on again, all three sides confirm it. No bank needs too little money for it. No reason code of the profile is true here, because FR still takes part. The service therefore tells BE outside the profile that the item was rejected because FR does not receive at present, as **What the banks are told** in [[Clearing-Settlement]] asks. The service sends this notice over the link with its signature and repeats it until the delivery is proven. It names the original references, the amount, the time, that nothing has settled, and the reason in words. BE records it under MSG-04 and does not isolate it because it is outside the profile. SCT-04 then applies at once.

## Limits and choices

No outside source was used for these rules, apart from S077 and S356 for the risks below and S176 for the codes. That no code of the profile fits a flag that is off for a time follows from S176 with PRF-03. A real scheme expects a rejection with a reason code, so the notice in words is a choice of this lab. The law for payment systems, for example on recovery and access, was not searched. The rules are choices of this lab, above all the three people, no recovery of the store, no change of release within a run, the second place for the numbers, a statement after each pass, the minute, the 30 minutes and the hour. These have a legal risk for a real bank or service:

- A service that lost its store stays closed, and the run takes no more payments. The payments under way have no proven result. The payer's bank then owes what SCT-07 and SCT-14 say.
- A payee waits for the money while the bank has only the statement and not the item. S077 Article 87(2) wants it available at once when the payee's bank has it. BOK-07 has the same risk and is approved.
- After a loss of the store both banks refuse new orders to each other. S077 Article 79(2) allows the payer's bank to refuse a valid order only if other law forbids the payment.
- A payment can be rejected because FR, or the service for a reason of security, switched a flag off. BE then answers to Anna for a payment that was not carried out, S077 Article 89. It also answers for one that ends because the service reached no finding in time, Article 83(1). What a bank owes for closing its receiving side was not researched.
- While a flag is off, the payer's bank refuses new orders that need it, and no longest time is set. S077 Article 79(2) allows a refusal of a valid order only if other law forbids the payment, and S356 Article 3(1) wants a payee's bank to be reachable from the whole Union.
- The service can switch off a bank's flag with a recorded reason of security alone. S077 Article 35(1) wants rules on access to a payment system that are objective, non-discriminatory and proportionate. Its exceptions were not examined.
