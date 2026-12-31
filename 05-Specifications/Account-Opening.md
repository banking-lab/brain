# Account opening

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

The made-up customers of the first release are admitted under CUS-01 and CUS-02 in [[First-Customers]]. This note holds the rules for a real request.

The other rules start from an account that exists. This note covers the time before that, from a person's request until the first payment may run. It covers payment accounts for private persons at BE, FR and MA. Businesses may hold accounts too, as the owner decided on 30 December 2026, see [[Decision-Log]]. How an ordinary company opens one is in [[Business-Account-Opening]], which uses OPN-08, OPN-09, OPN-11 and OPN-12 and takes the place of the others. How a person who trades in their own name opens one is in [[Sole-Trader-Accounts]], which uses OPN-01, OPN-02 and OPN-08 to OPN-12 and takes the place of OPN-03 to OPN-07. How an ordinary association opens one is in [[Association-Accounts]], which extends the rules for companies. For any other business no rule exists yet. The owner has not decided whether children may hold accounts. Sources and limits are in [[Account-Opening-Evidence]]. Public cases are in [[Account-Opening-Cases]].

**Words used here.** A *basic account* is the account that BE must offer under S371 VII.57, as changed by S330, or that FR opens after the Banque de France has named it. An *ordinary account* is any other payment account. A person is *checked* when the bank has established who they are, has verified it against evidence, and knows what the account is for. For a person with a prominent public office it also needs the steps under **Prominent public office**.

**Counting.** Day 1 is the first open business day of the bank after the event. The last day is included. A step due on a day may be taken until that day ends. The French period of 15 days in OPN-06 counts every calendar day. Its day 1 is the next calendar day, and it may end on a day when the bank is closed.

| Rule | Condition | Proposed decision |
|---|---|---|
| OPN-01 | A person asks a bank for an account | Record one request with the person, the bank, the kind of account, the way it was made, the time and each document received. Give the person a dated receipt and a list of what is missing. Asking again for the same kind of account while a request is open leads to one decision and at most one account. Each time the person asks is still recorded with its form and date and keeps its own time limit. A registered letter at MA always gets its own answer, but it never leads to a second account. A request has no account number and no balance, and no payment can use it. If the person dies first, the request ends and nothing opens. If the bank learns of the death only after the opening, the account counts as opened. ACC-15 then applies with the real date of the death, and money that arrived follows ACC-30. |
| OPN-02 | A request is open | Check the person before the account opens, using the table **Checks before opening**. A bank never opens first and checks later. Each future holder of a joint account must be checked, and the agreement must say whether each may sign alone. If one of them fails, no joint account opens, and the others may ask for their own. |
| OPN-03 | A person asks for a basic account at BE, for any account at FR, or for an account at MA after a refusal | Decide whether the law gives this person a right to one, using the table **Who has a right to an account**. A person without that right may still get an ordinary account. |
| OPN-04 | All needed facts are known, the bank records that a needed fact cannot be obtained or is clearly false, or a time limit for a decision in OPN-06 ends | Decide with the list **Opening or refusing**. The first point that applies decides. A person who passes every point is offered the written agreement within the same limit. If they do not accept it, the request waits and then lapses under OPN-06. |
| OPN-05 | The bank refuses | Record the ground and tell the person in writing, free of charge and on the same business day. Follow the table **What a refusal must say**. |
| OPN-06 | A request is waiting | Follow the table **Time limits**. Time alone never opens an account. |
| OPN-07 | FR is named by the Banque de France, MA by Bank Al-Maghrib, or BE is told by the complaints body to open a basic account | The bank may no longer refuse for its own commercial reasons. It must still check the person. The grounds that remain differ by bank. Follow **When another body names the bank**. |
| OPN-08 | OPN-04 allows the account and the person has accepted the written agreement | In one recorded step repeat the search for a freeze, then create one account with its holder, agreement version, currency, a zero balance, the first state below, its entry among the bank's permitted accounts and the holder's right to use it under CFG-05. A freeze stops this step unless a recorded authorisation covers that same freeze. So does a possible match that is not settled. BE and FR open in EUR, MA in MAD. There is no overdraft. Give the person the account number only now. A replay returns the same account. If any part fails, nothing opens and OPN-04 decides again. |
| OPN-09 | The account is open | Apply the table **First state**. From this moment the other rules treat it as any other account. |
| OPN-10 | The account is open and the law requires a report to a national register | BE reports to the central contact point by the fifth business day. FR reports to the national file of accounts within one month. A late or failed report opens a case. It never blocks the customer's payments or undoes the opening. No live register is contacted. |
| OPN-11 | The bank later doubts who a holder is | Follow **Doubt about the holder**. |
| OPN-12 | An account at MA that was opened at a distance closes before the holder's visit to the branch | Follow **Closing before the visit**. |

