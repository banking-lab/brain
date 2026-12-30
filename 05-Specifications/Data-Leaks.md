# Data leaks

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

A letter goes to the wrong person, an employee reads the file of a neighbour, a thief copies a list or a store is lost. This note says what BE, FR and MA do then: how they stop it, whom they tell, by when, and what they say if the data must stay secret. Sources and limits are in [[Data-Leak-Evidence]]. Public cases are in [[Data-Leak-Cases]].

**Which rule comes first.** [[Lost-Logins]] blocks a login and decides about the orders given with it. **Somebody else activated it** in [[First-Logins]] deals with a false holder. [[Bank-Keys]] deals with a stolen key, and [[Bank-Installation]] with a restore. EXC-07 to EXC-12 decide about money. These rules act at once and never wait for a step of this note. AUQ-08 in [[Authority-Questions]] says what the desk does with an answer that went to the wrong authority. For whom the bank tells and when, it uses this note. A name that the bank gives a payer under WAP-03 for a claim is no leak.

**Words**

- A *leak* is any mishap that the bank did not plan and that touches data about a person: somebody sees or gets them without a right, they are changed wrongly, they are lost, or nobody can reach them when they are needed. Paper and spoken words count too. A closing that was planned is no leak.
- A *stranger* is everybody without a right to the data. That can be another customer, a colleague without a purpose, another bank or an authority that did not ask.
- The bank *notices* a leak when it is reasonably certain that one has happened. Proof from a customer, such as a letter meant for somebody else, is enough at once.
- The *lead* is a named employee who is on duty for leaks at every hour of every day. The *privacy officer* of [[Personal-Data]] decides about the danger, and a named deputy does so at night and on closed days. Nobody who caused the leak or is suspected of it takes one of these parts.
- The *data authority* is the data protection authority at BE, the CNIL at FR and the CNDP at MA.

**Counting.** Hours run on every day, also at night and on closed days. They count from the minute in the record. The bank counts the hours that have really passed, also when the clocks change to summer or winter time.

| Rule | Condition | Decision |
|---|---|---|
| DLK-01 | A person or a system reports a sign of a leak | Record it, stop it and keep the proof. Follow **The first hour**. |
| DLK-02 | It is not certain yet whether there was a leak | Find out within 24 hours, as **Was it a leak** says. |
| DLK-03 | A stranger has the data or may have them | Follow **Getting the data back**. |
| DLK-04 | The bank has noticed a leak | Decide for each person how great the danger is, as **The danger** says. |
| DLK-05 | A danger to a person is not unlikely | Tell the data authority as **Telling the data authority** says. |
| DLK-06 | The danger to a person is high, or a person asks | Follow **Telling the person**. |
| DLK-07 | The leak touches data that must stay secret from the person | Follow **If the data are secret**. |
| DLK-08 | A computer system or a payment service is affected | Follow **Telling the supervisor**. |
| DLK-09 | A firm that works for the bank, or another bank, caused it or noticed it | Follow **Others**. |
| DLK-10 | Any leak, also a small one | Keep **The record** and look for the cause. |

## The first hour

1. *Any sign counts.* A call, a letter that comes back, an alarm, a complaint or an employee who sees their own mistake. The report is recorded with its minute. Nobody is punished for reporting their own mistake, which is a local choice.
2. *Stop it.* The lead closes the way by which data leave: a page, an access, a batch of letters, a link. A list that still goes out is stopped before anybody knows how many people it touched.
3. *Keep the proof.* The letter, the message, the list of looks into the file and the records of the system stay as they are. Under OPS-05 an open case holds them.
4. *Look for the other half.* If one person got the letter of another, somebody else may have theirs. The lead checks the whole batch, the same hour and the same template.
5. *Other rules start now.* If a login, a secret code or a key may be known, LGN-01, LGN-02, FLG-04 or KEY-05 applies at once. If an address or a number was changed by a thief, LGN-07 applies.

## Was it a leak

