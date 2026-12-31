# Notices of the first release

Accepted by the owner on 31 December 2026, see [[Decision-Log]]. These are the exact words that a customer of BE or FR reads or hears in the first release: on a screen, in a notice, in an e-mail, in a letter and on the telephone. The approved rules say what each text holds, when it goes out and what it must never say. They come first. If a text here differs from a rule, the text is wrong. The contract is in [[First-Release-Contracts]].

**Not in this note.** The words for the state of a payment and of its money are in [[Payment-View]]. The warnings after a name check are in [[First-Release-Behaviour]]. Neither is repeated here. How a text is stored, sent and laid out belongs to the technical design.

## How to read it

- Each text has an ID and a version. All are version 1. The record of a notice keeps both, with the text as it was sent (NTC-05).
- A field stands in braces. The names are those of [[First-Release-Screens]]: {reference}, {payee as entered}, {account number}, {amount}, {charges}, {time placed}, {day of receipt}, {latest day}, {time of the settlement}, {case number}. The table **Fields** has the others.
- A line in square brackets is printed only if its condition is met. The condition stands in front of the colon and is not printed.
- No other word is added. If a field has no value, the text is not sent, and operations are alerted. A guess never fills a field.
- If two texts apply to one event, one notice holds both: the heading of the later text in this note, the payment once, then the sentences of each text in the order of this note. The exceptions are in **After the order** in [[Payment-Notices]].

| Field | Form or meaning |
|---|---|
| {amount}, {charges} | €50.00. Charges are €0.00 |
| {time placed} and every other time | Tuesday 2 March 2027, 10:00. The time is that of Brussels |
| {day of receipt}, {latest day}, {value date} and every other day | Tuesday 2 March 2027 |
| {time of the settlement} | The time at which the clearing service settled, not the time at which the bank learned of it |
| {bank}, {other bank}, {address}, {customer line} | As in **The facts of each bank** in [[First-Release-Contracts]] |
| {last time to ask} | 09:00, without a date, because the text names the day |
| {last time to send} | 16:00 on the open day after the day of receipt, with the date |
| {own account number} | The number of the account that pays |
| {state} | The words of **Words for a payment** in [[Payment-View]] |
| {limit} | The limit of the bank for one order, as an amount |
| {notice number} | The number of this notice. A repeat has the same number |

## Parts that return

**Head of each notice**

> {bank} · Notice {notice number} · {time of the notice}
> [repeat: This is a repeat of a notice that may already have reached you.]
> [late: This notice is late. It should have reached you on {day on which it was due}.]

**The payment**

> Reference: {reference}
> To: {payee as entered}
> Account number: {account number}
> Amount: {amount}
> Charges: {charges}
> [result *almost*: The check before your order said that this name is almost right. The money may go to somebody else.]
> [result *no match*: The check before your order said that this name does not belong to this account number. The money may go to somebody else.]
> [no result: This name could not be checked before your order. The money may go to somebody else.]

The last sentence of each of these three lines changes with the state of the payment. From the settlement on it reads “The money may have gone to somebody else.” It is left out if the payment did not take place or came back.

**Foot of each notice**

> Questions? Call {customer line} or write to {address}. Did somebody else use your login? Call at any hour. The call is free.

## Before the order

**S01. Look and confirm.** On the screen before the confirmation (NTC-01).

> From: your account {own account number}
> To: {payee as entered}
> Account number: {account number}
> Name check: {words of the result in First-Release-Behaviour}
> Amount: {amount}
> Charges: {charges}
>
> [open day, before 16:00: If you confirm before 16:00 today, your order counts as received today, {day of receipt}. The money is at the bank of the payee on {latest day} at the latest. You can then no longer withdraw the order by yourself.]
> [open day, before 16:00: If you confirm at 16:00 or later, it counts as received on {next day of receipt}, and the money is there on {next latest day} at the latest. You can then ask to withdraw it until 09:00 on {next day of receipt}. We decide whether your request counts.]
> [any other time: Your order counts as received on {day of receipt}. The money is at the bank of the payee on {latest day} at the latest. You can ask to withdraw the order until {last time to ask} on {day of receipt}. We decide whether your request counts.]
>
> Confirm only if everything is right. You confirm with your device and your secret.

**S02. The days have changed.** Shown above S01 if a day is no longer right.

> The days have changed since you opened this page. Please look at them again before you confirm.

