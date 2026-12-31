# Name check between two banks

Research draft · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Before a payer can order a transfer, their bank asks the bank of the payee whether name and account number belong together. [[Payment-Entry]] says what the payer sees. It does not say how the question reaches the other bank. These rules do. Everything here is a proposal of this lab for the made-up banks BE and FR. Public cases are in [[Name-Check-Cases]].

**What this set leaves to others.** These points are drafts in other notes and not part of an approval of this set:

- a new key after a theft or before an old one ends, in [[Bank-Keys]]
- whether the holders of accounts must be told that somebody may have asked for their names, in [[Data-Leaks]]
- a bank that works again after it started from an older copy, in [[Bank-Installation]]
- what a customer is owed in the end if a wrong check led to a loss, in [[Wrong-Account-Payments]]. [[Handed-Over-Cases]] has the refund and its date
- the check before an instant payment or for an account at MA.

If such a point occurs and its draft is not approved, the case goes to REVIEW, and every time limit goes on running.

**Words.** The *asking bank* is the bank of the payer, here BE. The *answering bank* holds the account, here FR. The rules hold in both directions. A *check* is one question with its answer. The *check link* is the way between the two banks for these questions only. If both accounts are at one bank, it asks itself, and these rules do not apply.

**What stays elsewhere.** ENT-07 and VOP-01 to VOP-04 decide when a check is due, how long it counts, the four results, the five seconds and every word that the payer sees. These rules change none of that. They add two things, see steps 4 and 5 of **Using the answer**: what happens after two different answers in time, and the end of a check after a report about a key.

Question and answer are recorded as envelopes under MSG-01. They are no payment messages. MSG-02 to MSG-09 do not apply to them, and neither does the isolation that KEY-03 asks for. A question that cannot be used gets an answer or silence at once and is never looked at later. The two questions of the link check of LAU-04 ask for no name, and **The answer** does not apply to them. A closed bank answers the one with the confirmed key, also before the link has started. It sets aside the one with the unknown key and names it over the second path.

| Rule | Condition | Proposed decision |
|---|---|---|
| NCK-01 | A payer has entered a name and a number of an account at the other bank | Ask that bank once for this entry. Follow **The question**. |
| NCK-02 | A question arrives | Answer it at once with one of four results. Follow **The answer**. |
| NCK-03 | An answer arrives, or five seconds pass without one | Use the first answer only if it fits the question. Follow **Using the answer**. |
| NCK-04 | Two banks want to check names with each other, or the check link fails | Use a link and keys of its own. A failure never closes the way for payments. Follow **The link**. |
| NCK-05 | A check has ended | Keep only what proves it, and use it for nothing else. Look for misuse. Follow **Records and misuse**. |

## The question

1. The check starts when gates 1 to 5 of [[Payment-Entry]] have passed. The question holds a check ID, the asking bank, the answering bank, the account number, the name as the payer entered it, and the time of sending to the millisecond. It holds nothing about the payer, the amount, the order or its key.
2. The bank stores the check ID with the entry before it sends the question. An ID is never used for a second question.
3. The bank sends each question once and does not repeat it by itself. A new try by the payer is a new check with a new ID.
4. An entry has one open question at a time. If the payer changes the name or the number, the earlier question ends, and its answer counts as late.
5. The bank first tests the form of the number. A number that no account can have is shown to the payer as wrong and is not sent.

## The answer

The bank answers from its records of that moment. It uses the first line that fits.

| What the answering bank finds | Answer |
|---|---|
| The signature fails the check of KEY-03, the key was reported as possibly stolen, the sender has not joined the check link, or the check ID cannot be read | None. Alert operations. The asking bank sees no answer in time |
| It is closed, for whatever reason, or it cannot answer within five seconds of the receipt | None. It does not send an answer later. This line comes before what LAU-05 says on answering questions. What LAU-06 lets a bank with an older copy say, its people say over the second path |
| It can read the check ID but not the rest, or the question is for another bank | Cannot check, with the reason that the question is not usable |
| The same check ID came before | The same content gets the stored answer again. Other content gets *cannot check, not usable*, and operations are alerted |
| It holds no open account with this number | Cannot check, with the reason that it holds no open account with this number |
| The name is one that the run declares as a match for this account | Match, without a name |
| The name is one that the run declares as almost a match | Almost, with the recorded name of that one holder |
| Any other name | No match, without a name |

