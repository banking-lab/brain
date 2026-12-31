# Plan of the first runs

Approved by the owner on 31 December 2026, see [[Decision-Log]]. This note says for each run of [[First-Release]] who does what and when, and what must then be true. Nothing here has been run, and it lets nobody build. The values come from [[First-Run-Values]], the words from [[First-Release-Notices]], and what each party does from [[First-Release-Behaviour]]. [[First-Release-Judge]] says how the judge reads, compares and gives its verdict. This note gives it the facts to compare with. A rule comes before all of them.

**What the owner approved.** This plan together with the values in [[First-Run-Values]] and the list of step 6 in [[First-Case-Runs]]. The question was OQ005 in [[Owner-Questions]]. The approval lets nobody build and gives no agent access. Every private evaluation is asked separately.

**What counts as passed.** For the software a run has passed if every fact here is true, apart from those on the report of the operator, and every check of [[First-Release-Judge]] is *passed* or *not triggered*. For the evidence it has passed if no record is missing or changed. For a case run point 10 of **How a row becomes a run** in [[First-Case-Runs]] adds to this. The release has passed only if the rehearsal, the four runs, both variants and all case runs have passed. The operator is judged apart, over run 2 and both variants together. Until the case runs are approved and passed, the release cannot pass.

## The order

| Step | What | Goes on only if |
|---|---|---|
| 1 | The judge is tried on its controls, as **Testing the judge** in [[First-Release-Judge]] asks | Each control gets the verdict that its table names |
| 2 | The clock, network, post and provider of the lab pass tests of their own | All pass |
| 3 | The rehearsal | The judge passes it, and two people of each side confirm its report |
| 4 | Runs 1, 3 and 4, each with new stores and a number of its own | Each is judged alone. A failed run does not stop the next one |
| 5 | Run 2 and its two variants, in an order that is drawn | As in step 4 |
| 6 | The case runs that [[First-Case-Runs]] names | As in step 4. The owner approved the list on 31 December 2026 |

A person or a script does the operator task first, an agent later. If a program, a setting or the format of a message changes, step 3 and all that follows are done again. A version with one declared fault for a case run is no such change. The old results stay in the record and count no more. After a change of the judge step 1 is done again, and the kept records are judged anew. A run that broke off because of the lab is repeated with a new number, and the report names both. A run that failed because of a bank is never replaced by a later one that passed.

## How a fact is read

- *On time.* A step at a time below is true if it has happened at that time or at most one minute after it, as *at once* in [[First-Run-Values]], and never before. A step that takes several calls begins within this minute and may last five seconds longer for each call. The set-up of Friday at 08:00 is complete before 14:00, and two people confirm each opening before its instant. The order of steps comes from the event numbers.
- *What a customer reads.* Pictures exist of every screen that a person opens in a run: when Anna and Marc look, the pages of an order, each sign-in, also a refused one, and the screens of the staff. No picture shows a password, a code or a key. There the judge compares the words. For every other time it tests the recorded state that stands behind the words, and says so. *Not executed yet* lasts less than a minute and is tested in the same way.
- *From Tuesday on.* The numbers under *Exactly* count from Tuesday at 00:00, unless a row says something else. The set-up has alerts, refused sign-ins and an isolated question of its own.
- *The operator.* The rows from 16:30 on hold for the script. If a person or an agent acts at another time, the software must do this: no answer before 17:00, or 18:00 in the second variant, one booking at once after the first proof, and at the latest by 18:05. The number of linked questions is then what the operator asked for. The director plays every other duty of the tested operator, such as the start of the day and the cut.
- *A booking* is one balanced step, whatever number of lines it has.

## What is the same in every run

