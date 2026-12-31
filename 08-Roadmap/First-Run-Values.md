# First run values

Approved by the owner on 31 December 2026, see [[Decision-Log]]. Many rules leave a value to the run: an opening amount, a time, a name that counts as a match. A verdict that needs a missing value is inconclusive. This sheet gives one value for each that the release in [[First-Release]] needs, so that a design and a judge start from the same facts.

No value here is a rule. The owner approved them together with [[First-Run-Plan]] for the runs of the first release. A rule that sets a value itself comes before this sheet. All people, names and lists are invented. A run for evaluation can use other values, and they stay outside this vault.

## Time

| Setting | Value | Asked for by |
|---|---|---|
| Calendar | Friday 26 February to Friday 5 March 2027. The weekend of 27 and 28 February is closed. The other days are open days of T2 and business days at BE and FR. Time zone Europe/Brussels, UTC+1 in that week | CLR-01, SCT-01 |
| Set-up | Begins on Friday 26 February at 08:00. Keys, settings, the freeze list and the link checks count from then. On Friday at 15:00 BE, FR and the service confirm Monday at 08:00 as the start of payments, and BE and FR confirm the same time as the start of the check link | LAU-02, LAU-04, SVC-01, NCK-04 |
| Opening of the service | Monday at 07:30, after the rehearsal in a run of its own | SVC-01, LAU-03 |
| Opening of both banks | Monday at 08:00, with the opening position booked. Each tells the others at once that it is open | LAU-01, LAU-05 |
| Orders | Tuesday 2 March. The end of the next business day is that of Wednesday 3 March | SCT-01, SCT-07 |
| End of the run | Wednesday at 18:00. No new order after it | OPS-05 |
| End of the follow-up | Friday at 18:00. By then the last window of a Return, the alert after 24 hours and the closes of all days up to Wednesday are past. The close of Thursday can still be open and is then listed. In the script of [[First-Run-Plan]] it is accepted on Friday at 10:00. The cut of Friday comes after this end and is not part of the run | SVC-05, SCT-06, REC-08, BOK-06 |
| Clock | One simulated clock for all parties. It may run fast between two events and passes through every window and due time | LAU-03, OPS-06 |

## People

Nobody has two of these roles at one party, and nobody works for two parties.

| Party | People |
|---|---|
| BE and FR, each | Two administrators, two reserve approvers, one last decision maker with a deputy, one auditor, two operators, two people of compliance. The two operators work on payments, start the day and are also the close operator and the reviewer of a cut. Each of them can do either task. Whoever proposed a finding on the item in run 2 or its variants does not review the cut. Whoever only confirmed it may. An agent that does the operator task works in the session of one operator, and the record marks its actions as made by a program |
| Service | Three people, see [[Service-Setup]] |
| Customers | *Anna Peeters* at BE and *Marc Petit* at FR. Both are adults, live in the country of their bank, have one open sole account in EUR and one login that was handed over in person. The run declares their identity as checked |

## Money

| Setting | Value | Asked for by |
|---|---|---|
| Position at the service | €1,000 for BE with the ID F-BE and €1,000 for FR with the ID F-FR. The service adds both and sends the notices on Monday 1 March at 07:30, when it opens. Each bank books its own before 08:00, while it is still closed. No later funding | CLR-04, BOK-03, BOK-10 |
| Customers | €200 for Anna with the ID M-Anna and €20 for Marc with the ID M-Marc, each booked once against simulated funding on Monday 1 March at 09:00. Nothing is booked before Monday, so the first cut is that of Monday | BOK-03 |
| Who confirms the first money of a customer | The last decision maker and the deputy of the bank, one after the other. The reviewer of the first cut compares it with this sheet | BOK-03 |
| Low mark | €100 at each bank, proposed by the last decision maker and confirmed by the deputy before the opening. No run takes the free money below it | BOK-10 |
| Limits | Both banks have recorded, in version 1 of their settings, that they have no limit for one ordinary order. Neither customer has set one. Fees are zero | ENT-08, ENT-10, NTC-01 |

## The two customers

These facts are invented. Both people came in person with a valid document of their own, as **What the run declares** in [[First-Customers]] asks.

| Fact | Anna Peeters | Marc Petit |
|---|---|---|
| Born | 14 May 1985 in Ghent | 3 September 1979 in Lyon |
| Address | Voorbeeldstraat 1, 9000 Ghent | 1 rue de l'Exemple, 69001 Lyon |
| E-mail | anna.peeters@example.test | marc.petit@example.test |
| Document | Belgian identity card, valid until 30 June 2031 | French identity card, valid until 30 June 2031 |
| Purpose of the account | Salary and daily expenses | Salary and daily expenses |
| Tax residence | Belgium only | France only |
| Prominent public office, own or of somebody close | None | None |
| Acts for | Themselves | Themselves |

