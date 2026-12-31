# Agreements of the first release

Accepted by the owner on 31 December 2026, see [[Decision-Log]], apart from the additions named in the last section. These are the exact words that Bank BE, Bank FR and the clearing service confirm to each other in the first release, and the words that they use on the second path and in the one notice outside the message profile. The approved rules say what must be confirmed and what follows from it. They come first. If a text here differs from a rule, the text is wrong.

**What this is not.** It is no membership contract of a real payment scheme and holds no price, no liability and no way to settle a dispute. [[Service-Setup]] leaves these open. The addresses in the network and the fingerprints come from the technical design and the set-up of each run. An empty field keeps the link closed.

## A01. Joining the payment service

Bank BE, Bank FR and the service each fill in a sheet with the facts below and compare them over the second path (LAU-02, SVC-02). Each bank gets the first two tables and only its own column of the third. Only the service has both columns. Two people of each side confirm it. The values are those of [[First-Run-Values]].

| Fact | Bank BE | Bank FR | Service |
|---|---|---|---|
| Name | Bank BE | Bank FR | Clearing service of this test |
| ID | BANK-BE | BANK-FR | SERVICE-1 |
| Address | {address of BE} | {address of FR} | {address of the service} |
| Key to the service, or to each bank | {fingerprint}, from {start} to {end} | {fingerprint}, from {start} to {end} | One for each bank: {fingerprint}, from {start} to {end} |
| Contact on the second path | {contact} | {contact} | {contact} |
| Sends ordinary payments | Yes, to BANK-FR | Yes, to BANK-BE | Not used |
| Receives ordinary payments | Yes, from BANK-FR | Yes, from BANK-BE | Not used |

| Fact for all three | Value |
|---|---|
| Message version | {message version} |
| Open days | Monday to Friday, without {closed days} |
| Windows | 09:00, 12:00 and 16:00, Brussels time |
| Start of payments | {start in UTC}, which is {start in Brussels time} |

| Fact that only one bank and the service confirm | Bank BE | Bank FR |
|---|---|---|
| Opening position | €1,000.00 on {time of the opening position}, ID F-BE | €1,000.00 on {time of the opening position}, ID F-FR |

**The confirmation of each side**

> We, {name}, have compared every fact on this sheet that concerns us over the second path. They are the same as in our own records. Payments start at {start in UTC}, and not before all three sides have confirmed.
> Until then, and while one fact differs, we send no payment. We change none of our own entries only to make it match.
> If one of these facts is to change later, we confirm it again with the others for a later instant. Until then the old fact counts. We may switch off our own sending or receiving without the others, and we tell them before.
> Confirmed by {first person} and {second person} on {time of the confirmation}.

**What the service tells each bank**

> {other bank} has confirmed the facts that concern both of you: names, IDs, message version, open days, windows, directions and the start.

**If something differs**

> The facts are not the same on all sides. Nothing starts. It is about: {name of the fact}. Please check your own source before you change anything.

**If a side does not answer**

> {name} has not confirmed yet. Nothing starts.

## A02. The link on which names are checked

Bank BE and Bank FR confirm this sheet directly with each other over the second path (NCK-04). The service has no part in it. The key is used for nothing else.

| Fact | Bank BE | Bank FR |
|---|---|---|
| Name and ID | Bank BE, BANK-BE | Bank FR, BANK-FR |
| Address | {address of BE for names} | {address of FR for names} |
| Key | {fingerprint}, from {start} to {end} | {fingerprint}, from {start} to {end} |
| Contact on the second path | {contact} | {contact} |
| Start of the link | {start in UTC} | The same |

> We, {name}, have compared every fact on this sheet over the second path. They are the same as in our own records. We ask about a name only for a customer who wants to pay, or in a declared rehearsal. We use an answer only to show it to this customer, for a dispute, for a fault and to find a misuse. While we are open we answer at every hour of every day, and tell the other bank before a planned pause.
> Confirmed by {first person} and {second person} on {time of the confirmation}.

## Words on the second path

The person who calls names the own side and the time. The person who is called says the words again and calls back at the recorded contact if there is a doubt. Both sides record the words and the time. No word names a customer, apart from the account numbers in W08, W21 and W25 and the name of the payer in W25. STK-01 asks for what a bank needs to book and check a payment.

