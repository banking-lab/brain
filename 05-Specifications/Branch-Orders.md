# Orders at a branch

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note says how a holder orders a payment at a branch of the bank. It covers identity, consent, the payee check, information, limits and the start of the time limits. It matters most for a holder whose login is blocked, see **The block** in [[Lost-Logins]]. Sources and limits are in [[Branch-Order-Evidence]]. Public cases are in [[Branch-Order-Cases]].

**What stays the same.** Once the bank has received the order, the rules of its product apply without a change. ENT-01 to ENT-10 test the amount and the payee in the same order. Money on the account pays for the order. The lab has no cash payments. Orders by post, telephone, fax or e-mail and orders for a later day are outside this note, and the bank refuses them.

**Words.** The *clerk* is an employee of the bank at the branch. A *branch session* is a session under CFG-05 that the bank opens for one identified person at one of its own branches. It ends when that person leaves.

| Rule | Condition | Decision |
|---|---|---|
| BRO-01 | A person wants to order a payment at a branch | Open a branch session only after **Who is at the counter**. |
| BRO-02 | The person states the order | The clerk enters it and the bank checks it as **From the wish to the order** says. The clerk never consents for the person. |
| BRO-03 | The person agrees to the order | Record consent by a signature on the final text, on paper or on a screen of the branch, or in the form of point 5 of **Who is at the counter**. Without one of them there is no order. Where this note speaks of the signature, that form counts too. |
| BRO-04 | The bank receives the agreed order | Receipt is the moment at which the clerk sends the signed order into the bank's system, directly after the signature. All time limits of the product start there, except for the cut-off in **Receipt and time**. Give a copy at once. |
| BRO-05 | A step fails at the counter | Follow **If something fails**. |

## Who is at the counter

1. The person shows a valid official document. The clerk compares the photograph, the name and the number with the bank's own record. A login, a card or the clerk's memory is no proof.
2. A doubt ends the session. The clerk tells the person what is missing. If the document looks false or somebody else's, this is first a doubt about the visitor. No order is taken, the holder is told on the same day by a safe way, and the account stays open. LGN-02 in [[Lost-Logins]] applies if the visitor also knew something of the login. OPN-11 in [[Account-Opening]] applies only if a recorded fact puts the bank's own record of the holder in doubt. If the act raises a suspicion, or at MA already because of the doubt about who ordered, SUS-03 in [[Stopped-Payments]] applies. The rules on secrecy there decide what the holder is told.
3. The person must have the right to order. Anybody who acts for the holder needs a recorded power in force, as [[Account-Mandates]] defines it. That note also says which signatures the agreement asks for. If there are several, each person signs in a session of their own, and the bank receives the order only with the last signature. For the last person the bank repeats the payee check, and shows the final text. If the check now gives another result or a term has changed, everybody signs again. For an order with a rate everybody signs before the same quote ends. If that is not possible, there is no order. Before the clerk sends the order, the bank tests that every earlier signature still counts. If one does not, the order waits for another valid one as MND-04 says, and a doubt follows MND-07. The time limit for all signatures is the end of business day 5 after the very first one, also if somebody has to sign again. Then the order ends. Nothing is held while it waits.
4. An expired document is no doubt by itself, as in OPN-11. The clerk then asks for another official document that is valid. If there is none, a second employee at BE or FR compares the person with the recorded photograph and signature and records the result. This is a local choice. MA takes no order without a valid document, because its rules on identity never accept an expired one, see [[Account-Opening]].
5. A person who cannot sign or cannot read the text can still order at BE and FR if the agreement names this form. If it does not, the person can agree to the form at the counter in the same way. The second employee then compares the person with the recorded photograph, and the bank tells the holder of the new form by a safe way on the same day. The clerk reads the final text and the result of the payee check aloud. The person agrees by a mark or in clear words. A second employee who had no part in the order is present, and both record what was said. The same form counts for a power, for a request to close and for a change under point 1 of **Changes that a thief would make** in [[Lost-Logins]]. At MA the code asks for a signature by the person's own hand. For somebody who cannot read or write it asks for a notary or another authorised officer (S580 Articles 426 and 427). It does not name a payment order, so applying it here is a careful reading. There the bank takes such an order only from an agent whose power a notary recorded, or as a document from a notary. It says this when the account is opened or as soon as it learns of the need.
6. The block of a login does not stop the account. A restriction, a stop or a block of the account applies at the counter as everywhere else.

