# Service recovery

Draft for owner review · 2026-12-31 · Apply the shared evidence and failure rules in [[Business-Specifications]].

A payment service can lose its records or its place. SVC-03 in [[Service-Setup]] then closes the ordinary service safely, and it opens no more in that run. This note says how a service gets its records back, what proves that they are complete, how it goes on from another place and what the instant service does. Nothing here is approved. Sources and limits are in [[Service-Recovery-Evidence]], and public cases in [[Service-Recovery-Cases]].

**No part of the first release.** These rules count only in a run that declares them, for the ordinary service, the instant service or both. In such a run they take the place of points 4 to 6 of **The store** in [[Service-Setup]] once SVR-02 has closed the service. The words of point 5 on the link and on new orders stay. Points 1 to 3 stay whole. In every other run a service that lost its store stays closed.

**The main idea.** The dangerous mistake is a payment that settles twice or a settlement that is forgotten. Neither changes the sum of the two positions, so a correct sum proves nothing. A service therefore writes every result in two places before anybody hears of it, and one good place is enough to go on. If neither is left or can be trusted, the banks still hold what the service signed. It opens only when each payment of the run has one known state.

**Words.**

- The *service* is the ordinary or the instant service. Each is recovered by itself. Money and items at one never help the other.
- The *second place* is the one of SVC-03, which stands outside the store.
- A *signed message* is a statement, notice, answer or receipt that the service signed with a key that was valid at that time.
- The *cut* is the last instant of the old start. It is the hour of the loss, or the moment from which the records are in doubt.
- The *bank's list* is what a bank reports under **What each bank sends**. The *rebuilt list* is what the service makes from all sources.
- *Two people of the service* are those of SVC-04.

| Rule | Condition | Proposed decision |
|---|---|---|
| SVR-01 | A run declares that a service can recover | Have the means before the service opens for the first time. Follow **What must be ready**. |
| SVR-02 | A store or the second place is lost, or somebody has a reason to think that its records are wrong | Close first and find out afterwards. Follow **Closing and choosing the way**. |
| SVR-03 | The store or the second place holds every record, and nobody doubts it | Go on from it, at the same or at another place. Follow **From one good place**. |
| SVR-04 | Neither the store nor the second place is there, complete and free of doubt | Rebuild the records from the banks. Follow **From the banks**. |
| SVR-05 | The service has a rebuilt list, on either way | Prove that nothing is missing. Follow **What proves that it is complete**. Without that proof stay closed. |
| SVR-06 | The rebuilt list holds an item without a result | Give each such item one state before opening. Follow **Items without a result**. |
| SVR-07 | The proof of SVR-05 and every state of SVR-06 are there | Open for both banks at one agreed instant. Follow **Opening again**. |
| SVR-08 | The service that lost its records is the instant one | Follow **The instant service** as well. |
| SVR-09 | A fact shows up after the opening that contradicts the rebuilt list | Undo nothing. Follow **A contradiction after the opening**. |
| SVR-10 | A bank does not answer, or the service is still closed after four hours | Follow **If it takes too long**. |

## What must be ready

1. *Every record twice.* The second place takes the whole content of each record, not only its number. The run declares that the one durable step of [[Clearing-Settlement]] is complete only when the store and the second place both hold the record. The store takes it first. A result that stands only in the store does not exist yet. So nobody is ever told a result that the loss of one place can take away.
2. *Two places at a distance.* The store and the second place stand where no single event reaches both, as SIT-01 in [[Site-Loss]] asks of a bank. The software of the release in use and the means to run it are at both. A run can declare a third place that is prepared as the next second place.
3. *Three people decide.* The run names exactly three people of the service who may decide where it goes on. Every decision needs two of them. If a cut line leaves some of them on each side, only one side can have two. A decision on the place stands until the outage is over or the two who made it withdraw it. Until then neither of them takes part in another decision on the place. If one of the two cannot act any more, the other one and the third person can withdraw it. Once the chosen place has started, any withdrawal needs proof that it has stopped, or that the second place with which it works now refuses it. An older second place that refuses it proves nothing. All other decisions need any two of the three. A substitute for each is named before the run and counts only once two of the three have recorded that the person cannot act.
4. *A reserve key.* The second place has a key of its own for each bank, made known under KEY-02 and not started, as in point 3 of **What stands where** in [[Site-Loss]]. The key of the store never leaves its place. At least two of the three people, or their substitutes, did not propose this key, because step 5 of **One place acts** in [[Site-Loss]] needs two such people.
5. *What each bank keeps.* A bank keeps every signed message of the run, and every item, request and answer that it sent, with their times, until the end of the follow-up. It keeps them in its store and in its outside record.
6. *What both banks agree beforehand.* When a bank joins under LAU-02 it also confirms these three points: it sends its list within one hour of the request, a settlement that no source shows does not count (**Items without a result**), and after the opening the rebuilt list counts.
7. *A test.* Before the first opening the rehearsal shows one recovery from the second place and one from the banks. Without both, the run cannot declare these rules.