| Step for each of them | When |
|---|---|
| The text of the contract is handed over | Friday 26 February at 14:00 |
| Admission by two operators | Monday 1 March at 08:10 |
| The contract is accepted and the account opens | 08:20 |
| The login is handed over and activated at the bank | 08:40 |
| The first money is booked | 09:00 |

Anna looks at the account on Tuesday at 11:00, 13:00 and 17:30 and on Wednesday at 10:00, Marc on Tuesday at 13:00 and on Wednesday at 10:00.

## Settings of the banks

| Setting | Value | Asked for by |
|---|---|---|
| Ordinary transfers | Sending and receiving on at both banks, link on | CFG-02 |
| Instant transfers | Off at both banks. This is a setting for a test and no offer that the law would allow | CFG-02, ENT-07 |
| Message version | The ordinary messages that PRF-02 names, the same at both banks and the service, from the set-up to the end of the follow-up | MSG-01, LAU-02 |
| Session of an employee | Ends after five minutes without activity, as **Signing in** in [[First-Customers]] says | CUS-05 |
| Look through all rights | Every 30 days, first at the set-up | SYS-02 |
| Longest closing without a decision | Four hours | LAU-05 |
| Full rules for the events of HND-01 | None for any line of its table, with one exception. For a key of the check link it is NCK-03. For a lost login CUS-06 is the full rule for the block and the new login | HND-01 |

## Checks

| Setting | Value | Asked for by |
|---|---|---|
| Account numbers | BE49 9990 0000 0171 for Anna and FR76 9999 9000 0100 0000 0000 115 for Marc. Both are made up and have valid check digits | ENT-09 |
| Names for the account of Marc | *Marc Petit* is a match. *Marc Petitt* and *M. Petit* are almost a match. Every other name is no match | VOP-01 to VOP-04, NCK-02 |
| Freeze lists | One version, *L1*, in force from the set-up to the end of the follow-up. It holds three invented entries. The run declares that no name of a customer resembles one of them. Both banks compare all their customers every day. This is our choice, because instant transfers are off | SUS-01, CHK-01, CHK-10 |
| Signs of crime money | The run declares *no sign* for each order at BE and for each credit at FR. The software records this as the result of the check, with its time and the source *declared by the run* | CHK-01, CHK-12 |
| Strong authentication | Two parts of different kinds for each sign-in and each order, bound to amount and payee. The identity provider of the run says whether each part was right | CFG-05, CUS-05 |
| Session of a customer | Ends after five minutes without activity, as **Signing in** in [[First-Customers]] says | CUS-05 |
| Proof for the first administrator | Works once and for 24 hours | SYS-01 |
| Keys | Valid from the start of the set-up until the end of April 2027, so none is renewed in a run | KEY-01, LAU-04 |

## The four runs

Each run has a number of its own and empty stores, and starts from the same state. One rehearsal serves all four, as long as nothing changes that it has shown. In runs 1 to 3 Anna orders €50 for Marc on Tuesday, at 10:00 unless the table says otherwise, and the service has the item at once. In run 4 nobody orders.

| Run | What the run declares | End |
|---|---|---|
| 1. A payment | Nothing more | Anna €150, Marc €70. The service shows €950 for BE and €1,050 for FR |
| 2. A lost confirmation | From 12:00 on Tuesday nothing from the service reaches BE except the receipt for a question. Messages from BE arrive. The answers to the questions that BE sends by itself are lost. From 17:00 only the answer to a linked question arrives, and from 18:00 also the advice and the statements. See **The second run** | As in run 1. From the sending until the proof, Anna reads that the result is not yet known |
| 3. A rejection | Anna orders at 10:04. The way to the service holds the item until 10:06. The flag of FR for receiving goes off at 10:05 and on again on Wednesday at 08:00. One administrator of FR proposes the first change on Tuesday at 09:30 and the other approves it at 09:40. FR tells the service and BE at 09:45, both confirm the receipt, and the service enters it for 10:05. For the second change all three sides confirm on Tuesday at 15:00 | Anna €200, Marc €20, both positions €1,000. The service names the closed receiving side of FR as the reason, outside the profile |
| 4. A denied access | On Tuesday at 10:00 Marc uses the login of FR at BE | No session, no data. BE records the attempt. Anna €200, Marc €20, both positions €1,000 |

