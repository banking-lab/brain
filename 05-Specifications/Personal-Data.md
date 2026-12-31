# Personal data

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

A bank keeps data about its customers and about other people. This note says what a person can ask BE, FR or MA about their own data: a copy, a correction, an erasure and an end to some uses. It also says how long the bank keeps data and what it may not show. Sources and limits are in [[Personal-Data-Evidence]]. Public cases are in [[Personal-Data-Cases]].

**Which rule comes first.** How a new name, address or telephone number is proved and made safe is in [[Customer-Data]] and LGN-07 of [[Lost-Logins]]. What may be said about a stopped payment is in [[Stopped-Payments]]. A wrong entry in the books is corrected under [[Book-Controls]]. The technical records of a test run follow OPS-05 in [[Operational-Evidence]]. Statements and contract texts that a holder may ask for at any time stay with [[Customer-Information]]. Nothing here lifts a block, ends an account or moves money.

**Words**

- *Own data* is what the bank holds about a living person, in any form. Letters, recorded calls and notes of the staff belong to it. Data about a company alone do not.
- The *service file* holds what the bank needs for the account, the payments, the contract, complaints and advertising.
- The *control file* holds what the bank keeps only because of the laws on crime money and listed names: alerts, results of comparisons, the level of [[Customer-Risk]], analyses, reports and what follows from them. The desk of [[Authority-Questions]] keeps its record apart in the same way.
- What the person gave the bank, such as a name or a document, is in the service file, also if the control file uses it. That it stays open to the person at BE is a reading, because the bank needs it for the contract too.
- The *privacy officer* is the person whom each bank names for these requests. No operator with an open case about the person takes this part. **Roles** in [[Bank-People]] says which other roles do not go with it.

**Counting.** Periods count as in [[Counting-Periods]]. The last day of the bank for an answer at BE or FR that is a closed day moves to the next business day, because the EU rule on periods says so (S648 points 160 and 161 explain it). At MA the bank answers on the last business day before it.

| Rule | Condition | Decision |
|---|---|---|
| PDA-01 | A person is about to give the bank data, or a purpose changes | Tell them what **What the bank says first** lists. |
| PDA-02 | Somebody asks the bank about personal data | Record it and find out who asks, as **A request arrives** says. |
| PDA-03 | A person asks to see their own data | Give **The copy**. |
| PDA-04 | Any answer under this note goes out | It carries the sentences of **What the bank does not show**, whatever the bank holds. |
| PDA-05 | A person says that own data are wrong or incomplete | Follow **Correction**. |
| PDA-06 | A person asks for an erasure, or a period in **How long data stay** ends | Follow **Erasure**. |
| PDA-07 | A person does not want a use of their data | Follow **Ending a use**. |
| PDA-08 | The person who asks is no holder of an account, or asks about somebody else | Follow **Other people**. |
| PDA-09 | A request is open | Answer by the last day in **Time**. A refusal follows **Refusing**. |

## What the bank says first

Before a person hands over data for an account, the bank gives a short text, free of charge and in plain words. The same text can be read at any time.

1. The bank, its address and how to reach the privacy officer.
2. Each purpose with its reason: the contract, a named law, an own interest that is named, or the person's consent, which can be taken back at any time.
3. The kinds of data, and who receives them: the banks and services that a payment passes, tax offices and registers to which every account is reported, and firms that work for the bank.
4. That a payment to another country takes data there. For MA and the EU countries the text names what permits it.
5. The periods in **How long data stay**.
6. What the person can ask, how, and to whom they can complain. The right to object to a use stands apart from the rest, at the latest in the first message (S660 Art 21). At FR the text also says that a person can leave wishes for the time after death (S652 Art 48).
7. Which data are needed for the account and what follows without them.
8. Whether a machine alone decides anything that matters for the person, and how.
9. The sentences of **What the bank does not show**. At BE this is also the warning about the law on crime money that every new customer must get (S520 Art 64).
10. At MA the number of the receipt or authorisation of the CNDP (S254 Art 5).

*Data from another source.* The bank gives this text to the person and adds the source.

