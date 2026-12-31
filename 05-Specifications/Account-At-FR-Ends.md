# When a bank's account at FR ends

Draft for owner review · 2026-12-31 · Apply the shared evidence and failure rules in [[Business-Specifications]].

BE and MA each have an account at FR, and FR books the payments between BE and MA and between FR and MA there. This note says what happens when one of these accounts ends although all banks go on. It covers open payments, a later return and the balance. It is needed because MA must end the relationship if FR cannot send the data that the Moroccan rules ask for, see [[Moroccan-Exchange-Controls]]. Everything is simulated. Sources and limits are in [[Account-At-FR-Ends-Evidence]]. Public cases are in [[Account-At-FR-Ends-Cases]].

**What it leaves to others.**

- A bank that gives no answer or has failed follows [[Failed-Banks]]. A bank that is stopped for a time follows [[Stopped-For-A-Time]].
- A bank that withdraws international payments for its customers by choice follows [[Withdrawn-Products]]. FR's work as the bank between is no such product.
- A bank that leaves the lab or a clearing service is question 75 in [[Owner-Choices]]. Payments between BE and FR through the clearing services go on as before.
- The accounts of customers go on. None ends because of this note.

**Words.**

- The *owner* is BE or MA, whose account ends. The *other bank* is the one of BE and MA that keeps its account.
- The *last day for orders* is the last day on which a bank takes an order that needs this account.
- The *closing day* is the last day of ordinary use of the account. After it the account is *locked*. It takes no new payment and only the bookings that **What is still open** names.
- The account has *ended* when nothing is open and its balance is zero.

| Rule | Condition | Proposed decision |
|---|---|---|
| COE-01 | The owner or FR thinks about ending the account | Follow **Who decides, and why**. |
| COE-02 | The decision is made | Follow **The letter and the days**. |
| COE-03 | A customer orders, or has ordered, a payment that needs the account | Follow **Orders**. |
| COE-04 | A payment, a return or a question is open on the closing day | Follow **What is still open**. |
| COE-05 | The closing day has come and the account holds money | Follow **The balance**. |
| COE-06 | Money should go back, or a claim between the banks comes up, after the closing day and is not on the list, or an item was moved | Follow **After the end**. |
| COE-07 | The account has ended, or a bank wants a new one | Follow **The last check**. |

## Who decides, and why

1. *MA must end it* if FR cannot meet the rules on the data of payments. A missing field in one payment does not show that. MA first asks for the data and treats each incomplete payment under UNF-08. It also sets FR a day by which the gaps must end. If the gaps go on, compliance at MA records which data are missing, how often, what FR answered and why no other step is enough.
2. *FR or BE may have to act too.* If a bank fails again and again to give the data that the European rules ask for, the bank that receives them warns it and sets a day. After that it refuses its payments, limits the relationship or ends it. It reports the failure and its steps to its simulated authority without undue delay, at the latest three months after it found the failure. Before it ends the relationship, it records whether a milder step would be enough.
3. *Other reasons.* The owner can end its account without a reason. FR can do so only for a reason that the agreement names, because no other route between the banks exists.
4. *Who decides.* The management of the bank that ends the account decides, on a proposal of two people who do not decide. A person at the other side can answer first, within ten business days after the warning. If a law forbids any delay, the answer comes afterwards.
5. *No suspicion is told.* If a reason must stay secret, the letter names only the ground of the agreement. **What stays secret** in [[Stopped-Payments]] applies.

## The letter and the days

1. *The letter* goes by the normal link and the second path of SYS-09. It names the account, the ground, the last day for orders, the closing day, the persons in charge at both sides, and where the balance goes. The other side confirms that it has it. The days count from the proof of delivery.
2. *With notice.* The last day for orders is at least 90 calendar days after the delivery. The closing day is 20 business days later. The 90 days leave each bank time to tell its customers two months before.
3. *Without notice.* If a law forbids any further payment, or going on would put customers in danger, no new order is taken from the proof of delivery on. That day counts as the last day for orders, and the closing day is still 20 business days later. If the law also forbids to finish what is open, the moment of the delivery is the closing day too, and the list and the last statement follow on the next business day. The decision names the law or the danger.
4. *Until then* the account works as before. A payment without the required data still follows UNF-08, one by one. A notice is no reason to take incomplete data.
5. *The other bank* is told by FR on the day of the delivery, by the second path. It learns the account, both days and that there will be no route, and no reason.
6. *A change of mind.* Both sides can agree in writing to move the days or to stay. If the cause at FR is gone, MA decides anew under **Who decides, and why**. A day is never moved forward without a new letter.
7. *Something happens meanwhile.* If FR fails before the account has ended, the balance and all listed items follow **When FR has stopped** in [[Failed-Banks]]. An item that was already under **After the end** goes on there, because it does not need FR. If BE or MA fails, [[Failed-Banks]] applies from then on. If a bank is stopped for a time, the days run on, and what cannot be finished stays open under **What is still open**. A payout that falls into the stop leaves as **Starting again** in [[Stopped-For-A-Time]] says.