## Closing and choosing the way

1. *A short stop is no loss.* If the undamaged newest store starts again and the second place is there, points 1 to 3 of **The store** apply and nothing here. The store then first completes the second place.
2. *Doubt is enough.* The service also closes if a bank or one of its own people shows a reason to think that a record is wrong, for example a settlement that the sending bank never ordered, two results for one item or a stranger in the system. A doubt about one place is a doubt about both, because a wrong record is copied within the same step. Only if the fault is proven to be in one place alone does the other stay good.
3. *Close.* The service runs no pass, takes no item, answers no question and signs nothing. It keeps every store as it is and never repairs one in place.
4. *Tell the banks* at once by the second path, with the time of the cut as far as it is known. Point 5 of **The store** says what the banks do from this word on. A payment that a bank has already sent keeps its deadlines, and SCT-07, SCT-18 and INS-18 apply without waiting for the service.
5. *Choose within 30 minutes* of the discovery. Two of the three people record which way applies, SVR-03 or SVR-04, and at which place the service goes on. If they do not agree, or cannot tell whether a place is complete, SVR-04 applies. If SVR-03 turns out to be wrong, any two of them change to SVR-04.
6. *If a stranger may have been in the system,* KEY-05 applies to the keys. The new start uses a clean copy of the release and never software from the old place. The time from which the records are in doubt is the earliest one that anybody can show, and if none can be shown, the start of the run.

## From one good place

**The second place is left.** Steps 1 to 6 apply.

1. *Shut out the old start.* The new start takes a higher number in the second place first, as point 2 of **The store** says. From then on the second place, the store and every exit refuse the old one. An old store that still runs behind a cut line cannot write its records twice any more, so it can produce no result.
2. *A new second place.* If the old main place is gone, the service needs another second place before it opens, because it would otherwise work with one copy. A prepared third place takes minutes. Without one the service stays closed until it has one.
3. *Build the store* from the records of the second place, in their order. The last number there is the last record. A record that stood only in the lost store never became a result, and nobody was told of it.
4. *Change the key.* If the place has changed, the reserve key starts and the old key ends on each link, as step 5 of **One place acts** in [[Site-Loss]] says, with two people of the service and two of the bank. KEY-08 and the link check of KEY-07 come before the first other message.
5. *Ask the banks all the same.* Each bank says which statement and which other signed message is its newest. If a bank holds one that the place lacks, the place has a gap, and SVR-04 applies.
6. *Items that never arrived.* Each bank also names the items that it sent, with their number. An item that the place does not show was on its way at the loss. The bank hands over its content, as in **What each bank sends**, and the service takes it in as **Items without a result** says. The bank does not send it again.

**Only the store is left.** The service stops at once under point 3 of **The store**. It must be the store that ran until then and no copy. Two of the three people decide that it goes on. A new second place takes all its records and numbers, and two people compare both. Only then does a record count that had stood in the store alone. Then steps 5 and 6 apply, and the service starts again with a number above the last one.

## From the banks

1. *End the old start.* Before a bank makes its list, two people of the service and two of the bank name one instant at which the old key of the service ends on this link, whether or not anybody still has it. A new key follows under KEY-02. From this instant the bank isolates everything that the old start sends, even if it still runs somewhere, and books nothing from it.
2. *A new number.* The new start needs a number above every number that any place, person or signed message shows. Two people of the service record how they found it.
3. *Ask both banks at the same time.* The request names the service, the run and the cut. Before a bank makes its list it stores every message that reached it before the old key ended, and it compares the list with its own books under BOK-04. If it receives or finds anything of the old start after that and before the opening, it reports it at once. A message that it had received before the key ended corrects the list, and SVR-05 begins again. One that it received later proves nothing alone, whatever time it states, because an old start that still runs could have signed it after the end (KEY-03). It counts only if the other bank received a signed message with the same settlement ID before its key ended. Otherwise it does not count, and nobody has booked it.
4. *Ask the source of the money* for each opening position and funding event, with ID, bank, amount and time.
5. *Ask for the facts of LAU-02* again. All three sides confirm the list of banks, the flags, the calendar and the version. For the keys of the banks KEY-08 applies.
6. *Put the lists together.* What is left of the old places helps the search and proves nothing. For each item the service enters, in this order:

