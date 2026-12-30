# Ordinary euro transfers

Research draft · 2026-12-30. Both R1 directions, direct single electronic EUR, no fee or FX. All hours, tie breaks, journals and alarms are fictional. D is the deemed receipt day. D+1 means the following open day. B is the first instant outside D+1.

These rules follow one ordinary payment from the moment it has passed the gates of [[Payment-Entry]] until it has ended. It ends with the credit for the payee, with money back for the payer, or with an order that was never sent. Apply the shared evidence and failure rules in [[Business-Specifications]]. Public cases are in [[Ordinary-Payment-Cases]] and [[Ordinary-Cases]], sources in [[Ordinary-Evidence]] and [[Ordinary-Liability]]. Nothing here has been executed.

**Words.** *Placed* is the moment at which the bank recorded the authorised order. The *last window* of an order is 16:00 on D+1. *Held* money is still on the account, but the payer cannot use it. The *payable* is what the payer's bank owes the service after the debit. An order is *sent* at the one step of SCT-03 that debits the payer and stores the instruction. *Suspense* is money that the payee's bank has and cannot credit.

## External constraints

| Rule | Trigger | Required result within scope |
|---|---|---|
| SCT-08 | Payer bank receives a direct order | No earlier debit. Non-business days shift receipt to the next business day. Disclose any near-close cut-off for deferral. Respect irrevocability on receipt subject to legal and agreed exceptions. Distinguish an agreed future start with its preceding business day withdrawal right from internal deferral. |
| SCT-09 | Originator bank preparing an instruction | Verify authenticity, sufficient information, IBAN format and plausibility and requested BIC. Debit on or after D before sending. |
| SCT-10 | Valid electronic transfer | Credit the payee bank by end of D+1. Immediately make funds available to an eligible payee on bank credit, credit value date no later than that business day. Debit value no earlier than actual debit. Supply agreed details. |
| SCT-11 | Interbank rejection before settlement | Clearing sends a reasoned original-path Reject with original references and amount, preferably same day and by the next banking business day after rejection. Absent repair and resend within execution time, inform and recredit on agreed timing subject to remedy duties. |
| SCT-12 | Cannot apply funds after settlement for a valid reason | Beneficiary bank sends Return and original funds together through clearing within three banking business days after settlement, original path absent contrary agreement. Origin credits on agreed timing and supplies details. Voluntary send-back after credit needs a new transfer. |
| SCT-13 | Payer bank refuses execution | Respect agreed conditions and legal prohibitions. Notify by agreed means at earliest opportunity within execution deadline, including reasons and correction procedure where possible unless disclosure prohibited. Treat refused orders as unreceived for Articles 83 and 89. A downstream funding failure does not retroactively erase accepted execution duties. |
| SCT-14 | Direct non-execution, defective or late execution | Require the payer bank to demonstrate timely receipt by the beneficiary bank to shift responsibility. Check notice, identifiers and exceptions in [[Ordinary-Liability]]. Apply full-principal transfer in this fee-free model. On request trace non-execution or defective execution immediately for free and report. Where payer bank liable refund without undue delay and restore as applicable with value no later than debit. Where payee bank liable make available immediately with correct value. On payer bank request correct late credit value to no later than timely value. |

## From the order to the sending

| Rule | Condition | Action and result |
|---|---|---|
| ENT-10 | An ordinary order has passed the eight gates | Test the limit of the bank for one order first and the available money second. The first test that fails gives the result, REVIEW, BANK_LIMIT or INSUFFICIENT_FUNDS, and nothing is held. If both pass, accept the order. One durable step records the acceptance, the time of placing, D and one hold for the full amount. |
| SCT-01 | The order was placed on an open day before 16:00 | It counts as received when it was placed. D is that day. From then on the payer has no right to withdraw it alone. |
| SCT-02 | The order was placed at 16:00 or later, or on a closed day | It counts as received on the next open day at 09:00, and D is that day. Hold the money at once, show the payer the later day, and debit nothing before D. If the payer asks to withdraw, follow **Withdrawal**. |
| SCT-03 | The order counts as received | Send it as soon as every check in **Before sending** passes. In one durable step end the hold, debit the deposit, credit the payable, and store one instruction with its last window, then release one durable pacs.008 for delivery. That step is the sending, and it happens at most once for an order. While a check does not pass, nothing is sent and the hold stays. At the last window follow **When an order can no longer be sent**. |

