# Sending and receiving an instant payment

Draft for owner review · 2026-12-31 · These five rules say how an instant payment of €0.01 or more goes from a customer of BE to a customer of FR, or the other way, until the payer's bank has a result. What the payer's bank does with that result stands in [[Instant-Result-Basics]]. What the instant service does stands in the approved rules CLR-03 to CLR-06 of [[Clearing-Settlement]] and is not repeated. The shared evidence and failure rules are in [[Business-Specifications]], the public examples in [[Instant-Payment-Cases]] and the sources in [[European-Credit-Transfers]]. Everything here is a local proposal for the fictional banks, and it grants no legal clearance.

**Words.** *T* is the millisecond at which the payer's bank received the order. All times count from T, on the one clock of the run. The scheme sets five seconds as a goal and nine as the last moment for the result. This note records both as *targets*. *Usable* means that the payee can spend the money. The *question* is the message with which the service asks the payee's bank whether it accepts, and the *answer* is an acceptance or a refusal. The *proof of the credit* is a record of the payee's bank that repeats its acceptance and names the settlement ID, the account reference, the time at which the money became usable and the reference of the booking. A payment *may have left* if nobody can prove that its instruction never left the payer's bank.

**Not covered.** A payment between two accounts of the same bank, a payment to or from MA, orders for a later date, packages, orders through another provider, fees and money going back.

| Rule | Condition | Result |
|---|---|---|
| INS-20 | An authorised instant order reaches the payer's bank, at any hour of any day | Record T. It never changes, whatever happens later. Go through **Before sending** without a pause. If every step passes, hold the amount once, show the hold to the payer at once, store one instruction that carries T, and send it at once. If a step fails, send nothing and tell the payer at once. If there was already a hold, lift it once and free the limit in the same step, unless an opposition of the authority keeps the hold. Never wait for a business day, never make an ordinary payment of it, and never send it a second time as a new payment |
| INS-21 | A payment has left or may have left, T + 5,000 ms or T + 9,000 ms has passed, and the payer's bank has no result | Record each missed target once, also if the payment succeeds later. Nothing else follows from it. The hold stays, the payer is told nothing yet, and the bank neither ends the payment nor sends it again. At T + 10,000 ms INS-18 applies |
| INS-22 | The question about an instant payment reaches the payee's bank | Go through **Before the answer** and store one answer before sending it. Accept only if the bank can credit the money at once, and if the answer can still reach the service by T + 7,000 ms. Otherwise refuse at once with a true reason. Credit nothing on the strength of its own acceptance. The same question again gets the same answer |
| INS-23 | The payee's bank has accepted, and the service confirms the settlement to it | In one durable step book the money in once and make it usable at once, unless a legal restriction or a holder event says otherwise. The value date is the date of that credit. The payee can see the money at once. If it is usable, store the proof of the credit in the same step and send it to the payer's bank through the service at once, by T + 10,000 ms. Send it again until its delivery is proven, also after a crash. If the credit or the proof is later, record the missed limit, credit all the same with the true date, and send no money back. Without the confirmation credit nothing and follow **No word after an acceptance** |
| INS-24 | A payment has left or may have left, T + 9,000 ms has passed, and the payer's bank has no result | It may ask the service for the result. If it has not asked by T + 10,000 ms, it stores one inquiry in the same step in which INS-18 lifts the hold. The case opens with the inquiry. Lifting the hold and telling the payer never wait for the inquiry or its answer. Whoever gets the inquiry follows **Who answers an inquiry**. Silence is never a result, and no inquiry sends the payment again |

## Before sending