- *When.* At BE and FR within one month, and earlier with the first message to the person or before the data go to somebody else. At MA before the data are recorded, or at the latest when they first go to a third party (S254 Art 5).
- *Payers and payees who are no customers.* At BE and FR the text is on the public site, and the bank writes to nobody. This is a reading of the exception for an effort out of proportion. The Moroccan text that was read has no such exception. MA also uses the public site, and compliance decides before the first payment whether that is enough.
- *Not covered.* Data for the control file, and data whose source a law keeps secret. The text on the public site speaks of them in general.

If a bank wants to use data for a new purpose, it says so first. Data collected only for checks on crime money get no other purpose. MA starts no use that needs an authorisation of the CNDP before it has one. It tells the CNDP of a transfer abroad first, also to BE or FR (S254 Art 12, 43 and 44, S657).

## A request arrives

1. *Any way.* A letter, an e-mail, the mailbox, a call or a visit to any part of the bank is enough. No form and no legal word is needed, and nobody has to give a reason. Spoken words are written down, and the person gets that text.
2. *Receipt.* The bank confirms the request within two business days, with the day on which it arrived and the last day for the answer. If the CNDP still has to set that day, the receipt says so.
3. *A hold.* From the receipt until 90 days after the answer, nothing that the request could cover is erased only because its period ends. If the person complains or sues, the hold lasts until that is over. The 90 days are a local choice, with a legal risk at BE, where the law orders the erasure at the end of the period. The hold does not stop what the person wants erased under point 1 of **Erasure**. If they also ask for a copy, the copy of these data comes first, within the time for their erasure. Every answer that names a period adds: “While a request, a complaint, a claim or a duty is open, data can stay longer, at least until 90 days after our answer.”
4. *Who asks.* A sign-in with strong authentication is enough. So are the checks of **Who is at the counter** in [[Branch-Orders]]. For any other way the bank calls or writes back by a contact that it knew before. It asks for one more fact only if a real doubt is left, and says which. It asks nobody for a copy of an identity document as a routine. At MA a written request has to be signed and to come with such a copy (S656 Art 35). As a local choice MA asks for them only if the person has no login and does not come to a branch. The bank erases that copy after the check, also during a hold.
5. *Danger.* A thief with a login would like a full copy. The bank therefore sends a notice of each request to a contact that it knew before. For a request in the risky time of [[Lost-Logins]], or within seven days after a new login, device, address or number, the owner first confirms by that contact. Without a confirmation the copy waits, and the notice says why.
6. *Too vague.* “All my data” is clear. If the bank cannot tell what a person means, it asks once and says what it will give without an answer.
7. *With a complaint.* A message that also shows dissatisfaction is a complaint too. Both periods run apart, and neither answer waits for the other. A request is no reason to end an account, to raise a risk or to refuse a service.

## The copy

1. *At once.* A person with a login can download at any time, unless point 5 of **A request arrives** makes the copy wait: identity and contact data, accounts, entries, payments, statements, powers, consents and the texts in the mailbox. It is one file that people can read and one that a program can read. Without a login the bank prints it at a branch or sends it to the known address.
2. *The rest.* The download says what else exists and how to ask for it: letters, notes of staff, complaints, recorded calls, sign-ins and technical data. Whoever asked for everything gets both parts without asking twice.
3. *With it.* The download already holds, for each kind of data, the purpose, the source, the period and who received it. It also names the rights of the person, the authority for a complaint and what protects data that go to another country. The bank names the actual receivers, such as the other bank of a payment. For receivers that the law keeps secret it uses the sentences of **What the bank does not show**. An authority that asks in a single inquiry is no receiver in the sense of the EU law (S660 Art 4(9)). The answer also says what a machine decided and by which logic.
4. *Data, not always papers.* The person gets the data complete and unchanged. They get the whole document if the data cannot be understood without it. A recorded call comes as sound or as a complete text.
5. *Who looked at the file.* If asked, the bank gives the day and the purpose of each look into the service file. It gives no name of an employee. If the person needs the name to defend a right, the privacy officer weighs that. Everybody is told that some looks are never listed: those for the checks of **What the bank does not show**, and those by an auditor, the supervisor or the desk of [[Authority-Questions]]. The text is the same whether or not there was one. Whether the second group may be left out is a legal risk that REVIEW has to settle, and until then the bank does not say in a single case that it left one out.
6. *Data about others.* A payment shows the other side as a statement does. A holder of a joint account sees the whole account and who gave each order. Papers, address, sign-ins, letters and other accounts of the other holder are left out. If something is left out for another person, the answer says that and gives the rest.
7. *Notes about fraud.* They are in the service file. The bank leaves out only what would show another person or how the check works, and says so. A note that speaks of crime money, a report or a listed name belongs in the control file. If the person who prepares the copy finds one in the service file, compliance takes it out before the copy leaves. For an entry in the French national file of accounts point 4 of **A tip** in [[Outside-Requests]] applies.
8. *Free.* The copy costs nothing, also a second one and also on paper. This is a local choice beyond the first copy.
9. *On the way.* The file goes through the mailbox, over the counter or by registered letter, never by open e-mail.

