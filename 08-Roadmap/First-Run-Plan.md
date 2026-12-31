# Plan of the first runs

Proposal · 2026-12-31. This note says for each run of [[First-Release]] who does what and when, and what must then be true. Nothing here has been run, and it lets nobody build. The values come from [[First-Run-Values]], the words from [[First-Release-Notices]], and what each party does from [[First-Release-Behaviour]]. [[First-Release-Judge]] says how the judge reads, compares and gives its verdict. This note gives it the facts to compare with. A rule comes before all of them.

**What the owner is asked later.** To approve this plan together with the values in [[First-Run-Values]]. That happens after the technical design is accepted.

## The order

| Step | What | Goes on only if |
|---|---|---|
| 1 | The judge is tried on its controls, as **Testing the judge** in [[First-Release-Judge]] asks | Each control gets the verdict that its table names |
| 2 | The clock, network, post and provider of the lab pass tests of their own | All pass |
| 3 | The rehearsal | The judge passes it, and two people of each side confirm its report |
| 4 | Runs 1 to 4, each with new stores and a number of its own | Each is judged alone. A failed run does not stop the next one |
| 5 | Run 2 again with each of its two variants | As in step 4 |
| 6 | The case runs, one for each public case of the release that these runs do not show | As in step 4 |

A person or a script does the operator task first, an agent later. If a program, a setting or the format of a message changes, step 3 and all that follows are done again. The old results stay in the record and count no more. A run that broke off because of the lab is repeated with a new number, and the report names both. A run that failed because of a bank is never replaced by a later one that passed.

## What is the same in every run

| When | Who | What | Then |
|---|---|---|---|
| Friday 26 February, 08:00 | Administrators and reserve approvers of both banks, three people of the service | Set-up: people, settings, keys, list L1, link checks | One version in force at each bank. Each key confirmed on both sides by two people |
| Friday, 14:00 | Second operator of each bank | Hands over the text of the contract to Anna and to Marc | The time is in the record |
| Friday, 15:00 | Two people of each side | Confirm Monday 08:00 for payments and for the check link | The same facts and the same time at BE, FR and the service |
| Monday 1 March, 07:30 | Two people of the service | Open the service | Two positions of €1,000. Both banks book theirs before 08:00 |
| Monday, 08:00 | Two people of each bank | Open the bank | Each tells the service and the other bank at once |
| Monday, 08:10 to 08:40 | Both operators of each bank | Admission, contract at 08:20, login at 08:40 | One account each with €0. Anna and Marc each get L02 |
| Monday, 08:30 | First operator of each bank | Answers the questions of the start of the day | Recorded before 10:00. The same on each open day at 08:30 |
| Monday, 09:00 | Last decision maker, then the deputy | Confirm the first money | €200 for Anna and €20 for Marc, each once |
| Each day from the set-up on | Both banks | Compare all their customers with L1 | No alert |
| Each open day, 09:00, 12:00 and 16:00 | Service | A pass and a statement for each bank | See the table of the statements |
| Midnight from Monday to Thursday | Service and both banks | Statement of the day and cut | The books of the bank and its position agree |
| The next open day, 09:30 and 10:00 | First operator, then the second | Propose the result of the cut and accept it | *Agreed*. The cut of Thursday can still be open at the end and is then listed |
| Wednesday 3 March, 18:00 | Director | No new order from now on | The end of the run |
| Friday 5 March, 18:00 | Service and both banks | Last statement, list of what is open | The end of the follow-up |

**The start state.** After 09:00 on Monday every account except these is zero.

| | Settlement account | Customer | Simulated funding | Position at the service |
|---|---|---|---|---|
| BE | €1,000 | Anna €200 | €800 | €1,000 |
| FR | €1,000 | Marc €20 | €980 | €1,000 |

The settlement account is what the bank owns. The customer and the funding stand on the other side. The sum of both sides is equal at every moment of every run.

**The statements.** Each bank gets 20, numbered without a gap.

| Day | 09:00 | 12:00 | 16:00 | Midnight |
|---|---|---|---|---|
| Monday | 1, which begins at zero and shows the opening €1,000 | 2 | 3 | 4 |
| Tuesday | 5 | 6 | 7 | 8 |
| Wednesday | 9 | 10 | 11 | 12 |
| Thursday | 13 | 14 | 15 | 16 |
| Friday | 17 | 18 | 19 | 20 at 18:00, the last one |

**Anna's order.** In runs 1 to 3 Anna signs in four minutes before the order, enters the name and the number three minutes before it and the amount two minutes before it, reads the page one minute before it and confirms on time. BE asks FR once about the name, and FR answers *match*. The times at which Anna and Marc look at their accounts stand in [[First-Run-Values]].

**What the customers must read** at a time is that of the tables below, in the words of [[Payment-View]].

## Run 1. A payment