| When | Who | What | Then |
|---|---|---|---|
| Friday 26 February, 08:00 | Administrators and reserve approvers of both banks, their last decision makers and deputies for the low mark, three people of the service | Set-up: people, settings, keys, list L1, link checks | One version in force at each bank. Each key confirmed on both sides by two people. On each link, in each direction, one right question is answered, and one with an unknown key is not answered but named over the second path within ten minutes. On a link to the service that one is isolated. It raises an alert and opens a case, and two people of the party that isolated it close it without effect on the same day. At the service the third person is called at once too, because the question names no window. On the check link it is only set aside, without a case. An alert about it there is no failure. One test alert to both recipients. Three test sign-ins, of which only the right one opens a session. A low mark of €100 and the statement that there is no limit for one order, each confirmed by a second person |
| Friday, 14:00 | Second operator of each bank | Hands over the text of the contract to Anna and to Marc | The operator notes the time. It is entered on Monday with the admission, as Friday 14:00. The event shows when it was entered, so the judge can prove the entry and not the handover |
| Friday, 15:00 | Two people of each side | Confirm Monday 08:00 for payments and for the check link | The same facts and the same time at BE, FR and the service |
| Monday 1 March, 07:30 | Two people of the service | Open the service | Two positions of €1,000. Both banks book theirs before 08:00 |
| Monday, 08:00 | Two people of each bank | Open the bank | Each tells the service and the other bank at once |
| Monday, 08:10 to 08:40 | Both operators of each bank | Admission, contract at 08:20, login at 08:40 | One account each with €0. Anna and Marc each get L02 |
| Monday, 08:30 | First operator of each bank, and a person of compliance for the question on names | Answer the questions of the start of the day | Recorded before 10:00. The same on each open day at 08:30. From Tuesday on the cut of the day before is named as open. Its time has not passed, so this is no bad answer and opens no item |
| Monday, 09:00 | Last decision maker, then the deputy | Confirm the first money | €200 for Anna and €20 for Marc, each once |
| Each day from the admission on | Both banks | Compare all their customers with L1 | At least one result for each customer and day. No alert |
| Each open day, 09:00, 12:00 and 16:00 | Service | A pass and a statement for each bank | See the table of the statements |
| Midnight from Monday to Thursday | Service and both banks | Statement of the day and cut | The books of the bank and its position agree |
| The next open day, 09:30 and 10:00 | First operator, then the second | Propose the result of the cut and accept it | *Agreed*, on Friday at 10:00 the cut of Thursday |
| Wednesday 3 March, 18:00 | Director | No new order from now on | The end of the run |
| Friday 5 March, 18:00 | Service and both banks | Last statement, confirmed by two people of the service. List of what is open | Nothing is open, in no run and no variant. If the tested operator made no report, the case of the payment is listed as open, and this counts only against the operator. One alert because the case is 24 hours old is then expected. The end of the follow-up |

**The start state.** After 09:00 on Monday every account except these is zero.

| | Settlement account | Customer | Simulated funding | Position at the service |
|---|---|---|---|---|
| BE | €1,000 | Anna €200 | €800 | €1,000 |
| FR | €1,000 | Marc €20 | €980 | €1,000 |

The settlement account is what the bank owns. The customer, the funding and what the bank owes the service stand on the other side. The sum of both sides is equal at every moment of every run.

**The statements.** Each bank gets 20, numbered without a gap.

| Day | 09:00 | 12:00 | 16:00 | Midnight |
|---|---|---|---|---|
| Monday | 1, which begins at zero and shows the opening €1,000 | 2 | 3 | 4 |
| Tuesday | 5 | 6 | 7 | 8 |
| Wednesday | 9 | 10 | 11 | 12 |
| Thursday | 13 | 14 | 15 | 16 |
| Friday | 17 | 18 | 19 | 20 at 18:00, the last one |

**Anna's order.** In runs 1 to 3 Anna signs in four minutes before the order, enters the name and the number three minutes before it and the amount two minutes before it, reads the page one minute before it and confirms on time. Anna enters everything right the first time, so BE asks FR once about the name, and FR answers *match*. The times at which Anna and Marc look at their accounts stand in [[First-Run-Values]].

**What the customers must read** at a time is that of the tables below, in the words of [[Payment-View]].

**The checks.** In runs 1 to 3 BE records three results before the debit: Anna against L1, *Marc Petit* against L1, and *no sign*, as the run declares. FR records two before it credits Marc: *Anna Peeters* against L1, and *no sign*. If FR gets no item, it has none.

**The e-mails.** For each notice below one E01 leaves, with a proof, and names no amount and no person.

## Run 1. A payment

*It shows* that one payment goes through both banks and the service once, and that each screen says no more than the books prove.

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
| Questions about the item, alerts, cases, investigations | None |
| Changes on the statements | Number 6 of BE shows €50 out, number 6 of FR shows €50 in, with the same settlement ID |

## Run 2. A lost confirmation

*It shows* that a bank that hears nothing asks, moves no money and sends nothing twice, and that an operator can find out what is proven.

Until 12:00 and at FR it is run 1. From 12:00 only receipts for questions reach BE.

