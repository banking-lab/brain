# What disputes need around them

Draft for owner review · 2026-12-31 · Apply the shared evidence and failure rules in [[Business-Specifications]].

[[Dispute-Basics]] says what each bank decides, books and answers in a dispute, and by when. The approved rules of the first release have no way for a request from bank to bank, no place in the books for a loss, no text and no view for a dispute and no rehearsal of one. These rules add that, for the same payments and the same people as [[Dispute-Basics]]. They change no approved note. Where a point goes beyond an approved list, the text says so, and an approval would have to allow it. The owner has not chosen a release with disputes. Public cases are in [[Dispute-Setup-Cases]].

**What they leave to others.** The points that [[Dispute-Basics]] leaves to others stay there. Also left are a new key after a theft, a service that starts again after a lost store, and instant payments. If such a point occurs, HND-01 or the approved rule for it applies, and every time limit goes on.

**Words.** A *request*, *T2 days*, the *decision maker*, *loss* and *between banks* mean what [[Dispute-Basics]] says. A *question* asks where a payment is. A *reminder* asks for an answer that is late. A *no* is the negative answer to a request, and an *information* the answer to a question. These five are called *dispute messages*. They move no money. A *positive answer* moves money and is an item of [[Clearing-Settlement]]. The *service* is the ordinary service. The *second path* is that of [[Signing-Keys]].

| Rule | Condition | Proposed decision |
|---|---|---|
| DSP-11 | A bank has a dispute message for the other bank | Send it to the service, which passes it on. Follow **The way**. |
| DSP-12 | The service gets a dispute message | Pass it on once, or say why not. It decides nothing and moves no money. Follow **What the service does**. |
| DSP-13 | The service or a key fails, or something has to be said for which there is no message | Use the dispute contacts of the two banks. Follow **When the way fails**. |
| DSP-14 | A step of a dispute books money | Use the usual bookings of [[Bank-Day]] and the lines of **The bookings**. BOK-01 refuses any other. |
| DSP-15 | Something in a dispute happens that a customer must know | Tell them under **What customers are told**. |
| DSP-16 | A customer opens a payment that is in dispute | Add the words of **What the account shows**. |
| DSP-17 | A run with disputes is prepared | Confirm, rehearse and declare what **Before the run** lists. |
| DSP-18 | Money is about to go back, or has come back | Check the people first. Follow **Checks on money that goes back**. |

## The way

1. A dispute message takes the way of the payment itself, through the service. The scheme asks for this. It uses the link and the current key that the bank already has (KEY-03), and no new key is made for it.
2. The message names its own ID, its kind, the case number, the references of the original as MSG-06 or MSG-05 asks, and a reason that is true (PRF-03). A question also has the kind and the date that the payer names. No free text says who the payer suspects, how a login was misused or what a check has found.
3. The bank stores it with the case before it sends it. If the receipt is uncertain, it sends the same message with the same ID again until the service confirms the receipt, as the **Outgoing inquiry sequence** in [[Message-Contracts]] says.
4. *Which day counts.* A message counts as sent when the service has recorded its receipt. An answer period starts when the other bank has recorded the receipt. The receiving bank confirms it to the service, and the service tells the sender this time. If both records differ, the earlier proven time counts for the bank that has to answer.
5. *A cancellation is something else.* Before the settlement the bank asks the service to cancel its own item (**Cancelling** in [[Clearing-Settlement]]). This is no request to the other bank. If the service answers that the item has settled, the one request of DSP-03 can still go out.

## What the service does

1. It checks the signature under KEY-03 and that both banks take part (SVC-02). A message that fails is isolated.
2. It looks for the original in its own records and uses the first line that fits.

