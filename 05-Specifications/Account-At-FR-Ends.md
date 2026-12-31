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
| COE-06 | Money should go back, or a claim between the banks comes up, after the account has ended | Follow **After the end**. |
| COE-07 | The account has ended, or a bank wants a new one | Follow **The last check**. |

## Who decides, and why

1. *MA must end it* if FR cannot meet the rules on the data of payments. A missing field in one payment does not show that. MA first asks for the data, sets a day, and refuses payments that stay incomplete. If the gaps go on, compliance at MA records which data are missing, how often, what FR answered and why no other step is enough.
2. *FR or BE may have to act too.* If a bank fails again and again to give the data that the European rules ask for, the bank that receives them warns it and sets a day. After that it refuses its payments, limits the relationship or ends it. It reports the failure and its steps to its simulated authority within three months. Before it ends the relationship, it records whether a milder step would be enough.
3. *Other reasons.* The owner can end its account without a reason. FR can do so only for a reason that the agreement names, because no other route between the banks exists.
4. *Who decides.* The management of the bank that ends the account decides, on a proposal of two people who do not decide. A person at the other side can answer first, within ten business days after the warning. If a law forbids any delay, the answer comes afterwards.
5. *No suspicion is told.* If a reason must stay secret, the letter names only the ground of the agreement. **What stays secret** in [[Stopped-Payments]] applies.

## The letter and the days

1. *The letter* goes by the normal link and the second path of SYS-09. It names the account, the ground, the last day for orders, the closing day, the persons in charge at both sides, and where the balance goes. The other side confirms that it has it. The days count from the proof of delivery.
2. *With notice.* The last day for orders is at least 90 calendar days after the delivery. The closing day is 20 business days later. The 90 days leave each bank time to tell its customers two months before.
3. *Without notice.* If a law forbids any further payment, or going on would put customers in danger, the last day for orders is the day of the letter. The closing day is still 20 business days later, unless the law also forbids to finish what is open. The decision names the law or the danger.
4. *Until then* the account works as before. A payment without the required data is still refused one by one. A notice is no reason to take incomplete data.
5. *The other bank* is told by FR on the day of the delivery, by the second path. It learns the account, both days and that there will be no route, and no reason.
6. *A change of mind.* Both sides can agree in writing to move the days or to stay. If the cause at FR is gone, MA decides anew under **Who decides, and why**. A day is never moved forward without a new letter.
7. *Something happens meanwhile.* If a bank fails, [[Failed-Banks]] applies from then on. If it is stopped for a time, the days run on, and what cannot be finished stays open under **What is still open**.

## Orders

1. *Telling customers.* Each bank tells the customers who can order or receive such payments at least two months before the last day for orders, as INF-02 asks. If there was no notice, it tells them on the same day. The text names the day, the payments that stop and those that remain. It says that an own payment order for a later day will not be carried out. [[Withdrawn-Products]] decides about the contract, and nobody loses the account.
2. *After the last day for orders* a new order that needs the account gets ROUTE_UNAVAILABLE and no hold. This covers payments between BE and MA if either account ends. It also covers payments between FR and MA if the account of MA ends. There is no other route (CFG-03).
3. *Later dates.* An order for a day after the last day for orders is refused when it is given. A repeated order ends with the last date that can still be carried out. The customer learns this beforehand.
4. *Accepted in time, not sent.* The bank sends the order as usual until its **Time limit** in [[Stopped-Payments]], at the latest four common business days after the last day for orders. After that UNF-02 ends it once.
5. *Without notice* an accepted order that has not left ends at once under UNF-02, if the law forbids to send it. Otherwise point 4 applies. The bank reviews what it owes the payer. An agreed exchange rate ends with the order and costs the customer nothing.
6. *Sent and not booked.* FR books or rejects as always until the agreed time of UNF-01. That time ends before the closing day. If neither is proven, UNF-03 ends the hold.
7. *Booked.* The booking stands. The payee's bank credits its customer under its own rules, also after the closing day, because it had the money from the booking on. The end of the account is no reason to send it back.

## What is still open

1. *A list.* Ten business days before the closing day both sides, and the other bank as far as it is concerned, exchange a list of all open items: payments without a proven result, money in suspense that may have to go back, promised returns, questions, and requests for money at the source. The same is done on the closing day. Each difference is a case with an owner.
2. *Decide early.* The bank that holds money in suspense decides by the closing day whether it is credited or goes back. It does not credit a payee only to be done, and it sends nothing back that a freeze, a stop or a missing decision keeps.
3. *The locked account.* If an item is still open on the closing day, FR keeps the account for the items on the list and nothing else. It takes a return of such an item, the correction of a booking that both banks agree on, and the payout of the balance. This is no new payment and no reason to go on with the relationship.
4. *Money for returns.* The owner leaves on the account what its listed returns need. If the owner is to receive a return, no money needs to stay.
5. *How long.* Two people on each side look at the list on every fifth business day. After 60 business days the managements decide in writing for each item. They keep it for a stated time, or move it to **After the end**. No item ends as lost, refused or income because time has passed.
6. *If the law forbids even this,* the account takes nothing from the closing day on, and every item follows **After the end** at once.
7. *Periods run on.* The end of the account moves no day on which a customer must get money, an answer or a notice.