## What the bank does not show

Every download, copy and answer under this note ends with the same sentences, for every person and whatever the bank holds.

> “The laws on crime money and on listed people oblige us to make checks. We cannot show what we keep for these checks or say whether there is anything about you. It can also be our duty to keep data longer than usual. The law can oblige us to give data to authorities. We do not say in a single case whether we were asked. Everybody who asks gets these sentences.”

| Bank | Then follows | Law |
|---|---|---|
| BE | “You can complain to the data protection authority. It will tell you only that it has checked.” | S520 Art 65 takes away the right to see, to correct and to object for data collected for these checks |
| FR | “You can ask the CNIL to look at these data for you.” | S335 L. 561‑45 leads the request to the CNIL |
| MA | “You can turn to the CNDP.” | S253 forbids to reveal a report. S254 Art 2 leaves out data collected under a special law. That this covers the control file is a reading |

*Listed names.* The laws above speak of checks on crime money. For comparisons with lists of frozen people and for a stopped payment no law that closes the data was read. Holding them back is a local choice with a legal risk at BE and FR, as [[Stopped-Payments]] also says. If somebody insists on such data, compliance and counsel decide within the ordinary time, in the same way whether or not there are any. The person hears only the sentences until then.

*Reports of a wrong inside the bank.* The privacy officer cannot read them. Every answer also says: “We may hold reports about wrongs inside the bank. The person who takes these reports answers questions about them.” What that person then says stands in point 7 of **The person named** in [[Reporting-A-Wrong]]. These reports go on their last day, without the further month and the 90 days of **Erasure**. A request for data keeps none of them. Which other holds count stands in **How long it stays** there.

1. *Nothing else speaks.* The bank adds no hint: no “at present”, no extra delay, no longer list for one person, no gap that one could count. The list of looks, the receivers and the periods are the same for everybody in the same situation.
2. *Time.* A reason to answer later is never the control file. If compliance has to take something out, it does so within the ordinary time.
3. *A direct question.* “Did you report me?” gets the text of AUQ-03 in [[Authority-Questions]], “The law does not let us say whether such a report exists.”, then the same sentences and no other word. That is so on the telephone too. The two sentences on authorities are the text of AUQ-05. A customer who shows a paper of an authority gets the answer of that rule.
4. *What the person knows already.* A block or a freeze that the bank has told them about is not hidden. The copy shows it in the words of that notice.
5. *What they gave themselves* is always shown. The bank does not say that it has used it for a check.
6. *Two people compare.* The sentences stay the same before and after an event and for two holders of one account.

## Correction

1. *A fact has changed or was never right.* The person says what is right and shows a proof where [[Customer-Data]] or [[Account-Opening]] asks for one. The bank corrects it without cost. The old value stays in the record with its days if a law or a proof needs it, and is used no more. Otherwise it is erased.
2. *The proof is missing.* The bank answers in time all the same: what it changes, what it needs and how to complain. At MA it also gives a dated and signed receipt with the reason for the delay and asks the CNDP for more time at once (S656 Art 36).
3. *A mistake in the books.* An entry is never overwritten. [[Book-Controls]] adds a linked one, and the copy shows both.
4. *A payment that really happened* stays as it was ordered, with the name and the text that the payer entered. A wish to have the money back follows [[Wrong-Account-Payments]] or [[Payment-Exceptions]]. The person can have a note added.
5. *A view of the bank*, such as a note of a call. A wrong fact in it is corrected. If the person and the bank do not agree, the statement of the person is added and goes wherever the note goes.
6. *While it is open.* The bank marks the contested data. Until it has decided, it does not use them for a decision against the person, unless a law orders that. Duties on crime money, freezes and running payments go on.
7. *Who received it.* Within five business days after the correction the bank tells everybody to whom it gave the wrong data, unless that is impossible. The person hears who they are if they ask. If a law keeps a receiver secret, compliance decides how this one is told, and the person hears only the sentences of **What the bank does not show**. A report to a tax office or a register is corrected in the way that this office prescribes.
8. *The control file.* If somebody says that the bank thinks wrongly of them, the privacy officer passes the statement on to compliance. The answer is the sentences of **What the bank does not show**. A corrected name or date is corrected there too.