**The limit of the bank.** A bank has either recorded that it has no limit for one ordinary order or a positive amount in EUR with a version and the time from which it counts. An order for exactly the limit passes. If the setting is missing or ambiguous, the result is REVIEW. The version in force when the order was placed counts. There is no daily limit in this set. The limit of a person who acts for the holder is tested before, see [[Account-Mandates]].

**Order of orders.** Orders that share an account are tested one after the other in the order in which the bank recorded them. If two orders of €150 meet €200, the first is accepted and the second gets INSUFFICIENT_FUNDS. Orders that count as received at the same moment are sent in the same order.

**Crash at the acceptance.** If the step of ENT-10 was not recorded, there is no hold and no accepted order, and MSG-02 says what the bank answers. If it was recorded, a retry finds it and holds nothing more.

### Before sending

| Check | Passes when | Otherwise |
|---|---|---|
| Stops | No alert or stop that must be settled before sending is open. **Checks that stand in another note** lists them | [[Stopped-Payments]] says what follows and what the payer may be told |
| Right to order | Nothing puts in doubt that the person had the right when the order was placed | REVIEW. Somebody who loses the right later has still given a valid order, and the loss is no withdrawal |
| Withdrawal | The payer has not asked to withdraw, or it is decided that the request does not count | **Withdrawal** |
| Account | It is open, and neither a bank block of debits nor a legal restriction is recorded for it, its holder or the money | REVIEW. [[Account-Lifecycle]] has drafts that would let some of these orders go on or end at once. They are not part of this set |
| Route | CFG-02 still passes for this direction | The order waits and is sent as soon as the route is open again. A missing flag also alerts operations |
| Record | The order, its hold and its history can be read | REVIEW |

All of them are read in the step of the sending itself, so that nothing can change in between. If a restriction and the sending meet, the one that the bank recorded first counts. The bank does not test its limit, the money or the name of the payee again. The hold has reserved the money, and the order keeps the terms that the payer authorised. A waiting order moves neither D nor the last window nor B.

**When to send.** The bank sends at once and never waits for a later batch of its own. An order that counts as received at 09:00 is normally sent just after the 09:00 window and settles at 12:00.

**Withdrawal.** Until the sending, the payer of an order under SCT-02 may ask to withdraw it. Record the request with its time and channel, the agreed terms and the time limit that the payer had been told. Nothing is sent from then on until it is decided whether the request counts.

- *It counts.* End the order and lift the hold once.
- *It does not count.* The order goes on with the same D.
- *Nobody has decided yet.* Escalate at once, and look again at once whether the money may stay held. The time does not stop. [[Transfer-Recovery]] says who decides.

A request that the bank recorded after the sending stops nothing. The bank reviews it at once against the time at which it really arrived. Which of the two the bank recorded first decides what the program does and not who is right in law.

**When an order can no longer be sent.** After its last window the service would reject the item. If the order is still not sent then, the bank never sends it.

1. It ends the order once as not executed, lifts the hold and tells the payer so, with the reason if it may be told. An order that a stop holds is not ended here. **How a stop ends** in [[Stopped-Payments]] ends it.
2. If a bank block or a legal restriction is there, it goes on for the money, which is a part of the balance again. If a legal restriction is there, **Limit** in [[Account-Change-Basics]] decides whether the hold may be lifted.
3. If the bank or the service caused the delay, this is no refusal under SCT-13. The bank opens a review at once of what it owes the payer for the missing payment.
4. If the bank was down at the last window, it does all this first after the restart, with the state as of the last window.