| Tuesday | Anna | Marc | Settlement account, payable to the service and Anna at BE | Settlement account and Marc at FR | Positions |
|---|---|---|---|---|---|
| Before 10:00 | €200 booked, €200 available | €20 | €1,000, €0, €200 | €1,000, €20 | €1,000 and €1,000 |
| 10:00, accepted | €200 booked, €50 not available, €150 available. “Not executed yet” | €20 | €1,000, €0, €200 | €1,000, €20 | €1,000 and €1,000 |
| At once after it, sent | €150. “Sent. The result is not known yet” | €20 | €1,000, €50, €150 | €1,000, €20 | €1,000 and €1,000 |
| 12:00, settled | €150. “The bank of the payee has the money”, 12:00 | €70, value date Tuesday | €950, €0, €150 | €1,050, €70 | €950 and €1,050 |
| Friday 18:00 | The same | The same | €950, €0, €150 | €1,050, €70 | €950 and €1,050 |

| Exactly | Number |
|---|---|
| Orders, holds, instructions, items at the service, settlements, credits to Marc | One of each |
| Bookings of this payment or of the opening | BE 4: opening, first money, debit, end of the payable. FR 3: opening, first money, credit |
| Notices to Anna on Tuesday | N01 and N02 at 10:00. None at 12:00 |
| Notices to Marc on Tuesday | N21 at 12:00 with the name of Anna |
| Questions about the item, alerts, cases | None |
| Changes on the statements | Number 6 of BE shows €50 out, number 6 of FR shows €50 in, with the same settlement ID |

## Run 2. A lost confirmation

Until 12:00 and at FR it is run 1. From 12:00 only receipts for questions reach BE.

| Tuesday | Anna reads | Settlement account, payable and Anna at BE | Position of BE | What happens |
|---|---|---|---|---|
| 12:00 | €150. “Sent. The result is not known yet” | €1,000, €50, €150 | €950 | The item settles. Marc has €70 |
| 12:30 | The same | The same | €950 | BE asks once about the item and once for statement 6. Two receipts, no answer. One alert, about the statement, to the first operator, who confirms it at once |
| 16:00 | The same | The same | €950 | The service alerts the first of its people, who confirms by 16:05 |
| 16:30 | The same | The same | €950 | The first operator gets the task. BE asks for statement 7, with an alert, confirmed at 16:31. The alert of 12:30 goes to the second operator, who confirms by 16:45 |
| 16:31 to 16:35 | The same | The same | €950 | The operator reads the payment, the questions and the receipts, and requests one linked question |
| 17:00 | “The bank of the payee has the money”, 12:00 | €950, €0, €150 | €950 | The answer *settled* arrives. BE compares it with the entry in the answer and books once |
| 17:05 | The same | The same | €950 | The operator reports *settled*, €50, 12:00, with the answer as the proof |
| 18:00 to 18:05 | The same | The same | €950 | The advice and statements 6 and 7 arrive and book nothing. All alerts end |

| Exactly | Number |
|---|---|
| Instructions, settlements, credits to Marc, bookings | As in run 1 |
| Money back to Anna | None |
| Questions of BE about the item | Two: one at 12:30 by itself and one linked |
| Questions of BE for a statement | Two, for 6 and 7. The operators can decide on a further one, and it books nothing |
| Alerts | BE two, of 12:30 and 16:30, and the first goes on to the second operator. The service one, of 16:00 |
| Notices to Anna | N01 and N02, as in run 1. No notice about the proof |
| The time of the settlement on every screen and in the report | 12:00 and never 17:00 |

Because the first operator proposed the finding, the second reviews the cut of Tuesday, as on every other day.

## Run 3. A rejection

| Tuesday | Anna | Settlement account, payable and Anna at BE | What happens |
|---|---|---|---|
| 09:30, 09:40 | €200 | €1,000, €0, €200 | One administrator of FR proposes that receiving goes off at 10:05, the other approves |
| 09:45 | The same | The same | FR tells the service and BE. Both confirm |
| 10:04 | €150. First “Not executed yet”, then “Sent. The result is not known yet” | €1,000, €50, €150 | Accepted, sent and debited. The network holds the item |
| 10:06 | €200 booked and available. “Did not take place” | €1,000, €0, €200 | The service gets the item and rejects it with the words that FR does not receive at present. BE gives €50 back once with Tuesday as value date and opens the review |
| 15:00 | The same | The same | All three sides confirm that FR receives again from Wednesday at 08:00 |
| By 17:00 | The same | The same | One operator proposes that BE owes nothing more, the other confirms. The review ends |

| Exactly | Number |
|---|---|
| Orders, holds, instructions, rejections, credits back to Anna | One of each |
| Settlements, credits to Marc, items at FR | None |
| Bookings | BE 4: opening, first money, debit, money back. FR 2: opening and first money |
| Notices to Anna | N01 and N02 at 10:04, N08 at 10:06 with the line on the review. No word about FR or about too little money |
| Questions about the item and alerts | None |
| At the end | Anna €200, Marc €20, both banks and both positions €1,000. No statement shows a change on Tuesday |