| What the sources show | What the rebuilt list says |
|---|---|
| A signed message with a settlement ID, held by either bank | Settled, with this ID, its time and its amount. The other bank need not know of it |
| A signed rejection or cancellation, and no settlement | Rejected or cancelled |
| Both a signed settlement and a signed rejection or cancellation | A contradiction. The service stays closed until two people of the service and two operators of each bank have found out which one is true |
| A bank sent the item, and no source shows a result | Without a result, see below |
| Only a booking of a bank, or what a person remembers | No proof. The bank looks for the signed message on which it booked. As long as it finds none, SVR-05 is not met |

7. *During a doubt about keys or records* a signed message of that time proves nothing alone. A settlement counts then if the sending bank shows that it sent this item and the receiving bank shows a signed message with the same settlement ID and amount. It is false if the bank that should have sent the item says, with two operators, that it did not. In every other case it is a contradiction, and the third row applies.
8. *A false change.* If a bank's statement has a change that is found to be false, the rebuilt list names it as false and does not count it. **A false change in a statement** says how it is taken out.
9. *What the other bank still needs.* If an item has settled and the receiving bank does not have it, the service asks the sending bank for its content and delivers it after the opening. The receiving bank then goes on as in points 5 to 8 of **What a bank does with it** in [[Service-Setup]].
10. *No bank sees more than its own.* The service compares the lists. It tells a bank about an item only if the item is from it or for it, and never the position of the other bank.

### What each bank sends

Each list is signed with the current key of the bank. If its key is in doubt, two operators read out the fingerprint of the list over the second path. It holds, for the whole run:

- every statement with its number, and the newest one named as such
- every other signed message that is newer than this statement, or that belongs to an item without a result
- every item that the bank sent, with its content, message ID, the times of sending and of the signed receipt, its last window and its result if the bank knows one
- each request to cancel, each answer and each isolated item that is still open
- for each item without a result, whether the payer already has the money back, and whether the bank has recorded another reason for which it must not be paid any more, such as an order without valid consent
- at the instant service, each proof of a credit that the bank gave (INS-23)

It holds names and account numbers only inside the items without a result. For a settled item the service asks for them only if the other bank does not have the item.

## What proves that it is complete

The service opens only if all of these hold. Two people of the service record each one.

1. For each bank the statements run from number 1 to the newest without a gap. Each starts with the position with which the one before ended, and the changes add up. A change that was found to be false is named.
2. Each settlement on one bank's side is on the other's too, with the same ID and amount, or a signed message at one bank proves it and the other bank has now been told.
3. Each funding event of the source is there once, and no other money is.
4. The position of each bank follows from its own true changes. In the order of the settlements it was never below zero, see **A position below zero**. The two positions together equal the opening money and the funding. This last sum alone is never the proof, because it stays right if a payment is missing or is there twice.
5. Each item that a bank sent in this run has one state. The number of items on the list equals the number that the bank says it sent.
6. Each bank has confirmed its own part: its position, its settled items, its rejected ones and the state of each open one. Two operators of the bank do this after a call back to the recorded contact.

If one point fails, the service stays closed and looks for the missing part. A statement that one bank lost can be replaced by the statement of the other bank for the same pass, because there are only two banks and each payment is on both. If neither has it, the point is not met.

**If one place was complete,** points 1 to 5 are compared with its records, and point 6 needs only the position, the newest signed message and the number of items of each bank.