## Erasure

1. *What goes on request.* Data for advertising, data that were used only with a consent that is now taken back, contact data and names of use that no rule needs, copies that were made without need, papers that no rule needs, and wrong data that no proof needs. They go within ten business days at BE and FR and within ten days at MA.
2. *What stays.* For each other kind of data the answer names the law or the claim that needs it and the period in **How long data stay**. A person with an open account learns that the contract needs them too. They can end the account under [[Ending-Accounts]], and the bank does not take the request as that.
3. *After the end of the relationship.* Data that stay are taken out of daily use. The bank uses them only for a duty by law, a claim, money that it still owes, a request of the person and the proof of these. They are used for no advertising and for no new decision about an account.
4. *The end of a period.* The bank erases within one month after the last day, without being asked. It also erases what the control file holds.
5. *A hold* stops this for the data that it needs: an open request, complaint, claim or court case, a question of an authority, money that is still owed or blocked, money at a public fund that can still be claimed, or an order by law to keep. When the last hold ends, the month starts. The month is a local choice. Data that are kept only for a question of an authority appear in no copy. No law that closes such data for every authority was read, so this is a local choice with a legal risk at BE and FR (S660 Art 15). Compliance decides in each case whether a law forbids to show them. If somebody insists, compliance decides as *Listed names* in **What the bank does not show** says. Its answer never shows that an authority asked. If they are also wanted erased on request, the answer says “They are used no more and are erased as the law allows.” It says so to everybody, and never that they are gone.
6. *Copies.* Erased data stay in an older backup until it is overwritten, at the latest 90 days later. Nobody uses them there. After a restore the bank repeats the erasures before it opens, from a list that holds only references.
7. *Proof.* The bank records which kind of data was erased, for which period and when. The record holds no erased data.
8. *Firms and receivers.* Firms that work for the bank erase too and confirm it. The bank tells everybody to whom it gave the data of an erasure on request or of a lock, unless that is impossible (S660 Art 19, S254 Art 8). BE and FR can also leave out one if the effort is out of proportion. The Moroccan law has no such exception. For an erasure at the end of a period BE and FR tell nobody, which is a reading of that exception. MA tells the receivers that it can still reach. The person hears who they are if they ask, with the same exception for a secret receiver as in **Correction**.

## How long data stay

| Data | BE | FR | MA |
|---|---|---|---|
| Identity, documents, purpose, checks and analyses | Ten years after the relationship ends (S520 Art 60) | Five years after the account closes (S335 L. 561‑12) | Ten years after the relationship ends (S253 Art 7) |
| Payments with their order, messages and proofs | Ten years after the payment (S520 Art 60) | Ten years after the end of the year in which it was booked (S377) | Ten years after the payment (S253 Art 7) |
| Books | The same. The law asks for seven years (S371 III.88) | The same (S377) | The same, as a proposal |
| Contract, powers, consents, statements on tax residence, letters, complaints, recorded calls about them | Ten years after the relationship ends, as a proposal | Five years after it, as a proposal | Ten years after it, as a proposal |
| A request for an account that the bank refused | Five years after the refusal, as a proposal | The same | The same |
| A request for an account that lapsed or was withdrawn | One year after that day, as a proposal | The same | The same |
| Looks into a file, sign-ins and technical data | 18 months, as a proposal, because a payment can be denied for 13 months. Data that prove a payment stay with the payment | The same | The same |
| Recorded calls and messages that belong to nothing above | Six months, as a proposal | The same | The same |
| The record of a leak under [[Data-Leaks]] | Five years after the case ends, as a proposal | The same | The same |
| A tip under [[Outside-Requests]] that led to no check of a customer or payment, also about somebody who is no customer. After a check the first line of this table applies | One year after the decision, as a proposal | The same | The same |
| A report of a wrong inside the bank | As long as the writer works for the bank, and the names until the breach is time-barred. See **How long it stays** in [[Reporting-A-Wrong]] | One year after the end of the look, as a proposal | Two months after the end of the look (S876) |
| A confirmation and its number under [[Outside-Requests]] | Five years after its issue, as a proposal | The same | The same |
| A request under this note with its answer | Five years after the answer, as a proposal | The same | The same |
| The way in which the person wants texts and talks, without a reason | Until the person ends it. What proves how a text was given stays with that text, see [[Accessible-Service]] | The same | The same |
| An objection to advertising | As long as the bank holds anything about the person | The same | The same |