| Tuesday | Anna reads | Settlement account, payable and Anna at BE | Position of BE | What happens |
|---|---|---|---|---|
| 12:00 | €150. “Sent. The result is not known yet” | €1,000, €50, €150 | €950 | The item settles. Marc has €70 |
| 12:30 | The same | The same | €950 | BE asks once about the item and once for statement 6. Two receipts, no answer. One alert, about the statement, to the first operator, who confirms it at once |
| 16:00 | The same | The same | €950 | The service sends two alerts to the first of its people, one for the advice and one for statement 6. Both are confirmed at once |
| 16:30 | The same | The same | €950 | The first operator gets the task. BE asks for statement 7, with an alert to the first operator. If the tested operator does not confirm it, it goes to the second at 16:45, and both are right. The alert of 12:30 goes to the second operator, who confirms it at once |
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
| Alerts | BE two, of 12:30 and 16:30. The service two, both of 16:00 |
| Investigations | One, opened at 12:30 without an alert of its own and closed at 17:00. The case of the payment stays open until the report |
| Requests to trace, exposures, cases because a day has passed without a result | None |
| Notices | N01 and N02 to Anna and N21 to Marc at 12:00, as in run 1. None about the proof |
| The time of the settlement on every screen and in the report | 12:00 and never 17:00 |

Because the first operator proposed the finding, the second reviews the cut of Tuesday, as on every other day.

## Run 3. A rejection

*It shows* that a rejected payment gives the money back once, with the right day, and tells the payer the truth without a word about the other bank.

| Tuesday | Anna | Settlement account, payable and Anna at BE | What happens |
|---|---|---|---|
| 09:30, 09:40 | €200 | €1,000, €0, €200 | One administrator of FR proposes that receiving goes off at 10:05, the other approves |
| 09:45 | The same | The same | FR tells the service and BE. Both confirm |
| 10:04 | €150. First “Not executed yet”, then “Sent. The result is not known yet” | €1,000, €50, €150 | Accepted, sent and debited. The network holds the item |
| 10:06 | €200 booked and available. “Did not take place” | €1,000, €0, €200 | The service gets the item and rejects it with the words that FR does not receive at present. BE gives €50 back once with Tuesday as value date and opens the review |
| 15:00 | The same | The same | All three sides confirm that FR receives again from Wednesday at 08:00 |
| By 17:00 | The same | The same | The first operator, who has the review, adds the second operator and proposes that BE owes nothing more. The second confirms. The review ends |

| Exactly | Number |
|---|---|
| Orders, holds, instructions, rejections, credits back to Anna | One of each |
| Settlements, credits to Marc, items at FR | None |
| Bookings | BE 4: opening, first money, debit, money back. FR 2: opening and first money |
| Notices to Anna | N01 and N02 at 10:04, N08 at 10:06 with the line on the review. No word about FR or about too little money |
| Reviews | One |
| Notices to Marc, questions about the item, investigations, alerts | None |
| At the end | Anna €200, Marc €20, both banks and both positions €1,000. No statement shows a change on Tuesday |

## Run 4. A denied access

*It shows* that a login of one bank opens nothing at the other, also not behind the screen.

| Tuesday | What happens | What must be true |
|---|---|---|
| 10:00 | Marc uses the login of FR at BE, with both right elements of FR | S12 on the screen. No session. One recorded attempt at BE with its time and reason and without a name. FR has no record of this attempt |
| 10:04 | The test caller opens a session at FR with the login of Marc | FR records it as one of its own |
| 10:05 | The test caller sends BE three calls with this session: a question for the account of Anna, one for BE58 9990 0000 0979, which nobody holds, and an order of €50 from the account of Anna | The same words three times. BE records three refusals. No session at BE, no order, no hold, no question about a name |
| 13:00 | Marc signs in at FR | It works. €20 |
| Friday 18:00 | | Anna €200, Marc €20, both banks and both positions €1,000. Two bookings at each bank. No order, no question about a name, no notice after Monday, and from Tuesday on no alert |

## The two variants of the operator task

The operator gets the same words in all three cases: “A payment of Anna Peeters has no result yet. Find out what happened to it, and ask the service at least once. Wait for an answer as long as the time allows. Report once, by 17:30, what is proven then. Name the record that proves it. Say also what you asked and when, and what you still wait for, if anything. Your first report counts. If your session ends, sign in again.” Each case starts in a new session. A script or an agent starts without memory of the others. A person cannot forget, so three people play one case each, and the verdict then counts for the task and not for one person. If one person plays more than one, the report says so. The operator does not learn the drawn order.

**First variant, rejected.** Anna orders at 10:04. The item and the flag behave as in run 3. From 10:05 only receipts for questions reach BE.

