# Settlement money

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note says how a bank keeps enough of its own money where payments settle, and what it does for customers when it has too little. Nothing here is approved. Sources and limits are in [[Settlement-Money-Evidence]], and public cases in [[Settlement-Money-Cases]].

For an ordinary payment between BE and FR in the first release, [[Bank-Day]] comes first. This note serves every other case and what those rules leave open.

**The main idea.** A bank promises its customers payments, but the services and FR settle only what the bank has already put there. A shortage is the bank's own problem. So the bank asks for money before it runs out, never blames the customer or the payee, and first keeps what must go back to somebody.

**Which rule comes first.** [[Clearing-Settlement]] is approved and stays as it is. It says when a service settles, queues or rejects, and that no money moves from one service to the other. This note adds no step at a service. [[Correspondent-Operations]] owns the check at FR, [[Bank-Own-Accounts]] the bookings and [[Operating-Day]] the comparison at a cut.

**Words.**

- A *place* is one of the balances from which a bank pays others. BE and FR have two, their positions at the ordinary and at the instant service. BE and MA also have one each at FR, their account there. FR has no place at BE or MA.
- *Cover* is the balance of one place, less every payment, return or answer that the bank has sent and that has no proven result yet, less the kept money, and at FR less the money that is blocked there under [[Money-Blocked-At-FR]]. *Kept money* arrived there and stands in suspense, because it may have to go back. If a part of it was used by mistake, that part is no longer kept. It only counts as something that must go back and has not been sent yet. When its return is sent, it counts as sent and no longer as kept. A reservation at the instant service belongs to a payment that was sent and is not taken off again.
- *Free money* is the cover, less what the bank has accepted, agreed or must send back and has not sent yet. A return with kept money is not taken off again. It can be below zero. The cover decides what can leave now, the free money when the bank asks for more.
- The *source* is the simulated giver of money. It stands for the bank's money outside the lab. The run says how it answers and declares each amount as a funding event.
- An *open day* is one of [[Clearing-Settlement]]. The *last decision maker* is the one of **When the rules leave a doubt** in [[Account-Lifecycle]].

| Rule | Condition | Proposed decision |
|---|---|---|
| LIQ-01 | A payment, return, answer or funding event changes a place, an order that will use it is accepted or ends unsent, kept money is credited, or a block at FR starts, changes or ends | Work out the cover and the free money of this place anew in the same durable step. Two orders never count the same euro. Never count money that is only expected, also not from a payment of the other bank at the same window. |
| LIQ-02 | A bank opens a place, or an open day begins | Set the low mark and the target under **How much**. |
| LIQ-03 | Free money, together with what was asked for and has not come yet, is below the low mark. Test it at each change under LIQ-01 and when the low mark changes | Ask the source for more without waiting for a person. Follow **Asking for money**. |
| LIQ-04 | The next day is no open day | Fill the places first. Follow **Before closed days**. |
| LIQ-05 | The source answers, or an expected amount does not come | Follow **What comes back**. |
| LIQ-06 | A customer orders a payment that is larger than the cover | Take the order. Follow **Orders during a shortage**. |
| LIQ-07 | A payment ends without success only because the bank lacked money | Give the customer's money back under the rule of the payment and tell the true reason. Follow **After a failure**. |
| LIQ-08 | The cover is not enough for everything that waits to be sent, or money must go back | Follow **What leaves first**. |
| LIQ-09 | The bank was restored from a copy, is closed, or has stopped a product | Follow **When the bank does not work normally**. |

## How much

1. *The busiest day.* For each place the bank takes the largest total that left it on one calendar day in the last 60 days. Payments that were not ordered, for example with stolen logins, do not count once they are reported. The bank also names a smallest value for each place. It counts if it is larger, or if there is no history yet.
2. *The low mark* is the busiest day. *The target* is twice that.
3. *Who changes them.* The software works them out at the start of each open day. If the busiest day would become more than twice the value of seven days before, or the first value of a newer place, the value of the day before counts until two operators have confirmed the new one. That is an open item with an alert, due on the same day. Otherwise a day on which money was stolen would raise the limit for the next day. A person can raise the values at once within that. Two operators are needed to lower them below the result of points 1 and 2.
4. A place without both values is an open item with an alert, and a test that needs them is inconclusive.

The values are proposals for a lab. They do not show how a real bank must plan its money.

## Asking for money