1. *Limit.* The lead decides within 24 hours after the first sign. The guidance knows a short check and names no limit for all cases. It gives 24 hours as an example (S688).
2. *Still not clear.* After 24 hours the bank treats the leak as noticed if one recorded fact speaks for it, such as a look into the file without a purpose at the time in question. The time in the record is then the end of the 24 hours. This is a local choice, so that nobody can wait for certainty.
3. *Nothing speaks for it.* The bank records what it checked and closes the case. If a person had reported it, they get the frame of point 12 of **Telling the person**. A person whose report led to a leak of secret data gets the same words. The bank does not say which looks it checked, and it does not claim that nothing can have happened.
4. *A look that nobody can explain* counts as one without a purpose. The bank must be able to show why a file was opened. The Belgian authority warned a bank that could not (S694).
5. *Data out of reach.* A failure that nobody planned is a leak in the sense of this note as soon as it keeps people from their data or their money. **The danger** decides what follows. A loss that a complete copy repairs in time is likely to harm nobody if no one without a right was in the system. It is recorded. If somebody was, for example a thief who locked the data and asks for money, the bank also finds out whether data were seen or taken. A good copy does not answer that.

## Getting the data back

1. *Ask at once.* The bank asks the stranger not to read further, not to copy and to tell nobody. It takes a letter back free of charge, by a prepaid envelope or at a branch. A file is to be deleted.
2. *Written answer.* The bank asks whether the letter was opened, who saw it and whether there is a copy. Without an answer it asks again after one business day and then counts the data as not returned.
3. *What the stranger hears.* That something reached them by mistake, and what to do. The bank says nothing more about the other person, also not whether the content is right.
4. *No harm to a helper.* If the stranger is a customer, the event changes nothing on their account and leaves no remark about them. The bank does not ask them to pay or to come.
5. *A no.* If the stranger refuses, asks for money or shows the data to others, the danger is high. Counsel decides on further steps. The bank pays no one for silence.
6. *A colleague.* Their access to the data ends until the case is decided. If they looked for a private purpose, that access does not come back without a decision of the management. Everything else about their employment is outside this note.
7. *Data that came back* were still seen. The bank records the leak all the same.

## The danger

The privacy officer decides within 24 hours after the bank noticed the leak, for each person or each group with the same data. If a fact is missing, the higher step counts until it is known. If a promised letter does not come, point 2 of **Getting the data back** applies and the bank decides again.

| Step | When | Examples | What follows |
|---|---|---|---|
| None likely | Nobody can use the data, or the receiver is bound by secrecy and has confirmed that the data are gone | An encrypted computer is stolen, the key is safe and a complete copy exists. A letter comes back unopened. A tax adviser got the paper of another client of the bank and has destroyed it | Record |
| Some | Few and ordinary data reached strangers whom the bank knows and who have no link to the person. They have returned or deleted the data, or have confirmed that they will, and nothing speaks against that | A customer opened the letter with one statement of another and returned it. An e-mail showed the addresses of 50 customers to each other | Record, and tell the data authority |
| High | The data help somebody to take money or to pass as the person, or they went to somebody who may use them against the person, or they cannot be found again, or the harm cannot be undone | Login data, a copy of an identity document, telephone number with birthday and account. Any account data in the hands of a thief or of a person close to the customer, such as a former partner. The address of a person who hides from somebody. A signed statement on tax residence with its tax number. A paper that shows a belief, an opinion or an illness, such as the list of members of an association. A payment that went wrong because data were changed | Record, tell the data authority and tell the person |

1. *One person is enough.* A leak about one customer can be a high danger. A large number raises the danger and a small one does not lower it.
2. *Data add up.* A name or an account number alone is little. With a birthday, a telephone number or a payment they serve for a false call from “the bank”.
3. *Everybody whose data left counts*, not only those whose account was entered. That is the example of the guidance for a bank (S689, case 7).
4. *It can change.* If a new fact comes, the bank decides again within 24 hours. A step that was lowered later stays in the record with its reason.
5. *Who is not a customer* counts in the same way: a payee, an agent, an owner or director of a company, a board member of an association, a person checked for the money of a group, a former customer.
6. *Dead people, companies and associations.* The EU law on personal data does not cover them. As a local choice BE, FR and MA tell the heirs whom they know, or the company or association, if the leak can cost them money.

## Telling the data authority