## Checks before opening

| Bank | Who the person is | How the bank verifies it | Other facts needed |
|---|---|---|---|
| BE | Name, first name, place and date of birth and, as far as possible, address (S520 Art 26) | Evidence that suits the risk (S520 Art 27) | Purpose, before opening (S520 Art 34). Tax residence, at the opening (S624) |
| FR | Name, first names, date and place of birth (S335 R. 561‑5) | Valid original with photo and a copy, or a listed electronic identity (S335 R. 561‑5‑1). Only if neither is possible, at least two of the measures listed for that case (R. 561‑5‑2) | Purpose and nature, before opening (S335 L. 561‑5‑1). Tax residence, before opening (S335 L. 564‑1) |
| MA | The customer record of S258 circular 5/W/2017 Art 14, with exact address, occupation, origin of the money and purpose. For a passport also the country that issued it (S251, a change whose approval and publication are not confirmed) | Valid official document with photo. An expired one is never accepted. An interview is recorded and signed (Art 13). From abroad one more identity document (Art 20) | The bank must establish the address and may decline if it cannot (Art 22). Tax residence, at the opening (S626 Art 214) |

**Prominent public office.** Every bank asks before opening whether the person holds such an office or is a close relative or associate of someone who does. If so, the person is checked only when the origin of the money and wealth is established and the opening is approved. At BE a senior manager approves, at FR a member of the executive body or someone it has authorised, and at MA the management body (S520 Art 41, S335 R. 561‑20‑2, S258 directive 2/W/2019 Art 7, with S253 Art 4 for relatives and associates). Closer monitoring follows. The office alone is no reason to refuse. The approval may be withheld only for the risk in point 3 of the list, with the same record. If it is still missing at the time limit, point 2 applies.

**Risk.** Before the account opens it gets a level of risk under RSK-02 in [[Customer-Risk]]. The level alone is no reason to refuse or to wait. Only a customer of BE or FR with a link to a listed country can need an approval first. Point 8 of **The level at the start** there says when.

**Personal data.** Before the person hands over any data, the bank gives the text of PDA-01 in [[Personal-Data]]. How long the data of a refused or lapsed request are kept is there too.

**Tax residence.** The person signs a statement on where they are resident for tax. What it holds, and what follows if it is missing, is in **Tax residence** of [[Customer-Data]]. A person without it is not checked.

**No fixed address.** At BE and FR a missing address alone is no reason to refuse. The bank records how the person can be reached. MA must establish an address, so it asks for other evidence first and may decline only if none exists.

**No early opening.** The laws of BE and FR allow late verification in narrow cases. This draft does not use them, because a payment could then arrive for someone whom the bank does not know. For the same reason FR does not choose the first payment as one of its two measures at a distance, although R. 561‑5‑2 lists it.

**Someone who acts for the holder.** The bank checks a representative before that person's first act. A request made for an adult under a protection measure goes to REVIEW with a named compliance operator, because [[Account-Holder-Events]] covers only existing accounts. If the representative's power is not proven by the time limit, point 2 of the list applies and the refusal names the missing proof.

## Who has a right to an account

| Bank | The person has the right if | Another account |
|---|---|---|
| BE | They are a consumer who lives legally in a member state of the European Union, or a Belgian outside it who was removed from the population register less than ten years ago | BE may refuse if the person has another payment account in Belgium with the same services. A high balance is no ground any more since 24 December 2026 (S330 Art 9). It ignores an account that the person declares will be closed. A signed declaration is enough evidence |
| FR | They have no individual deposit account in France and are domiciled in France, live legally in another member state, or are French and live abroad | A joint account does not count. A sole account that the bank is ending stops counting when the person receives that decision (S335 R. 312‑6). An account outside France does not count |
| MA | They have no sight account, a bank refused one that they had asked for by registered letter with proof of receipt, and Bank Al-Maghrib finds the refusal unfounded | Any sight account ends the right. S258 also tells banks to open accounts for people who have none, without a first deposit (directive 4/G/10). It does not say whether a bank may refuse such a person |

## Opening or refusing