A run that wants capitals, a missing accent or two names in another order to count declares each of them. The comparison itself changes nothing.

A question moves no money and opens no case. An answer never says that an account is blocked, and the holder of the account is not told.

## Using the answer

1. The asking bank measures the time with its own clock from sending to receipt, as **Time** in [[Payment-Entry]] says.
2. An answer counts only if its signature passes KEY-03, its check ID is the open question of this entry, and its content is one of the results above. A name must stand with *almost* and nowhere else.
3. If one of these is missing, the bank waits for the rest of the five seconds. After that the result is VOP-04. A name that stands where it may not is not shown and not kept. The record says only that there was one.
4. The first answer that counts is the result. If a second one with other content arrives under the same ID within the five seconds and before the payer has authorised, and it passes step 2 as well, neither counts, and the result is VOP-04. A result that was already shown is replaced, and the payer chooses again. A later one is only recorded as late. Operations are alerted in both cases.
5. *A key of the check link may be in other hands.* This is the full rule for that event. It comes before the line on keys in [[Handed-Over-Cases]], so no order waits because of it. The bank that hears of it stops using the key at once and tells the other bank by the recorded contact, and not with the key. From the report on neither bank uses a question or an answer that is signed with this key, and new checks give VOP-04 until the end of the run, also if the report was false, because no new key is made in this release. A bank asks and answers with the same key, so both points below apply to every report.
   - *The key of the answering bank.* Each check that was answered with it and not yet authorised ends, and the payer needs a new one. The asking bank lists the checks since the time from which the key may have been in other hands, or since the start of the link if no time is known, with the payments that followed. An order that was accepted goes on, whether or not it is sent, because SCT-03 does not test the name again. The payer is told at once that the check may have been wrong. If the money reached a wrong payee for that reason, an operator of the payer's bank decides, by the end of the next business day after the bank learns of it, whether the check counts as not done as the law wants. If it does, the table of dates in [[Handed-Over-Cases]] has the refund.
   - *The key of the asking bank.* Somebody else may have asked with it. The answering bank lists the questions since that time and the names that it gave. A person looks at the list on the same day.

## The link

1. The two banks ask each other directly. No third party stands between them. Each bank has a signing key for this link that it uses for nothing else, under KEY-01 to KEY-03. It lasts until after the end of the follow-up.
2. Both banks confirm the same facts over the second path, as LAU-02 asks for the payments: the name and the ID of each bank, the address, the fingerprint of each key with its start and end, the contact, and the time of the start as one instant in UTC. The service takes no part in this. One fact that differs keeps the link closed.
3. Before the start both sides show the lines of **The answer** in the rehearsal of LAU-03, apart from the reported key, and an answer after five seconds, one with a wrong signature and one under an unknown ID. For this a bank sends test questions at the times that the run declares. They need no entry, payer or gate, and they count for neither of the two counts in **Records and misuse**. The link check of LAU-04 follows on the real link.
4. Until this link has started, a bank keeps its own flag for sending ordinary transfers to the other bank off, as LAU-01 says, because the law asks for a check before each payment. Gate 5 in [[Payment-Entry]] then gives ROUTE_UNAVAILABLE. After the start a failure of the link gives VOP-04 and an alert. It is no reason to refuse an order.
5. The state of the link is no part of CFG-02. That rule is about the way on which money moves.
6. Both banks ask and answer at every hour of every day, also on closed days. A planned pause is announced to the other bank before it begins. For the payer it is still VOP-04.

## Records and misuse