## Orders

1. *Telling customers.* Each bank tells the customers who can order or receive such payments at least two months before the last day for orders, as INF-02 asks. If there was no notice, it tells them on the same day. The text names the day, the payments that stop and those that remain. It says that an own payment order for a later day will not be carried out. [[Withdrawn-Products]] decides about the contract, and nobody loses the account. A customer who rejects the change keeps the contract, but there is no route. The order then gets ROUTE_UNAVAILABLE, and the bank reviews what it owes. A last payment under PRD-05 and a payout to a former holder that needs this account are ordered by the last day for orders. After that the money stays owed.
2. *After the last day for orders* a new order that needs the account gets ROUTE_UNAVAILABLE and no hold. This covers payments between BE and MA if either account ends. It also covers payments between FR and MA if the account of MA ends. There is no other route (CFG-03). Each bank stops new orders by a later version under SYS-02. For orders accepted before and for items on the list this is no lost route under CFG-04.
3. *Later dates.* An order for a day after the last day for orders is refused when it is given. A repeated order ends with the last date that can still be carried out. The customer learns this beforehand.
4. *Accepted in time, not sent.* The bank sends the order as usual until its **Time limit** in [[Stopped-Payments]]. After that UNF-02 ends it once. That is always before the closing day.
5. *Without notice* an accepted order that has not left ends at once under UNF-02, if the law forbids to send it. Otherwise point 4 applies. The bank reviews what it owes the payer. An agreed exchange rate ends with the order and costs the customer nothing.
6. *Sent and not booked.* FR books or rejects as always until the agreed time of UNF-01. That time ends before the closing day. If neither is proven, UNF-03 ends the hold. If a law forbids to book it, FR rejects it at once, and the payer's bank ends the hold with this proof.
7. *Booked.* The booking stands. The payee's bank credits its customer under its own rules, also after the closing day, because it had the money from the booking on. The end of the account is no reason to send it back.

## What is still open

1. *A list.* Ten business days before the closing day both sides, and the other bank as far as it is concerned, exchange a list of all open items: payments without a proven result, payments that are booked and not yet credited to the payee, money in suspense that may have to go back, promised returns, questions, and requests for money at the source. The same is done on the closing day. Each difference is a case with an owner.
2. *Decide early.* The bank that holds money in suspense decides by the closing day whether it is credited or goes back. It does not credit a payee only to be done, and it sends nothing back that a freeze, a stop or a missing decision keeps.
3. *The locked account.* If an item is still open on the closing day, FR keeps the account for the items on the list and nothing else. It takes a return of such an item, money from the source for such a return, the correction of a booking that both banks agree on, and the payout of the balance. This is no new payment and no reason to go on with the relationship.
4. *Money for returns.* The owner leaves on the account what its listed returns need, and the amount of each payment that is booked for its customers and not yet credited. If the owner is to receive a return, no money needs to stay.
5. *How long.* Two people on each side look at the list on every fifth business day. After 60 business days the managements decide in writing for each item. They keep it for a stated time, or move it to **After the end**. The bank that owes the item still owes it. No item ends as lost, refused or income because time has passed.
6. *If the law forbids even this,* the account takes nothing from the closing day on, and every item follows **After the end** at once.
7. *Periods run on.* The end of the account moves no day on which a customer must get money, an answer or a notice.

## The balance

