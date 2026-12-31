# Notices on an ordinary payment

Research draft · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These rules say what a bank at BE or FR tells its customer about an ordinary euro payment between the two: before the order, after it, on a refusal and when money arrives. They cover an account with one holder, who is a private person and uses the own login of the bank. Public cases are in [[Customer-Side-Cases]], sources and their limits in [[Customer-Information-Evidence]]. What the account shows between two notices is in [[Payment-View]].

**Words.** The bank *provides* a text if it sends it or actively says where it is. A *notice* is a text that the bank must provide. The *mailbox* is the place in online banking where the notices of one customer lie. *Placed*, *D*, *last window*, *B*, *held*, *sent* and *suspense* mean what [[Ordinary-Transfers]] says. The *latest day* is D+1, by the end of which the payee's bank must have the money.

**Which rule comes first.** These rules decide what a text contains and how it reaches the customer. They never decide what happens to the money. **What the customer is told** in [[Payment-Checks]] owns every text about an order or an amount that a check has stopped, and nothing here adds to it.

**What this set leaves to others.** These points are drafts in other notes and not part of an approval of this set:

- every other product, a joint account, an agent, a business and an account of the bank MA, in [[Customer-Information]]
- a provider that looks at the account or starts a payment for the customer. The law gives the customer a right to use one, so a real bank cannot leave this out. No rule of this release covers it
- the monthly statement, the yearly overview and a change of the contract, in [[Customer-Information]]
- what the bank owes for a wrong, late or missing text, in **Missing or wrong information** there, and a complaint, in [[Customer-Complaints]]
- a person who cannot read the texts, in **How it reaches the customer** there
- the texts after a death, a loss of control or a legal restriction, and for a former holder, in the notes that own them
- the texts on a Recall and on a payment that the payer denies or sent to a wrong account, in [[Payment-Exceptions]], [[Transfer-Recovery]] and [[Wrong-Account-Payments]].

If such a point occurs and its draft is not approved, the case goes to REVIEW. An assigned person decides and records the text and the reasons, and every time limit goes on running.

| Rule | Condition | Decision |
|---|---|---|
| NTC-01 | A payer has filled in an order and not yet authorised it | Show every item of **Before the order** without being asked. A changed item starts a new display. The record keeps what was shown and when. |
| NTC-02 | An order was accepted, or something in **After the order** happens to it | Tell the payer what that table says, at the time that it names. |
| NTC-03 | The payer's bank refuses an order or closes it as not executed | Tell the payer under **Refusal**. |
| NTC-04 | A payment from the other bank is credited to a customer, or it waits in suspense for one | Tell the payee what **To the payee** says, at the time that it names. |
| NTC-05 | The bank provides a notice under these rules | Follow **How a notice reaches the customer**. |
| NTC-06 | A notice was wrong, or it is missing | Follow **Wrong or missing**. |

## Before the order

| Item | Content |
|---|---|
| Parties | The account that pays, the name of the payee as entered, the number of the payee's account, and the result of the name check with the text of VOP-01 to VOP-04 |
| Amount | The amount in EUR and the charges, also because they are zero |
| Time | The day on which the order counts as received and the latest day, for an order placed before 16:00 and for one placed later. On a closed day only the second applies |
| Withdrawal | An order placed on an open day before 16:00 can no longer be withdrawn by the payer alone. For a later one the payer can ask until 09:00 of the next open day, and the bank then decides whether the request counts |

The days are named as dates. If one of them is no longer right when the payer wants to authorise, for example after midnight, the screen shows the new ones first. If an authorised order is recorded later than the screen assumed, SCT-01 and SCT-02 still set D, and the first notice names the real days.

## After the order