## From the wish to the order

1. *Enter.* The clerk enters the amount, the name and the account number as the person states them, and names the product. At BE and FR the person can choose an instant payment wherever an ordinary one can be ordered. If the person has no wish, the clerk says what both cost and when each arrives.
2. *Check the payee.* For a euro transfer inside the Union the check runs before consent, also for a paper form, because the person is present. The clerk shows or reads out the result and the warning that VOP-01 to VOP-04 ask for. For every other payment the clerk reads the number back and says that the bank does not compare the name with the number, as WAP-07 asks.
3. *Tell.* The person sees everything that **Before an order** in [[Customer-Information]] lists, before signing. At MA [[Moroccan-Exchange-Controls]] says which documents a payment abroad needs and how long a rate is valid.
4. *Limits.* If somebody acts for the holder, the limit of that person's own power is tested first under MND-02. Only the holder can raise it, under MND-01. The holder's limit for instant payments applies too and counts orders of all channels together. The holder can change this limit at the counter before the order, and so can an agent whose power names that. LGN-07 applies to such a change. No other limit applies at a branch than elsewhere.
5. *Pressure and fraud.* If the person seems to act under pressure or on instructions by telephone, the clerk asks and may call a second employee. A stop follows only [[Stopped-Payments]].
6. *Sign.* The final text shows everything from points 2 and 3. The person signs it. A change after the signature needs a new text and a new signature.

The clerk enters and the person decides. That keeps the refusal of an operator's own consent in [[Bank-Configuration]]. An employee never enters an order for their own account or for a person close to them.

## Receipt and time

The bank's system records the signature and the receipt as two times. The clerk sends the order at once, at the latest one minute after the signature. That is a proposed value.

- *Instant.* The ten seconds start at receipt. The result comes while the person is still there. The clerk shows it and prints it on request.
- *Ordinary.* The cut-off of SCT-01 applies to the receipt and not to the arrival at the branch. If the cut-off falls between the signature and the receipt, the signature counts, in favour of the person. This holds for international orders too. If the order will be too late for today, the clerk says so before the signature.
- *International.* UNF-01 in [[Unfinished-Payments]] applies.

The copy names the order's reference. Later notices go where INF-09 says. While a login is blocked, point 6 of **The block** in [[Lost-Logins]] says how they reach the owner safely.

A withdrawal at the counter follows the rule of the product, also if the order was given by the login.

## If something fails

- *No connection to the bank's system.* No order is taken. The clerk does not keep signed forms for later, because the person would not know when the order counts. The person is told where and when they can try again.
- *The connection ends after the signature.* The clerk looks for the order by its reference once the system is back, and never enters it a second time before that. If the system does not hold it, the bank blocks the reference in the same step, so that a late message cannot start the payment. It was then not received, and the form is marked as void. The person is told on the same day. If the system is still down when the branch closes, the person is told that the result is open. The bank tells the result on the day on which the system is back, and until then sends a message on every business day. If it was received, the times in the system count.
- *The person leaves before the result.* The order goes on. The notice of INF-04 follows.
- *Refusal.* The person learns the reason that INF-06 allows at the counter and gets it in writing.
- *Signature denied later.* EXC-07 to EXC-12 apply. The bank needs the form, the record of the document and the name of the clerk to prove consent.

## Choices for the owner

| Choice | Suggestion | Alternative |
|---|---|---|
| Form of consent | Signature on paper or on a screen | A code sent to a telephone, which a holder with a lost telephone cannot use |
| Expired document | Accept with a second valid document, or at BE and FR with a second employee | Refuse until there is a valid one |
| Forms for later entry | None | Accept them and count receipt from the entry |
| Orders by post or telephone | Not offered | Offer them with a call back |