1. **Freeze.** The person is under an asset freeze that binds this bank. Refuse by the time limit and say why. This is a cautious choice, because the Belgian and Moroccan texts read here do not say what to do. If only a possible match exists, compliance settles it before the time limit, also at a named bank. A match found in the opening step after that limit is settled on the same day. If it cannot, refuse with a true but general text and let the person ask again. A bank that another body has named follows the section on that instead. If the Banque de France has named FR and the freeze is confirmed, FR does not refuse. It asks the minister first and opens nothing until an answer. With an authorisation it continues with points 2 and 3 and may open only the services that the minister allows (S335 L. 562‑14). A list of another country does not count as a freeze. It leads to point 3.
2. **Not checked.** The bank could not finish OPN-02 before the time limit, or has recorded that a needed fact cannot be obtained or is clearly false. Refuse. At BE and FR compliance decides the same day whether to report a suspicion. MA must report at once when it refuses because identification data are incomplete or clearly false, and that includes the exact address (S258 circular 5/W/2017 Art 26). A document that the person can still bring leaves the request open until then. For MA this is a reading.
3. **Risk that cannot be controlled.** Two authorised operators record why this person's own facts create a risk of money laundering or terrorist financing that closer monitoring or fewer services cannot control. Refuse. Nationality, asylum status, a country or another country's list is never enough alone (S521, S522).
4. **No right.** The person asked for a basic account at BE and does not have the right in the table. Refuse the basic account and offer to treat the request as one for an ordinary account.
5. **Another account.** BE may refuse a basic account as the table says. Whether it should is a business choice.
6. **Commercial refusal of an ordinary account.** FR may refuse because the person can go to the Banque de France. BE and MA may also have such grounds. The suggestion is to use none, so this point never applies unless the owner decides otherwise.
7. **Open.**

The following facts are never a reason to refuse. They are debt settlement or a credit agreement at BE, an entry in the payment incident files at FR, a joint account at FR, no first deposit at MA and refusal of any additional service. A need, a helper, slowness or a missing language is never one either, see **Able to decide** in [[Accessible-Service]]. A past fraud conviction is a ground for BE to end a basic account but is not on its list of grounds to refuse one. BE therefore opens, and does not later end the account for a conviction that it knew when it opened. This is a cautious reading.

## What a refusal must say

The person gets the text in a way that they can use, as **Able to decide** in [[Accessible-Service]] says.

| Bank | Content |
|---|---|
| BE, basic account | The specific reason, written on the request form, the complaint and appeal routes, and the contact details of the complaints body and the supervising ministry. The law itself asks for writing and no charge (S330 Art 9). BE also sends its decision to the complaints body without delay, and to a debt mediator if there is one |
| BE, ordinary account | The reason, that a basic account exists and how to ask for one. The offer is a local choice |
| FR, person with the right | The reason, on paper, and a certificate of refusal. The bank says that the Banque de France can name another bank and offers to send the request there for the person |
| FR, person without the right in the table above | The reason only. The Banque de France names a bank only for people who have the right, so the text does not send the person there |
| MA | The reason and where to complain. A person who has no sight account and asked in another way also learns that a request by registered letter with proof of receipt opens the way to Bank Al-Maghrib. One who already asked by such a letter learns that they can go there now. One who has a sight account is not sent there. The written reason is a local choice |

**Reasons that must stay secret.** Never tell the person or anyone else without a right to know that a suspicion was or may be reported. Never give a false reason instead. BE may then leave out the reason and the notice to the complaints body, and still sends the rest (S371 VII.59/1 and VII.59/2). French law names no such exception, so compliance approves a true but general text that fits the ground, for example that the bank's legal duties do not allow it to open this account. MA does the same. Compliance must supply that text before the time limit.

## Time limits

| Bank | Starts | Decide and offer the agreement by |
|---|---|---|
| BE, basic account | The completed form arrives. Missing identity evidence does not delay the start, because the law ties it to the form | Business day 10 |
| FR | The last document needed arrives | Business day 6 |
| FR, no answer to a person with the right | The request is handed over at the counter or its receipt is confirmed | Calendar day 15. This limit does not start a decision under OPN-04. If no decision was given by its end, send the certificate of refusal with the reason, for example the missing document, on the next open business day and point to the Banque de France. The request stays open at FR, so a later complete file can still lead to an account |
| FR, named by the Banque de France | The decision of the Banque de France arrives, then the last document | List of documents by business day 3, then account by business day 3 after the last document |
| BE, told by the complaints body, and MA, named by Bank Al-Maghrib | The decision arrives, then the last document | No legal limit was found. The suggestion follows the French row, with the list of documents by business day 3 and the account by business day 3 after the last document. If nothing is missing, the days start with the decision. The bank asks for nothing that it already has. If this bank had ended the account, END-05 in [[Ending-Accounts]] comes first |
| MA, and an ordinary account at BE | The last document needed arrives | No legal limit was found. The owner sets one. The suggestion is business day 10, as at BE |