**After a crash.** A stored instruction that is proven not to have left the bank is delivered after the restart if its last window has not passed. **A restriction after the sending** names the exception. An instruction whose delivery is uncertain is not sent again under a new ID. SCT-21 asks for its state. If it is proven that nothing has left and nothing can still leave, the bank moves the payable back to the deposit once, as SCT-04 does.

**A restriction after the sending.** ACC-25 applies. If a legal restriction is recorded while it is proven that the instruction has not left the bank, the delivery waits for the decision under **Limit** in [[Account-Change-Basics]]. If nobody has decided by the last window, nothing leaves any more, and the payable goes back to the deposit once under ACC-26. A bank block or a request to close does not stop the delivery.

## From the sending to the end

| Rule | Condition | Action and result |
|---|---|---|
| SCT-05 | The service has settled the item | *Payer's bank.* On the verified advice debit the payable and credit the settlement asset. The payer sees that the bank of the payee has the money. *Payee's bank.* On the item with its settlement ID debit the settlement asset and credit the payee's account at once, with the day of the settlement as value date. The payee can use the money at once. A restricted account follows ACC-27. If the account cannot be credited, the money goes to suspense, see **Which money goes back**. |
| SCT-04 | The service proves that it rejected or cancelled the item before the settlement | Apply PRF-03. Check issuer, path, item, amount, reason and that nothing has settled. Then at once debit the payable and recredit deposit once, with the value date of the original debit. Tell the payer once, and close any open question. A restricted or closed account follows ACC-26. If the bank had already given the money back, or two results contradict each other, SCT-18 applies. |
| SCT-06 | The item has settled, and the payee's bank cannot credit it, because it does not hold the account number, the account was closed before the settlement, or ACC-27 sends the money on the return path | Credit suspense instead of the account. Send one Return of the full amount as soon as this is known. When it has settled, debit suspense and credit the settlement asset. The payer's bank debits its settlement asset and credits the payer at once, or follows ACC-26 if the account is restricted or closed. Money that the payer already has back clears the exposure under SCT-18 instead. |
| SCT-21 | A question is due under **Asking for a missing result** | Ask the service for this item by its original references, compare the answer with the bank's position that the service states and follow the table there. Never send the payment again and move no money because an answer is missing. SCT-07 still applies at B. |
| SCT-07 | B has come, the payment was sent, and neither the settlement nor a failure is proven | Open one overdue case. Ask the service for the item, alert operations and start to assess at once what the bank owes the payer, without waiting for an answer. Record a complaint, a dispute and a request to trace each by itself. Silence and answers without a result leave the case open. If it is still open 24 elapsed hours later, send one more alert. An alert moves no money. |
| SCT-18 | It is established that the bank must give the money back while the result is still unknown, or the bank has already given it back | Credit the payer at once and only once, against an exposure of the bank, with the value date of the original debit. ACC-26 applies to a restricted or closed account. Money that comes back later reduces the exposure instead of paying twice, see **After the money was given back**. The bank takes nothing back by itself, and it blocks nothing for this. |

**What the payer sees.** While the item is under way, the payer sees that it was sent and that its result is not yet known. After the settlement the last state is that the bank of the payee has the money. No message in this service reports the credit itself, so the bank does not say that the payee was credited. A missing report of the credit alone starts no question, no trace and no alert. A trace starts at once if the payer or the payee says that the money is missing, if a Return arrives, if two records contradict each other, or if the settlement was proven only after the case of SCT-07 had opened.

**Which money goes back.** An account that was still open at the settlement was entitled to the money. If it was closed before the bank booked the credit, the money belongs to the former holder under ACC-26 and does not go back. If a legal restriction covers or could cover the money in suspense, nothing goes back, and the case goes to REVIEW. [[Account-Lifecycle]] has a draft for it.

**Return.** Its last window is 16:00 on the third open day after the settlement. The reason is a true one that PRF-03 allows. Suspense is debited only when the Return has settled. If it is rejected for lack of cover, the money stays in suspense, an overdue case opens, and the bank sends a new Return once it has cover. The payer's bank matches a Return to its original and never credits more than the payer was debited and has not yet got back. Anything else goes to suspense and to REC-07.