**S03. A field in the form, and what the form cannot offer.** The reason and the correction of T01 or of T04 to T08, without “Order again”, and then “Nothing was ordered.”

**S04. The payment is not possible at the moment.** In the form, before a check of the name (ROUTE_UNAVAILABLE).

> This payment is not possible at the moment. Nothing was ordered. Please try again later.

**S05. The bank cannot offer the payment now.** In the form, for ACCOUNT_BLOCKED and for REVIEW, whatever the ground is.

> We cannot offer this payment now. Nothing was ordered. Your balance shows what you can use now. You can reach us on {customer line} or at {address}.

## After the order

**N01. Accepted** (NTC-02)

> **We have accepted your order**
> *The payment*
> Placed: {time placed}
> Counts as received on: {day of receipt}
> At the bank of the payee at the latest on: {latest day}
> {amount} was held on your account at that time. The payment has not been executed yet.

**N02. Sent** (NTC-02)

> **We have sent your payment**
> *The payment*
> Debited from your account: {amount}, value date {value date}
> The result is not known yet.

**N03. A request to withdraw, not decided** (NTC-02, SCT-02)

> **We have your request to withdraw an order**
> *The payment*
> We received your request on {time of the request}. We will not send the order until we have decided whether your request counts.

**N04. The request does not count**

> **Your order goes on**
> *The payment*
> Your request to withdraw this order does not count. The reason: {reason}. The order goes on, with the same days as before.

{reason} is this one, or a sentence that the person who decided wrote and a second person read:

> it reached us after {last time to ask} on {day of receipt}, which was the last time to ask

**N05. Any other request to withdraw**

> **Your request does not stop this payment**
> *The payment*
> We received your request on {time of the request}. It does not stop the order. One of our people looks at your request. You get no other receipt for it.

**N06. Withdrawn**

> **Your order was withdrawn**
> *The payment*
> We will not send this order. You can use the {amount} that was held again.

If a check still keeps the amount, N19 takes the place of N06.

**N07. Never left the bank, money given back**

> **Your payment did not take place**
> *The payment*
> This payment was not sent and did not take place. It never left our bank.
> [N02 went out: Our notice of {day of N02} said that we had sent it. That was not right.]
> Credited to your account: {amount}, value date {value date}
> [the money cannot be used: Your balance shows this amount as not available.]
> We are looking at whether we owe you anything more for this.

**N08. Rejected or cancelled at the service, money given back**

> **Your payment did not take place**
> *The payment*
> This payment did not take place. The reason: the payment could not be carried out between the banks.
> Credited to your account: {amount}, value date {value date}
> [the money cannot be used: Your balance shows this amount as not available.]
> [a review was opened: We are looking at whether we owe you anything more for this.]

**N09. The money came back**

> **Your payment came back**
> *The payment*
> The money came back. The reason: {reason from outside}.
> Credited to your account: {amount}, value date {value date}
> [the money cannot be used: Your balance shows this amount as not available.]

{reason from outside} is one of the first three texts of **Reasons from outside** in [[Payment-Notices]], in these words:

> the bank of the payee holds no account with this number
> the account of the payee is closed
> the bank of the payee could not credit the payment

**N10. Did not take place, and the bank had already given the money back**

> **Your payment did not take place**
> *The payment*
> It is now certain that this payment did not take place. You already have the money: we credited {amount} on {day of the credit}, and this settles it. We do not credit it a second time.

**N11. Settled, and the bank had already given the money back**

> **The bank of the payee has the money**
> *The payment*
> The bank of the payee has had the money since {time of the settlement}.
> The {amount} that we credited on {day of the credit} stays on your account. We take nothing back by ourselves.

**N12. The money came back, and the bank had already given it back**

> **Your payment came back**
> *The payment*
> The money came back. You already have it: we credited {amount} on {day of the credit}, and this settles it. We do not credit it a second time.

**N13. No result in time** (SCT-07)

> **We do not know the result of your payment yet**
> *The payment*
> We sent this payment on {time of the sending}. We still do not know its result, and we are asking for it.
> You can ask us to trace the payment. This is free. You do it at the payment in your account or on {customer line}.
> Please wait for the result before you order this payment again.

**N14. Money given back while the result is unknown**

> **We have given you the money back**
> *The payment*
> Credited to your account: {amount}, value date {value date}
> [the money cannot be used: Your balance shows this amount as not available.]
> The result of the payment is still not known. We go on asking and will tell you.
> The first payment may still arrive. Please wait for the result before you order this payment again.