- If one piece of data belongs to two lines, the later day counts, and only for the purpose of that line.
- For an owner, a director, a board member, an agent or a person whom the bank checked because of the money of a group (ASC-09), the relationship is that of the account for which the bank recorded them. Their data stay as long, also if they leave earlier. This is a proposal, because the texts name the customer relationship and not the part of one person.
- With several accounts, the relationship ends with the last one. A payment has its own period from its own day.
- Money that is owed to a former customer is no reason to keep everything. The bank keeps what it needs to recognise the person and to pay them, as long as it can still owe the money. The same holds for money that went to a public fund, until the claim period in [[Dormant-Accounts]] ends. The privacy officer looks every ten years whether less is enough.
- From 10 July 2027 Regulation (EU) 2024/1624 asks BE and FR to keep the data of the first line for five years and then to erase them, also after a refusal (S523 Art 77). BE then changes ten years to five unless a law allows more. That is a task for a review before that day.

## Ending a use

1. *Advertising.* The bank sends none without a consent that was given apart from the contract. This is a local choice for every way of sending it. Whoever says no, in any way and without a reason, gets none from the end of the next business day. That is so for profiles made for advertising too. The bank keeps the no and the proof of the earlier consent, and nothing else for this purpose. Messages that a rule requires are no advertising and go on.
2. *Another use that rests on an interest of the bank.* The person names their situation. The bank stops the use until it has decided. It goes on only if it proves a strong reason or needs the data for a claim.
3. *A use that a law or the contract needs* goes on. The answer names the law or the contract.
4. *Keep it but do not use it.* A person at BE or FR can ask for this while data are contested, or if they need data for a claim that the bank would erase. MA does the same as a local choice, and its law also knows a lock (S254 Art 8). The bank tells the person before the lock ends (S660 Art 18, at MA a local choice).
5. *A decision by a machine.* If a machine alone refused something that matters to the person, a member of the staff looks at it again, hears the person and explains the result. If the reason must stay secret, the person gets the sentences of **What the bank does not show**. As **What people are told** in [[Stopped-Payments]] says for refused orders, somebody who knows the usual texts can see that a reason is kept back.
6. *Take the data along.* The file for programs in **The copy** serves this. The bank does not send it to another bank itself, because no agreed way exists between the banks of the lab.

## Other people

