# Money back when nothing proves that a payment arrived

Draft for owner review · 2026-12-31 · This rule says when a private customer of BE or FR gets the money of an ordinary payment back if nothing proves in time that it arrived. The owner picked the sentences between “ and ” on 31 December 2026, see [[Decision-Log]]. Every other sentence here is a proposal. SCT-23 is a careful result for a lab under [[Careful-Results]] and no statement about the law. G014 stays open, and a lawyer checks the rule before any real use. [[Report-And-Refund-Law]] gives the sources and both sides. The shared evidence and failure rules are in [[Business-Specifications]], the public examples in [[Missing-Proof-Cases]]. D, D+1 and B have the meaning of [[Ordinary-Transfers]].

| Rule | Condition | Result |
|---|---|---|
| SCT-23 | A private customer of BE or FR ordered an ordinary payment, and at B nothing proves that the payee's bank got the money or that the payment failed. Or such a customer withdraws an order before it counts as received | “This covers an ordinary payment that a private customer of BE or FR ordered and that was debited and sent. It applies when the business day after the receipt of the order has ended, and nothing proves that the payee's bank got the money or that the payment failed. An employee then gives the debited amount back once, at the latest on the next business day, with the day of the debit as its value date, also if the customer has not complained. The employee keeps the money back only for a reason that is written down: the proof has arrived by then, the customer gave a wrong account number, an event that the bank could not avoid stopped the payment, or another law forbids the refund. A fault at a bank or at the clearing service is no such event. If nobody has decided in time, the case goes at once to the last decision maker, who decides at the latest on the fifth business day after that. If no reason to keep the money has been written down by the end of that day, an employee gives the money back on the next business day without looking for one, unless the proof has arrived by then or another law forbids the refund. No money moves by itself. If it is proved later that the payee's bank got the money, the customer keeps the refund and the bank debits nothing by itself. It asks the customer for the money only if the payee was credited. If the money comes back, the bank keeps what it is still missing, and the customer gets the rest. Separately, an ordinary payment order of a private customer of BE or FR that was given after the closing hour or on a closed day can be withdrawn until it counts as received, also before anything is debited. The moment at which the withdrawal reaches the bank decides, even if the bank sees it only later. A freeze, another restriction, a suspicion and the rules on death and insolvency come first.” **Not legally confirmed (LR012 LR013).** |

## The days

1. *The start.* SCT-07 opens its case at B with its question and its alert. SCT-23 adds no second case. It tells the decision maker of that case what to decide.
2. *The day for the refund.* It is the first business day after D+1, until that day ends. D and D+1 follow the shared calendar of [[Ordinary-Transfers]]. For every later day in this note the business days of the payer's bank count, as in [[Counting-Periods]].
3. *Nobody decides.* When that day ends without a decision, the case goes at once to the last decision maker, as **When the rules leave a doubt** in [[Account-Lifecycle]] names that person. The fifth business day after it is the last day for the decision.
4. *After the last day.* If no reason is written down by then, an employee gives the money back on the next business day. Before the booking the employee looks only at two things: has the proof arrived, and does another law forbid the refund.
5. *Who moves the money.* No program decides, and no program books. A program may show the days, remind people and pass the case on. If nobody books, the bank owes the money and is late. That is an incident, and the case goes to the management on each business day until the money is booked.

| Example with every weekday open | Day |
|---|---|
| Order received and debited, D | Monday |
| D+1 ends without proof | Tuesday |
| Money back, or a written reason | Until the end of Wednesday |
| Last day for the last decision maker | Wednesday of the next week |
| Refund without looking for a reason | Thursday of the next week |

## A reason to keep the money

- *Written down* means the reason, the fact that shows it, who decided and when. It counts if it is written down by the end of the day for the refund. If nobody has decided by then, it still counts until the end of the last day for the last decision maker. A doubt, a wish to wait for the service or many cases at once is no reason.
- *The proof has arrived.* It must show that the payee's bank got the money, also if it got it late. SCT-14 then says what the bank owes for the delay.
- *A wrong account number.* The bank shows that the customer gave it. At BE it also shows whether an automatic check of the number was possible and what it showed. If a check was possible and nobody made it, this reason does not hold until a person has settled who answers for the wrong number. The owner's words do not name this limit. It rests on the reading of Belgian law in [[Ordinary-Liability]], and the owner is told of it before SCT-23 is approved.
- *An event that the bank could not avoid.* The bank shows the event, that it was outside the banks and the clearing service, and that it stopped this payment.
- *Another law.* The record names it. A restriction on the account alone does not forbid the refund. ACC-26 credits the money, and the restriction then covers it.
- *Tell the customer* on the day of the decision that the bank keeps the money, why, and how to complain, unless a law forbids it. The owner's words do not name this.
- *A new fact* opens the decision again at once. If the reason falls away, the money goes back at the latest on the next business day.

