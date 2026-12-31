# The daily limit and an instant payment without a result

Draft for owner review · 2026-12-31 · These two rules say what the payer's bank at BE or FR does with the customer's daily limit for instant payments, above all while a payment has no result. The owner chose their content on 31 December 2026, see [[Decision-Log]]. LIM-03 is a careful result for the lab under [[Careful-Results]] and no statement about the law. G002 stays open. [[Instant-Limit-Law]] gives the sources and both sides. The shared evidence and failure rules are in [[Business-Specifications]], the public examples in [[Open-Payment-Limit-Cases]]. T is the receipt of the order by the payer's bank, as in INS-15.

| Rule | Condition | Result |
|---|---|---|
| LIM-02 | The customer has set a daily limit for instant payments at BE or FR | All instant payments from one account share one daily limit, whatever app, website or branch the order comes from. An ordinary transfer does not count. A payment counts for the calendar day on which the bank received the order, in the local time of BE and FR. A result that arrives on a later day changes nothing in the limit of that later day. ENT-05 says which version of the limit an order meets. A limit per payment and an account without a limit do not use this rule |
| LIM-03 | An instant payment from BE or FR has no result at T + 10,000 ms | *The limit.* The bank counts an instant payment that has no result after ten seconds toward the daily limit of its day, as it did before. After a success it goes on counting it. As soon as a failure is known, it stops. It refuses an instant order that would exceed the limit. If the order fails only because of the open payment, the bank says so at once. It always says how to raise the limit, and a new limit counts at once unless the customer has chosen a delay. *The money.* After ten seconds without a result the bank makes the money usable again and places no new hold for that payment, whatever the contract says. If the payment turns out to have arrived, the bank debits nothing by itself and asks the customer for the money. Not legally confirmed (LR001 LR002 LR003 LR004) |

## How the two rules work

1. *What counts.* Count each instant payment once on its day, from its acceptance until its failure is known. That covers a payment that waits for its result, one without a result and one that succeeded. A repeated message changes nothing.
2. *Test.* Add the new order to what counts. If the sum is equal to the limit or below it, the limit allows the order. The test and the reservation are one step (ENT-05), so two orders at the same moment cannot use the same room.
3. *Refusal.* Refuse before acceptance, hold nothing and tell the customer at once. If the order would fit without the payment that has no result, the message says so and names that payment. It always says how to raise the limit.
4. *A failure.* INS-19 says when a rejection ends the payment. From that moment it no longer counts. An order that was refused before is not sent by itself. The customer can order again.
5. *A late success.* It goes on counting for the day of the order and for no other day. INS-19 and UNF-06 say how the bank tells the customer and asks for the money.
6. *Another hold.* A hold for another payment, a freeze or an attachment has its own rule. LIM-03 excludes only a new hold for the payment without a result.

## What the owner was told

The customer's own limit always holds, and the money stays usable. A customer can be refused for a payment that never happened. The European Commission expects that a customer without a result can pay again, so a court could decide that the open payment does not count. The bank then answers for a refusal without a valid reason. If the first payment arrived and the customer has spent the money and does not pay, the bank loses the amount.

## How this fits the other rules

- LIM-01 in [[Payment-Rules]] stays the experiment that compares RETAIN and RELEASE. LIM-03 matches RETAIN with the scope ACCOUNT. No run is approved.
- A bank that uses LIM-02 and LIM-03 needs no decision by REVIEW under **Limit use** in [[Instant-Result-Basics]].
- New EU rules, signed but not yet in force, will let a higher limit count only after four hours, unless the customer changed that or opted out. Then LIM-03 needs a new text.