If the period at BE ends while the person is not checked, point 2 applies and a new request is possible at any time. A request that waits for documents without a running limit, or for the person to accept the agreement, lapses after a period that the owner sets. It counts from the last list of missing documents, or from the offer of the agreement. A French certificate does not restart it. Documents or acceptance on the last day still count. At MA compliance decides before a lapse whether the missing data must be reported. The suggestion is six months. A lapse is not a refusal, and the person is told.

## When another body names the bank

Points 4 to 6 of the list no longer apply to a named bank.

- **FR.** It must offer the basic services of S335 D. 312‑5‑1 free of charge. If point 2 applies it opens nothing and tells the Banque de France why (S335 L. 561‑8 and R. 312‑8‑1). If identity and purpose are established, but point 3 applies, the approval for a prominent public office or for a listed country is missing or withheld, or a possible freeze match is not settled, it opens nothing yet and escalates to REVIEW before the limit. L. 561‑8 names only identity and purpose. The naming lapses if the person does not answer within six months (R. 312‑7‑1).
- **BE.** The decision of the complaints body binds the bank. If point 1, 2 or 3 applies, BE opens nothing, tells that body as far as secrecy allows and escalates the conflict to REVIEW at once. The texts do not say which duty prevails.
- **MA.** If point 1, 2 or 3 applies, the bank opens nothing and tells Bank Al-Maghrib why, as far as secrecy allows. The bank may limit the account to cash services. The suggestion is not to use this limit, because the lab tests payments. If the limit is set, refuse transfer orders as a service that the account does not have.

## First state

| Situation | Money in | Money out |
|---|---|---|
| BE and FR | Allowed | Allowed up to the available balance. A basic account at BE may never go below zero, also not through a fee or a compensation (S330 Art 8) |
| FR, opened with the minister's authorisation | The freeze is recorded under ACC-08 and each credit follows ACC-27 | Only what the authorisation allows. ACC-01 refuses everything else |
| MA, opened at a branch | Allowed | Allowed up to the available balance |
| MA, opened at a distance from within Morocco | Allowed | Refused, with no payment instrument, until the person has come to the branch, identity is confirmed there, the interview report is signed and the further documents are complete. A visit that ends without these changes nothing. If the person cannot come, point 3 of **Closing before the visit** applies in the same way while the account is open. The bank says this before the opening |
| MA, opened at a distance from abroad | The first credit must come from an account that the person already holds at a bank in a country that meets the FATF standards. Treat any other credit before it as blocked under ACC-07. The bank says this before the opening. If it refuses a credit for this reason, it tells the holder on the same day and names the step that is missing. After the first credit all credits are allowed under closer monitoring. MAD-16 and MAD-05 still decide whether money from abroad may be booked | As above |

MA's ban on money out comes from its model agreement of 2016. A letter of 2020 allows opening at a distance with technology that equals physical presence, and does not mention the ban. Until this is settled the ban stays. It covers the customer's own orders and a payout on closing. A payment that the law requires, for example to a creditor, follows [[Account-Lifecycle]].

A payment that arrives before the account opens has no account to go to. The receiving bank treats it under the rule of its product for an unknown account, and never keeps it for the person who asked. A return that has started is not stopped because an account opens later.

A basic account at BE may cost the customer at most €12 a year. S330 Art 8 lets a higher limit be set for a customer with a high average balance, at most twice as much. MA may charge nothing for six months while an account has had no credit. The lab charges no fees, so both hold.

A suspicion or a possible listed name that comes up after the opening follows [[Stopped-Payments]].

If the bank later doubts who the holder is, OPN-11 applies. MA also uses the notice of ACC-31 for an account without any credit after six months, if reason 6 in [[Ending-Accounts]] is met. Its directive of 2010 allows closing without notice, but the later Article 503 of the Commercial Code requires it.

## Doubt about the holder

This part is about who the holder is. If somebody else may have used the holder's login, that is another question, see **Doubt about who ordered** in [[Stopped-Payments]]. An expired document, an old address or a changed name is no doubt by itself. The account works as before, and [[Customer-Data]] says what the bank asks for and what follows without an answer.