| Who asks | What they get |
|---|---|
| Holder of a joint account | Own data and the whole account, as point 6 of **The copy** says. A correction of the other holder's data only with that holder |
| Agent | Own data as an agent. Data of the holder only if the power names this right. A power to order payments is not enough |
| Verified representative of a holder who lost control | What the appointment covers. The holder can still ask for their own data. If the appointment is unclear on this, REVIEW decides within the time |
| Heir at BE | The law on personal data gives no right for a dead person as such (S655). As a local choice an heir who has proved it gets the balance on the day of the death, the entries since then and what is owed. On a joint account REVIEW decides which entries after the death the heir sees. It also decides within the time about older entries that the heir needs for the estate or a claim. An heir gets data about themselves, such as a claim that has passed to them |
| Heir at FR | What the settlement of the estate needs, with the proof of being an heir: accounts, balances and the entries that matter for it. A wish that the holder left with the bank comes first, and so does the person named in it. An heir can ask that the use of the data ends and that the death is recorded, and the bank proves without cost that it did so (S652 Art 85). A dispute between heirs goes to the court |
| Heir at MA | As at BE. The law gives rights to the person themselves. The model of the CNDP counts heirs among the people concerned and the possible receivers (S657), so giving them this is possible |
| Sole trader | They are a person. All data of the business account are own data too |
| Company or association | No right under this note, because its data are not personal data. The contract and [[Customer-Information]] say what it gets. Its director, board member, agent and owner each get own data and nothing about the others |
| Person behind the money of a group (ASC-09) | Own data that the bank holds because of the group. Nothing about the account or the other persons |
| Payer or payee without an account here | The data of the payment that concern them, if they name day, amount and account number. If that leaves a doubt, they show who they are. Nothing about the account or person of the customer beyond what the payment itself showed them. *Own data* under **Where is my money** in [[Outside-Requests]] adds a sentence on orders and sets the day of the answer |
| Person whose request for an account was refused | Own data, and the reason as OPN-05 allows. The sentences of **What the bank does not show** are the same as for all |
| Somebody in whose name another person opened an account | **Somebody else activated it** in [[First-Logins]] comes first. Once it is established that the identity was false and the person has proved who they are: the data in their own name, that an account was opened in it and when, and who was told, except a receiver that a law keeps secret. Nothing else about the account or the other person. REVIEW decides a doubt |
| Former customer | Own data. That is so as long as the bank holds them, also after the periods, for example for an open request, a claim or money that is still owed or lies at a public fund. Point 5 of **Erasure** says what is left out. If nothing else is left: “Apart from what these sentences speak of, we hold nothing about you”, with the sentences. The words are the same for everybody |
| Somebody about whom the bank holds nothing | The same words as for a former customer of whom nothing else is left |
| Anybody else, such as a wife, an employer or an authority | Nothing under this note |

A wish of a customer at FR for the time after death can be left with the bank in writing or through the login, and can be changed at any time. The bank tells everybody of this right and presses nobody to use it. The wish needs its own consent, apart from the terms of the contract (S652 Art 85).

## Time

| Bank | The download | The complete answer | More time |
|---|---|---|---|
| BE and FR | At once, unless point 5 of **A request arrives** makes it wait | As soon as possible, and at the latest one month after the receipt | Up to two more months if the request is complex or the person sent many. The bank gives the true reason within the first month |
| MA, copy | At once, unless point 5 of **A request arrives** makes it wait | On the same business day if possible. If not, a dated and signed receipt with the reason goes out by the next business day, which is a local choice, and the bank asks the CNDP for a time at once | The time that the CNDP sets. Until it answers, the bank works towards ten business days, as a local choice |
| MA, correction or erasure | – | Ten days after the receipt | As for the copy. The law gives ten clear days, which end one day later |

- If the bank asks who the person is or what they mean, the period stops with its question and goes on with the answer. It asks within two business days. Later questions stop nothing.
- A period that ends without a complete answer opens a case. The person gets what is ready, the true reason and the way to complain. Nothing counts as refused by silence.
- An answer on a payment that no own account of the person shows leaves on business day 5, see [[Outside-Requests]].
- A request that arrives at the wrong bank gets the answer that it has to go to the other bank. BE, FR and MA do not pass it on, because each keeps its own data.

## Refusing

1. The bank refuses a request only if it can prove that it is clearly without ground or excessive, for example the same complete copy every week. A long file, a dispute or a court case is no such reason. The privacy officer decides and records why.
2. A right of another person or a law can take out a part. The rest is given.
3. For all other data the answer says what is refused, which general ground applies, and that the person can complain to the authority or go to court: the data protection authority at BE, the CNIL at FR and the CNDP at MA. Data that must stay secret are not named as refused. The sentences, which everybody gets, are the whole answer about them.
4. A complaint about the answer follows [[Customer-Complaints]]. The bank does not ask for one before the person goes to the authority.

## What this note leaves open

- Choices for the owner are questions 67 to 69 in [[Owner-Choices]].
- What a bank does when data reach a stranger or are lost is in [[Data-Leaks]]. When a bank names a payee to a payer for a claim in court, WAP-03 decides. Whether the payee is told is open there.
- Data of children wait for the question on children in [[Account-Opening]].
- What permits data to go from BE or FR to MA is the subject of chapter V of the EU regulation (S277). **What the bank says first** names it, and compliance confirms it before the first payment.