| What the service finds | What it does |
|---|---|
| The same message ID with the same content | Repeats what it told the sender the first time, and passes nothing on again |
| The same message ID with other content | Isolates the later one |
| It has no such original between these two banks, or the sender is on the wrong side of it. A request, a question and a reminder come from the payer's bank, a *no* and an information from the payee's bank | Passes nothing on and says so |
| The original has not settled | Passes nothing on and tells the sender the state of the original. It cancels nothing by itself |
| A request for this original was already passed on | Passes no second request on and names the first one |
| A *no* or an information without the request or question that it answers | Passes nothing on and says so |
| A reminder before the time for the answer is over, or after an answer was passed on | Passes nothing on and names the time or the answer |
| None of these | Records the message, confirms the receipt and passes it on |

3. It passes a message on at every hour of every day, within ten minutes, with its content unchanged and the name of the bank whose key it checked. It repeats this until the receipt is proven. A dispute message waits for no window and has no place in a queue.
4. The message, its times and the proof of its delivery stay in the store of the service. A restart goes on from there (SVC-03).
5. The service never judges whether a request is right or whether a period for it has ended. That is for the banks.

## When the way fails

1. *Dispute contacts.* Each bank names a contact for disputes and a deputy, both operators. The two banks confirm them over the second path before the run starts, and any change later in the same way. They speak to each other directly.
2. *What goes over them.* A message whose way through the service is closed, and everything for which no message exists: the proof of a failed check and the reply to it (DSP-08), the word that a payment was credited wrongly (DSP-05), the wish for money after the last day for a request (DSP-03), the name and address of a payee (DSP-03), and a question about a payment that is older than 13 months (DSP-06).
3. *How.* On each side two operators take part. One calls the recorded contact, never a number that a message names. The content is written down with a case number and a time, and the other side reads it back. That is the receipt. Names and addresses go only to these people. They never stand in an ordinary e-mail.
4. *The service is closed for a time.* The bank goes on sending under point 3 of **The way**. If the service has not confirmed the receipt by 16:00 on the last day for a request, the contacts take its place. If the first message arrives later, it has the same ID and is a repeat.
5. *The store of the service is lost.* The service opens no more in this run. Dispute messages go over the contacts. No money can go back any more. The payee's bank asks no payee for it and answers no, with the true reason that no way for the money is open.
6. *A key was reported.* HND-02 and STK-01 say what stops. From the report on no dispute message is signed with this key, and the service isolates one that is. The contacts take its place. What the service recorded before the report is passed on. The list of STK-01 then also names each dispute message that the key signed. If the bank says that one of them is forged, the service tells the other bank at once by the second path. That bank stops the question to its customer, tells the customer that it was a mistake and answers nothing. A forged request does not count as the one request for a payment.
7. *Money sent back after a forged request.* If the item is not sent yet, the bank does not send it and credits the payee again. If it has settled, the bank that got the money keeps it in suspense, tells the other bank and does not use it for an exposure. A person decides how it goes back.
8. *A closed bank* still receives, answers and counts days, because LAU-05 lets its duties go on.

## The bookings

BOK-01 lets a bank book only on the accounts of [[Bank-Day]]. This table uses two more, loss and *between banks*, see question 156 in [[Owner-Choices]]. The approved comparison for the payable expects a payment that was sent. Here a positive answer that is stored for sending or was sent counts as one too, and an approval would have to allow this.

| Step | Debit | Credit |
|---|---|---|
| Refund to the payer (DSP-02) | Exposure | Payer |
| The bank sent an order twice and debited it once, when the second item settles | Exposure | Settlement account |
| The bank sent more than it debited, when it settles | Payable with the debited amount, exposure with the rest | Settlement account |
| The bank debited more than it sent, when it settles | Payable with the amount sent | Settlement account |
| The rest of that payable, once the refund is booked | Payable | Exposure |
| The payee agrees, and the positive answer is stored (DSP-04) | Payee | Payable |
| It settles, at the bank that sent it | Payable | Settlement account |
| It is rejected | Payable | Payee |
| It settles, at the payer's bank (DSP-07) | Settlement account | The first of these that is open for this payment: exposure, then *between banks* and loss, then the payer. What is left goes to suspense |
| The payee's bank credited somebody else, or too little to the right payee (DSP-05) | Exposure | Right payee |
| It credited more than the item had | Exposure | The account on which the missing part was booked wrongly, usually the settlement account |
| The customer who got too much agrees | This customer | Exposure |
| The payer agrees to pay (DSP-07) | Payer | Exposure |
| The bank bears the amount | Loss | Exposure |
| The payee's bank confirms a claim for a failed check (DSP-08) | Loss | Between banks |
| The payer's bank records that claim | Between banks | Exposure, or loss if it was already booked |
| Money comes back later for a confirmed claim, at the payee's bank | Between banks | Loss |
| Compensation (DSP-10) | Loss | Customer |