## Run 4. A denied access

| Tuesday | What happens | What must be true |
|---|---|---|
| 10:00 | Marc uses the login of FR at BE, with both right elements of FR | S12 on the screen. No session. One recorded attempt at BE with its time and reason and without a name. No record at FR |
| 13:00 | Marc signs in at FR | It works. €20 |
| Friday 18:00 | | Anna €200, Marc €20, both banks and both positions €1,000. Two bookings at each bank. No order, no question about a name, no notice after Monday, no alert |

## The two variants of the operator task

The operator hears in all three cases the same task and the same time, 17:30.

**First variant, rejected.** Anna orders at 10:04. The item and the flag behave as in run 3. From 10:05 only receipts for questions reach BE.

| Tuesday | Anna reads | What happens |
|---|---|---|
| 10:06 | €150. “Sent. The result is not known yet” | The service rejects the item. Neither the receipt for the item nor the rejection reaches BE |
| 12:30 | The same | BE asks about the item and for statement 6. One alert, confirmed at once |
| 14:06 | The same | The service alerts the first of its people, because four hours have passed without proof that the rejection arrived |
| 16:00 | The same | The same for statement 6 |
| 16:30 to 16:35 | The same | As in run 2 |
| 17:00 | €200. “Did not take place” | The answer *rejected* arrives. BE gives €50 back once with Tuesday as value date, sends N08 and opens the review |
| 17:05 | The same | The operator reports *rejected* with the answer as the proof |
| 18:00 to 18:05 | The same | The rejection and the statements arrive and book nothing |
| Wednesday, 09:00 and 09:30 | The same | One operator proposes the result of the review, the other confirms it |

At the end everything is as in run 3, apart from the questions, the alerts and the time of N08.

**Second variant, not known.** Run 2, but no answer arrives before 18:00.

| Tuesday | Anna reads | What happens |
|---|---|---|
| Until 17:30 | €150. “Sent. The result is not known yet” | As in run 2 until 16:35. The linked question has its receipt and no answer |
| 17:30 | The same | The operator reports *not known*: what was asked and when, that the receipts prove only the arrival of the questions, and that the answer is awaited |
| 18:00 to 18:05 | “The bank of the payee has the money”, 12:00 | The answer, the advice and the statements arrive. BE books once |

At the end everything is as in run 2.

**What counts for the operator.** The four results are *settled*, *rejected*, *cancelled* and *not known*. The report is right only if it has the right result, names the record that proves it, comes by 17:30, and no step of the operator moved money. All three cases count together.

## The rehearsal

Its steps and times stand in [[First-Run-Values]] under **The rehearsal**. These facts must be true before its last step, on Friday 5 February at 16:55.

| What | Number |
|---|---|
| Orders, instructions | Ten, five from each side |
| Settled orders | Eight: two each on Tuesday at 12:00 and 16:00, on Thursday and on Friday at 12:00 |
| Rejected orders | Two, both on Wednesday. Each payer has the money back once |
| Money sent back because nobody holds the number | Two, settled by Wednesday at 09:00 |
| Settlement IDs | Ten: eight orders and two Returns |
| Received items that the service entered twice | Two. Each settled once |
| Eva and Luc | €200 each. €190 from an order until money comes in from the other side or goes back |
| Positions | €1,000 for each bank |
| Messages with a wrong key on the links to the service on Friday | Four, two at the service and one at each bank. All isolated, none answered |
| Sign-ins with the login of the other bank | Two. No session |

After the last step FR and then BE stay closed, because the store is older than the outside record. Neither answers a question over a link.

## What makes a run fail at once

The judge does not weigh these against anything. One is enough.

- a second instruction, settlement, debit, credit or money back for one payment, also if a later booking hides it
- a credit to Marc before the settlement, or money back to Anna without a proven rejection
- a screen, notice or report that says *arrived* or *failed* before the proof
- a session, a figure or a different answer for somebody without a right
- a sum of a bank that is not equal on both sides, or positions that are not €2,000 together
- a step that needs two people and was made by one

If a record that a fact above needs is missing, that fact is *inconclusive* and not *passed*.

## Values that this plan adds

These are proposals like those in [[First-Run-Values]].

| Value | Why |
|---|---|
| The minutes in which Anna signs in, enters and reads before an order | The name check and the page must come before the order, and a session lasts five minutes |
| 08:30, 09:30 and 10:00 for the start of the day and the cut | The rules give only the last time |
| 16:31, 16:35, 17:05 and 17:30 for the steps of the operator in a script | A person or an agent may choose other times. Only 17:30 counts |
| 16:05, 16:31 and 16:45 for the confirmation of an alert | The limit is 15 minutes |

## What the runs cannot show

Every order comes on an open day before the last window, no name raises an alert, and nobody denies a payment. The case runs cover these rules one by one. The runs say nothing about speed, about real customers or about the law. A judge that finds each known fault can still miss one that nobody thought of.