1. *Gates.* Go through the eight gates of [[Payment-Entry]] under ENT-01. They hold the range of the amount, the check of the payee, the consent and the rule for a repeated order.
2. *What changed since T.* If a block of debits, a restriction, the end of the account or a holder event was recorded since T, the result is REVIEW. An instant order cannot wait, so MSG-02 closes it as not executed. If the route has closed (CFG-04) or durable proof shows that the payee's account is closed (ACC-07), refuse the order. An alert on the payer's name that is open now also refuses it at once (SUS-02), whenever it was raised. Nothing is held in any of these cases.
3. *Limits, then money.* First test the limit of a person who acts for the holder, see [[Account-Mandates]]. Then test the customer's own limit under ENT-05, and a daily limit also under LIM-02. Then test the available money under ACC-02. The first test that fails gives the reason, and a refusal because of the customer's own limit says how to change it. This note sets no limit of the bank itself. A lack of the bank's own money at the service is no reason to refuse. **Orders during a shortage** in [[Settlement-Money]] says when the payer is warned beforehand (question 117).
4. *Accept.* If all tests pass, one durable step records the acceptance, the use of the limit and one hold for the full amount.
5. *Names and signs of crime.* [[Stopped-Payments]] decides about an alert on the payer that is recorded only after step 4 (SUS-02), about a sign of crime (SUS-04) and, at FR, about the comparison of both names with the French list (SUS-12). It also says how long a check may last. A check that has not finished by then counts as not cleared, and the order is refused. If the authority has opposed this payment, that comes first: nothing is sent, and the hold stays until the opposition ends, also after T + 10,000 ms. The order can never leave after that, so at the end of the opposition the bank refuses it and lifts the hold once, unless a decision of a court or prosecutor says otherwise. Until then the payer hears only that the order has not been executed yet. Nobody compares the names of an instant payment with the EU lists while it runs, as SUS-01 says.
6. *Last look.* Look again, now that the order is accepted. A closed route, proof that the payee's account is closed, an open alert on the payer or a recorded suspicion ends the order. Lost authority follows CFG-06, a legal restriction or a bank block ACC-09, and a holder event ACC-29. If the bank has ended the account, ACC-31 applies. If the holder has closed it, **Unsent when the holder closes** in [[Account-Lifecycle]] does.
7. *Store and send.* Store the instruction and then send it. The payment counts as sent when it leaves the bank. From then on it can only be traced. If the instruction could not leave at once, for whatever reason, go through step 6 again directly before it leaves. An event of step 6 that is recorded while it waits ends or stops it in the same way.

**An order that cannot leave in time.** This part serves every instruction or accepted order that is proven not to have left, whatever the reason: a crash, a line that is down, or a decision that step 6 waits for. If it can no longer reach the service before T + 7,000 ms, it is never sent, because the service would reject it. In one step, at once and at the latest at T + 7,000 ms, the bank refuses the order, lifts the hold and frees the limit. It tells the payer at once that the payment was not executed, and gives the reason as far as it may be told. What the payer may do with the money follows from the rules of step 6. An opposed payment keeps its hold as step 5 says. If the bank has ended the account, the held money becomes the open item of ACC-31 in the same step. If the holder has closed it, the money of the lifted hold is owed to the former holder under ACC-26. If the bank was down at that time, it does this as soon as it is back, also after T + 10,000 ms. INS-18, INS-21 and INS-24 do not apply to such an order. A proof that comes in the same millisecond as T + 10,000 ms goes first. If the proof that it never left comes only after the message of INS-18, tell the payer then and end the case. The payment no longer counts toward the daily limit, and nothing is lifted a second time. The bank had accepted this order, and what it owes the payer for not sending it is not decided here.

**After a crash.** The bank goes on from what it stored, with the same T and the same message ID. It handles the messages and times that passed meanwhile in their original order. If the instruction may have left, the bank does not send it again. The payment waits for its result, and INS-18 applies at T + 10,000 ms. If the instruction never left and can still arrive in time, step 7 applies, and step 6 comes first again. Otherwise **An order that cannot leave in time** applies.

## Before the answer

The payee's bank tests in this order. The first test that fails gives the refusal.

1. The message is complete and genuine under [[Message-Contracts]], and it names T. A message that fails here is isolated, and **Life of an isolated message** there says how it ends. Until then it gets no answer.
2. T + 7,000 ms has not come, and an answer that leaves now can arrive by then.
3. The bank is open. **While a bank is closed** in [[Bank-Installation]] asks for a refusal at once.
4. The account exists, is open and can take a credit (ACC-07).
5. No open alert about the payee and no uncleared sign of crime stands in the way, and FR has finished the comparison with the French list. [[Stopped-Payments]] decides this under SUS-02, SUS-05 and SUS-12, and its suggestion is to refuse (question 15).

A freeze or another legal restriction is no reason to refuse if the account can still take a credit. ACC-27 then says that the money is credited and what is kept from use, and ACC-30 says so for a holder event. The bank's own block of debits is no reason to refuse either.