**A position below zero.** No position can be negative at a service. If the list shows one, either a settlement that brought the money in before is missing, or a false change paid for it. If the list names a false change before that settlement, nothing is inferred, the service stays closed, and SVR-10 applies. Otherwise a settlement is missing. The service looks at the items without a result that the other bank had sent. It goes through the passes again in the order of [[Clearing-Settlement]], from the first one with an item without a result up to the settlement that needed the money. The items that these passes must have settled before then count as settled in their pass and on its day, although nobody was told. They get a new settlement ID with a mark that they were rebuilt, and both banks confirm them. If the receipts do not show the order, or the position stays below zero, the service stays closed. At the instant service the same holds with the order of the settlements.

**A false change in a statement.** The first statement after the opening takes it out with a line of its own. The line has a correction ID, names the false ID and shows the opposite amount. For SVC-07 this ID counts like a settlement ID. A bank that had booked the false change books the opposite under this ID. If the money stood in suspense, it leaves suspense. If a customer was credited from it, the amount becomes a named item in REC-07, and the customer's account stays as it is until that case is decided. A bank that had not booked the false change books nothing now either. For it the false line and the correction line close each other. If a bank had booked from a false notice and no statement showed the change, no correction line comes. The bank takes its booking out in the same way under REC-07.

## Items without a result

This part is for a rebuilding from the banks, and for an item that had not arrived when a complete place shows the others. The items that a complete place shows go on as after a normal restart.

1. *Nobody was told.* If no source shows a result, no bank has booked one, and no customer was told one. The rebuilt list then says that the item has not settled, even if the lost store may have held a settlement. Both banks agreed to this when they joined. The only exception is a settlement that **A position below zero** proves. The positions leave it out as well, so no money is lost or made.
2. *The payer has the money back, or the bank names a reason against the payment.* The service rejects the item in the new store. The bank follows SCT-04, or the table **After the money was given back** in [[Ordinary-Transfers]]. Only the rebuilding allows this. A cancellation later follows **Cancelling** in [[Clearing-Settlement]].
3. *Its last window was on a day that has ended.* The service rejects it, as **A window that the service missed** in [[Clearing-Settlement]] says.
4. *Its last window is still to come, or was missed today.* It waits again, also a Return or another item of money going back. The service takes the content from the bank's list, with its first message ID. The bank sends nothing again. So the approved rule that an uncertain instruction is not sent a second time is kept. If the same item arrives later from the network, it is a repeat.
5. *The order of the queue.* Items with a signed receipt come first, by the time of the receipt. The others follow in the order in which their bank sent them, with the time of the new start as receipt. If no window up to their last one is left then, they are rejected at once, as CLR-01 says.
6. *Isolated items* are isolated again until two people have settled the finding. *Requests to cancel* are entered with the time that the signed receipt shows. Without one the bank says in its list whether it still asks.
7. *Windows of the same day.* If the service opens before midnight, it runs each missed window of that day in order, also one that had begun. As [[Clearing-Settlement]] says, only the items and requests with a receipt up to the time of that window take part. An item without a signed receipt therefore waits for the next window after the new start. A pass is never made up after midnight.

An item that was rejected here can be paid only by a new order of the customer. The bank tells the customer that this payment was not carried out, and that a new one is needed.

## Opening again

1. Both banks and the service name one instant in UTC. Nothing opens for one bank alone, because the service has only two.
2. At this instant the software tests the points of **What proves that it is complete** once more, and that both places take records, that the keys are confirmed and that the link checks have passed.
3. The first message to each bank is a statement. If a place was complete, the stored statements and notices that this bank has not confirmed come first, with their numbers and content and a signature of the new key. After a rebuilding from the banks the first statement has the number after the newest one that this bank holds, starts with the position of that one and shows every change that the bank had not heard of. It names the number of the new start and says that no other statement of an earlier start counts after the cut. A bank follows SVC-07 for each new line. If the service was closed at midnight, no statement of that midnight is made later. This one covers the time, and the bank's cut follows BOK-07 until then.
4. Then the bank gets a notice for each item that was rejected here.
5. Funding that fell into the outage is added after the missed windows, as **Opening money and funding** in [[Clearing-Settlement]] says.
6. New settlement IDs and record numbers carry the number of the new start, so none is ever used twice.
7. The flags that counted before the outage count again, unless a bank or the service has switched one off since. A bank that is itself closed follows its own rules first.
8. An old store and an old second place that are no longer used are kept as evidence under OPS-05. They are locked and can never start.

## The instant service

