# A payment inside one bank

Draft for owner review · 2026-12-31 · These six rules say when a payment between two accounts of the same bank is carried out, which day it carries and which limit holds, also at night and on a closed day. ACC-04 in [[Customer-Accounts]] keeps the booking itself, and [[Payment-Rules]] the route with R5. The shared evidence and failure rules are in [[Business-Specifications]], the public examples in [[Same-Bank-Payment-Cases]] and the sources in [[Same-Bank-Payment-Evidence]]. Everything here is a local proposal for the fictional banks, and it grants no legal clearance.

**Words.** A *payment inside one bank* goes from one account to another at the same bank, in the currency of both. The two accounts can belong to two customers or to the same one. *T* is the millisecond at which the bank received the order. *Day* means the calendar day in the local time of the bank.

**Not covered.** The payout of a whole balance on a named day in [[Moving-Abroad]], money that the bank itself takes, returns or corrects, money going back after a dispute, and tokens.

| Rule | Condition | Result |
|---|---|---|
| LOC-01 | A customer of BE or FR orders a payment inside the bank, at any hour of any day | There is one kind of such a payment. It is carried out at once, like an instant payment, and is free. Record T when the order arrives. A closed day or a late hour never moves T |
| LOC-02 | Such an order has arrived at BE or FR | Go through **Steps at BE and FR** without a pause. The payment is booked by T + 10,000 ms or never. If it is not booked by then, refuse it at once. Tell the payer the result at once. Never wait for a business day. Two things differ: an order that the authority opposes follows **An opposed order**, and a stop of the bank's system **After a crash** |
| LOC-03 | The bank books a payment inside the bank | Debit and credit are one step with one time. Both entries carry the day of that time as booking date and value date, also on a closed day. The payee can use the money at once, unless a legal restriction or a holder event says otherwise. ACC-27 says when MA puts the money in restricted suspense in place of the credit. The day is the same then |
| LOC-04 | The payer has set a limit for instant payments at BE or FR | A payment inside the bank counts toward this limit like an instant payment, also between two accounts of the same person. A daily limit follows LIM-02 and counts the day of T. A limit per payment tests this one amount |
| LOC-05 | A customer of MA orders a payment inside the bank | Follow **At MA**. LOC-03 holds there too. The ten seconds and the limit of the other rules do not |
| LOC-06 | The bank stops working after it received the order | The durable record decides. If the payment was booked, it stands, and the payer is told so if there is no proof that this was done. If not, follow **After a crash** |

## Steps at BE and FR

1. *Entry.* The payer sees before the authorisation that the payment is carried out at once, that it cannot be withdrawn after the order, and that it counts toward the limit for instant payments if there is one. If the payer has asked for an ordinary or an instant payment, **No silent change** in [[Payment-Entry]] applies. The bank says that this payment is as fast as an instant one.
2. *Gates.* The eight gates of [[Payment-Entry]] come first, and the bank asks itself for the payee check. The amount is tested as step 2 of **Which amount rules apply?** in [[Payment-Rules]] says, so the ceiling of the euro services does not count here. For this product the steps here take the place of the other steps there. Then the payee's account must exist, be another account than the payer's, and be able to take a credit (ACC-04, ACC-07).
3. *What changed since T.* Step 2 of **Before sending** in [[Instant-Payment-Basics]] applies, without the route.
4. *Limits, then money.* Test the limit of a person who acts for the holder, then the customer's limit under LOC-04, then the money under ACC-02. The first test that fails gives the reason.
5. *Accept.* One durable step records the acceptance, the use of the limit and one hold for the full amount.
6. *Signs of crime.* [[Stopped-Payments]] decides, with the times of an instant payment. A check that has not finished in time counts as not cleared, and the order is refused. The bank does not compare the two names with a freeze list for this payment. Both are its own customers, SUS-01 compares them every calendar day and after each change of a list, and the law forbids a further comparison with the EU lists during an instant payment. An open alert on the payer or the payee refuses the order (SUS-02). A doubt about who gave the order refuses it too (SUS-07).
7. *Last look.* Step 6 of **Before sending** in [[Instant-Payment-Basics]] applies to the account of the payer. ACC-07 and ACC-27 decide again about the account of the payee.
8. *Book.* One durable step repeats the last look, turns the hold into the debit, credits the payee and stores both entries. A restriction, a holder event, a suspicion or an opposition and this step come in one durable order. What is recorded first counts. ACC-09, ACC-29 and [[Stopped-Payments]] then treat the order as not sent. What comes after the booking no longer stops the payment and reaches only the money that is on each account. The bank may book until T + 10,000 ms, that millisecond included.
9. *Refuse.* If a step fails, or if nothing is booked at T + 10,000 ms, one durable step refuses the order, lifts the hold and frees the limit. No booking can follow. Tell the payer the reason as far as it may be told. The payer can order again with a new consent.

Step 8 and step 9 exclude each other. If both are ready in the same millisecond, the booking goes first. Two orders for the same money or the same room in the limit take step 4 and step 5 one after the other. The same order with the same key gets the recorded result (MSG-02).