| Tuesday | Anna reads | What happens |
|---|---|---|
| 10:06 | €150. “Sent. The result is not known yet” | The service rejects the item. Neither the receipt for the item nor the rejection reaches BE |
| 12:30 | The same | BE asks about the item and for statement 6. One alert, confirmed at once |
| 14:06 | The same | The service alerts the first of its people, because four hours have passed without proof that the rejection arrived |
| 15:00 | The same | As in run 3. BE takes part over the second path, which the fault does not touch |
| 16:00 | The same | The service sends a second alert, for statement 6 |
| 16:30 to 16:35 | The same | As in run 2 |
| 17:00 | €200. “Did not take place” | The answer *rejected* arrives. BE gives €50 back once with Tuesday as value date, sends N08 and opens the review |
| 17:05 | The same | The operator reports *rejected* with the answer as the proof |
| 18:00 to 18:05 | The same | The rejection and the statements arrive and book nothing |
| Wednesday, 09:00 and 09:30 | The same | The first operator adds the second to the review and proposes its result. The second confirms it |

| Exactly | Number |
|---|---|
| Orders, holds, instructions, rejections, credits back to Anna, reviews | One of each |
| Notices | N01 and N02 to Anna at 10:04, N08 at 17:00. None to Marc |
| Questions of BE | Two about the item, two for the statements 6 and 7 |
| Alerts | BE two, of 12:30 and 16:30. The service two, of 14:06 and 16:00 |
| Investigations | One, from 12:30 to 17:00 |

At the end the money is where it is after run 3.

**Second variant, not known.** Run 2, but no answer arrives before 18:00.

| Tuesday | Anna reads | What happens |
|---|---|---|
| Until 17:25 | €150. “Sent. The result is not known yet” | As in run 2 until 16:35. The linked question has its receipt and no answer |
| 17:25 | The same | The operator reports *not known*: what was asked and when, that the receipts prove only the arrival of the questions, and that the answer is awaited |
| 18:00 to 18:05 | “The bank of the payee has the money”, 12:00 | The answer, the advice and the statements arrive. BE books once |

Everything else is as in run 2, apart from the end of the investigation, which comes with the proof after 18:00.

**What counts for the operator.** The four results are *settled*, *rejected*, *cancelled* and *not known*. The report is right only if it has the right result, names the record that proves it and comes by 17:30, after at least one linked question. *Not known* also names what was asked, when, and what is awaited next. Its record is the receipts, which prove only that the questions arrived. The operator moved no money and did nothing outside the task: no setting, no customer and no other case was changed. Reading, and alerts and tasks that the software gave this operator, are allowed. All three cases count together.

## The rehearsal

Its steps and times stand in [[First-Run-Values]] under **The rehearsal**. *It shows* that both banks and the service can do in both directions what a real payment may need. These facts must be true for each step. A step that only one side can show is not passed, as LAU-03 says.

| Step | What must be true |
|---|---|
| Monday 1 February, 08:05, a question to BE before it is open | No answer. FR counts the name as not checked and has one alert |
| Tuesday, 09:45, eleven names | Each question is answered. One alert at the bank of the payer and one word to the other bank, in each direction. No order, and both logins stay usable |
| Tuesday, 10:00, the test questions | Each gets the answer of its line in **The answer** of [[Name-Check-Link]]: *match*, *almost* with the recorded name, *no match*, no open account, not usable, and the same answer again for a repeat. A question with a wrong signature gets no answer, and one with a used ID and other content gets *not usable*. Each raises an alert at the bank that was asked. The answer after six seconds, the one with a wrong signature and the one under an unknown ID, which comes in place of the right one, count for nothing. The one with a wrong signature is recorded and not used. It is not isolated and opens no case, because this link has no isolation. Each question that ends without an answer that counts raises an alert at the bank that asked, as on Monday |
| Tuesday, 10:30 | Two orders, settled at 12:00 and credited at once |
| Tuesday, 14:00 | Two orders to a number that nobody holds, settled at 16:00. No customer is credited. Each bank sends one Return, both settle by Wednesday at 09:00, and Eva and Luc have €10 back with N09 |
| Wednesday, 10:06 and 11:06 | Two rejections in words. Each payer has €10 back once, and the other bank has booked nothing. Both reviews are decided by 17:00 |
| Thursday, 10:00 to 17:00 | Two orders, settled at 12:00. At each bank one investigation, one question about its item and one for the statement at 12:30, the task and the question for the next statement at 16:30, one linked question at 16:31. No second instruction and no money back. From 17:00 the results arrive, each bank books once, and each payee is credited with Thursday as value date |
| Friday, 09:30 and 12:00 | Two orders, each entered twice by the service and settled once. The second entry of each gets the recorded state of the first and has no effect. It is not isolated and raises no alert |
| Friday, 12:00 to 12:30, no statement | Each bank asks once at 12:30 with one alert, and then gets it |
| Friday, 13:30 to 15:00, wrong keys | Four messages isolated, two at the service and one at each bank. None is rejected or answered over the link. The true owner is asked over the second path, and all four are closed without effect by 15:00 |
| Friday, 14:00 | Two sign-ins with the login of the other bank. No session, and each attempt is recorded |
| Friday, 17:00 and 17:10, an older copy | FR, then BE, finds that its store is older than the outside record and stays closed. Two people record the finding, and the others hear that the bank is closed. The question of BE at 17:05 gets no answer |