1. *What it needs in addition.* The approved rules of [[Service-Setup]] are for the ordinary service. A run that declares SVR-08 gives the instant service people, a start, a store and a second place in the same way (SVC-01, SVC-03, SVC-04), and the statement of midnight of SVC-06. Between two midnights the confirmations of each settlement take the place of a statement.
2. *A stop at any hour.* The service works every day, so two of the three people can be reached at every hour. From the word that it is closed, both banks refuse new instant orders before a hold.
3. *Every open item is too old.* Seven seconds after the payer's bank received the order, an item without a recorded acceptance can no longer settle. So after a loss nothing waits. Each original without a proven settlement is rejected, and no reservation comes back.
4. *An acceptance without a confirmation.* The payee's bank credits only when it has the confirmation of the settlement (INS-23). If neither bank has one, nobody was credited, and the item is rejected although the payee's bank had accepted.
5. *A confirmation at one bank only* proves the settlement. If only the payee's bank has it, the payer's bank has long lifted the hold under INS-18. It then records its exposure under INS-18 and takes nothing from the customer by itself. The settlement does not prove that the payee can use the money. So the service also passes on the proof of the credit from the list of the payee's bank, even if it had done so before. Only with this proof does the payer's bank tell the customer under INS-19 that the money arrived.
6. *Money going back* through this service has no deadline. If no source shows a result, it is rejected here, and the bank sends a new one with its own ID as **Money going back** in [[Clearing-Settlement]] allows.
7. *No start at zero.* The service does not open with empty positions while the old ones are still being looked for. TIPS, the instant service of the Eurosystem, does this (S872). There the banks put new money in at once, and the central banks later pay the old balances in. In the lab only declared funding brings money, and nobody pays old balances in. Question 151 in [[Owner-Choices]] asks the owner.

## A contradiction after the opening

1. *What can appear.* A signed message of the old start arrives late, a bank finds one that was missing from its list, or somebody finds the old store.
2. *Nothing moves by itself.* The rebuilt list counts for the positions. The late message is isolated, because its key has ended. Nobody books from it, sends money back or changes a customer's account because of it.
3. *The old store proves nothing against the list* if no bank was told. Both banks agreed that such a settlement does not count.
4. *A bank was told and did not say so.* This is a mistake in its list. It is a case under REC-07 with an owner at both banks and at the service, on the same day. If a payee was credited, the payee keeps the money while the banks look. The service changes no position. How the banks settle the amount between them, and who bears it, is not decided here.
5. *More than one such case* is a reason for doubt about the whole list. SVR-02 closes the service again.

## If it takes too long

1. *Aims.* Two hours from the loss to the opening if the second place is complete, and the end of the same day if the banks rebuild the list. EU law asks two hours, and payment by the end of the day, of payment systems that count as systemically important (S873). The lab assumes that its services are not. An aim never opens a service. Only the proof does.
2. *After four hours* the two people decide and record: go on with a new time, or stop trying. They decide again every four hours, and at night at least by 08:00. The banks hear each new time.
3. *A bank is silent or has lost its own records.* The service asks again every 30 minutes and tells the other bank that it waits. Silence is no confirmation. If the bank comes back from a copy, it first ends **Restored copy** in [[Bank-Installation]], and it uses the signed messages of the service and the statements that the other bank holds only through the service.
4. *Both ways fail.* If two people record that a part cannot be proven any more, the service opens no more in this run. Point 6 of **The store** then applies, and each payment without a proven result stays without one.
5. *A bank has failed* and an authority has declared it. [[Failed-Banks]] says that the service takes no new item from it or for it. The list is still rebuilt with the office holder, because an order that the service had received before the declaration can still be binding (S680). The signed receipts show when that was. No item of the failed bank is rejected or settled under this note before two people have recorded what the law of the system says. That was not researched.

## Not settled yet

- Questions 151 and 152 in [[Owner-Choices]].
- Who bears a loss if a bank confirmed a list with a mistake. Question 162 in [[Owner-Choices]] asks it.
- What a bank owes its customers for payments that ended because the service lost its records. SCT-14 has what the law says about a payment that was not carried out.
- Whether an invented service would be a payment system under the national laws on settlement that is final. Then its own rules would say when an order is received and final, and point 1 of **Items without a result** would have to stand in them.
- The link for payments with MA. MA uses neither service. If FR lost its records, [[Bank-Installation]] applies.
- The 30 minutes, one hour, two hours and four hours are proposals.