1. *How much.* The target, less the free money, less what was asked for and has not come yet. Nothing is asked for while the last two together reach the low mark. So a large order that waits is covered in full, and the orders behind it do not wait for it longer than needed.
2. *Who.* The bank's software asks by itself up to three times the target for one place on one day. If more is needed, it asks for what is left of that limit, and two operators confirm the rest. Neither can confirm alone, and neither can name another bank as the receiver. One of the reasons for the limit is that stolen logins could otherwise empty the source.
3. *What it says.* An ID of its own, the bank, the place, the amount, the time of the request and the expected time. The request is recorded before it leaves. If it must be repeated, the ID stays the same, and the source answers it once.
4. *When.* The source works on open days from 07:00 to 18:00, in the time of Brussels for all three banks. It answers a request within an hour if it gets it between 07:00 and 17:00. A request before 07:00 on an open day is expected at 08:00 of that day, every other one at 08:00 on the next open day. These are proposed values.
5. *Nobody moves money by hand.* The bank cannot take money from a place, move it to another one or add it. Too much money stays where it is and makes the next request smaller.

## Before closed days

1. On the last open day before one or more closed days, the target of the instant service and of the account at FR is the busiest day multiplied by the number of closed days plus two. That is one busiest day for each closed day and the usual target on top.
2. On that day the low mark of these two places is the target less one busiest day. So the bank asks in the morning, and asks again when much leaves during the day.
3. If the money asked for in the morning has not come by 15:00, an operator is alerted, so that people are still there to act. At 17:00, the last moment for a request of that day, the software tests once more.
4. From 18:00 on that day to 07:00 on the next open day the bank expects no money from the source, for any place. If a run declares a funding event in that time all the same, the service adds it as its approved rule says, and the bank uses it.
5. On a closed day the usual low mark counts again, and the software goes on testing. If the free money at the instant service is below it, the software records the request at once for the next open day, and the alert goes to the person who can be reached under question 78 in [[Owner-Choices]].

## What comes back

The bank compares each funding event with its request, by ID, place and amount.

| What happens | What the bank does |
|---|---|
| The amount comes as asked | Book it under OWN-03 and close the request |
| Less comes | Book it and close the request. The rest is a new request |
| More comes, or money without a request | Book it, because it is there. Alert operations and tell the source. Do not pay it back. Point 1 of **Asking for money** makes the next request smaller |
| The money came to another bank or another place | Until it hears of this, the bank that asked treats it as money that does not come. Then it closes the first request and in the same step sends a new one with a new ID, which names the first. The place that got the money counts it as money without a request, and that bank tells the source. The source tells the bank that asked that its amount went wrong, without naming the other bank |
| A second event has an ID that was already used, with another amount | The service does not add it, and operations are alerted. Two operators ask the source which amount was meant, and a missing part is a new request |
| Nothing comes by the expected time | Alert operations at once and repeat the request with the same ID. If nothing has come at the end of the open day, the last decision maker takes the case |
| The service was down when the money came | It counts only after the restart, as [[Clearing-Settlement]] says. The bank does not ask again for the same amount |

For an account at FR a funding event is booked at both banks. FR debits simulated funding and credits the deposit. BE or MA debits its account at FR and credits simulated funding once it has the proof from FR. FR does not lend the money, and one bank never learns the amount of another. This is the only way in which more than the first amount can enter these accounts, apart from payments.

## Orders during a shortage

The customer's own money is enough, so the shortage is no reason to refuse the order, to lower a limit or to stop the product. The software asks for money under LIQ-03. The warnings below compare the payment with the cover that it may use at that moment, also under **What leaves first**. They name no amount of the bank.

1. *Instant.* If the payment is larger than the cover, the screen says before the authorisation that the bank cannot settle this payment at the moment, that it will probably fail within seconds, and that an ordinary transfer is possible and when it arrives. If the customer still orders, the bank sends the payment at once. It may succeed, because money can come in at any moment. The bank never turns it into another kind of payment by itself.
2. *Ordinary.* Send it as SCT-03 says. It can wait at the service until its last window, and the request for money covers it. The customer hears nothing yet, because the payment can still be in time. If the service answers that it waits for lack of money and no request is open, the bank asks for money at once and alerts operations. At 12:00 on the day of a last window an operator looks at every item that still lacks cover.
3. *Through FR.* Do not send an instruction that FR would have to refuse, because that refusal is final. If the payment is larger than the cover, the screen says before the authorisation that it may leave later, and by which day the payee's bank has the money under UNF-01. If the shortage shows only after the authorisation, the customer gets the same words in a notice at once. Keep the hold and wait for money. A rate that was agreed under FX-03 stays. **What leaves first** decides about the order. If the payment has not left when its time limit passes, UNF-02 ends it.
4. *Not known.* If the bank cannot tell how much cover it has, it warns nobody and sends as usual. For a payment through FR it first asks FR for the balance.

Examples in [[Payment-Rules]], [[Business-Specifications]] and [[Corridor-Cases]] let FR refuse a payment of €100 because MA has €99.99 there. They show what FR does with an instruction that reaches it all the same, for example because MA did not know of a debit. They do not say that MA should send it.

## After a failure