| What happens | The payer learns | When |
|---|---|---|
| The order is accepted | Reference, the payee as entered, account number, amount, charges, the time at which it was placed, D, the latest day, and that the amount was held at that time | At once |
| It is sent | The same reference and payee, the amount debited, charges, value date, and that the result is not known yet | At once |
| It has settled | That the bank of the payee has the money, and when. Never that the payee was credited | [[Payment-View]] shows it at once. A notice goes out only if an earlier one said that the result is still open after the latest day |
| The payer asks to withdraw an order under SCT-02 that is not sent, and nobody has decided yet | That the bank has the request, and that the order is not sent until the bank has decided | At once |
| That request does not count | That the order goes on, and why | At once after the decision |
| Any other request to withdraw, for example after the sending | That it does not stop the order, and that the bank reviews it | At once |
| It ends before the sending, and the bank has not refused it, because a withdrawal counts | That it will not be sent, and that the amount is free again. If [[Payment-Checks]] still keeps the amount, for example during an opposition, the third text of **What the customer is told** in [[Payment-Checks]] takes the place of both | At once |
| Not given back yet: it was debited, and it is then proven that it never left the bank and can no longer leave | That the payment was not sent and did not take place, and the amount credited with its value date | At once after the credit |
| Not given back yet: the service rejected or cancelled it | That the payment did not take place, the reason under **Reasons from outside**, and the amount credited with its value date | At once after the credit, on the day on which the bank learns it |
| Not given back yet: the money comes back and is credited | The reference of the payment, amount, value date and the reason under **Reasons from outside** | At once after the credit |
| The service rejected or cancelled it, or it is proven that it never left, and the bank had already given the money back | That the payment did not take place, and that the earlier credit settles this. Nothing more is credited | On the day on which the bank learns it |
| It has settled, and the bank had already given the money back | That the bank of the payee has the money, and since when, that the earlier credit stays, and that the bank takes nothing back by itself | On the day on which the bank learns it |
| The money comes back, and the bank had already given it back | The same reference, that the money came back, and that it settles what the customer already got | On the day on which the bank learns it |
| B has come without a proven result | That the payment was sent, that its result is not known, that the bank is asking, and that the payer can ask for a free trace | At once when SCT-07 opens its case |
| The bank gives the money back while the result is unknown | Reference, amount, value date and that the result is still not known | At once after the credit |

If a credit goes to an account whose money cannot be used, the notice adds the words of **What the customer is told** in [[Payment-Checks]]. An alert, a question or an investigation inside the bank is no reason for a notice.

- **Who was paid.** The reference alone is not enough. Each notice names the payee as the payer entered the name, with the account number. If the name check found a difference, the notice says so. A name that VOP-02 returned is shown only as far as that rule allows.
- **Honest words.** A notice says what the record proves. “Sent” does not mean “arrived”.
- **Two reasons at once.** If two rows apply to the same event, one notice names both facts. If the bank learns on one day that a payment settled and came back, the row on the money that came back stands alone.

### Reasons from outside

| Code that the bank received | Text |
|---|---|
| AC01 | The bank of the payee holds no account with this number |
| AC04 | The account of the payee is closed |
| Any other code from the bank of the payee, also MS03 and AC06, and none | The bank of the payee could not credit the payment |
| Any code of the service in a rejection or cancellation, and none | The payment could not be carried out between the banks |

The bank never passes on another code or free text that it received. It could reveal something about the other customer. If the payer asks for more, the assigned operator decides what may be told.

## Refusal

This covers an order that reached the bank, also one that did not come through the screen. If an entry stops in a preview, the screen says why, and no notice follows.

1. *Content.* The reference if there is one, the order as entered, that it was not executed, the reason with the text below, any other reason that the bank already knows and may tell, how to correct it if the payer can, and that no money left the account. If a hold existed, the notice says whether the amount is free again.
2. *Time.* At once after the decision, at the latest by the end of D+1. On a screen that is still open the payer sees the same words at once.
3. *Effect.* A corrected order is a new order with a new check of the name and a new authorisation.
4. *Charge.* None.
5. *A text of [[Payment-Checks]].* It takes the place of the reason and of every word on how to correct the order. The reference and the order as entered still stand beside it. They are the same for every ground.

| Result | Text for the payer |
|---|---|
| FORBIDDEN | You cannot order from this account. This attempt did nothing. Whether an earlier order exists is not known here, so check that before you order again. The text is the same whether or not the account exists. Only the screen shows it, and no notice follows |
| ACCOUNT_CLOSED | The account is closed. A person without a right gets the text of FORBIDDEN |
| ACCOUNT_BLOCKED | The first text of **What the customer is told** in [[Payment-Checks]], whatever the ground is |
| NAME_MISSING, INVALID_ACCOUNT, INVALID_AMOUNT, FIELD_RANGE | Which field is wrong and what the bank accepts there |
| UNSUPPORTED | The bank does not offer this payment, and which one it does offer to this account, if there is one |
| ROUTE_UNAVAILABLE | This payment is not possible at the moment. Name another service only if it is open |
| PAYEE_CHECK_MISSING | The name has not been checked yet. The payer can start the check again |
| NOT_AUTHORISED | The order was not confirmed as the agreement asks |
| CONFLICT | An order with other terms was already given under this key, with its reference and state. This order did nothing |
| BANK_LIMIT | The amount is above the limit for one order, with the limit |
| INSUFFICIENT_FUNDS | The available amount is not enough. If money is missing because a check stops a part of it, the first text of **What the customer is told** in [[Payment-Checks]] takes its place |
| REVIEW before acceptance | The bank cannot carry out this order now, and what the payer can do. If the bank has to settle something, it says when that is done. If a check, a block or a restriction is behind it, only the first text of **What the customer is told** in [[Payment-Checks]] is used |
| An accepted order that could not be sent by its last window, or that the bank ends earlier | The bank did not carry out the order, and why, if it knows the reason and may tell it. If the bank reviews what it owes the payer, as [[Ordinary-Transfers]] asks after a missed last window, it says so. If a check, a block or a restriction is behind it, only the first text of **What the customer is told** in [[Payment-Checks]] is used |