**An opposed order.** If the authority opposes the payment before it is booked, nothing is booked, also after the opposition has ended. The order is not refused yet. The hold stays, and the order goes on counting toward the limit of its day. The payer hears “not executed yet” and no reason. On the next working day after the end the bank refuses the order once, as point 1 of **How a stop ends** in [[Stopped-Payments]] says for an instant order. Then the hold and the use of the limit end.

**An account with several holders.** An alert on one holder stops the account, as [[Stopped-Payments]] says. If the account needs several signatures, T is the arrival of the last one, also if the first came on another day.

**What the payer and the payee learn.** The booking is the proof that the payee has been credited, so there is no state “result open” and no inquiry. INF-04 and INF-05 in [[Customer-Information]] give the content. If a restriction keeps the credited money from use, the payer hears that the payment was booked. Nothing in the message tells the payer about the restriction.

**After a crash.** At the start the bank reads its record. An opposed order goes on as **An opposed order** says. For every other order without a booking it looks at the clock. If T + 10,000 ms has passed, step 9 applies at once and only once. If not, it goes on with the first step that has no recorded result, and step 7 comes again in any case. A check for signs of crime without a recorded result counts as not cleared once its own time has passed, so the order is refused. The bank never books such an order late, because the payer may already have paid in another way. At MA the latest moment under **At MA** takes the place of T + 10,000 ms.

**At a branch.** T is the moment at which the bank's system receives the order that the clerk sends, as **Receipt and time** in [[Branch-Orders]] says.

## At MA

1. *When.* The bank carries out the payment at once, at every hour of every day at which it takes orders. The steps of **Which amount rules apply?** in [[Payment-Rules]] apply with R5: the right to order, the terms, restricted exchange activity under MAD-05 and the money. Add the limit of a person who acts for the holder and the state of both accounts (ACC-01, ACC-07). WAP-07 says how the payer checks the number of the payee. Then come the check for signs of crime and the booking in one step with a last look, as in step 8 above. A missing permission or document closes the order as not executed, and nothing waits (MSG-02).
2. *A check that needs time.* An open alert on the payer refuses a new order at once (SUS-02). If an alert on the payee or a sign of crime is open, or an alert on the payer comes after the acceptance, [[Stopped-Payments]] keeps the hold. The latest moment for the result is the end of the business day of receipt. If the order arrived on a closed day, it is the end of the next business day. The bank books or refuses by then. An opposition keeps the hold beyond that. After its end two authorised people decide on the next working day, as **How a stop ends** in [[Stopped-Payments]] says. The bank looks at both accounts again before a late booking.
3. *Which day.* If the payment is booked later than ordered, both entries carry the day of the booking. The day of the order stays in the record and gives neither side another value date.
4. *Withdrawal.* A payer who signed on paper can withdraw the order until the debit (S250 Article 521). For an order given with a login the law is open (G019). From the wish on nothing is debited until REVIEW has decided, as **Withdrawal before sending** in [[Unfinished-Payments]] says for an international order. If the latest moment of point 2 passes first, the bank refuses the order. When a withdrawal counts, the hold is lifted once, unless an opposition or another ground keeps it.
5. *A frozen payee.* ACC-27 books the money to restricted suspense and not to the account. The payer is debited on that day. [[Account-View]] has the words for the payer, who does not learn of the freeze.
6. *Limit.* The Moroccan texts that were read know no limit that the customer sets for such payments, and the lab offers none.

## What comes from a source and what is a choice

- *Read from the law.* The regulation on euro transfers covers a payment with one bank in it (S889 Article 1(1)). An instant payment is one that is carried out at once at every hour of every day (S051 Article 2(1a)). From that follow T, the ten seconds, the day of the credit and the limit (S051 Article 5a). That these four hold inside one bank is a careful reading and not confirmed law, see [[Same-Bank-Payment-Evidence]].
- *Choice: one kind.* A bank could offer a slower kind too, with the older rules on business days. Then the payer would have to choose between two kinds that arrive equally fast, and the bank would have to explain two dates.
- *Choice: refuse at ten seconds.* The older rules would leave BE until the end of the business day and FR until the end of the next one. A payment with a doubt could then wait for a person. With one kind it is refused, and the payer orders again after the check. That carries the legal risk named in point 4 of **Before sending** in [[Stopped-Payments]].
- *Choice: the limit.* The words of the law name no exception for two accounts of the same person, and they do not say either that the limit reaches a payment inside one bank. One Belgian bank leaves out moves between a person's own accounts. Question 158 in [[Owner-Choices]] puts this to the owner.
- *Choice: everything at MA.* No Moroccan text on the day or the time was found. One bank there gives such a payment the day of the operation (S856).

## How this fits the other rules

- [[Instant-Payment-Basics]] leaves a payment inside one bank out. This note uses only the steps that it names. INS-17 to INS-24, the instant service and the money of the bank there have no part in it.
- LIM-02 speaks of instant payments. LOC-04 says that a payment inside one bank is one of them for the limit. LIM-03 never applies, because no such payment stays without a result.
- [[Bank-Day]] keeps books for every calendar day. A payment on a Sunday therefore stands in the books of that Sunday and in the statement of its month. It changes no account at a service.
- If the payer denies the payment later, EXC-07 decides about the refund at BE and FR and EXC-11 at MA. EXC-12 in [[Payment-Exceptions]] says how the bank asks the payee for the money. A wrong account follows [[Wrong-Account-Payments]].