**N15. The result comes after N13**

> **The bank of the payee has the money**
> *The payment*
> The bank of the payee has had the money since {time of the settlement}. Our notice of {day of N13} said that the result was not known. It is now known.

If the bank had already given the money back, N11 takes the place of N15.

**N16. A name check may have been wrong** (NCK-03). Only for a payment whose check was answered with a key that was reported.

> **The check of a name may have been wrong**
> *The payment, without the line on the name check*
> Before this order we checked the name and the account number. Our answer was: {result}. We have learned that this answer may have been wrong.
> [the payment has not ended: Your order goes on.]
> [the payment did not end without settling: When the payment has been sent, please ask the payee whether the money is there. If it went to somebody else, tell us at once on {customer line}.]

{result} is one of “match”, “almost right”, “no match” or “not checked”. The name that the other bank returned is never in this notice.

## Refusal

**N17. We refused your order** (NTC-03)

> **We have not executed your order**
> *The payment, without the lines that the order did not have*
> We did not execute this order. The reason: {text of the reason}
> No money left your account.
> [there was a hold: You can use the {amount} that was held again.]
> [the payer can correct it: {how to correct it}]
> [another reason is known and may be told: There is another reason: {text of the reason}]
> [a new order is possible: A new order needs a new check of the name and a new confirmation.]
> There is no charge.

| ID | Result | Reason | How to correct it |
|---|---|---|---|
| T01 | ACCOUNT_CLOSED | The account is closed. | The line is not printed, and neither is the one on a new order |
| T04 | NAME_MISSING | The name of the payee is missing. | Enter the name of the person or company that should get the money. Order again. |
| T05 | INVALID_ACCOUNT | The account number of the payee is not valid. | Compare it with the number that the payee gave you. A number at {other bank} has {number of characters} characters and starts with {country letters}. Order again. |
| T06 | INVALID_AMOUNT | The amount is not valid. | Enter an amount above zero with at most two digits after the point, for example 50.00. Order again. |
| T07 | FIELD_RANGE | The amount is too high. | The highest amount for one payment is €999,999,999.99. Order again. |
| T08 | UNSUPPORTED | We do not offer this payment. | From this account you can send an ordinary payment in euros to an account at {other bank}. |
| T09 | ROUTE_UNAVAILABLE | This payment is not possible at the moment. | Please order again later. |
| T10 | PAYEE_CHECK_MISSING | The name of the payee has not been checked yet. | Start the check again, look at its result, and order again. |
| T11 | NOT_AUTHORISED | The order was not confirmed as your contract asks. | Confirm with both your device and your secret. Order again. |
| T12 | BANK_LIMIT | The amount is above our limit of {limit} for one order. | Order again with a smaller amount. |
| T13 | INSUFFICIENT_FUNDS | The available amount on your account is not enough. | Order again with a smaller amount or when there is more money on the account. |
| T14 | REVIEW before the acceptance, for a reason that may be told | We cannot carry out this order now. | [a date is known: We expect to have settled this by {date}. Order again after that.] [no date is known: Please call {customer line}.] |

T02, T03 and T15 have texts of their own: S08, N18 and S10. The number of characters is 16 at BE, with the letters BE, and 27 at FR, with the letters FR. No bank of the first run has a limit, so T12 is not used there. It stands here because the rule names it.

**N18. Not executed, without a reason** (first text of **What the customer is told** in [[Payment-Checks]]). For ACCOUNT_BLOCKED, for money that a check stops, and for every order that ends because of a check, a block or a restriction. The words are the same for every ground. If the order had been accepted and its money stays held after its end, N19 is sent and not N18.

> **We have not executed your order**
> *The payment, without the lines that the order did not have*
> We did not execute this order. No money left your account.
> Your balance shows what you can use now. You can reach us on {customer line} or at {address}.

**N19. The amount cannot be used yet** (third text of the same table). For an order that has ended and whose money stays held.

> **Your order has ended**
> *The payment*
> This order has ended and will not be sent. The amount cannot be used yet.
> You can reach us on {customer line} or at {address}.

**N20. An accepted order was not sent** (NTC-03). Also if the bank ends it earlier, for example because the holder says that somebody else gave it.