### After the money was given back

| What is proven later | What the bank does |
|---|---|
| The service rejected or cancelled the item | Clear the payable against the exposure. Nothing more for the payer |
| The item settled | Clear the payable against the settlement asset. The exposure stays open, and the payer keeps the money. [[Unfinished-Payments]] has a draft on how the bank may ask for it |
| The item settled and then came back | The money that came back reduces the exposure instead of paying twice |
| The rejection that led to the credit was false, and the item settled | The settlement stands. Debit the exposure and credit the settlement asset. The payer keeps the money |
| Two results contradict each other, and nobody has settled yet which one is true | REC-07 at once. Nothing is posted from either of them |

If the item is still unknown, the exposure is an account of its own and the payable stays. If the payer has spent the money, no hold and no overdraft follows. If the account cannot take a credit at all, the debt to the payer stays recorded, and somebody is asked at once to find another way to pay. Record separately whether the credit was a mistake, what is still owed and which way to claim it, if any, is allowed.

## Asking for a missing result

This is SCT-21. It covers an original that was sent and for which the bank has no proof that it settled, was rejected or was cancelled. A Return follows SCT-06. Each question follows the **Outgoing inquiry sequence** in [[Message-Contracts]].

1. *Times.* The first question is due 30 minutes after the first window at or after the sending. If no window is left for the item, it is due 30 minutes after the sending. The next ones are due 30 minutes after each later window of the item. After its last window, or if none was left, one is due every hour until B. The service can run a missed window late on the same day, so an answer can still appear in the evening.
2. *Investigation.* When the first question is due, the bank opens one investigation of the item and stores the question with its ID there before it sends it. Opening it raises no alert. If it is still open after 24 elapsed hours, REC-08 alerts operations once.
3. *It is not proven that the question arrived.* At the next due time the bank sends the same question again with the same ID. This assumes that the service removes duplicates and answers a repeat with what it knows then. If it does not, the assigned operator acts as the sequence says. An answer also proves that the question arrived.
4. *The question arrived, and there is no answer or no result yet.* The bank asks nothing more by itself. At the next due time it gives the assigned operator the task to request one further linked question. If the operator has not done so by the due time after that, the task escalates.
5. *After a restart of the bank.* One question or one task at once for all due times that were missed.
6. *End.* Proof of a result ends the questions and closes the investigation. At B, SCT-07 opens its overdue case with its own alert and its own 24 hours. The investigation moves into that case with all its questions and answers and stays unresolved there. It raises no further alert of its own. If no earlier question is proven to have arrived, SCT-07 sends the same one again, or the first one if none was due yet, and repeats it every hour until it is proven to have arrived. If one has arrived, the assigned operator requests the linked one at once. Due times that were set before B lapse.
7. *Sent at or after B.* The review of the missing payment is open already. One question is due 30 minutes after the sending and belongs to that review. The assigned operator decides on any further one.
8. *Counting.* The public cases of SCT-07 in [[Ordinary-Cases]] count only its overdue case, the question from B on and the alerts of that case. Questions, tasks and the alert of an investigation before B are extra and are counted here.

The service answers with its record of the item and the bank's position. The bank's own books cannot confirm a settlement that it has not booked yet. The question is an inquiry record under MSG-05 between the bank and the service, not a message under PRF-02. The 30 minutes and the hour are proposed values. Until there is proof, the payer sees that the payment was sent and that its result is not yet known.

| Answer | What the bank does |
|---|---|
| Settled, and the change of the bank's position at the service agrees | SCT-05 |
| Rejected before settlement | SCT-04 |
| Cancelled before settlement | SCT-04, also if the bank did not expect the answer. [[Transfer-Recovery]] says when a bank asks for a cancellation |
| Still waiting in the queue | Record it and go on with step 4 |
| Received but isolated, so that it has no result yet | Record it and alert operations at once. It is neither waiting in the queue nor rejected. Go on with step 4 |
| No such item | Alert operations at once. Deliver the stored instruction if it is proven that it has not left the bank and its last window has not passed. It is no proof of a failure. Go on with step 4 |
| The answer does not agree with the bank's position at the service or with an earlier proven result | REC-07. Post nothing from either of them alone |
| None | Record it. Go on with step 3 or, if the question is proven to have arrived, with step 4 |


