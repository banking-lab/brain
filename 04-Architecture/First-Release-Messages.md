# Messages of the first release

Accepted by the owner on 31 December 2026, see [[Decision-Log]] · Fourth part of the technical design of [[First-Release]]. It follows [[First-Release-Data]], lets nobody build, and nothing here has been tried.

This note says what the messages between BE, FR and the clearing service look like, how they are signed, confirmed and checked, and which words go over the second path. [[Message-Contracts]] and the notes named in the tables decide what a message means. This is a form of the lab. It names the type of the bank standard that it stands for and does not claim to follow its XML.

## Three layers

| Layer | Holds | Signed? |
|---|---|---|
| Content | What the message says | Yes |
| Envelope | Run, link, sender, receiver, service, message ID, kind, version of the form, type of the standard that it stands for, time of creation, the last window for an original or a Return, the message that it answers | Yes |
| Wrapper | The signature with the fingerprint of its key, the number of the present start, the number of the try | No |

Envelope and content are one text in JSON, written once and stored as bytes. The signature covers exactly these bytes, and the receiver checks the bytes that arrived and never a text that it wrote anew. A new signature or a new try changes only the wrapper.

The type of the key is Ed25519. A fingerprint is the SHA256 value of the public part. One key belongs to one link and one purpose (KEY-01).

**The IDs of the original** are its message ID, its transaction ID and its reference from end to end. For a Return its own ID comes in addition.

**Rules for the text.** No field may appear twice. An unknown field makes the message fail. An amount is a text of whole cents such as "5000" beside the currency "EUR". A time is in UTC with milliseconds. A name is kept exactly as it was entered.

## Kinds of messages

### Between a bank and the service

| Kind | From | Content beside the envelope | Stands for | Confirmed by | Rules |
|---|---|---|---|---|---|
| Instruction | Bank | Transaction ID, reference from end to end, names and numbers of payer and payee, both banks, amount and currency | pacs.008.001.08 | Receipt | MSG-03, SCT-03 |
| Return | Bank | A new Return ID, the IDs and the settlement ID of the original, the full amount and currency, the reason | pacs.004.001.09 | Receipt | MSG-07, SCT-06 |
| Request to cancel | Bank | Case ID, the IDs of the original | A form of the lab | Receipt, then an answer | CLR-05 |
| Question about an item | Bank | Question ID, the purpose, the IDs of the original, the earlier question for a linked one | A form of the lab | Receipt, then an answer | SCT-21, MSG-05 |
| Question about a statement, an advice or an item seen in a statement | Bank | Question ID, the purpose, the number or the settlement ID | A form of the lab | Receipt, then the stored message again or the answer below | SVC-07 |
| Answer about a statement or item | Service | Question ID, and that no such statement exists because its window was missed, or that the item cannot be delivered | A form of the lab | Receipt | SVC-06, SVC-07 |
| Word on the state of the bank | Bank | *Open*, *closed*, *sending off* or *receiving off*, from when it counts, and when the bank gave it | A form of the lab | The next line | LAU-02, LAU-05, CFG-02 |
| Confirmation of a word | Service | The word, the time from which it counts | A form of the lab | Receipt. A bank sends no new payment before it has this after its opening | LAU-02, LAU-05 |
| Opening position or funding | Service | Funding ID, amount, position after it | A form of the lab | Receipt | BOK-03, SVC-01 |
| Item | Service | The instruction or Return as it came, under a new envelope, with the settlement ID, the day, the time and the bank whose key the service checked | pacs.008 or pacs.004 with a record of the settlement beside it | Receipt | CLR-06 |
| Advice | Service | The IDs of the original, settlement ID, amount, time, position after it | A form of the lab | Receipt | CLR-06, SCT-05 |
| Rejection | Service | The IDs of the original, amount, time of the result, a true reason code, that nothing has settled | pacs.002.001.10 with RJCT | Receipt | PRF-03, SCT-04 |
| Rejection in words | Service | The same without a code, the reason in one of the declared sentences | Outside the standard, and says so | Receipt | PRF-03, SVC-08 |
| Cancellation | Service | The IDs of the original and of the request, amount, time of the result, that nothing has settled | A form of the lab | Receipt | CLR-05 |
| Answer | Service | Answer ID, the ID of the question or of the request to cancel, one of six states: *settled*, *rejected*, *cancelled*, *waiting*, *isolated*, *no such item*. For *settled* its entry in the position. For *rejected* and *cancelled* the reason and that nothing has settled. The time of the answer | A form of the lab | Receipt | SCT-21, MSG-05 |
| End of an isolated message | Service or bank | The message ID, how it ended, the state of the first item if it was a repeat. It is never a rejection | A form of the lab | Receipt | SVC-04, MSG-09 |
| Statement | Service | Number, time up to which it reaches, first and last position, each change with its ID, amount, direction and time, and for a payment or Return the references of the item and of the original | A form of the lab | Receipt | SVC-06 |