1. Each line names the payment and the item that it opens, raises or lowers. No item falls below zero.
2. If a part of the credit to the right payee stands in suspense for this payment, suspense is used first and exposure only for the rest.
3. BOK-04 compares loss and *between banks* with the sum of their items at each cut. Neither account is money of the bank at the service, so neither counts for the free money.
4. The software books a refund, a positive answer and money that comes back by itself. A loss, a claim, a payment of the payer and a compensation need the recorded decision of the person whom [[Dispute-Basics]] names.
5. At the end of the run the last cut names each open exposure, loss and claim.

## What customers are told

Each text is a notice under NTC-05. The table adds to **After the order** and **To the payee** in [[Payment-Notices]] and changes none of their rows. If [[Payment-Checks]] keeps something secret, its texts come first. The bank says what is proven, calls nobody a thief and names no login, address or balance of another person.

| What happens | Who | The text says | When |
|---|---|---|---|
| A report was recorded | The person who reports | Case number, the payment, what happens next and the last day for it. If a login was blocked, how to get help | At once |
| The payer has the money back | Payer | The payment, the amount, the value date, why, and that the bank goes on asking who ordered it, if the payer denied it | At once after the credit |
| A request has gone out | Payer | That the bank has asked, that this is no guarantee, and the last day for an answer | On that day |
| The time for the answer is over without one | Payer | *No answer yet*, and that the bank has asked again | On the next T2 day |
| A *no* has come | Payer | That the other bank said no, with the reason as far as the law allows. After a mistake of the payer or a failed check also that the payer can ask who got the money | At once |
| Money has come back | Payer | The amount, and whether it is credited or settles what the payer already got | At once after the booking |
| A request arrives | Payee | The payment, what the other bank reports, that the payee may agree or refuse, that nothing is blocked, the last day, and that a court decides if both sides disagree | On the day of receipt or the next business day |
| The payee agreed, and the bank sends the money back | Payee | The amount debited, the value date and the case number | At once after the debit |
| That sending was rejected | Payee | That the money is back on the account | At once after the credit |
| The bank credited the wrong account or amount | Right payee | The amount credited now, with its true value date, and that the bank made a mistake | At once after the credit |
| The same | Customer who got too much | The amount, that it was a mistake, that nothing is taken without agreement, and the last day of the 14 | On the same day |
| An information has come | Payer | Credited on which day with which value date, or why not | At once |
| The bank asks the payer to pay | Payer | What **Who bears the rest** in [[Dispute-Basics]] asks for | On the day of the decision |
| The bank bears the amount | Payer, if the payer was refunded | That the credit stays and that the bank asks for nothing more about this payment | On the day of the booking |

A *no* that says that the payee did not answer is told in just these words. It is never told as a refusal.

## What the account shows

The words of [[Payment-View]] stay as they are, also *The bank of the payee has the money* for a payment in dispute. One line is added below them. It says what the dispute has reached, with the day.

| What is proven | The payer reads |
|---|---|
| A case is open and nothing has gone out | “We are looking at this payment” |
| A request or question has gone out | “We have asked the other bank. No answer yet” |
| A *no* | “The other bank said no” or “The other bank said no, because the receiver did not answer” |
| A positive answer is announced, and no money has settled | “We have asked the other bank. No answer yet”. An announcement is no money |
| The money has settled back | “The money came back on” the day |
| The dispute has ended | “Closed on” the day |