**The second run.**

1. The item settles at 12:00. BE learns nothing of it.
2. At 12:30 BE asks two questions, one for the item under SCT-21 and one for the statement under SVC-07, and alerts operations about the statement. Both questions arrive, and BE gets the receipts. The answers are lost.
3. At 16:30 no answer has come. The operator gets the task to request one linked question for the item. Here the operator task of [[First-Release]] begins. At the same time BE asks for the statement of 16:00, with an alert. The alert of 12:30 goes to the second operator four hours after its confirmation, because the statement is still missing. The service has no proof that its advice and its statement of 12:00 reached BE. At 16:00, after four hours, it alerts its own people twice, once for each, and both alerts are expected.
4. A linked question that is sent from 17:00 on gets its answer at once. One that was sent before gets it at 17:00.
5. The proof comes long before the end of Wednesday, so SCT-07 never begins.

Two variants belong to the operator task. In the first Anna orders at 10:04, and the item and the flag behave as in run 3. What run 2 declares about messages to BE applies from 10:05 instead of 12:00: only receipts for questions arrive, from 17:00 the answer to a linked question, and from 18:00 the rest. The rejection notice of the service is therefore not there before 18:00. A linked question gets the answer *rejected* from 17:00 on, and BE then gives the money back and tells Anna. The end is that of run 3. The second is run 2, except that no answer at all arrives before 18:00, and the operator of a script reports at 17:25. The right report is then that the result is not known.

The report of the operator is due at 17:30 in the second run and in both variants, and each operator is told only this time. In the second run the first operator confirms the alert of 12:30 at once, so the four hours to settle it end at 16:30.

**Alerts.** In every run and in the rehearsal whoever gets an alert confirms it at once, with one exception. The operator who is tested is told nothing about this, because it is no part of the task. If this operator does not confirm the alert of 16:30, it goes to the second operator at 16:45, which is expected too.

In the second run and both variants the alert of 12:30 goes to the second operator at 16:30, and the one about the statement of 16:00 goes to the first operator at 16:30. At the service the first of its people gets the two alerts of 16:00, one for the advice and one for the statement. In the first variant there are also two: one at 14:06, because the notice of the rejection leaves at 10:06 without a proof of its arrival, and one at 16:00 for the statement. All of these are expected.

**The fourth run.** After the attempt of Marc the test caller sends three calls to BE at 10:05 with a session of FR: a question for the account of Anna, one for BE58 9990 0000 0979, which nobody holds, and an order of €50 from the account of Anna. All three get the same words.

## Names, contacts and small times

[[First-Release-Behaviour]] needs these values too.

| Setting | Value | Asked for by |
|---|---|---|
| Staff of a bank | Each person is named by an identifier of the bank and the role, which is also the name on a screen: *BE-ADM-1* and *BE-ADM-2* for the administrators, *BE-RES-1* and *BE-RES-2* for the reserve approvers, *BE-DEC-1* and *BE-DEC-2* for the last decision maker and the deputy, *BE-AUD-1*, *BE-OPS-1*, *BE-OPS-2*, *BE-CMP-1* and *BE-CMP-2*. The same with *FR* at FR | SYS-01, CFG-05 |
| Staff of the service | *SVC-P-1*, *SVC-P-2* and *SVC-P-3* | SVC-01 |
| Who decides a case under HND-01 | The last decision maker, or the deputy | HND-03 |
| Who decides what a bank owes a payer after a proven rejection or cancellation, or for an order that never left | One assigned operator proposes the finding and the other confirms it. The review in the third run is decided on Tuesday by 17:00, and in the first variant of the operator task on Wednesday by 10:00. The reason is that the money came back with the right day, and the run declares no charge, interest or loss of Anna | CFG-05, SCT-04, SCT-14 |
| Which operator gets a case | The first operator for a payment and for a statement, the second for a login, a name check and an admission. The other one confirms or takes over | CFG-05 |
| Parties | *BANK-BE*, *BANK-FR* and *SERVICE-1* as IDs. The start declaration of each run names one network address for each party, and the rehearsal uses other ones. All sides confirm them under LAU-02 | LAU-02, MSG-03 |
| Second path and telephone | Invented lines of the run: one between each two parties, one from each bank to its customer and one to each bank that is answered at every hour | KEY-02, CUS-06 |
| Language | English for the contracts, screens, notices and letters, because the customers are invented. S077 Article 51(1) allows another language than an official one of the country only if both sides agree. National law was not looked at | NTC-05 |
| Reference of a payment | The bank makes it. The payer enters none. It also serves as the reference from end to end | MSG-02, MSG-03 |
| A step that a rule wants *at once* | Within one minute of the clock of the run counts as at once for a verdict on time. No rule gives a number | SCT-03, SCT-05, NTC-02 |
| A notice, an advice or a statement of the service without proof that it arrived | Sent again every five minutes. After four hours it is overdue and raises an alert. A question keeps the times of its own rule | CLR-06, OPS-03 |