| ID | When | Words | Rule |
|---|---|---|---|
| W01 | A bank has opened, or opens again | “{name} is open since {time}.” | LAU-05 |
| W02 | A bank closes | “{name} is closed from {time}.” | LAU-05 |
| W03 | A bank switches off its receiving or sending | “{name} does not {receive or send} ordinary payments from {time} on.” | LAU-02 |
| W04 | All three switch it on again | “{name} {receives or sends} ordinary payments again from {time} on. We confirm this together with {the two others}.” | LAU-02 |
| W05 | The one who is called | “We have received this at {time}. From {time} on we count it as you said.” | LAU-02, LAU-05 |
| W06 | A key may be in other hands | “The key {fingerprint} of {name} for {payments or names} may be in other hands since {time, or: we do not know since when}. Do not act on any message signed with it that you receive from now on.” | HND-01, NCK-03 |
| W07 | A message is set apart because its signature or sender does not fit | “We have set apart a message that names you as its sender. ID {message ID}, received at {time}. Did you send it?” | KEY-03, MSG-09 |
| W08 | The answer to W07 | Two people say: “We {sent, did not send, or cannot say whether we sent} the message with the ID {message ID} that you received at {time}.” If the bank says that it sent a payment, the two operators of the case add: “Its amount is {amount}, the account of the payee is {account number}, and its content is what we stored.” | KEY-03, STK-01 |
| W09 | The service has lost its records | “The service has lost its records. They are proven up to {time}. It does not open again in this run. No new payment can be sent.” | SVC-03 |
| W10 | A bank with an older copy is asked about anything | “The records of {name} are not complete since {time}. We cannot say whether we have what you ask about.” | LAU-06 |
| W11 | The service switches off a bank for security | “The service has switched off {receiving or sending} of {name} from {time} on, for a reason of security. All three of us must confirm before it is switched on again.” | SVC-02 |
| W12 | The question with an unknown key in a link check has arrived | “In the link check we have set apart your question {message ID} with the unknown key.” | LAU-04 |
| W13 | A side has confirmed a new key of the other | “Two of us have confirmed your key {fingerprint}, from {start} to {end}.” | KEY-02 |
| W14 | A bank asks for the end of an item that has not settled, after a report about its key or the key of the service | “Please cancel the item {message ID} that you received at {time}. The reason: {the payer did not order it, we sent it twice, we have no order for it, or we have given the money back after a result that you never gave}.” | HND-02, STK-01 |
| W15 | A bank plans a pause of the name check | “{name} does not answer questions about names from {time} to {time}.” | NCK-04 |
| W16 | A bank gets more than ten questions about one number in 24 hours | “Since {time} you have asked more than ten times about one account number of ours. Please look at why.” | NCK-05 |
| W17 | The other bank, which quotes the references, asks about a payment that has settled and is not yet credited, and the change on the statement is still open under SVC-07 | “The money for {original references} has settled. It is not yet credited.” | SVC-07 |
| W18 | A side does not know whether its message or its word has arrived | “Have you received {our message {message ID}, or: our word of {time} that {the words}}?” | LAU-05, SCT-21, MSG-05 |
| W19 | The answer to W18 | “We {received it at {time}, received it at {time} and have set it apart, or: have no record that we received it}.” | LAU-05, SCT-21, MSG-05 |
| W20 | The service has closed an isolated message without effect | “We have closed your message {message ID}, received at {time}, without any effect, because {it repeats an item that we already have, its ID belongs to other content, or this answer came too late or contradicts a result}. The item {message ID of the first item, or of the item that it answers} {has settled at {time}, waits in the queue, was rejected at {time}, was cancelled at {time}, or is set apart and has no result yet}.” | SVC-04, MSG-09 |
| W21 | The service gives the list after a report about a key, or one line for an item that it set apart later | “The key {fingerprint} was reported at {time}. We read you {every line since the start of the run, or: one more line}. {Item, cancellation of {message ID}, result, funding event or statement}, {message ID}, {amount}, {account number of the payee}, {received or sent} at {time}, {waits, is set apart, has settled with the settlement ID {settlement ID}, was rejected at {time}, or was cancelled at {time}}. {the next line}. That is the end, {number} lines.” For a funding event the line names its ID, amount and time. For a statement it names its number, date, first and last position. | STK-01 |
| W22 | Two operators of the bank answer a line of the list | “{message ID}, received at {time}: {we find it genuine, it is forged, or we cannot say}.” For a forged item that waits and is no Return they add: “Please cancel it.” For something that the list lacks: “We {sent, or: have received at {time}} {kind and ID}. It is not on your list.” For a line of the service: “{ID}: {we have the same, or: we did not receive it}.” The service answers what its list lacks: “{We never gave it, or: we gave it at {time}}.” | STK-01 |
| W23 | The owner says that a reported key was safe | “The key {fingerprint} was in nobody else's hands. The reason: {reason}.” | STK-01 |
| W24 | The service ends the stop of a key | “The stop of the key {fingerprint} ends at {time}. Messages that arrive from then on count again.” | STK-01 |
| W25 | The key of the service is stopped, after each pass and each funding event, and for each line that the bank did not receive | “{original references or ID of the funding event}: {it settled at {time} with the settlement ID {settlement ID}, it was rejected at {time} because {the words of V01, or for an original: the position of {the bank that sent it} was too small at its last window, code ED05}, it was cancelled at {time}, or the money was entered at {time}}. Amount {amount}. {For the bank that receives it: Account number of the payee {account number}, name of the payer {name}, account number of the payer {account number}.} {For a Return: It sends back {original references}. The reason: {reason}.}” Or: “Nothing of yours in this pass.” | STK-01 |
| W26 | The key of the service is stopped, and a statement of midnight is due | “Statement {number} of {date}. It begins with {amount} and ends with {amount}. The lines are: {settlement ID or ID of the funding event}, {amount}, {in or out}, at {time}, {references of the item and of its original}. {the next line}. That is the end, {number} lines.” | STK-01 |
| W27 | A bank asks for a result while a key is stopped | “What is the state of {the item with the original references, or: the statement {number}}?” | STK-01 |
| W28 | The answer to W27 | For a result the service says W25. Otherwise: “At {time} it {waits, is set apart, or is not known to us}.” For a statement it says W26. | STK-01 |
| W29 | A bank asks once for the money of a forged item that settled | “The item {settlement ID} over {amount} was forged with our key. Please give the money back.” | STK-01 |
| W30 | The answer to W29 | “We received your request at {time}. We cannot give the money back.” Only if the payee has already ordered a new transfer for it and the law lets the bank say so: “The payee has ordered a new transfer of {amount}.” | STK-01, HND-02 |