1. *Start.* Record on the same day the fact behind the doubt. Tell the holder what is missing, how to bring it and the last day, by a way that the bank already knew. The last day is business day 10 after the message was delivered. If it cannot be delivered, REVIEW decides by the end of the fifth business day after the last failure. It orders one more search for an address or treats the last day as reached. If the fact also raises a suspicion, **What people are told** in [[Stopped-Payments]] gives the text. At MA doubt about the identity of the person who orders or receives a payment is enough for a report. SUS-03 therefore asks for one at once for each such payment, and the last day is not awaited.
2. *Until then.* Record a bank's own debit block under ACC-08 with this ground. It covers the whole account, also a joint one. Money still comes in. An unsent order waits under ACC-09 and is refused at its time limit. A sent one goes on. Two operators can limit the block to larger or unusual payments if the fact leaves only a small risk.
3. *Review.* The block has an owner, who checks it on every business day. Lift it on the day on which identity is confirmed. If a named document is on its way, two operators can give ten more business days once. If the person shows that they cannot come, **A person who cannot come** in [[Branch-Orders]] applies, also if they have a login. The last day is then business day 10 after an offered way can be used. If the document is still missing after the ten more business days for a reason outside the person's control, REVIEW can set one last new day, at most ten business days later. The block stays. The laws set no time for this, so the wait is a local choice with a legal risk.
4. *Last day.* If identity is confirmed, the account works again. If it cannot be verified, the law of all three countries forbids further operations for this person and requires the bank to end the relationship. These duties are in S520 Art 33 and 35, S335 L. 561‑8 and S258 circular 5/W/2017 Art 26. At BE a rule of the supervisor can allow other limits (S520 Art 33). Compliance decides so on that day and considers a report, which MA makes at once if none was made before. ACC-31 then applies, and its decision on a shorter notice names this ground. For a basic account at BE or FR compliance first checks whether a ground in **The bank ends a basic account** in [[Ending-Accounts]] is met. If none is, the block stays, REVIEW decides within five business days and names the text that prevails.
5. *The money.* It becomes an obligation under ACC-26 and is paid only once it is verified who may receive it. The block never lets the bank keep the money as income. As a local choice, a joint account ends for all holders, because the law speaks only of the person who cannot be verified. The bank offers a holder whose identity is not in doubt an account of their own. What the holders share stays owed to them together and is paid only on an instruction that all of them can validly give or on a court decision.

The block before the last day and the days are local choices. The laws set no time. A wrong block harms a real holder, so the time is short and the review is daily.

## Closing before the visit

The Moroccan ban on money out before the visit also covers the payout on closing. OPN-12 therefore adds a condition to ACC-26 and ACC-32.

1. Before the bank confirms the closing, it tells the holder that the balance is paid only after the visit. The holder can wait with the closing.
2. The account can close without the visit. Its balance is then an obligation to the former holder under ACC-26. The former holder can complete the visit at any branch later. The same steps confirm identity, and the bank then pays under ACC-26.
3. If the person cannot come, compliance decides within ten business days after they say so whether identity can be confirmed in a way that the letter of 2020 treats as physical presence. Without that the money stays owed, and compliance reviews the case once a year. FHM-05 in [[Former-Holder-Money]] says whether such money ever goes to a public fund.
4. A payment that a law requires, for example to a creditor, does not wait for the visit.
5. If the holder dies or loses control before the visit, no visit of that holder is asked for. ACC-30 keeps the money apart, and whoever [[Account-Holder-Events]] or a decision names as entitled is identified in person at a branch and proves the right. If the documents leave a doubt about who the holder was, compliance decides within ten business days whether they prove it. The model agreement does not speak of this case, so this is a reading that counsel checks. The same identification replaces the visit in **First state** if the account stays open for a holder who lost control.

If the bank ends the account itself, the same condition applies to the payout.

## Choices for the owner

| Choice | Suggestion | Alternative |
|---|---|---|
| Commercial refusal of an ordinary account | None. Every person who passes the checks gets an account | Let each bank list its grounds. FR then depends on the Banque de France route |
| BE refuses a basic account because of another account | Do not use it | Use it. Every refusal then needs evidence of the other account |
| MA time to decide, and an ordinary account at BE | Ten business days | Another period, stated to the customer |
| Time before an unfinished request lapses | Six months | Another period |
| Time to prove identity after a later doubt | Ten business days, once ten more | Another period. A longer one keeps a real holder blocked for longer |
| MA limits an account opened on instruction to cash | Do not use it | Use it. Such customers cannot send transfers |

Children are a separate question to the owner. Until it is answered a request from a child is out of scope, and a test that depends on it is inconclusive. So is a request from a business that neither [[Business-Account-Opening]] nor [[Sole-Trader-Accounts]] covers.

## When to look again

Regulation (EU) 2024/1624 applies to BE and FR from 10 July 2027. It adds to the identity data, for example nationality and usual residence (S523). These rules must be checked again before a test is dated on or after that day. A Belgian bill on refusing accounts and any later Moroccan text on opening at a distance are also reasons to look again.