An item carries the names and the number, because the bank of the payee needs them. A statement never does, and it does not show the position of the other bank.

### Between BE and FR on the check link

| Kind | Content | Confirmed by | Rules |
|---|---|---|---|
| Question about a name | Check ID, account number, name as entered, time of sending. The mark *test* only in a rehearsal | Nothing. The answer is the only reply | NCK-01 |
| Answer | Check ID, one of four results, a name only for *almost*, a reason only for *cannot check* | Nothing | NCK-02 |

### On both links

| Kind | Content | Rules |
|---|---|---|
| Receipt | The message ID that was stored and the time of its receipt. It says nothing about the content | MSG-01 |
| Question and answer of the link check | An ID, and in the answer the ID of the question | LAU-04, NCK-04 |

A receipt is signed like any other message, because it ends the uncertain moment. A receipt gets no receipt.

## Sending

1. The bank or the service writes the text, stores it in the step that decides it, and gives it the mark *ready*.
2. It tests again what [[First-Release-Architecture]] names, has the text signed and stores the mark *about to send* in the store and outside.
3. The courier gives the wrapper and the text to the network, once.
4. The network keeps the message with its time and answers *taken* or *refused* with a reason. *Taken* says only that the network has it. *Refused* proves that it did not leave.
5. A signed receipt of the other side gives the mark *receipt proven*. For an instruction an advice, a rejection, a cancellation or an answer about it proves this too, except the answer *no such item*. After that one SCT-21 says what follows.

The network refuses a try with a number of a start that is not the highest.

## Receiving

The order is that of [[Message-Contracts]]. The first line that does not pass ends the test.

| Test | If it fails |
|---|---|
| Store the bytes with the time of the receipt | No receipt. The sender knows nothing |
| Sender, receiver and link fit. The key is confirmed, not paused or stopped at the time of this receipt, and in its period. The signature is right (KEY-03) | Isolated. No receipt and no answer. Its message ID stays free |
| This sender may send this kind. A bank for example can send no advice (MSG-04) | Isolated and an alert, no receipt |
| The message ID is new for this service, sender and receiver | The same bytes: the recorded receipt or state again. Other content: isolated and an alert, no receipt. The sender hears how it ended with the message for this |
| Form, version and each field are as this note says | Isolated, with a receipt |
| The content fits what the store knows: the original, amount, state, direction, last window | Isolated, or the result that the rule names, such as a rejection by the service |
| No other message ID stands for the same payment. A true settlement notice after a false one of the same payment passes and only clears the difference (STK-01) | Isolated and an alert |
| All passed | The one step of [[First-Release-Data]] |

Questions about a name have a table of their own (NCK-02). A question that is closed out by the first line gets no answer.

| Test on the check link | If it fails |
|---|---|
| The signature and the key pass, the key was not reported, the check ID can be read | No answer, and an alert |
| The bank is open and can answer within five seconds of the receipt | No answer, also not later |
| The rest can be read, and the question is for this bank | *Cannot check*, not usable |
| The check ID is new | The same content: the stored answer again. Other content: *cannot check*, not usable, and an alert |
| An open account with this number exists | *Cannot check*, no open account with this number |
| The name | *Match*, *almost* with the recorded name, or *no match* |