W17 names no payee, no account number and no amount. The bank says it in place of W19 as long as the change is open, and never says then that nothing has arrived. A bank with an older copy says W10 in place of W17 and W19. After a loss of its records the service says W09 in place of W19 and W20. A side that cannot read its records at the moment says that, and not that it has no record. W19 says only what the records show. It is no result of a payment, and nobody sends a payment again or moves money because of it. W20 follows **Messages that a service has isolated** in [[Clearing-Settlement]] and is never called a rejection. If there is no such item, its second sentence is left out. If the message was forged, the service tells the true owner of the key in the call of W07 and W08 and does not say W20.

W01 and W02 say nothing about the reason.

STK-01 in [[Stolen-Key-Stop]] was approved while these words were written. After a report about a key it asks for W21 to W30. An account number or the name of a payer is read out only where these lines name it.

## V01. The rejection in words

If no reason code of the message profile is true, the service tells the bank that sent the item the reason in words (SVC-08, PRF-03). The bank never passes these words on to a customer. For an original the payer reads N08 in [[First-Release-Notices]].

The last words are {reason}. An original that a pass rejects on its last window for lack of cover gets the code ED05 and not this notice. If a last window was missed and its pass is no longer run, the reason is the window that has passed, with or without cover. If a code is true for one of the other causes, the service sends the code. Otherwise it takes the line of the cause for which it rejected the item. The lines on flags and on the link count only if the flag or the link was off when the service received the item. If several of these were off then, it takes the first of them:

| Cause | {reason} |
|---|---|
| Two people of the service have found that the item is invalid | two people of the service have found that this item cannot be used, because {what is wrong with it} |
| The payee's bank has switched off its receiving, or is closed | {name of the payee's bank} does not receive ordinary payments at present |
| The payer's bank has switched off its sending | {name of the payer's bank} does not send ordinary payments at present |
| The service has switched off the receiving of the payee's bank or the sending of the payer's bank for a reason of security | the service passes no ordinary payments {to {name of the payee's bank}, or: from {name of the payer's bank}} at present |
| The link of one of the two banks is off | the link of the service with {name of the bank} is not in operation |
| No window is left, because the item came too late, a window was missed or a finding came late | the last window of this item, {last window}, has passed |
| A Return has no cover on its last window | the position of {name of the bank that sent it} was too small for this item at its last window, {last window} |

The two people write what is wrong with an invalid item, and the reason for any other cause without a true code. They name no customer and no check.

While the key of the service on this link is stopped, the bank hears a rejection only over the second path (STK-01).

The three lines about flags are only for an original, because flags do not matter for money going back. If the first payment has settled, a rejected Return does not change that, and the money stays with the bank that wanted to send it back (CLR-08). Only then the notice ends with this sentence: “This ends only this attempt. The first payment stays settled.”

> Rejection {ID of this notice}. Item: {original references}. Amount: {amount}. Rejected at {time of the rejection}. This item has not settled and has changed no position. Reason: {reason}.

## What this note chooses

No approved rule fixes these points. The owner accepted them with this note.

1. The person who is called says the words again, and calls back if there is a doubt.
2. The confirmation repeats three duties that LAU-02 already holds, so that the people who sign know them.
3. The words of the table and of V01. The rules say what they hold.

**Added after the acceptance.** The technical design needed more sentences. These are proposals that the owner has been told of and has not accepted one by one: W17 to W20 with the paragraph below the table that explains them, and in V01 the lines for an invalid item, a link that is off, a last window that has passed and a Return without cover, with the text around them. V01 also says more exactly which line counts, that a bank “does not send” and that this item has not settled, and its line on security now covers both directions. W14 now names the time at which the service received the item and a fourth reason, and W08 names this time too and lets the bank say that it does not know, as STK-01 asks. The approved rule STK-01 then needed W21 to W30. They too are proposals that the owner has not accepted one by one, and so are the time of receipt in W20 and the longer sentence above the table on what names a customer. [[First-Release-Supplement]] asks the owner to accept all these additions.