## Checks that stand in another note

Before SCT-03 sends an order, SUS-04 looks for signs of crime money, SUS-02 covers an alert on the bank's own customer and SUS-12 compares the other party with the freeze lists. While such an alert is open, nothing is sent. **Before sending** in [[Stopped-Payments]] says what follows a suspicion, and its time limit still counts. At the payee's bank a name alert on the payer keeps the money in suspense until it is settled under SUS-12. An alert on the payee under SUS-02 or a sign of crime money under SUS-05 does not stop the credit of SCT-05. Those rules say whether the money can be used. The matrix cannot list SUS-04, SUS-05 and SUS-12 for SCT-03 and SCT-05, because they themselves build on ordinary transfers. SUS-02 does not, but it also covers payments at MA and would bring in the open gap G003, so it is named only here. The readiness report therefore does not show them, and whoever builds or judges SCT-03 and SCT-05 must read them there.

## Calendar and records

Use a unique posting role for each application, payable clearance, customer remedy and reverse movement. Do not consume the same principal twice. No repair and resend in this slice. Use a frozen shared Monday–Friday calendar excluding recorded closures, Brussels and Paris local dates with aligned windows. Require coverage through recovery and preserve zone version. Missing coverage means REVIEW, never invent a date or reset a timer. End of day excludes next midnight. Scheduled events use occurrence time for timeliness and the receiving bank’s durable receipt sequence for knowledge. Recover missed timers against history as of their due time. Record late operation explicitly.

**What is known at B.** A failure that the bank knows by B needs no case under SCT-07. A proof that arrives before B or exactly at B prevents the alarm. The credit at the payee's bank must have happened before B to be in time. A later report of an earlier credit does not erase the alarm. It answers the question of the delay by the real time of the credit.

**Refusals.** Under SCT-13 tell the payer promptly on the agreed channel, with the first reason that may be told, how to correct it and at the latest within the legal limit.

**Records.** OPS-01 to OPS-09 in [[Operational-Evidence]] apply to every rule here, above all from placing to sending and to SCT-07 and SCT-18 with their assessments, alerts and postings.

- For an order, keep the time of placing, D, what the payer was told, any request to withdraw, each check before the sending with its result, and the time of the sending.
- For SCT-07, keep the time limit, its source, the amount, the real time of the credit at the payee's bank and the time at which its proof arrived. A confirmation that the item was sent and a correct debit do not prove that the other bank got the money.
- Keep when the payer first knew of a problem, what the payer was told, reported and asked for, with channel and time. A payer can report a defect and ask for a trace in one message. A trace that the payer asks for is free, starts at once and ends with an answer, also if the bank was already asking for itself.
- Assess again at each material fact, and record who decided, why and when. Never delay a credit that is due for a form, for the next alert or for the result of the service. A program never decides from a missing proof alone whether the bank must pay.
- For a payer at BE, record whether an automatic check of the account number was possible and what it showed, before the bank relies on a wrong number as a defence. Other claims of the payer for charges, interest or damage stay open.

If one of these records is missing, a judgment that needs it is inconclusive. That changes no duty of the bank.

## Sources and choices

The sources settle the seven rules under **External constraints**. These points are choices of this lab:

- the cut-off at 16:00 and the receipt at 09:00 on the next open day
- the tests in the order limit of the bank, then money
- to send at once and not in batches
- to keep an order that finds its route closed until the last window instead of ending it at once
- not to test limit and money a second time
- to end an order that was not sent by the last window
- the settlement as the last state that the payer sees
- the 30 minutes, the hour and the 24 hours for questions and alerts
- the exposure account and the way it is cleared.
