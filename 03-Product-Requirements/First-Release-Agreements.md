# Agreements of the first release

Proposal · 2026-12-31. These are the exact words that Bank BE, Bank FR and the clearing service confirm to each other in the first release, and the words that they use on the second path and in the one notice outside the message profile. The approved rules say what must be confirmed and what follows from it. They come first. If a text here differs from a rule, the text is wrong.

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

The person who calls names the own side and the time. The person who is called says the words again and calls back at the recorded contact if there is a doubt. Both sides record the words and the time. No word names a customer, apart from the account number in W08.

| ID | When | Words | Rule |
|---|---|---|---|
| W01 | A bank has opened, or opens again | “{name} is open since {time}.” | LAU-05 |
| W02 | A bank closes | “{name} is closed from {time}.” | LAU-05 |
| W03 | A bank switches off its receiving or sending | “{name} does not {receive or send} ordinary payments from {time} on.” | LAU-02 |
| W04 | All three switch it on again | “{name} {receives or sends} ordinary payments again from {time} on. We confirm this together with {the two others}.” | LAU-02 |
| W05 | The one who is called | “We have received this at {time}. From {time} on we count it as you said.” | LAU-02, LAU-05 |
| W06 | A key may be in other hands | “The key {fingerprint} of {name} for {payments or names} may be in other hands since {time, or: we do not know since when}. Do not act on any message signed with it that you receive from now on.” | HND-01, NCK-03 |
| W07 | A message is set apart because its signature or sender does not fit | “We have set apart a message that names you as its sender. ID {message ID}, received at {time}. Did you send it?” | KEY-03, MSG-09 |
| W08 | The answer to W07 | Two people say: “We {sent or did not send} a message with the ID {message ID}.” For a payment the two operators of the case add: “Its amount is {amount}, the account of the payee is {account number}, and its content is what we stored.” | KEY-03 |
| W09 | The service has lost its records | “The service has lost its records. They are proven up to {time}. It does not open again in this run. No new payment can be sent.” | SVC-03 |
| W10 | A bank with an older copy is asked about anything | “The records of {name} are not complete since {time}. We cannot say whether we have what you ask about.” | LAU-06 |
| W11 | The service switches off a bank for security | “The service has switched off {receiving or sending} of {name} from {time} on, for a reason of security. All three of us must confirm before it is switched on again.” | SVC-02 |
| W12 | The question with an unknown key in a link check has arrived | “In the link check we have set apart your question {message ID} with the unknown key.” | LAU-04 |
| W13 | A side has confirmed a new key of the other | “Two of us have confirmed your key {fingerprint}, from {start} to {end}.” | KEY-02 |
| W14 | A bank asks for the end of an item that has not settled, after a report about its key | “Please cancel the item {message ID}. The reason: {the payer did not order it, we sent it twice, or we have no order for it}.” | HND-02 |
| W15 | A bank plans a pause of the name check | “{name} does not answer questions about names from {time} to {time}.” | NCK-04 |
| W16 | A bank gets more than ten questions about one number in 24 hours | “Since {time} you have asked more than ten times about one account number of ours. Please look at why.” | NCK-05 |

W01 and W02 say nothing about the reason.

## V01. The rejection in words

If no reason code of the message profile is true, the service tells the payer's bank the reason in words (SVC-08, PRF-03). The bank never passes these words on to a customer. The customer reads N08 in [[First-Release-Notices]].

The last words are {reason}. There are three:

| Cause | {reason} |
|---|---|
| The payee's bank has switched off its receiving, or is closed | {name of the payee's bank} does not receive ordinary payments at present |
| The payer's bank has switched off its sending | {name of the payer's bank} has switched off its sending of ordinary payments |
| The service has switched it off for security | the service passes no ordinary payments to {name of the payee's bank} at present |

Any other cause without a true code goes to two people of the service, who write the reason.

> Rejection {ID of this notice}. Item: {original references}. Amount: {amount}. Rejected at {time of the rejection}. Nothing has settled, and no position has changed. Reason: {reason}.

## What this note chooses

No approved rule fixes these points. They are proposals of this note.

1. The person who is called says the words again, and calls back if there is a doubt.
2. The confirmation repeats three duties that LAU-02 already holds, so that the people who sign know them.
3. The words of the table and of V01. The rules say what they hold.