An asking bank that gets a second answer with other content within the five seconds counts none of them (NCK-03).

The service does not reject because of a fault in its own test. It isolates. On the links with the service every isolation opens a case and raises an alert, as MSG-09 says, also where the table names only the isolation.

## What is repeated, and what a repeat gets

[[First-Release-Design-Choices]] has the table. Two points belong to the form:

- *The same message again* has the same bytes and another number of the try. A receiver answers with its receipt. For a question about an item it adds an answer with a new ID and with what it knows now.
- *The interval* is five minutes for what the service sends by itself: an item, an advice, a rejection, a cancellation, a statement, an opening position, a funding event and a confirmation. [[First-Run-Values]] holds this value. It ends with the receipt.
- *An answer* is sent once for each question or repeat of it, and never again by itself. If it is lost, the next question brings a new one.
- *A word of a bank* is repeated every five minutes until its confirmation, and people say it over the second path as well.
- *A request to cancel* is repeated with the same ID at the times of a question and never under a new ID. The bank sends one in the three cases of **What goes on** in [[Handed-Over-Cases]] and in one of [[Stolen-Key-Stop]]: a verified payer denied the payment, the bank sent it twice, the item carries the key of the bank and the bank has no order for it, or the bank gave money back on a false rejection or cancellation and the item still waits. For a second item with the ID of the first it sends none. If the key was reported, two people say it over the second path instead.

## The second path

A word over the second path is spoken or written between two named people. It uses no key. The lab carries it from the screen of one to the screen of the other, and each side records who said it, who heard it, when, and what a second person confirmed.

The exact words, W01 to W30, stand in [[First-Release-Agreements]]. This table says between whom they pass. A word that is not in that note is a gap to report. The owner has accepted all of them, see [[Decision-Log]].

| Word | IDs | Between | Rules |
|---|---|---|---|
| The facts for joining, on the sheets A01 and A02. The service tells each bank only its own opening position | A01, A02 | Bank and service, BE and FR | LAU-02, NCK-04, SVC-02 |
| The public part of a new key, as a file beside its fingerprint. The key stays *announced* until W13 | No words | The two sides of a link | KEY-02 |
| Two people have confirmed a key with its fingerprint, start and end | W13 | The two sides of a link | KEY-02 |
| The question of the link check with the unknown key was isolated | W12 | The two sides of a link | LAU-04 |
| Open, closed, or receiving or sending off, and the confirmation. A bank does not say why it is closed | W01 to W03, W05 | All three | LAU-05, CFG-02 |
| A flag is on again from a time that all three confirm | W04 | All three | LAU-02 |
| The service has switched a flag off for a reason of security | W11 | The service to both banks | SVC-02 |
| A planned pause of the name check | W15 | BE and FR | NCK-04 |
| Has this message or word arrived, and the answer | W18, W19 | Any two sides | LAU-05, SCT-21 |
| Is this isolated message genuine, and the answer | W07, W08 | The two sides of a link | KEY-03, SVC-04 |
| An isolated message was closed without effect. The message *end of an isolated message* says this if the signature was right and the link is on. In every other case people say it, unless the message was forged. Then the true owner of the key hears it in the call of W07 and W08 | W20 | The service to a bank | CLR-05 |
| A key may be in other hands, and since when | W06 | The two sides of a link | NCK-03, HND-01 |
| The list of what a reported key signed, or of what the service sent with its own | W21 | Service to the owner of the key, or to the bank on the link | STK-01 |
| What two operators found for each line | W22 | Bank to service | STK-01 |
| Why the key was in nobody else's hands, and that the stop ends | W23, W24 | The owner to the service, the service to both sides of the link | STK-01 |
| The question of a bank whose key, or whose link, is stopped, and its answer with the words of W25 or W26, or *waits*, *is set apart* or *is not known* | W27, W28 | Bank and service | STK-01, SCT-21, SVC-07 |
| The one request for the money of a forged item, and the answer | W29, W30 | BE and FR | STK-01, HND-02 |
| Results after a pass, and the position and lines of midnight, while the key of the service is stopped | W25, W26 | Service to the bank on the link | STK-01 |
| Please cancel an item, if the key of the bank or of the service was reported | W14 | Bank to service | HND-02 |
| Many questions about one number | W16 | BE and FR | NCK-05 |
| A payment has settled and is not yet credited | W17 | BE and FR, both ways | SVC-07 |
| The service has lost its store, and up to when it is proven | W09 | The service to both banks | SVC-03 |
| The records of a bank are not complete since a time. Only as the answer to a question | W10 | The bank that is asked | LAU-06 |