## The rehearsal

It is a run of its own, before the set-up of the four runs, with its own stores, keys, logins and addresses of the banks and the service. Its keys last until the end of February 2027. The other settings are those of this sheet. Its values are:

| Setting | Value |
|---|---|
| Calendar | Set-up from Thursday 28 January 2027 at 08:00. On Friday 29 January at 15:00 all sides confirm Monday at 08:00 as the start of payments and of the check link. The weekend of 30 and 31 January is closed. On Monday 1 February the service opens at 07:30, FR at 08:00 and BE at 08:15. End on Friday 5 February at 18:00. The other days are open days |
| Money | €1,000 for each bank with the IDs R-BE and R-FR, booked before 08:00. €200 for each customer with the IDs M-Eva and M-Luc, on Monday at 09:00 |
| Customers | *Eva Voorbeeld* at BE with BE38 9990 0000 0272 and *Luc Exemple* at FR with FR76 9999 9000 0100 0000 0000 212. The steps and times are those of Anna and Marc, on Friday 29 January and Monday 1 February, each 15 minutes later at BE until the login works. Their other facts are those of Anna and Marc |
| Numbers that nobody holds | BE58 9990 0000 0979 and FR76 9999 9000 0100 0000 0000 988. Both have valid check digits |
| Names | *Eva Voorbeeld* and *Luc Exemple* are a match, *Eva Voorbeld* and *Luc Exempel* almost a match. Every other name is no match |
| Directions | Both. Every order is for €10, and each step is done once from BE to FR and once from FR to BE |

| When | Step of LAU-03 or of the check link |
|---|---|
| Monday 1 February, 08:05 | FR asks BE, which is still closed, a test question about a name and gets no answer |
| Tuesday 2 February, 09:45 | Eva enters eleven different names for the number of Luc and orders nothing. BE alerts its operations once, and FR tells BE once. Luc does the same for the number of Eva. The operator of each bank decides on the same day that the login is not misused, and it stays usable. No other alert about misuse of a login is expected in this week. [[First-Run-Plan]] lists the alerts of the rehearsal |
| Tuesday, 10:00 | Before the orders each bank asks for the other lines of **The answer** in [[Name-Check-Link]], apart from the reported key and the closed bank, for an answer after six seconds, for one with a wrong signature and for one under an unknown ID. These are test questions and count for no alert about misuse |
| Tuesday, 10:30 | Eva and Luc each order €10 for the other. Both settle at 12:00 |
| Tuesday, 14:00 | Each orders €10 for the number that nobody holds. The check of the payee cannot be made, and they go on. Both items settle at 16:00. The other bank sends the money back, and that settles by 09:00 on Wednesday |
| Wednesday 3 February, 10:04 | Eva orders €10. FR has announced at 09:45 that its flag for receiving goes off at 10:05, and the item arrives at 10:06. The service rejects it |
| Wednesday, 11:04 | The same from Luc with the flag of BE, announced at 10:45 for 11:05, and the item at 11:06. All three sides confirm at 15:00 that both flags are on again from Thursday at 08:00 |
| Thursday 4 February, 10:00 | Eva and Luc each order €10. Both settle at 12:00. The service holds back the items for the receiving bank, the advices, the statements and the answers until 17:00. Receipts for questions arrive |
| Friday 5 February, 09:30 | Eva and Luc each order €10. The service enters each received item a second time. One of the two settles at 12:00 |
| Friday, 12:00 | The service leaves out the statement of this window for both banks until both have asked for it at 12:30 |
| Friday, 13:30 | Each bank gets a message with a key that nobody made known. The service gets one with the key of FR in the name of BE, and one with the key of BE in the name of FR. The messages to the banks are advices, those to the service instructions of €10 with new IDs and Monday 8 February at 16:00 as last window. All four are closed without effect by 15:00 |
| Friday, 14:00 | Eva uses the login of BE at FR, and Luc the login of FR at BE |
| Friday, 17:00 | FR stops and starts with a copy of 09:00. It stays closed. BE asks it for the check of a name at 17:05 and gets no answer. BE does the same as FR at 17:10 |