1. *When.* As early as possible and at the latest 72 hours after the bank noticed the leak. The bank counts 72 hours by the clock. Whether the EU rule on periods adds working days (S698) was not settled by a text read, and the bank does not rely on it.
2. *What.* What happened, which kinds of data and about how many people and records, the privacy officer as the contact, what can follow, and what the bank has done and will do.
3. *Not complete.* The bank sends what it knows, says what is missing and sends the rest later without being asked. If it comes after 72 hours, it gives the true reason.
4. *No names.* The notice holds no names and no account numbers. The authority can ask for them.
5. *It turns out to be nothing.* The bank tells the authority so. A notice too many does no harm.
6. *MA.* The law on personal data asks for security (S254 Art 23) and names no duty to tell the CNDP. A practice guide says the same and recommends the notice (S697). As a local choice MA tells the CNDP in the same cases and times, see question 110 in [[Owner-Choices]].

## Telling the person

1. *When.* As soon as the danger is found to be high. If the person can still protect themselves, at once and at the latest 12 hours after the decision. Otherwise by the end of the next calendar day. The law at BE and FR says “without undue delay”. The 12 hours and the day are a local choice. A missing detail or the notice to the authority is no reason to wait.
2. *A message of its own.* It has a clear title and holds nothing else, no other news and no advertising. Everything in point 3 stands in the first message itself and not only behind a link or a telephone number. The CNIL fined a firm whose e-mail left out what could follow (S696).
3. *What it says*, in plain words:
   - what happened and when,
   - which of their data are concerned,
   - who has them, as a kind, such as “another customer”, and whether they came back,
   - what somebody could do with them,
   - what the bank has done,
   - what the person can do now, such as a new login, care with calls that claim to come from the bank, and a look at the account,
   - how to reach the privacy officer and that they can complain to the data authority,
   - that the bank never asks for a code or a login.
4. *Last sentences.* Every such message ends with the sentences of **What the bank does not show** in [[Personal-Data]], the same for everybody. They give no sign that there is more.
5. *The way.* The bank uses a contact that the leak did not touch. If a thief may read the mailbox, the telephone or the post, it does not use that one. It uses the language of the contract and the form that the person chose, as INF-09 asks. A person who can still protect themselves is also called.
6. *Not reached.* If a message comes back, the bank tries every other contact that it has on the next calendar day. It does not wait for the next visit, as **Not delivered** in [[Customer-Information]] otherwise allows.
7. *No contact at all*, or an effort out of proportion for many people without an account: a public text that is as easy to find, with a number to call. It names nobody. Whoever gets in touch later hears what concerns them.
8. *Joint account.* Each holder whose data left gets an own message. The bank tells a verified representative instead if the person cannot act, and the person too if they can understand it.
9. *Somebody close was the stranger.* The message does not name them on its own. If the person asks who it was, the privacy officer weighs that, as point 5 of **The copy** in [[Personal-Data]] says for an employee. If life or health is in danger, the bank says what the person needs for their safety.
10. *The police ask to wait.* The bank waits only if a police or judicial authority asks for it in writing and says why. The case names a day on which the bank asks again, at the latest after ten business days. When the reason ends, the message goes out on the same day. If waiting puts somebody in danger, counsel decides at once.
11. *When the bank need not tell.* The data cannot be read by the stranger, or the bank has removed the high danger before anything could happen. The record says which and why. The data authority can still order the message.
12. *A person asks* whether their data were in a leak. Everybody gets the same frame within two business days. First come the leaks of their service data, also those with a small danger. Then follows “Apart from what these sentences speak of, we found no other leak of your data”, and then the sentences. If no leak was listed, the word “other” is left out. The words depend on nothing else.
13. *Money.* A payment that was not ordered follows EXC-07 to EXC-12. Somebody who wants compensation makes a complaint under [[Customer-Complaints]]. The message does not ask anybody to give up a right.

## If the data are secret

This is about the control file of [[Personal-Data]], the questions of authorities and papers on frozen names. The danger is judged as always, and the stop, the return and the record go on. Only the message to the person changes.

1. *Compliance takes over the case* as soon as such data are touched. Only the people who need it for the leak learn of the content.
2. *The stranger* is asked for silence too and does not hear what the paper means.
3. *The person.* A question from them gets the frame of point 12 of **Telling the person** and no other word about the control file.