## The balance

1. *Requests to the source* for this account end on the last day for orders. What the source sends later goes back to it unbooked, and neither bank counts it. Until the closing day the owner keeps enough for its open payments. Money that it lacks still follows [[Settlement-Money]].
2. *Agree on the amount.* On the closing day FR sends a last ordinary statement with every booking since the last common comparison. The owner compares it with its own account. A difference stays on the account as an item and is not paid out.
3. *Pay out.* On the next business day FR pays the rest, less the money for listed returns, to the account that the letter names. This is an account of the owner itself outside the lab. For MA it is an account abroad in its own name or that of another Moroccan bank, as the exchange rules allow. In the lab the money goes to the source, and each bank books it against simulated funding, as OWN-03 does for money that leaves the lab.
4. *Two proofs.* FR debits the deposit once when it sends the money. The owner credits its account at FR once, when the receipt is proven. Until then its books show the amount as sent and not received. If the money comes back, FR credits it again and both look for the reason.
5. *No fee and no set-off.* FR takes nothing from the balance for a claim of its own unless the owner agrees in writing or a court decides. It reports the claim separately.
6. *A freeze or an attachment* comes first. FR pays neither the owner nor the creditor until it is decided who gets the money.
7. *A balance below zero* does not exist, because FR gives no credit (COR-02).

## After the end

This covers a return, a request for money back or a claim between the banks that comes up when the account no longer takes a booking.

1. *Customers first.* A bank that owes its own customer a refund pays it on its day. It does not wait for the other bank or for a route.
2. *A request for money back* goes over the contact channel of [[Failed-Banks]] or the second path. It carries no payment. The payee's bank asks its customer as always. If the customer agrees, the bank debits the money and keeps it in suspense for the payer.
3. *Money that belongs to the other side* stays in suspense with the names of payer and payee, the original and the reason. Both banks confirm in writing whose customer it belongs to. It never becomes income.
4. *How it moves.* The two banks agree on one simulated payment outside the lab, with the item, amount and currency. The bank that pays debits suspense and credits simulated funding when the receipt is proven. The bank that receives debits simulated funding and credits its customer, or lowers its own exposure if the customer already has the money. Two people on each side confirm it. This is for such items only and never for a new payment of a customer.
5. *No agreement.* If the banks do not agree within 20 business days, the managements decide, and each looks at the item once a month. The customers on both sides are told what is known and what they can do.
6. *Money that arrives for the ended account* from anybody else is not booked and goes back the way it came.

## The last check

1. *The end.* When the list is empty and the balance is zero in both books, two people at each side record that the account has ended. FR then takes the route out of its settings under SYS-02, and so do BE and MA.
2. *Keys and addresses* of this link stay valid only for the locked account. After the end they are ended under [[Bank-Keys]]. The contact for the second path stays, because questions can still come.
3. *Records* of the account, its messages and statements are kept as long as before. A bank can still ask for proof of a booking.
4. *The daily comparison* of the account ends with the first cut after the end that shows zero at both sides.
5. *A new account* is opened only as a first one under SYS-09, with new facts, a rehearsal and a link check. If the old one ended because of missing data, the bank that ended it first records why this is solved. Old orders are not revived.

The 90, 60, 20 and ten days are proposals.

## Questions for the owner

[[Owner-Choices]] holds them with a suggestion each, numbers 142 to 144. They concern the length of the notice, the time in which the old account still takes returns, and the way in which later claims are paid.

## What stays open

- **How soon MA must stop.** The Moroccan rule tells MA to end the relationship and names no day. Whether 90 days are too long when FR cannot comply needs counsel. Until then MA refuses each incomplete payment.
- **The notice that FR owes.** The payment law on notice does not cover payments between banks for their own account. Whether the general French rules on ending a contract or a commercial relationship ask for more than the agreement was not checked.
- **A claim of FR against the balance.** Whether the law lets FR net it needs counsel.
- **A payment outside the lab.** It is a simulation of money that the lab cannot see. A judge can check the books of both banks and the two confirmations, and not the transfer itself.
- **Customers without another way.** A customer of MA who lives from money that comes from abroad has no route in the lab. The bank says so early and cannot offer another.