1. The asking bank keeps what **Records** in [[Payment-Entry]] asks for, and the check ID. The answering bank keeps the check ID, the asking bank, the number and name that were asked, the times, the result with its reason, and the version of its records.
2. Only people who work on a dispute, a fault or a possible misuse may read the names. The records are used for nothing else. They do not become part of what a bank knows about its customer, and they are kept for the time that the run declares under OPS-05.
3. The asking bank counts, for each login, the checks of the last 24 hours, apart from those whose entry became an order. When the eleventh starts, it alerts operations once for that day. This and later checks still run, and the payer sees their results. A named operator of the asking bank decides on the same day whether the login is misused. The number is a proposed value.
4. The answering bank does not learn whether a payment followed. It counts all questions of one bank for one account number in the last 24 hours. When the eleventh arrives, it tells that bank once for that day by the recorded contact. It does not stop answering by itself.

If a record of the question, the answer or a time is missing, the check is inconclusive. It is never counted as a match.

## Sources and choices

S042 is the rulebook of the European scheme for this check. [[Payment-Entry-Evidence]] has its address and edition. It was read for this note on 30 December 2026.

| Point | What the rulebook says | Place |
|---|---|---|
| Content | One number and one name for each question, a reference and a time to the millisecond. The answer holds the reference, the time and the result, and a name only after almost a match | §3.5.2 and §3.5.3, pp. 28 to 30, AT-T056 and AT-R010, p. 34 |
| Way | The asking bank uses the way and the supplier of its choice, and both banks check that the other takes part | §1.3, p. 11, and §3.4, p. 25 |
| Faulty question | The answering bank sends a suitable reason if the question is not valid or not complete | §4.8, point 7, p. 42 |
| Hours | Questions and answers at every hour of every day. Planned pauses are possible | §4.7, point 6, pp. 39 and 40, and §4.8, point 3, pp. 41 and 42 |
| Use of the data | Only to answer, and for a dispute | §4.7, point 19, p. 40, and §4.8, point 17, p. 42 |
| Misuse | Only for real payments. The asking bank makes reasonable efforts against misuse | §4.7, points 3 and 17, pp. 39 and 40 |

S051 Article 5c(1) asks for the check before the payer can authorise, and Article 5b(2) for no charge. It is why step 4 of **The link** ties transfers to it.

These points are choices of this lab: the direct link, one question without a repeat, the silence after a wrong signature and from a closed bank, although the rulebook expects a reason where a bank can give one (§3.2.1, p. 21), *no match* for every name that the run does not declare, no order that waits after a report about a key of this link, no result after two different answers in time, although the rulebook discards an answer that comes after the payer was told (§3.3.2, p. 23), and the count of ten. The rulebook gives no number for misuse. Whether a bank may stop the checks of a login by itself is not settled here, because the law wants a check before each payment. The specification of the interface between banks, the recommendations on names and Annex II were not read. The rulebook is a contract between banks that join it, and this lab copies none of its messages.

These choices have a legal risk for a real bank:

- Until the check link has started, a bank refuses orders to the other bank. S077 Article 79(2) allows a refusal of a valid order only if other law forbids the payment, unless the contract says that such payments are not offered yet.
- After a report about a key of this link no name is checked until the end of the run, and orders go on. A closed bank and a wrong signature give no answer either. S051 Article 5c(1) wants a check before each order. If the check was not done as the law wants and the money reaches a wrong payee for that reason, Article 5c(8) makes the payer's bank refund it without delay. Here the decision may take until the end of the next business day and the refund one business day more. If the failure was at the payee's bank, that bank compensates the payer's bank.
- A name that the run does not declare is no match, for example *MARC PETIT* in capitals. The law wants the payer to see the name of the holder when the entry almost matches.
- The rulebook lets the data of a check be used only for the answer and for a dispute (§4.7, point 19, and §4.8, point 17). The count at the answering bank, and reading the names after a fault or a possible misuse, go further. The law on personal data was not read for this.