> **We have not carried out your order**
> *The payment*
> We did not carry out this order.
> [the last time to send has passed: It could be sent only until {last time to send}.]
> [the reason is known and may be told: The reason: {reason}]
> No money left your account.
> [the account is open: You can use the {amount} that was held again.]
> [a review was opened: We are looking at whether we owe you anything for this.]
> [the last time to send has passed, and the login works: You can order the payment again. You need a new check of the name and a new confirmation.]

{reason} is one of these, or a sentence that the person who decided wrote and a second person read:

> payments to {other bank} were not possible until then.
> you told us that you did not give this order.
> we had not decided in time on your request to withdraw the order.
> our own systems did not work in time.

If a check, a block or a restriction is behind it, only N18 or N19 is used.

**S06. The answer on the screen.** After the confirmation the screen shows the text of the notice that goes to the mailbox: N01, N17, N18, N19 or N20. S07 to S10 stand alone, because no notice belongs to them.

**S07. We are still deciding**

> We are still deciding on this order. It may still be paid. Please do not order it again. You find its state under your payments.

**S08. No right to the account** (FORBIDDEN). Only on the screen.

> You cannot order from this account. This attempt did nothing. We do not know here whether an earlier order exists. Please check that before you order again.

**S09. No answer reached the screen, or the bank cannot write its records**

> We do not know yet whether your order reached us. It may still be paid. Look for it under your payments. If you press “Try again” here, we send the same order again and never a second one.

**S10. Another order under the same key** (CONFLICT)

> You already gave an order with other details from this page. Its reference is {reference}. Its state: {state}. What you sent now did nothing.

## Money that arrives

**N21. Credited** (NTC-04)

> **You have received money**
> Reference: {reference}
> From: {name of the payer as received}
> Credited to your account: {amount}, value date {value date}
> Charges: {charges}
> [the money cannot be used: Your balance shows this amount as not available.]

**N22. Waiting** (fourth text of **What the customer is told**). Without an amount, a name or a reference.

> **An amount has arrived**
> An amount has arrived for you and cannot be credited yet.

## A notice that was wrong or missing

**N23. Correction** (NTC-06)

> **Our notice {number of the wrong notice} was wrong**
> Our notice {number of the wrong notice} of {day of the wrong notice} was wrong. It said: “{the wrong sentence}”
> This is right: {the right sentence}
> The wrong notice stays in your mailbox. This correction changes nothing on your account.

The person who found the mistake writes both sentences, and a second person reads them. If the wrong sentence holds a fact about somebody else, it is described and not repeated. If the books were wrong too, their correction is an entry of its own, and the last sentence is left out. A missing notice is sent with its own text and the line *late* in the head.

## Traces, requests and reports

**N24. Receipt** (CFG-05, HND-01). For a trace, a request for the money back, a report of a payment that was not ordered, a complaint and any other report.

> **We have your message**
> [it is about a payment: *The payment*]
> On {time of the message} we received this from you: {kind of message}. Case number: {case number}
> {what happens next}

| Kind of message | What happens next |
|---|---|
| request to trace the payment | We started the trace at once. It is free. We tell you what we find. |
| request for the money back | This payment was already sent. One of our people decides what can be done and tells you. We cannot promise that the money comes back. |
| report of a payment that you did not order | We check at once that it is you who reports it. If you did not order this payment, and it was debited, you get the money back at the latest on {next business day}, unless the law lets us wait. If you did not order it and it was not sent, the order ends. We tell you then what happens to the money. |
| complaint | You get a full answer by {business day 15 after the receipt}. If something outside our control makes this impossible, we write to you by then with the reason and the last day. |
| report | One of our people looks at it. We contact you if we need something from you. |

Somebody without a right to the account gets only this, by telephone, letter or at the bank:

> Thank you. We have your report. Case number: {case number}. We can give you no information on an account.

**N25. Result of a trace** (SCT-14)

> **What we found about your payment**
> *The payment*
> [settled: The bank of the payee has had the money since {time of the settlement}. If the payee does not find it, the payee should ask {other bank} and name the reference.]
> [not sent yet: We have not sent this payment yet.]
> [ended before the sending: We did not send this payment. No money left your account.]
> [no result yet, also if two proofs contradict each other: We still do not know the result. We go on asking and will tell you.]
> [did not take place: This payment did not take place. We gave you the money back on {day of the credit}. We do not credit it a second time.]
> [came back: The money came back. You have had it since {day of the credit}. We do not credit it a second time.]

## Signing in

**S11. The sign-in page**