| What is proven | The payee reads |
|---|---|
| The payee was asked | “The other bank asks for this money back. You can answer until” the day |
| The payee agreed, and the money left the account | “Sent back with your agreement on” the day. This entry is a debit, although a payee otherwise sees only credits |
| That sending was rejected | “Could not be sent back. The money is on your account” |

The view shows nothing about the other customer, a check or a loss of the bank. An operator with the case sees all steps and dates of it (SEE-01).

## Before the run

1. *Joining.* When the two banks and the service confirm their facts under LAU-02, they also confirm that the service passes dispute messages on in both directions, from which time, and in which message version. The two banks confirm their dispute contacts.
2. *Rehearsal.* These steps come on top of those of LAU-03 and are recorded in the same way:

| Step | What must be shown |
|---|---|
| A request and a *no* | One of each arrives. The receiver's time of receipt is known at the sender |
| A request and a positive answer | One debit of the payee, one settlement, and the money clears the exposure of the payer's bank |
| A positive answer without enough cover | A rejection in its last window. The payee has the money again |
| The same request twice, and a second request with another ID | The payee is asked once |
| A request for an item that has not settled | Nothing reaches the other bank |
| A question, an information and a reminder after a late one | No money moves |
| The service is closed on the last day of a request | The contacts take its place, and the later message is a repeat |
| One loss and one claim between the banks | Both accounts agree with their items at the cut |

3. *What the run declares.* The faults that it puts in, with their time. The decision maker and the deputy of each bank. Who plays the outside body for complaints, and its address. Two people or roles for each dispute contact. A follow-up that lasts until every period of a dispute that starts on the last day has ended. A declared clock can run faster.
4. A run that has not shown a step has no disputes of that kind. This is a limit for the lab and not for a real bank, whose duties do not wait for a rehearsal.

## Checks on money that goes back

1. *Before the payee is debited.* The payee's bank looks whether an alert, a suspicion or a freeze on this customer or this money is open. If one is, nothing is debited, because CHK-11 and ACC-27 keep the money. If all have ended by the end of T2 day 14, the step goes on. If not, the bank answers no by the end of T2 day 15. It does not name the ground, and if no true code fits, PRF-03 says who settles the words.
2. *When a positive answer has settled,* the payer's bank compares the name of the payee, as the order had it, with the freeze lists, as CHK-10 does for a payer. While an alert is open, the money stands in suspense and clears nothing. If the match is disproved, DSP-07 goes on at once. If it is confirmed, CHK-10 says what follows.
3. A refund never waits for these checks. It is the bank's own money.
4. The report that a payment was not ordered is a sign of crime money at the payee's bank. CHK-12 decides about it, and the request itself blocks nothing.

## Sources and choices

- *Rules of the scheme.* S160 sends a request, a question and their answers through the same way as the payment, and says that the clearing service passes a request on once the payment has settled (§§4.3.2.3, 4.3.2.4 and 4.4, pages 31 to 39, read on 31 December 2026). A positive answer goes through the service too. The bank must tell the payer that a customer request is no guarantee. The reason of the payer is shown to the payee.
- *Law.* The notice of a debit and a credit (S077 Articles 57 and 58), and the information about who got the money (S077 Article 88(3)).
- *Choices of the lab.* All eight rules apart from these points. Above all: the service refuses a second request, ten minutes for passing on, the contacts with two people on each side, no new key, the words of the texts and of the view, the new check of a name when money comes back, and no positive answer once the store of the service is lost.
- *Not researched.* How a real service handles a second request, and what the law on personal data says about names and addresses that go from bank to bank. S160 names codes for each answer in a guide that [[Payment-Exception-Evidence]] and [[Exception-Comparison]] cite.