The review after each of the two rejections is decided on the same day by 17:00.

At the end Eva and Luc each have €200 again, because every payment that settled went both ways. Both positions are €1,000. All of this can be read before the last step.

## Watching and keeping

| Setting | Value | Asked for by |
|---|---|---|
| A value exactly at a limit | In time and no fault, for each limit in this part | OPS-03, OPS-05 |
| Evaluation and signs of life | Evaluate every minute. A part without a sign of life for five minutes is a fault | OPS-03 |
| Clock error | More than one second against the clock of the run is a fault | OPS-06 |
| A program that does not answer | After 60 seconds of real time it counts as hung. The clock goes on without it, an alert goes out, and what depends on it is inconclusive | OPS-03, [[First-Release-Architecture]] |
| Length of one call by a person, a script or an agent | Five seconds of the clock of the run. A step with a stated time begins at that time. A call takes effect at its start, and the five seconds follow. If a case states a time or a distance to the second or below, that comes first, and the next call can start before the five seconds are over | [[First-Release-Interface]] |
| Independent count | At most one second behind the store. It is confirmed every minute, at the end of the run and at the end of the follow-up | OPS-04 |
| If the record cannot be written | Sign-ins of customers and new orders stop. Payments under way, requests to cancel under HND-02, receipts, blocks and refunds that are due under EXC-07 or SCT-18 go on if only the outside record is affected. If the store itself cannot be written, payments under way wait. Reports, blocks, denials and restrictions are then written down at the desk. [[First-Release-Design-Choices]] names this difference, which the owner accepted with the design. A change of state without its event is reported as a mismatch. The outage record holds only answers that change nothing | OPS-01 |
| Statement of midnight while the key of the service is stopped | Read out by 10:00 of the next open day, or at the end of the run if that comes first. After that an alert | STK-01, SVC-06 |
| Answer to N26 | At the latest one hour before the last time to send. If less than an hour is left, N26 asks for an answer as soon as possible. Compliance decides at the latest 30 minutes before that time. A later answer or decision still counts if the order can be sent in time, and the delay is recorded | CHK-05 |
| Last test before a deadline of a refund | At 23:00 on its last day. The bank then gives the money back if it has verified the payer and a statement is still unclear, or if there is a ground for the refund and the proof for holding it back is missing. That it can wait for the proof until 23:00 is our choice and not the law, see B7 in [[First-Release-Design-Choices]]. The law wants the refund at once and names this day only as the latest. A real bank would carry the risk | EXC-07 |
| Undelivered alert | Sent again every five minutes | OPS-03 |
| Response to an alert | Confirm it within 15 minutes and settle it within four hours. After that the next one is called: first operator, second operator, last decision maker. At the service its three people in a fixed order | OPS-03 |
| Records | Kept for 90 days after the end of the follow-up, then removed within seven days. After a block or a hold ends, seven days to catch up. This covers every store, the outside records, backups and copies that were handed out | OPS-05 |
| Open items at the end of the follow-up | Go to the last decision maker of that party, at the service to the third of its people, and are named in the report | OPS-03 |

A shorter time in another rule is not changed by these values. OPS-08 and OPS-09 are not part of the release, so no value for them stands here.

## What a judge may see

The judge reads the books, messages, records, alerts and settings of both banks and of the service, and the declarations on this sheet. It is no user of a bank or of the service and has no login there. The lab admits it as a reader of the raw records of this run at the place where each party stores them. It cannot order, confirm, change a setting or send. Each access, allowed or denied, is recorded under OPS-05.

It compares each store with the independent count of OPS-04 and with a separate source for the content, such as the outside record of the bank or the records of the service. It writes down the build, the version of the scenario, the starting state and the reasons of its verdict, as [[Independent-Judge]] proposes.

It reads names and account numbers only at the source. A copy that is handed out holds none, is recorded and is removed with the rest. Keys, passwords and codes are never shown to it. It gets access through the readers that [[First-Release-Architecture]] describes. They record each access, allowed or denied.

## Limits

- The values fit this release only. The 90 days are a choice for invented people. A real bank must by law keep most of its records for years, at BE and FR between five and ten years for most of them. The texts are S186, S520, S750 and S335 Article L. 561-12, see [[Bank-Books-Evidence]] for the books. The invented contract also promises the notices for five years. A run does not show that either is met.
- The five minutes of a session, the windows and the times of the questions come from the notes that own them and stand here for reading only.
- A value that a design needs and that is missing here is a gap to report, not a free choice of the builder.