The refusal names a true reason. If that would reveal a suspicion or another secret, it says only that the payment cannot be executed. PRF-01 says which codes the messages allow.

**An acceptance binds the bank.** An answer that was sent is never replaced by its opposite, because the first one may have arrived. What is recorded after the acceptance changes this much:

- *The end of the account* waits until the money is credited or the payment has ended without settlement, whoever wanted the end and whenever it was asked for. This comes before the end of the notice period in ACC-31 and ACC-32. From the planned end on the bank accepts no new order and no new question for this account.
- *An alert or a suspicion.* The bank books the money as usable and stores the proof of the credit in one step. Directly after it, the bank applies the stop, as [[Stopped-Payments]] says. The stop never waits until the proof has left or arrived, and the proof is still sent.
- *A freeze, another legal restriction or a holder event.* The money is booked once and kept from use as far as ACC-27 or ACC-30 says. Only an account that is blocked for any transaction follows the other path in ACC-27.

**Money that is not usable.** While a legal restriction or a holder event keeps the credited money from use, there is no proof of the credit. The bank's own block of debits has no effect on the credit (ACC-27), so the proof is sent. **Limit** in [[Account-Change-Basics]] or **Open part** in [[Holder-Change-Basics]] decides what the payee's bank may tell the other bank. Without a valid result INS-18 applies at the payer's bank at T + 10,000 ms, and the proven settlement is its exposure.

**No word after an acceptance.** Until T + 7,000 ms the bank sends the same answer again if it cannot tell whether the service got it. After that it opens one case with an owner and asks the service for the recorded state, as **Outgoing inquiry sequence** in [[Message-Contracts]] says. An answer that names the settlement ID counts as the confirmation and leads to INS-23, however late it comes. A rejection ends the payment at the payee's bank, and nothing is credited. Until one of the two comes, the money is not credited. The bank alerts operations when it opens the case, and REC-08 does so again after 24 hours. If neither can ever be proven, two authorised people settle the case with the service, and the last decision maker says when an account that should end may do so with a named open item. To the question of the payee's bank the service only says what it has recorded.

**After a crash.** The bank reads its stored answer and the messages that arrived meanwhile. A question without a stored answer starts again at test 1. A confirmed settlement that is not booked yet is booked once, with the date of that booking. If the money was already booked as arrived and waits in suspense, the credit uses that amount and books nothing in a second time.

## Who tells whom

| What happened | The payer's bank learns | The payee's bank learns |
|---|---|---|
| The service rejects before it asks | The rejection with its reason | Nothing |
| The payee's bank refuses in time | The rejection with the reason that the payee's bank gave | Nothing more |
| No valid answer by T + 7,000 ms | The rejection with a true reason, never with TM01 | The rejection with TM01 |
| Settled | The confirmation of the settlement from the service, and the proof of the credit from the payee's bank | The confirmation of the settlement |

The approved text in [[Clearing-Settlement]] decides what the service sends. For the payer's bank the confirmation of the settlement alone is no success, because it does not prove that the payee can use the money. The proof of the credit is the success that INS-17 asks for. It is enough by itself, because it repeats the acceptance and names the settlement ID. A confirmation of the settlement that comes later changes nothing for the payer. The service stores the proof before it confirms its receipt, passes it on at once, and repeats it until the payer's bank has it, also after a restart. A repeated proof changes nothing. The proof belongs to the lab and not to the messages of the scheme, as [[Message-Contracts]] says under **Instant inquiry sequence**. Lifting the hold of the customer never touches the money that the bank has reserved at the service.

## Who answers an inquiry

The inquiry takes the same way as the payment and names it. **Outgoing inquiry sequence** in [[Message-Contracts]] says how it is stored, repeated and closed. Everybody answers at once.

1. *Never arrived.* The service has a complete record that shows it. It answers with a formal rejection and the reason. The payment cannot arrive later and succeed, because T + 7,000 ms has passed and CLR-03 would reject it.
2. *Rejected.* The service repeats that result.
3. *Settled.* The service repeats the confirmation, and also the proof of the credit if it has it. If not, it passes the inquiry on to the payee's bank.
4. *No result yet, for example because the payment is isolated.* The service says so and passes the inquiry on to the payee's bank. That is no result. Once it has one under [[Clearing-Settlement]], it sends it.
5. *The record cannot be read.* The service says so, alerts operations and passes the inquiry on. An unreadable record proves nothing.