## A rejection in words

If an original has no cover at its last window, the code ED05 is true and is used (PRF-03). Where no code is true, the service says the reason in words (SVC-08). V01 in [[First-Release-Agreements]] holds the words and says which reason comes first. In run 3 it is the closed receiving side of FR. The field *reason* holds the filled words of the line that fits, without the frame around them. For a rejected Return the field *closing* holds the last sentence of V01. The bank that gets the notice never shows it to a customer.

## Examples

The instruction of run 1. The IDs are invented and shortened. The account numbers are the made-up ones of [[First-Run-Values]].

```json
{
  "envelope": {
    "run": "RUN-1", "link": "BE-SERVICE", "from": "BANK-BE", "to": "SERVICE-1",
    "service": "ordinary", "messageId": "m-7f3a", "kind": "instruction", "form": "1",
    "standsFor": "pacs.008.001.08", "created": "2027-03-02T09:00:01.000Z",
    "lastWindow": "2027-03-03T15:00:00.000Z"
  },
  "content": {
    "transactionId": "t-19c2", "endToEnd": "e-5b10",
    "payer": { "name": "Anna Peeters", "account": "BE49999000000171", "bank": "BANK-BE" },
    "payee": { "name": "Marc Petit", "account": "FR7699999000010000000000115", "bank": "BANK-FR" },
    "amount": "5000", "currency": "EUR"
  }
}
```

The two instants are 10:00:01 on Tuesday and 16:00 on Wednesday in Brussels. The name of the payee is the one that Anna entered. The wrapper stands beside this text and is not signed:

```json
{ "key": "fingerprint of the key of BE for this link", "signature": "over the bytes above", "start": 1, "try": 1 }
```

The receipt of the service:

```json
{
  "envelope": {
    "run": "RUN-1", "link": "BE-SERVICE", "from": "SERVICE-1", "to": "BANK-BE",
    "service": "ordinary", "messageId": "m-81d0", "kind": "receipt", "form": "1",
    "answers": "m-7f3a", "created": "2027-03-02T09:00:02.000Z"
  },
  "content": { "received": "2027-03-02T09:00:01.500Z" }
}
```

The rejection in words of run 3. The original there has other IDs:

```json
{
  "envelope": {
    "run": "RUN-3", "link": "BE-SERVICE", "from": "SERVICE-1", "to": "BANK-BE",
    "service": "ordinary", "messageId": "m-c402", "kind": "rejection-in-words", "form": "1",
    "answers": "m-2b96", "created": "2027-03-02T09:06:00.100Z"
  },
  "content": {
    "original": { "messageId": "m-2b96", "transactionId": "t-4e07", "endToEnd": "e-90aa" },
    "amount": "5000", "currency": "EUR", "result": "2027-03-02T09:06:00.050Z",
    "nothingSettled": true,
    "reason": "Bank FR does not receive ordinary payments at present"
  }
}
```

## Sources and limits

- The types of the standard come from PRF-01 to PRF-03 and [[Payment-Messages]]. That note says which editions were read. A question about the state of an ordinary payment has no type there (PRF-02), so the lab uses a form of its own.
- Ed25519 is described in [RFC 8032, section 8.2](https://www.rfc-editor.org/rfc/rfc8032.txt), which is informational and no standard. The same bytes and key always give the same signature. SHA256 is described in [FIPS 180-4, August 2015](https://csrc.nist.gov/pubs/fips/180-4/upd1/final). NIST has decided to revise that document. Both were opened on 31 December 2026. They are choices for the lab and no advice for a real bank.
- Nothing here shows that a real clearing service would take such a message.