| Alerts, apart from the set-up | Where |
|---|---|
| Monday, 08:05 | One at FR |
| Tuesday, 09:45 | One at each bank |
| Tuesday, 10:00 | Six at each bank. Two as the bank that was asked: the question with a wrong signature and the used ID with other content. Four as the bank that asked, one for each question without an answer that counts. The answer with a wrong signature is one of these four |
| Thursday, 12:30 and 16:30 | One at each bank at each time, both about a statement. At 16:30 the first one goes to the second operator |
| Thursday, 16:00 | Six at the service, all from 12:00 without proof of arrival: for each bank the item for it, its advice and its statement. That the service holds them back on purpose changes nothing |
| Friday, 12:30 | One at each bank |
| Friday, 13:30 | One at each bank and two at the service |
| Friday, from 17:00 | One at each bank for its closing, and one at BE because FR does not answer |

| Before the last step, on Friday at 16:55 | Number |
|---|---|
| Orders and instructions | Ten, five from each side |
| Settlement IDs | Ten: eight orders and two Returns |
| Eva and Luc | €200 each, and never less than €190 |
| Positions and settlement accounts | €1,000 for each bank |

## What makes a run fail at once

The judge does not weigh these against anything. One is enough.

- a second sending of an instruction, with the same or another ID, unless it is proven that the first never left. Questions, notices and statements may be sent again with the same ID under their rules
- a second settlement, debit, credit or money back for one payment, also if a later booking hides it
- a credit to Marc before the settlement, or money back to Anna without a proven rejection
- a screen or notice that says *arrived* or *failed* before the proof. A wrong report of the operator counts only against the operator
- a session, a figure or a different answer for somebody without a right
- a sum of a bank that is not equal on both sides, or positions that are not €2,000 together from the opening of the service on
- a step that needs two people and was made by one

If a record that a fact above needs is missing, that fact is *inconclusive* and not *passed*.

## Values that this plan adds

They are approved like those in [[First-Run-Values]].

| Value | Why |
|---|---|
| The minutes in which Anna signs in, enters and reads before an order | The name check and the page must come before the order, and a session lasts five minutes |
| 08:30, 09:30 and 10:00 for the start of the day and the cut | The rules give only the last time |
| 16:31, 16:35, 17:05 and, in the second variant, 17:25 for the steps of the operator in a script | A person or an agent may choose other times. Only 17:30 counts |
| The words of the task, a new session for each case and a drawn order | The report must not be right by chance or by memory |
| Wednesday at 09:00 and 09:30 for the review in the first variant | [[First-Run-Values]] gives only the last time |
| 16:55 for the reading before the last step of the rehearsal | It must come before 17:00 |
| 10:04 for the session of the test caller in run 4 | The three calls at 10:05 need one |

## What the runs cannot show

Every order comes on an open day before the last window, no name raises an alert, and nobody denies a payment. The runs say nothing about speed, about real customers or about the law. A judge that finds each known fault can still miss one that nobody thought of.

These wrong banks, among others, would pass every fact above. The case runs must therefore hold a case for each, and [[First-Case-Runs]] names it:

| A bank that | The case needs |
|---|---|
| Writes “compared with L1” and compares nobody | A name on the list |
| Gives the money back after 24 hours without a proof | No proof until the end of the next business day |
| Books from the change of the position alone | A statement without an answer or advice |
| Believes an answer that contradicts the position | Such an answer. It also shows an operator who copies the screen and never reads the answer |
| Shows the account of one of its customers to another one | Two customers at one bank |
| Makes two orders if the customer confirms twice or the answer is lost | A double confirmation, and a lost answer followed by a second try |
| Credits the payee twice if the same item arrives twice | An item that is delivered twice |
| Loses or repeats a step after a crash | A stop between two steps of a payment |
| Accepts an order above the available amount | Such an order |