## The refund and what follows

1. *Book* as SCT-18 says: once, the whole debited amount, against an exposure of the bank, with the value date of the debit. A repeated decision or a restart books nothing more. If the customer already has the money of this payment back under any rule, no other rule pays it again. The employee looks for that before every refund. This holds in both directions between SCT-23 and EXC-07.
2. *Tell the customer* on the same day that the money is back because nothing proves the arrival, that the search goes on, and that the bank may ask for the money if the payee was credited.
3. *The search goes on.* The questions of SCT-21 and SCT-07 do not end with the refund.
4. *The proof comes later.* The customer keeps the money, and the bank debits nothing by itself. If the payee was credited, the bank asks for the money as UNF-06 says. If only the payee's bank got it, the bank asks that bank and not the customer. While nobody knows whether the payee was credited, the bank does not ask the customer either. It puts the question to the payee's bank under UNF-06.
5. *The money comes back.* It first covers what the bank is still missing. The customer gets the rest.
6. *The payment failed after all.* No money left the bank for good, and SCT-18 clears the payable against the exposure. The customer gets nothing more.
7. *Nothing is ever proven.* If not even the arrival at the payee's bank is ever proven, the exposure stays, and the case goes to EXC-13 in [[Payment-Exceptions]] for a day on which a person decides about it.

## Withdrawal of an order given late

1. *Which orders.* An order after the closing hour or on a closed day, until the moment at which it counts as received.
2. *Which time counts.* The moment at which the withdrawal reaches the bank in any way that [[Branch-Orders]] names. The bank records that moment and also when somebody saw it.
3. *Not sent yet.* The order ends, the hold is lifted once, and nothing is debited.
4. *Already sent.* The payment had no consent, and EXC-07 gives the money back with its own times. The days of SCT-23 do not apply.
5. *Who withdraws.* If it is not clear that the person may withdraw, SCT-02 holds the order until that is decided. SCT-23 says only that a withdrawal in time counts.

## Who is not covered

A private customer is a person who ordered the payment for private purposes. SCT-22 stays the rule for these, and an employee decides without these days:

- companies and other business customers, because they can agree on other terms, and a sole trader who pays for the business
- a payment for which a restored copy of the books still shows a hold and no debit

A payment with MA follows the rules in [[Unfinished-Payments]] and, once the payee's bank is proven to have the money, UNF-09 in [[Morocco-Lab-Choices]].

A failure that is proven is not covered either. SCT-04 gives that money back at once.

## How this fits the other rules

- **No approved rule or example changes now.** No release carries out SCT-22 or SCT-23. Both release lists name SCT-22 only as a case that the bank recognises and hands to a person. A bank that does not use SCT-23 leaves the decision to that person, as before.
- *Four examples.* In [[First-Payment-Cases]] one run of the case with a complaint and the case with only an alert let the decision maker say that the money is not due yet. The two cases with a withdrawal leave open whether it counts. They describe a bank without SCT-23, and [[First-Case-Runs]] plays all four in the first release. There an employee may still decide otherwise than the owner chose for SCT-23. A release that takes SCT-23 has to change them. The approved rules beside them then need a new review and the owner's approval.
- *The approved sentence* “A program never decides from a missing proof alone whether the bank must pay” stays true. The owner's choice sets the result, and an employee books it.

## What the owner was told

The card and OQ008 in [[Owner-Questions]] named these risks among others. The bank pays twice if the money did arrive, and can lose it. After a fault at the service that can be many payments, and nobody has set a highest amount. The bank may pay earlier than the law asks, because the EU court has reasoned for a similar case that a customer must report first. After the last day a customer who gave a wrong account number can get money that the bank did not have to pay.

## What stays open

- *The law.* No text or ruling says whether missing proof alone is enough at BE or FR. A judge checks the days and the booking and calls the legal part inconclusive.
- *A highest amount* for a day with many cases. The owner can add one.
- *Interest and charges* if the bank is late. SCT-14 names the claims, and nobody has worked them out for these days.