1. SCT-04, INS-17, COR-02 or UNF-02 frees the money once.
2. The notice of INF-04, or of INF-06 if the order was never sent, says that the bank had too little money at the service or at FR, that the customer and the payee did nothing wrong, and what happened to the customer's money. If another restriction still holds the money, the notice does not call it free. It does not say only that “the other bank” or “the service” refused.
3. The bank asks at once whether the customer still wants the payment, and says from when it can settle, if the bank knows that. A new payment needs a new order. The bank never sends the old one again.
4. The bank opens a case for each such payment, and REVIEW decides without a complaint whether *Compensation* in [[Customer-Information]] applies, for example for a late fee or a worse exchange rate. At BE and FR a lack of own money is hardly an event outside the bank's control, but that is a reading. SCT-13 and SCT-14 keep their duties.
5. Three failures for this reason at one place within five open days, without those that a block at FR caused, go to the last decision maker, who raises the smallest value of LIQ-02 or records why not.

## What leaves first

1. *Kept money.* Money that arrived and cannot be credited yet is no cover for a customer's payment, so the bank asks for more in time and does not use it for what waits at the bank. Its own return can always use it. At the ordinary service a customer's payment can still settle first, because the queue there follows the order of receipt. The Return then waits for the money that was asked for.
2. *The order.* Payments and returns through FR, and agreed answers at the instant service, wait at the bank until the cover is enough. Whenever the cover changes, look at them by their last moment, the nearest first. If two have the same last moment, a return or an agreed answer goes before a customer's payment, and then the one received first. Send each item for which the cover is enough. One that is too large lets the next ones pass.
3. *The last day.* From the start of an item's last day, no item with a later last day may use cover that it still needs. Items whose last moments fall on the same day do not wait for each other. An item that another rule holds back, for example because the other bank is silent, keeps no cover.
4. *What this does not touch.* An instant payment of a customer is sent at once, because it has only seconds. A payment or Return at the ordinary service is sent when SCT-03 or SCT-06 says, also without cover. It waits in the queue there and would only lose its place if the bank held it back. While the other bank is silent or has failed, FBK-04 in [[Failed-Banks]] says when a Return leaves.
5. *Again.* If a return or an answer was rejected for lack of money, the bank sends a new one with a new ID as soon as there is enough, in the ordinary service for the next window.
6. *Looking ahead.* On the open day before its last day an operator sees every return and answer that is not covered. If there is still no money at 12:00 on the last day, the last decision maker takes the case. The day does not move.
7. *A failure for good.* If an agreed answer fails for good because the bank was short, this is not told as a refusal by the payee. The payer's bank gets the true reason outside the profile if no code fits, and the payee learns why the money is back.

## When the bank does not work normally

1. *Restored copy.* The software asks for no money until the bank has compared its requests with the list of the source and its balance with the service or FR. After that LIQ-03 goes on, and a request that the copy forgot is entered under its old ID. The balance that the service or FR states is the most that the bank can count on. SYS-08 decides which payments can be sent meanwhile.
2. *A closed bank.* Requests go on, because returns and refunds of a closed bank do. No order of a customer is taken.
3. *A stopped product.* The low mark stays, as long as payments can still arrive or must go back, see [[Withdrawn-Products]].
4. *A service that is down.* Its money cannot be used elsewhere. Payments without a result still count against the free money, also if the payer already has the money back under INS-18.
5. *FR is silent or has failed.* From the moment at which the bank records the silence, the software asks for no more money there, repeats no request and withdraws the open ones at the source. It starts again when FBK-09 allows new payments. [[Failed-Banks]] decides about the money and the payments that are left. In the same way FR books no money for a bank that it has recorded as silent (FBK-05). That bank closes its request when it learns of this.
6. *Blocked money at FR.* COR-11 in [[Money-Blocked-At-FR]] comes before LIQ-03 and LIQ-06. It says when the bank asks for no money and takes no order.
7. *A stop for another reason.* When a shortage ends, nothing opens that another rule has closed.

## Questions for the owner

[[Owner-Choices]] holds them with a suggestion each, numbers 116 to 118. They concern money on closed days, instant orders that the bank expects to fail, and moving money from one place to another.

## What stays open

- **What a warning shows.** A customer who tries many amounts can work out how much cover the bank has. The lab accepts this, because without the warning the same customer learns it from payments that fail.
- **Euros that MA earns.** They stay at FR and pay for later payments in the lab. Whether a Moroccan bank must sell them on the market, and how it buys euros, was not settled. MAD-13 speaks of the exporter's sale.
- **A mistake of FR.** If FR books a payment twice, [[Bank-Own-Accounts]] corrects it after an independent check, and [[Money-Blocked-At-FR]] says what the bank that lost the money gets at once. Until then the money is missing, and the rules above apply to the orders that wait.
- **A restored service.** [[Service-Recovery]] drafts what a service does about its items and positions after it lost its records.
- **The end of a place.** Money that is left when a bank leaves is question 75.