| Bank | Does the bank tell the person of the high danger | Does it tell the data authority |
|---|---|---|
| BE | No, for data that the bank collected for the checks on crime money. S520 Art 65 takes away this message | Yes. The article does not take away this notice |
| FR | No text read lifts the duty for these checks. S335 L. 561‑18 forbids to say that a report exists. A decree lists the exceptions that S652 Art 58 allows, and it was not read. So counsel decides before the time in **Telling the person** ends. Without a decision by then the bank sends nothing about the secret data and records why. The last decision maker then asks counsel every day. This silence is a local choice with a legal risk, because S660 Art 34 may ask for the message. For an alert that led to no report no ban was read | Yes |
| MA | No. S253 forbids to reveal a report. For an alert and other papers of the checks silence is a local choice. No duty to tell the person was read | Yes, as in **Telling the data authority** |

4. *What the authority hears.* That papers from the checks which the law orders were seen by a stranger, how many people it touches and what the bank did. It does not hear whether a report exists or about whom, unless it asks and the law lets the bank answer. Counsel reads the notice first, and the 72 hours do not stop for that.
5. *Mixed leaks.* If service data of the same person left too, their danger is judged as if the secret data had not left. If it is high by itself, the person gets the message of DLK-06 about the service data, at the same time as everybody else with the same data. If it is not, no message goes out, because it would show that there is more. The message does not say that something is missing. It ends with the sentences, like every other one.
6. *A question of an authority* that a stranger has seen. The desk tells that authority on the same day, because its inquiry can suffer. The law at BE above does not cover such questions by itself. Counsel decides whether the person can be told, and asks the authority for its view. If the message waits, the bank asks again every ten business days.
7. *Listed names.* No law that closes these papers was read. Counsel decides, and secrecy alone is no reason to be silent about a high danger.
8. *Safety first.* If a leak of secret data puts life or health in danger, the bank asks the police or the authority for protection at once. Counsel decides on the same day what the person must hear.
9. *The person is the one who got the paper.* If a secret paper about Ana reaches Ana, it is no leak to a stranger, but what must stay secret is known. Compliance decides on the same day whether the unit for reports must hear of it. Nobody confirms or explains the paper to Ana. The rules on her money and her account do not change because of it.

## Telling the supervisor

This is a second and separate notice. It depends on the size of the failure and not on the danger to a person. One notice never replaces the other.

1. *Record.* The bank records every incident in its systems and its payment services, also one without personal data. The law at BE and FR counts an incident in a payment service whether or not a computer failed (S613 Art 3 and 23). So a lost batch of statements on paper is judged here too.
2. *Major or not.* The lead classifies it within 20 hours after the first sign, and again when a fact changes. The 20 hours are a local choice that leaves four for the report. At BE and FR both of these must be true:
   - *The service counts* (S687 Art 6). The incident hits a system behind a critical or important function, or a service that needs a licence or is supervised, or it is itself a successful break-in.
   - *It is large* (S687 Art 8 and 9). Either somebody broke in with bad intent and data can be lost by it, or two or more of these lines are met.

| Line | Met if |
|---|---|
| People and payments | More than 10 percent of the clients of the service or more than 100,000, more than 30 percent of the other banks, more than 10 percent of the usual daily payments by number or amount, or a client or bank of special weight |
| Good name | The press reports it, different clients complain again and again, the bank may fail a duty towards its supervisor, or it may lose clients to an extent that hurts it |
| Time | It lasts more than 24 hours, or a critical service is down for more than two |
| Countries | Two or more EU countries feel it |
| Data | A loss of data harms the aims or the legal duties of the bank |
| Money | It costs more than €100,000 |

3. *Small and again.* Every month the bank looks for incidents with one cause that came at least twice in six months. If together they reach point 2, they count as one major incident.

| | BE and FR (S686 Art 5) | MA |
|---|---|---|
| First report | Within four hours after the incident was classified as major, and within 24 hours after the bank became aware of it. If it becomes major only later, within four hours from then | Within four hours after the class and never later than 24 hours after the detection (S690 Art 36). The directive has no line for an incident that becomes major later. MA then reports at once and says why |
| Next report | Within 72 hours after the first, also without news, and when service is back | Within three days after the first |
| Last report | Within one month after the latest of these. If the day is closed, by noon of the next working day | When the incident is under control, and at the latest three weeks after the first |
| To whom | The financial supervisor of the bank | Bank Al-Maghrib |
| Closed days | The first and the next report do not wait for a working day | The directive has no exception |