> Sign in to {bank} with your device and your secret.
> Lost your device, or does somebody know your secret? Call {customer line} at any hour. The call is free, and we block your login at once.

**S12. The sign-in did not work.** The same words after a wrong device, a wrong secret, an unknown login and a login of the other bank.

> The sign-in did not work. Please try again.

**S13. Blocked for one hour.** After five attempts in a row, also for an unknown login.

> This login is blocked until {end of the block}, because five attempts in a row did not work. You can try again after that. For help call {customer line}.

**S14. Blocked for another reason.** Also after ten wrong attempts in a row with an unknown login.

> This login is blocked. Please call {customer line} or come to {address}.

**S15. Nobody can sign in**

> Nobody can sign in at the moment. Please try again later. You can still report a lost login on {customer line} at any hour.

**S16. The session has ended**

> You are signed out. Signing out does not stop an order that you confirmed.

If the session ended because the login was blocked, S14 is shown in its place.

## Looking at the account

**S17. Older figures**

> These figures are from {moment of the figures}. Newer entries may be missing.

**S18. No figures**

> We cannot show your figures now. Please try again later or call {customer line}.

**S19. An order that is not in the list**

> No such order has reached us so far. An order can still be on its way. To ask, call {customer line}.

**S20. An answer about money that is not available.** On the telephone too, and only if the customer asks.

> This amount cannot be used yet.

**S21. An answer about an order that waits.** On the telephone too.

> The order has not been executed yet.

While N22 counts, the view of the payee shows the sentence of N22 and nothing more about it.

## E-mails

An e-mail has no name, no amount, no other person, no account and no link.

**E01. Something new** (NTC-05)

> Subject: Something new from {bank}
> There is something new in your mailbox at {bank}. Sign in the way you always do to read it. This e-mail has no link, and we never ask for your secret.

**E02. Five wrong attempts** (CUS-05)

> Subject: Your login at {bank} is blocked for one hour
> Five attempts in a row to sign in with your login did not work. The login is blocked until {end of the block}.
> After five more wrong attempts in a row it stays blocked until you have come to us.
> Was it not you? Call {customer line} at any hour. The call is free.

## Letters

Each letter starts with the name and the address of the customer and the day. It ends with “{bank}, {address}, {customer line}”. No letter holds a secret or anything that could start a login.

**L01. A notice by letter** (NTC-05). It stands above the full text of the notice.

> Here is a notice of {bank}. You get it by letter because {reason}.

| When | {reason} |
|---|---|
| No login works | you have no login that works at the moment |
| The customer prefers letters | you asked us to write by letter |
| The e-mail came back | our e-mail of {day} did not reach you. Please give us a new e-mail address on {customer line} |

**L02. Your login works** (CUS-04)

> Your login at {bank} was activated on {time of the activation} at {address}.
> Was it not you? Call {customer line} at any hour. The call is free, and we block the login at once.

**L03. Five wrong attempts** (CUS-05)

> Five attempts in a row to sign in with your login did not work. The login is blocked until {end of the block}.
> After five more wrong attempts in a row it stays blocked until you have come to us.
> Was it not you? Call {customer line} at any hour. The call is free.

**L04. Your login stays blocked** (CUS-05). After five more wrong attempts.

> Your login at {bank} is blocked since {time of the block}, because five more attempts in a row did not work.
> Please come to {address} with your identity document. You can keep your device and choose a new secret. Until then you cannot order. Money still arrives, and our notices come by letter.
> Was it not you? Call {customer line} at any hour. The call is free.

**L05. We have blocked your login** (CUS-06). After a report or a sign that the bank saw.

> Your login at {bank} is blocked since {time of the block}. The reason: {reason}.
> Until you have a login that works, you cannot order, and there is no other way to order at present. Money still arrives, and our notices come by letter.
> You can ask at any hour on {customer line} for the end of the block. If the reason was wrong or has ended and nobody else can know your login, the same login works again. Otherwise you get a new one at {address}. Please bring your identity document.

| Ground | {reason} |
|---|---|
| The holder reported it | you reported on {time of the report} that it was lost, stolen or known to somebody else |
| Somebody else reported it | somebody reported to us that it was lost, stolen or known to somebody else |
| The bank saw signs | we saw signs that somebody else may be using it |

If telling the reason would make the login less safe, or the law forbids it, the second sentence is left out. The bank records why.