1. *Requests to the source.* From the last day for orders on the low mark and the target of the owner are zero. It asks only for what its accepted orders and listed returns still lack, and only until these have left or ended. What the source sends after that goes back to it unbooked, and neither bank counts it. This differs on purpose from LIQ-05, because the account has to become empty.
2. *Agree on the amount.* Directly after the closing day has ended, FR sends the last ordinary statement with every booking since the last common comparison. The owner compares it with its own account. If the two differ, FR pays by the lower one. The difference is an item on the list, and the account does not end before it is settled.
3. *Pay out.* On the next business day FR pays the rest, less the money that **What is still open** keeps for listed items, to the account that the letter names. This is an account of the owner itself outside the lab. For MA it is an account abroad in its own name or that of another Moroccan bank, as the exchange rules allow. In the lab the money goes to the source, and each bank books it against simulated funding. When a listed item is done, or is moved to **After the end**, FR pays out by the next business day in the same way what is no longer needed. The same holds for money that arrives for a listed item.
4. *Two proofs.* FR debits the deposit and credits simulated funding once, in the step that sends the money. This differs from OWN-03, which waits for the receipt, because a deposit must not be paid twice. The owner debits simulated funding and credits its account at FR once, when the receipt is proven. Until then it still claims the whole amount, also from an office holder if FR fails. If the money comes back, FR reverses both lines and both look for the reason. The amount is then an item on the list. FR pays it out again by the next business day after the owner has confirmed the right account.
5. *No fee and no set-off.* FR takes nothing from the balance for a claim of its own unless the owner agrees in writing or a court decides. It reports the claim separately.
6. *A freeze, an attachment or a law that forbids the payout* comes first. FR pays neither the owner nor a creditor until it is decided who gets the money. The amount is an item on the list with an owner. Two people look at it once a month and ask what is allowed.
7. *A balance below zero* does not exist, because FR gives no credit (COR-02).

## After the end

This covers a return, a request for money back or a claim between the banks that comes up after the closing day and is not on the list, or that was moved here.

1. *Customers first.* A bank that owes its own customer a refund pays it on its day. It does not wait for the other bank or for a route.
2. *A request for money back* goes over the contact channel of [[Failed-Banks]] or the second path. It carries no payment. A question under UNF-04 about a credit goes the same way. The payee's bank asks its customer as always. If the customer agrees, the bank debits the money and keeps it in suspense for the payer. At MA, MAD-16 and MAD-17 come first. If the payee already has dirhams, nothing is debited until G004 is decided or an authorised decision names the rate, see **Open part** in [[Corridor-Basics]]. The item has an owner and a monthly look.
3. *Money that belongs to the other side* stays in suspense with the names of payer and payee, the original and the reason. Both banks confirm in writing whose customer it belongs to. It never becomes income.
4. *How it moves.* The two banks agree on one simulated payment outside the lab, with the item, amount and currency. The bank that pays debits suspense and credits simulated funding when the receipt is proven. The bank that receives debits simulated funding and credits its customer, or lowers its own exposure if the customer already has the money. MA books an amount in euros only and exchanges nothing for it before G004 is decided. Two people on each side confirm it. This is for such items only and never for a new payment of a customer.
5. *No agreement.* If the banks do not agree within 20 business days, the managements decide, and each looks at the item once a month. The customers on both sides are told what is known and what they can do.
6. *Money that arrives for the ended account* from anybody else is not booked and goes back the way it came.

## The last check

1. *The end.* When the list is empty and the balance is zero in both books, two people at each side record that the account has ended. FR then takes the account and the rest of the route out of its settings under SYS-02, and so do BE and MA.
2. *Keys and addresses* of this link stay valid only for the locked account. After the end they are ended under [[Bank-Keys]]. The contact for the second path stays, because questions can still come.
3. *Records* of the account, its messages and statements are kept as long as before. A bank can still ask for proof of a booking.
4. *The daily comparison* of the account ends with the first cut after the end that shows zero at both sides.
5. *A new account* is opened only as a first one under SYS-09, with new facts, a rehearsal and a link check. If the old one ended because of missing data, the bank that ended it first records why this is solved. Old orders are not revived.

The 90, 60, 20 and ten days are proposals.

## Questions for the owner

[[Owner-Choices]] holds them with a suggestion each, numbers 143 to 145. They concern the length of the notice, the time in which the old account still takes returns, and the way in which later claims are paid.

## What stays open

- **How soon MA must stop.** The Moroccan rule tells MA to end the relationship and names no day. Whether 90 days are too long when FR cannot comply needs counsel. Until then MA follows UNF-08 for each incomplete payment.
- **The notice that FR owes.** French law lets each side end a contract without a term with the agreed notice, or else a reasonable one. A long business relationship can need more, up to 18 months. Whether this second rule covers an account between banks was not found. If the payment law covers the account, it asks FR for two months unless the contract says otherwise. Counsel must check whether 90 days are enough.
- **FR needs a reason.** The contracts read and French law let a bank end such an account without one. The lab asks for a reason, because no other route exists.
- **A claim of FR against the balance.** The contracts read let the bank set off its claims. The lab does not, so that the balance stays simple to check. French law allows set-off by agreement. Whether it applies here without one needs counsel.
- **A payment outside the lab.** It is a simulation of money that the lab cannot see. A judge can check the books of both banks and the two confirmations, and not the transfer itself.
- **Customers without another way.** A customer of MA who lives from money that comes from abroad has no route in the lab. The bank says so early and cannot offer another.