4. *MA before May 2028.* The directive of Bank Al-Maghrib (S690) applies from 5 May 2028. MA follows it from the start, as a local choice. It asks the bank to set its own criteria and gives a list of what they must cover, without numbers (S690 Art 35). MA uses the lines of point 2 without the one on EU countries. It adds the effect on staff and on firms that it depends on, on the stability of the banks as a whole, on the trail of the data and on national security.
5. *MA and the cyber authority.* A body that the state has named as vital declares an incident in its systems to the DGSSI as soon as it learns of it (S691 Art 8 and 14). Banking is one of the sectors (S692). The list of the bodies is secret. MA therefore acts as if it were on it. It sends what it knows at once and completes it later (S693).
6. *Late.* The bank tells the supervisor before the time ends that it will be late, and why (S686 Art 5). At MA this is a local choice.
7. *Clients.* If a major incident touches the money interests of clients, BE and FR tell them as soon as they know of it, with what the bank has done (S613 Art 19). That holds for companies and associations too, and for a leak that is no danger to a person. MA does the same as a local choice. If the same person also has to be told under DLK-06, one message can serve both if it holds everything.
8. *Secret papers* stay out of this report as they stay out of the notice to the data authority.

## Others

1. *A firm that works for the bank* tells it at once and at the latest 24 hours after it noticed a leak, on every day and at any hour. It does not judge the danger first. The 24 hours are a proposed value for the contract, because the law at BE and FR says only “without undue delay”. The directive at MA leaves the time to the contract (S690 Art 22). The 72 hours of the bank start when the firm tells it, or earlier if the bank knew.
2. *Whose data.* Each bank decides about the data for which it is responsible and tells its own authority. BE does not do it for FR or MA.
3. *Another bank got data by mistake*, for example a message with the wrong receiver. It tells the sender on the same day, uses the data for nothing, keeps only what its own rules on messages make it keep and confirms that in writing. It does not write to the customer of the other bank.
4. *A bank whose failure touches the customers of others*, such as FR as the correspondent of MA. It tells the other banks at once, so that they can judge the danger for their customers. If FR decided itself why and how it used the data, it also follows DLK-04 to DLK-07 for them, also for people who are not its customers. If it only worked on behalf of the other bank, point 1 applies. Counsel decides a doubt, and the 72 hours do not stop for it. If a law forbids to tell the other banks, compliance decides what they can hear.
5. *An authority lost the data* that it had received lawfully. That is a matter for this authority. The bank still helps a customer who asks how to protect the account.

## The record

1. *Every leak* has a record: the first sign, the time of the noticing, the facts, the kinds of data, the number of people, the danger with its reason, whom the bank told, when and in which words, and what it did. If somebody was not told, it says why. The bank must be able to show this to the data authority (S660 Art 33). At MA it is a local choice.
2. *Not in it.* The leaked data themselves and the reason why something is secret.
3. *Who sees it.* The lead, the privacy officer, compliance and the auditor. For secret data it lies in the control file, and the open record holds only a number.
4. *How long.* Five years after the case ends, as a proposal, see **How long data stay** in [[Personal-Data]].
5. *The cause.* Within ten business days the bank finds the cause, looks for other cases with the same one and names what it changes. A mistake that comes back after that goes to the management.
6. *It ends* when the danger is judged, everybody is told or the reason for silence is recorded, the way is closed and the cause is known. The step of the listed days in [[Operating-Day]] shows what is late.

## What this note leaves open

- Questions 110 to 112 in [[Owner-Choices]] hold the choices for the owner.
- **FR and secret data.** The decree with the exceptions from the message to the person was not read. Until it is, counsel decides each time.
- **Which bank is vital at MA.** The list is secret, so no public test can show it.
- **Forms.** The web forms of the authorities and the templates for the supervisor were not compared.
- **Money for harm.** How much a person can ask for after a leak was not studied. [[Customer-Complaints]] takes the request.