If the key history cannot be read, or it is still being decided whether the order was accepted, the bank refuses nothing yet. It says that the order may still pay, as [[Message-Contracts]] asks, and gives the final answer when it is known.

## To the payee

Reference, the name of the payer as received, the text sent along, the amount credited, charges, also because they are zero, and the value date. This notice goes out on the day of the credit, at once after it. If the money cannot be used, the words of **What the customer is told** in [[Payment-Checks]] follow.

Money can wait in suspense for a payee whom the bank knows. If it has not been credited by the end of the day of the settlement, the payee gets the fourth text of **What the customer is told**, that an amount has arrived and cannot be credited yet, and nothing else about it. The bank says this once, by then. When the money is credited later, the notice of the credit follows. If it goes back, the payee gets no reason, and the operator of the case decides what may be told.

## How a notice reaches the customer

1. *A text that stays.* The notice lies in the mailbox. The customer can keep and copy it, and nobody can change it afterwards, the bank included. It stays there for five years. If the login ends earlier, the bank first offers a copy.
2. *An active message.* At the same moment the bank sends an e-mail to the address that the contract names and that the customer uses with others too. It says that something new is there and names no amount, no other person and no account. Without it the notice only lies there and is not provided. A customer who prefers it gets the full text by letter instead.
3. *Who.* The holder, and nobody else.
4. *Language.* Plain words in the language of the contract.
5. *Cost.* Free.
6. *It does not arrive.* If the e-mail comes back, the notice is not recorded as provided. The bank sends the full text by letter to the address in the contract on the next open day and asks for a new e-mail address. If the letter comes back too, the text stays in the mailbox, operations are alerted, and an assigned person looks for another way.
7. *No login that works.* Before the first activation, and while a login is blocked without an end, the full text goes by letter. A block of one hour changes nothing. CUS-05 and CUS-06 in [[First-Customers]] say when a login works.
8. *Proof.* The record keeps the text, its number, the event, the times at which it was put into the mailbox and at which the message left, and a failure. Logs and traces name the number and never the text or the address.

**One event, one notice.** The step that decides the event also records the duty to send the notice. After a crash the bank sends the missing one. If it may have left already, it is sent again with the same number and marked as a repeat. A repeated order under the same key gets the recorded answer and no second notice.

## Wrong or missing

1. The books and the proven messages decide, not the notice.
2. If a notice was wrong, the bank sends a new one at once that names the wrong one and says what is right. The wrong one stays in the mailbox.
3. If a notice is missing, the bank sends it as soon as it notices this, with the real date and the word that it is late.
4. The bank looks for the same mistake at other customers. If a text reached somebody else, nothing more is sent to that address, and the case goes to REVIEW.
5. No payment is undone and no money is credited because of a notice alone. Whether the bank owes something for the mistake goes to REVIEW.

## Sources and choices

*The law* at BE and FR asks for the reference, the payee, the amount, the charges and the value date after a debit and for the matching facts after a credit, without undue delay (S077 Articles 57 and 58, S371 VII.27 and VII.28, S335 L. 314‑14). For FR Article 7 of the order of 29 July 2009 in its present version lists the same facts (S749). Before an order the bank gives the longest time and the charges if the payer asks (S077 Article 56, S371 VII.26). It asks for the notice of a refusal at the earliest opportunity and within the execution time, with the reason and the way to correct a mistake if possible, unless other law forbids it (S077 Article 79, S371 VII.49, S335 L. 133‑10). The information is free (S077 Article 40). The payer's bank must say who was paid, and a bare code is not enough (S510, about cards). A text in the mailbox is provided only if the bank actively says that it is there, and only if nobody can change it (S509, about changes of a contract).

*Choices with a legal risk:*

- One text covers every blocked account and every check. The payer then does not learn whether a check, an order of an authority or the bank itself is behind it. S077 Article 79(1) asks for the reason unless other law forbids it. For a block that no law keeps secret, a customer could claim that the reason was owed.
- The name as entered and the account number are enough to say who was paid. S510 asks for the facts that identify the person who really got the money. If the name check found a difference or gave no answer, the entered name can be wrong. The notice says so, but it is not proven that this is enough.
- An order that FORBIDDEN stops gets words on the screen and no notice. The contract must say so.

*Other choices of this lab* are above all these points:

- to show time and charges before every order. The law asks for them only if the payer wants them
- to send a notice when the order is accepted. The law asks for it only for a single payment without a contract
- to send no notice when the payment has settled, because the view shows it. The payer is never told that the payee was credited, because no message says so
- the general words for every reason of another bank except a wrong number and a closed account
- five years for the mailbox, because the court says only “an adequate time”.