The payee's bank repeats the answer that it stored at once. The proof of the credit goes with it, or follows as soon as the money is usable. If the settlement is confirmed and not booked yet, INS-23 comes first for the proof, but not for the stored answer. If its complete record shows that it never accepted, it says so. As a caution of this lab, that alone is no rejection, but operations use it to settle the case.

INS-17 or INS-19 says what a result does at the payer's bank. If no result comes, the case stays open under REC-08. The scheme sets no last moment for an answer and no number of repeats.

## What comes from a source and what is a choice

- *Law (S051, Article 5a).* The time of receipt at every hour, the checks, the hold or debit and the sending at once, the usable money and the confirmation within ten seconds, the value date, the free message to the payer, the restored account after ten seconds without a confirmation, and the customer's own limit with the word on how to change it. Three corrections of this act were published up to July 2025. They exist only for the Danish, Spanish and German text, see [[Instant-Limit-Law]].
- *Scheme (S050, unchanged in S039).* The time stamp, five, seven and nine seconds, the refusal of an answer that would be late, the credit only once the acceptance has surely arrived, the hold and the credit shown at once, and the duty to answer an inquiry at once. Only starting an inquiry is left to the payer's bank.

These are choices of this lab, and some of them depart from the scheme:

- The order of the steps before sending.
- The payee's bank waits for the confirmation of the settlement. The scheme requires the credit at once as soon as the bank knows that its acceptance arrived. Here the service settles in the same step in which it records the acceptance, so both come together and nothing is delayed. Elsewhere this wait could break the scheme and the ten seconds of the law.
- The payer's bank asks for the proof of the credit. In the scheme the positive answer of the payee's bank is enough for the debit. With that answer and no proof by T + 10,000 ms, the lab lifts the hold where the scheme would debit. The law speaks of a message that the money is available, and that is why the lab asks for it.
- The payee's bank sends no refusal after an acceptance, also if it is certain that the acceptance did not arrive. The scheme asks for one. Here the service rejects at T + 7,000 ms by itself and tells both banks.
- The service asks the payee's bank although it can already repeat the confirmation, because the proof of the credit may be missing.
- One inquiry at T + 10,000 ms at the latest.
- An opposed payment keeps its hold after ten seconds. The law asks for the restored account without naming this case, so counsel would have to confirm it.
- The refusal of an accepted order that never left. The scheme forbids the payer's bank to end a payment by itself after seven seconds. It speaks of a message that was forwarded and of waiting for its answer. This note therefore reads it as a rule for payments that were sent. The scheme does not name the other case.
- A message that is genuine but incomplete is isolated first, although the scheme wants a refusal when a check fails.

## How this fits the older rules

- The five rules repeat INS-01 to INS-05, INS-12, INS-13, INS-15 and INS-16 of [[Instant-Transfers]] in plain words, and INS-10 as far as it needs no answer to an open question. INS-20 stands for INS-01 and INS-15, INS-21 for INS-03 and INS-05, INS-22 for INS-04, INS-23 for INS-12 and INS-13, and INS-24 for INS-10 and INS-16. What INS-02 says about the service is now in CLR-03.
- The old rules could not move. Their examples in [[Delayed-Confirmation]] stand beside examples of approved rules, approved notes point to the old text, and the independent model in [[Verification-Model]] keeps a fingerprint of parts of it. An edit would undo approvals. The old text therefore stays word for word.
- The old text differs from the approved [[Clearing-Settlement]] in one place. It says that the service reports the reason of a rejection to both banks. The approved rule tells the payee's bank only if it was asked and gave no valid answer in time, and it counts.
- This note leaves three things to approved rules: the range of the amount to ENT-02, and opposite answers at the same millisecond and a restart of the service to [[Clearing-Settlement]].
- This note says more than the old text, and here the new words count. The payer's bank refuses an order that is proven never to have left, where the old text only knows the wait until ten seconds. No second inquiry is stored at ten seconds if the bank has already asked. The payee's bank asks the service what is recorded if it hears nothing, although [[Clearing-Settlement]] speaks only of a bank that asks about its own item. An alert after the acceptance does not hold back the proof of the credit.
- If the two texts seem to differ anywhere else, that is a mistake. The case goes to REVIEW and the texts are corrected.