**L06. Are these orders yours?** (CUS-06). By letter, or read out on the telephone after the bank has checked that it speaks to the holder, never by e-mail and never to an address or number that was changed since the time in question.

> We need to know which of these orders you gave. We have not sent those marked “waits”.
> {for each order: reference, payee as entered, amount, time placed, and “sent” or “waits, can be sent until {last time to send}”}
> Please call {customer line} as soon as you can. If you did not give an order marked “sent”, tell us at once. Clause 8 of your contract says when you get the money back.
> An order that waits ends if we do not hear from you in time. You can order again once you have a login that works.

**L07. Proof of your report** (CUS-06). On request, for 18 months after the report.

> You reported to {bank} on {time of the report} that your login was lost, stolen or known to somebody else. We blocked it on {time of the block}. Case number: {case number}

**L08. The block has ended** (CUS-06)

> The block of your login at {bank} ended on {time of the end}. The same login works again.
> Did you not ask for this? Call {customer line} at any hour. The call is free.

## Spoken at the bank and on the telephone

**P01. A report of a lost login.** The bank blocks first. Before the caller is verified as the holder:

> We have your report of {time of the report}. If there is such a login, it is blocked. Your case number is {case number}. We never ask for your secret.

After that:

> Your login is blocked since {time of the block}.

**P02. No account can be opened** (CUS-01). The same words for every reason.

> We cannot open the account now.

**P03. A call back before the end of a block** (CUS-06). At a number that the bank had before the block.

> This is {bank}. You asked us to end the block of your login. We now ask you some questions to check that we speak to the holder. We never ask for your secret.

## An example

Run 1 of [[First-Release-Behaviour]]. Anna orders €50 for Marc on Tuesday at 10:00.

> Bank BE · Notice BE-N-1 · Tuesday 2 March 2027, 10:00
>
> **We have accepted your order**
> Reference: BE-REF-1
> To: Marc Petit
> Account number: FR76 9999 9000 0100 0000 0000 115
> Amount: €50.00
> Charges: €0.00
> Placed: Tuesday 2 March 2027, 10:00
> Counts as received on: Tuesday 2 March 2027
> At the bank of the payee at the latest on: Wednesday 3 March 2027
> €50.00 was held on your account at that time. The payment has not been executed yet.
>
> Questions? Call the customer line of Bank BE or write to Voorbeeldplein 1, 1000 Brussels. Did somebody else use your login? Call at any hour. The call is free.

The form of a number and of a reference is an example. The design decides on it.

## Which text belongs to which rule

| Texts | Rule |
|---|---|
| S01, S02 | NTC-01 |
| S03 to S05 | ENT-09, NTC-03 |
| N01 to N15 | NTC-02 |
| N17 to N20, T01 to T14, S06 to S10 | NTC-03 |
| N21, N22 | NTC-04 |
| E01, L01, the head of each notice | NTC-05 |
| N23, the line *late* | NTC-06 |
| P02 | CUS-01 |
| S11 to S16, E02, L02 to L08, P01, P03 | CUS-04 to CUS-06 |
| S17 to S21 | SEE-05, SEE-06 |
| N16 | NCK-03 |
| N24, N25 | CFG-05, HND-01, SCT-14 |

## What this note chooses

No approved rule fixes these points. The owner accepted them with this note.

1. *N13 and N14 ask the payer to wait* before ordering again. The rule asks only for the facts before it. The sentence protects against a second payment and promises nothing.
2. *N16 asks the payer to check with the payee.* NCK-03 says only that the check may have been wrong.
3. *N20 says that the payer can order again,* and N25 that the payee should ask the own bank. No rule asks for either.
4. *A person can write a reason* in N04 and N20 and the sentences of N23, and a second person reads it. The rules ask for the reason and cannot foresee each one.
5. *A trace gets a written result* (N25). SCT-14 asks for a report and names no form.
6. *An e-mail holds no link,* so that a customer learns never to follow one.
7. *A text with a missing field is not sent,* and operations are alerted.
8. *Every text is in English,* see [[First-Release-Contracts]].

## Texts that a person writes

No approved rule says what these texts hold. If the event occurs, the case goes to REVIEW, and an assigned person writes the text: the refund of a payment that the payer denied, the texts after a death, a loss of control or a legal restriction, the answer to a complaint, the result of the look at what the bank owes, an answer to another bank that asks for money back, and the end of an account. The four runs need none of them, apart from the result of the look in run 3, for which no rule asks the bank to write to Anna.
