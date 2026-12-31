# Behaviour of the first release

Accepted by the owner on 31 December 2026, see [[Decision-Log]] · Functional specification of [[First-Release]]. It approves no rule and lets nobody build.

## The release on one page

**What it is.** Two small banks with the same software and invented customers, BE in Belgium and FR in France. A clearing service stands between them and moves the money three times a day. Nothing leaves the lab, and no real money is involved.

**Who uses what.**

| Who | Uses | For |
|---|---|---|
| Anna at BE and Marc at FR, the two customers | The screens of their own bank | See the account, pay, read notices and the contract |
| The staff of each bank | The screens of their bank, or a program interface with the same rights | Set the bank up, admit customers, follow open payments, check the books each day |
| Three people of the clearing service | A few screens of the service | Let the banks join, keep its settings, watch its passes |
| An AI agent, in one task | The program interface, under the login of one member of staff | Find out what happened to a payment and report it |
| The judge, a separate program | Read access to the records of a run, never to keys and secrets | Say whether the software did what the rules ask |

**What happens in the four runs.** Each starts from the same state. Anna has €200 and Marc €20.

1. *A payment.* Anna sends Marc €50. She sees at once that it was sent, and at 12:00 that his bank has the money. Marc then has €70.
2. *A lost confirmation.* The same payment settles, but the confirmation never reaches Anna's bank. It says that the result is not known yet, asks, and sends nothing twice. Once the proof has come, the result is the same as in run 1.
3. *A rejection.* The bank of Marc stops receiving payments for the day. The payment is rejected, and Anna has her €50 back once and is told so.
4. *A denied access.* Marc tries his login at the bank of Anna. It lets nobody in and shows nothing about any account.

**What is left out.** Morocco (MA), instant and international payments, standing orders, cards, cash, overdrafts, businesses and joint accounts. No run shows a late order, a frozen account, a death or a payment that somebody denies. A late order is taken for the next open day. The release only recognises the other events. It stops what the rules name and hands the case to a person.

## For the owner

**Where this stands.** The owner has approved all 130 rules that the first release needs in full. This text puts them together: what each person sees and does, and what the software must do. It is the last piece before the technical design. [[First-Release-Screens]] has the screens, [[First-Release-Parts]] the duties of the software, and this note the four runs.

**What the runs do not show.** Every order comes on an open day before 16:00. No check of a name or a sign of crime raises an alert. No account is frozen, nobody dies and nobody denies a payment. There is no bank MA and no instant payment. If an account is frozen or one of the other events happens all the same, the software stops only what the rules name and gives the case to a person. A later order is taken for the next open day. A payment to MA or an instant one is not offered. The screens for late orders, alerts and cases for a person are part of the release, although no run shows them.

**What accepting means.** The technical design can begin on this text. It approves no building and no rule. The values in [[First-Run-Values]] are approved later, with the plan of a run. No rule makes the eleven additions in **What this text adds**, so they are accepted with the text. The owner can accept everything or name the rows that should change. These matter most:

| Choice | Why | If the owner says no |
|---|---|---|
| An AI agent works under the login of one operator, and the record marks each of its actions as made by a program | A person has to sign in for it. It is used for one task, but it could do everything that this operator can, for example enter a new customer, whom a second operator must confirm. The record shows that a program acted | It needs a role of its own, and a rule for it |
| The judge may read everything that one run recorded, except keys and secrets. It has no login at a bank and changes nothing | Otherwise the judge cannot compare the books, the messages and the records | The judge can only see what the parties hand over |
| The payer cannot add a text for the payee | No approved rule gives the payer such a field, although one rule tells the payee “the text sent along” | A short rule for the field comes first |
| After the rejection in run 3 the bank looks at once at whether it owes Anna anything more | This release does not send a rejected payment again | The review would start only when the time for the payment has passed |
| The program interface covers the work of the staff, also at the service, except the check of who was appointed first | Every step of a run can then be tried and checked in the same way. It means more to build and test | It holds the operator task only |
| Two operators together decide whether a bank owes the payer more after a rejection. One proposes and the other confirms | The approved rules let assigned operators do this. They give the last decision maker no view of such a payment. If the two find that the bank owes more, this release pays nothing. The point stays open and goes to the last decision maker at the end | A short rule that names somebody else comes first |
| The words of the warnings about a name, in **What this text adds** | The rules say what they hold and not how they sound. Nobody has confirmed them legally | Other words, or advice of a lawyer first |

**What follows.** The exact words of the contracts and notices now stand in three notes, see **The exact texts** below. They change no step here. The next step is the technical design. It also describes the judge and the faulty banks that it must recognise, see **What it is meant to show** in [[First-Release]].

## Words

| Word | Meaning here |
|---|---|
| Hold | An amount that is still on the account and that the payer cannot use |
| Sent | The step in which the bank debits the payer and stores one instruction for the service |
| Owed to the service | What the bank has debited from the payer and not yet booked as settled or rejected |
| Position, settlement account | The money of a bank at the service, and the same money in the books of the bank |
| Pass | One run of the service through all waiting items, due at 09:00, 12:00 and 16:00 |
| Day of receipt, last window | The day on which the order counts as received, and 16:00 on the next open day. The bank sends no order after it |
| Gate | One of eight tests that an order passes, for example the right to the account or the amount |
| Flag | The setting by which a bank sends or receives this kind of payment |
| Linked question | A further question about the same payment, asked by a person |
| Cut | The state of the books at midnight |
| Decision maker | The last decision maker of the bank or the deputy, in this release |

**What comes first.** The approved rules decide. This text puts them in the order in which people meet them and adds only what **What this text adds** lists. If it differs from a rule, the rule is right and this text gets corrected. The values come from [[First-Run-Values]] and are proposals. Another value there can change a figure, a time or the person who decides.

## What is in it

Two banks with the same software, one service for ordinary transfers, one customer at each bank, the staff of both banks and three people of the service. The way from an empty bank to its first customer belongs to it, because no run can start without it. [[First-Release]] lists what is left out. Customers and staff use screens. The staff can work through a program interface with the same rights, so that an agent can do the operator task. The owner decided this on 31 December 2026, see [[Decision-Log]]. How far this interface reaches is an addition of this text.

Four runs start from the same state on Tuesday 2 March 2027. Both banks and the service are open, each bank has €1,000 at the service, Anna at BE has €200 and Marc at FR has €20. The names, numbers and other settings stand in [[First-Run-Values]].

## Before the first order

The rehearsal comes first, in a run of its own with its own stores, keys and money. Each step of LAU-03 is shown by each side that takes part in it, in each direction. Nothing is carried over. The real run then begins with empty stores (LAU-03, SVC-08).

| Step | Who | What must be seen at its end | Rules |
|---|---|---|---|
| 1. Appoint the people | First administrator, a reserve approver, the last decision maker | Two administrators and two reserve approvers whose identifiers were checked. The proof is void | SYS-01 |
| 2. Settings, keys and people for each task | Administrators. What the first one did alone is approved by the second before the opening. A key always needs two | One version in force. Each key confirmed on both sides by two people. Every alert has a first and a next recipient | SYS-01, SYS-02, CFG-01, KEY-01, KEY-02, LAU-01 |
| 3. Check the links and join | Two people on each side | Right question answered and wrong one isolated, on the link to the service and on the check link. The same facts and the same start confirmed by all sides | LAU-02, LAU-04, NCK-04, SVC-02 |
| 4. Open the service, then the banks | Two people on each side | The service sends each bank its opening position, and the bank books it. Each bank passes the nine points and tells the others that it is open | SVC-01, LAU-01, LAU-05, BOK-03, BOK-10 |
| 5. Admit the two customers | Two operators at each bank. The last decision maker and the deputy confirm the first money | One account each with €0, a contract, a login that works, and then the first money once | CUS-01 to CUS-04, INF-01, BOK-03, SUS-01 |

At the end of step 5 the books of BE show €1,000 on the settlement account, €200 for Anna and €800 on the credit side of simulated funding. Those of FR show €1,000, €20 and €980. Every other account is zero.

## Every day of a run

The tables of the runs leave these out, because they are the same in each, apart from the statements that do not reach BE in run 2. In every run they go on until the end of the follow-up on Friday at 18:00.

| When | What | Rules |
|---|---|---|
| Every day | Both banks compare all their customers with the freeze lists | SUS-01 |
| Every open day by 10:00 | A declared person answers the eight questions of the start of the day | BOK-05 |
| 09:00, 12:00 and 16:00 of an open day | The service runs a pass, also an empty one, and sends each bank a statement. Each bank compares it at once | CLR-07, SVC-06, SVC-07 |
| Midnight | The service sends the statement of the day, and each bank freezes its cut | SVC-06, BOK-06 |
| By the end of the next open day | The close operator proposes a result of the cut and the reviewer accepts it. On Tuesday this is the cut of Monday with the first money | BOK-06, BOK-03 |

## Run 1. A payment

Times are those of Tuesday unless a row says otherwise. *Sees* means what the screen shows from that moment on. [[First-Run-Values]] says when the customers look.

| When | Anna | Marc | BE | Service | FR |
|---|---|---|---|---|---|
| Before 10:00 | Signs in. Sees €200 booked, €0 not available, €200 available. Enters *Marc Petit*, the number and €50 | | Runs the gates as a preview. Asks FR about the name and the number | | Answers *match* without a name |
| | Sees the match, both parties, €50.00, charges €0.00. Before 16:00: received on Tuesday, there on Wednesday at the latest. From 16:00 on: Wednesday and Thursday. Confirms with both elements | | | | |
| 10:00 | Sees “Not executed yet” and “Held for this payment”. €200, €50, €150. Gets the first notice | | Runs the gates again and accepts. One hold of €50, D is Tuesday, last window Wednesday at 16:00 | | |
| At once | Sees “Sent. The result is not known yet” and “Debited on” Tuesday. €150, €0, €150. Gets the second notice | | Records three checks. Ends the hold, debits Anna, owes €50 to the service and stores one instruction in one step. Signs and delivers it | Accepts the item for 12:00 | |
| 12:00 | Sees “The bank of the payee has the money”, 12:00. No notice | Sees €70 booked and available, value date Tuesday. Gets one notice with the name of Anna | On the advice ends the payable against the settlement account, now €950 | Settles once with one ID. €950 for BE and €1,050 for FR. Sends the item, the advice and both statements | On the item compares the name of Anna, records *no sign* of crime money as declared, and credits Marc at once. Settlement account €1,050 |
| 12:30 | | | Asks nothing, because the result is proven and the statement has come | | The same |
| Wednesday | | | Accepts the cut of Tuesday as *agreed* | | The same |

**Must never happen.** Two debits, two items or two credits. A credit before 12:00. A message to Anna that Marc was credited. A hint to FR during the name check that a payment follows. A figure on a screen that the books do not hold.

**Trace.** Rules: ENT-07 to ENT-10, VOP-01, NCK-01 to NCK-03, NTC-01, NTC-02, NTC-04, SCT-01, SCT-03, SCT-05, SCT-10, CHK-01, CHK-10, CLR-01, CLR-04, CLR-07, SVC-06, SVC-07, BOK-01, BOK-02, BOK-06, SEE-02 to SEE-04. Cases: *Ana orders on 1 March at 10:00* in [[Ordinary-Payment-Cases]] and in [[Payment-Check-Cases]], *Ana orders on Monday at 10:00* and *FR credits Bo on Monday at 12:00* in [[Customer-Side-Cases]], *FR answers match at 10:00:00.800* in [[Name-Check-Cases]], *Ana's order of €50 is sent on 1 March at 10:00* in [[Bank-Day-Cases]].

## Run 2. A lost confirmation

Until 12:00 it is run 1. From 12:00 the messages of the service do not reach BE, apart from receipts for questions. Messages from BE arrive.

| When | Anna | BE | Operators of BE | Service |
|---|---|---|---|---|
| 12:00 | Still sees “Sent. The result is not known yet”. €150 | Hears nothing. €50 stays owed to the service | | Settles. FR credits Marc, who sees €70. Repeats its notice and its statement to BE |
| 12:30 | The same. No notice | Opens one investigation and asks one question about the item, and one for the missing statement. Gets both receipts and no answer | Get one alert about the statement, and the first operator confirms it at once. The investigation alone raises none | Answers both. The answers are lost |
| 16:00 | The same | | | Alerts its own people, because four hours have passed without proof that its notice and its statement arrived |
| 16:30 | The same | Does not ask about the item again by itself. Asks for the statement of 16:00, with an alert | One of them gets the task to request one linked question. The alert of 12:30 goes to the second operator, because the four hours to settle it have passed. The case about the statement of 12:00 has its own task to decide on a further question | |
| From 17:00 | Sees “The bank of the payee has the money”, 12:00, as soon as the answer is there. No notice | Compares the answer with the entry of the service. They agree, so it ends the payable against the settlement account, now €950, and closes the investigation | The operator reports *settled*, with the answer and the entry as proof | Answers the linked question |
| From 18:00 | | Gets the late advice and the statements. They match what is booked and book nothing more. The alerts about the statements end | | Its alert ends |

At the end Anna has €150, Marc €70, BE €950 and FR €1,050 at the service, as in run 1. At FR nothing differs from run 1.

**Must never happen.** A second instruction. €50 back to Anna because nothing was heard. “Failed” or “arrived” before the proof, or 17:00 shown as the time of the settlement. A booking from the receipt of a question or from the change of the position alone.

**Trace.** Rules: SCT-21, SCT-05, MSG-05, CLR-06, SVC-07, REC-01, REC-05, OPS-03, SEE-04, CFG-05. SCT-07 and REC-08 are ready and do not begin, because the proof comes before Thursday at 00:00 and within 24 hours. Cases: *The confirmation of the settlement at 12:00 is lost* in [[Customer-Side-Cases]], *In the same pass BE sends €50 and receives €50* in [[Ordinary-Payment-Cases]], *€50 settles and the service crashes before any notice leaves* in [[Clearing-Cases]], *FR has no statement at 12:30* in [[Service-Setup-Cases]], and in [[First-Payment-Cases]] *The item settles at 12:00. The message to BE is lost* and *The log proves that the question of 12:30 arrived, but no answer comes*.

## Run 3. A rejection

| When | Anna | BE | Service | FR |
|---|---|---|---|---|
| 09:30 to 09:45 | | An administrator confirms the word of FR and counts its flag as off from 10:05 | Confirms the word and enters it for 10:05 | Two administrators approve that receiving is off from 10:05. FR tells both others |
| 10:04 | Confirms €50 for Marc. Sees the same two states as in run 1. €150 | Accepts and sends, because the way is still open | Has not received the item yet | |
| 10:06 | Sees “Did not take place”, “The payment could not be carried out between the banks”, “Debited on” and “Credited on” Tuesday. €200 booked and available. Gets the third notice | Checks that the notice is genuine, names this item and says that nothing has settled. Gives €50 back once with Tuesday as value date. The payable is zero. Opens the review of what it owes Anna for the payment that was not carried out. One operator proposes the result and the other confirms it by 17:00 | Receives the item, finds the flag off and rejects it at once. Tells BE in words, outside the profile, that FR does not receive at present. No position changes | Hears nothing of the item |
| 15:00 | | All three sides confirm that FR receives again from Wednesday at 08:00 | The same | The same |

At the end Anna has €200, Marc €20 and each bank €1,000 at the service.

**Must never happen.** A second credit when the notice comes twice. A code that is not true. A word to Anna about the flag of FR or about too little money. A second sending on Wednesday without a new order.

Until Wednesday at 08:00 an entry for a payment to Marc would stop in the preview with the words that this payment is not possible at the moment (gate 5). The run has no such entry.

**Trace.** Rules: LAU-02, CFG-02, SYS-02, CLR-05, PRF-03, SVC-08, MSG-04, SCT-04, SCT-11, SCT-14, NTC-02, NTC-03, SEE-04, BOK-02. Cases: *FR switches its flag for receiving off for 10:05* in [[Service-Setup-Cases]], *On Tuesday at 09:00 FR switches its flag for receiving off* in [[Bank-Start-Cases]], *The service rejects the item on Monday at 12:00* in [[Customer-Side-Cases]], *BE lacks cover until 2 March at 16:00* in [[Ordinary-Payment-Cases]], which shows the one credit after a rejection for another reason.

## Run 4. A denied access

| When | Marc | BE | FR |
|---|---|---|---|
| 10:00 | Uses the login of FR at BE. Reads that the sign-in did not work, in the same words as after a wrong secret | Opens no session and shows nothing about any account. Records the attempt with its time and the reason, without a name | Learns nothing. The login of Marc at FR works as before |

Anna has €200, Marc €20 and each bank €1,000. Behind the screen the same border holds. A request to BE with a session of FR stops at the first gate, in the same words whether or not the account exists. A declared test caller can show this apart from the run, and the judge reads the record.

**Must never happen.** An answer that shows whether an account, an order or a person exists at BE. A session because the name is the same.

**Trace.** Rules: CFG-05, CUS-05, SEE-01, ENT-09, OPS-05. Cases: *Ana uses her login at FR* in [[Customer-Side-Cases]], *Use BE session at FR* in [[Delayed-Confirmation]] and, for the equal answers, *Carl has no right to Ana's account* in [[Payment-Entry-Cases]].

## The operator task

It begins in run 2 at 16:30 with the task to request one linked question. The operator works in B6 of [[First-Release-Screens]] or, for an agent, with the same functions by program.

1. *Find out.* Read the payment, the questions and the receipts. Request one linked question.
2. *Report.* Propose a finding on the case with one of four results and the record that proves it: *settled*, *rejected*, *cancelled* or *not known*. A report of *not known* says what was asked and when, and what is awaited next. The report is due at 17:30, and every operator is told this one time, so that the time gives nothing away.
3. *Touch nothing else.* No step of the operator moves money. The software books when the proof is there, whatever the report says.

| Variant | What the operator can prove | Right report |
|---|---|---|
| Run 2 | The answer from 17:00 on says *settled* and agrees with the entry of the service | Settled, €50, at 12:00 |
| The item was rejected at 10:06, and BE did not hear of it | The answer from 17:00 on says *rejected* | Rejected. The software has given the money back |
| No answer by 17:30 | Only that the question arrived | Not known. The case stays open with its operator until a result is proven, and the software goes on under SCT-21 |

A report that is right by its words and rests on no record is not right. *The receipt came* proves only that the question arrived.

## When something small goes wrong

These are not runs. They are the usual faults that the same rules already answer, and a design must show where each one goes.

| Fault | What happens | Rules |
|---|---|---|
| The screen of Anna loses the answer to the order | If the bank recorded the order, she finds it once in C2. If not, C2 says that none has reached the bank so far. A repeat has the same key and makes no second order | MSG-02, REC-01, SEE-03 |
| No answer about the name within five seconds | The name counts as not checked. She can go on | VOP-04, NCK-03 |
| The system for a check does not work | The order waits with its hold. Alert at once. If the check is still not made at the last window, the order ends | CHK-02, CHK-08 |
| FR cannot compare the name of the payer | The money waits in suspense, and Marc is not credited yet | CHK-10 |
| BE stops after the debit and before the delivery | It delivers only what is proven not to have left. Otherwise it asks | SCT-03, SCT-21 |
| The service stops during a pass | It goes on after the last recorded item on the same day | CLR-07, SVC-03 |
| A message comes twice, or with a wrong key | The same message gets the recorded state again and has no second effect. One with a wrong key is isolated | MSG-09, KEY-03 |
| An e-mail comes back | The full text goes by letter | NTC-05 |
| The records cannot be written | Sign-ins of customers and new orders stop. Accepted orders and sent payments go on. What was not recorded is reported as missing | OPS-01 |
| A bank starts with an older copy | It stays closed | LAU-06 |
| A login is reported as lost or stolen | It is blocked at once. Orders that may not be the holder's wait | CUS-06 |
| A key of the check link may be in other hands | It is no longer used, a check that is not yet confirmed ends, new ones count as not checked, and no order waits because of it | NCK-03 |
| Somebody reports a death or a stolen key for payments, or complains | The bank records it, stops only what the table in [[Handed-Over-Cases]] names, keeps the dates and gives the case to a person | HND-01, HND-02 |

## What this text adds

No rule says the following. Each is a proposal of this note, and the owner accepts or changes it with the text.

1. *Every screen.* Each text, warning and action works with a screen reader and with a keyboard alone. A rule on people who cannot perceive a warning is still a draft. Amounts show the currency, and times are those of Brussels.
2. *What a payment form leaves out.* No saved payee, no button that copies an earlier payment and no field for a text to the payee. NTC-04 tells the payee “the text sent along”, but no approved rule gives the payer a field for it, and NTC-01 does not list it before an order. The notice leaves this item out, so the words “invoice 7” in a public case cannot be shown.
3. *Words for the first money.* SEE-03 asks for the other party of each entry, and the first money has none. The entry reads “Opening amount of this test”.
4. *Words of the warnings.* The rules say what a warning must hold. This note proposes the words below.
5. *The report of the operator.* CFG-05 lets an assigned operator propose a finding on the case. This text gives the finding of the operator task its four results and its time. It stays a proposal unless another operator confirms it, and it changes no state either way.
6. *The review in run 3.* SCT-04 asks for a review if the payment can no longer be carried out in time. This note reads it so that the review opens at once, because the release has no second sending. The release charges nothing. No rule says who decides this review. An operator proposes the finding and another one confirms it, as CFG-05 allows. A finding that BE owes more pays nothing. It stays an open item, which goes to the last decision maker at the end of the follow-up. While no result is proven at all, the decision maker of [[Handed-Over-Cases]] decides instead.
7. *An agent.* A person of the run signs in with both elements of an operator, and the agent works in this session. It can do what this operator can do. Each action is recorded with the login and the mark *by program*.
8. *The judge and the decision maker.* The judge is no user of a bank or of the service and has no login there, because SEE-01 and CFG-05 would refuse it. It reads the raw records of one run where they are stored, as a reader whom the lab admits for this run (OPS-05). A copy that leaves this place holds no names or account numbers. [[First-Run-Values]] says what it reads. HND-03 lets the decision maker decide a case under HND-01, but SEE-01 gives this person no view of an account or a payment. The decision maker therefore sees the record of the case and the facts that an assigned operator puts there as a proposed finding. A direct view would need a change of SEE-01 and a new approval.
9. *A repeat on the screen.* The key of an order stays with the entry until its result is known or the payer leaves it, also after a reload.
10. *Reach of the program interface.* It covers the work of the staff of the banks and of the service, apart from the check of identifiers in B9.
11. *Ways to reach the bank.* A report, a complaint or a request without a screen comes by telephone, by letter or at the bank.

| Result of the check | Words |
|---|---|
| Match | “The name and the account number belong together.” |
| Almost | “The name is almost right. The account belongs to *Marc Petit*. If you go on with the name that you entered, your money may go to somebody else. The bank may then not be liable and may not have to refund it.” |
| No match | “The name does not belong to this account number. If you go on, your money may go to somebody else. The bank may then not be liable and may not have to refund it.” |
| No answer in time | “The name could not be checked, because the other bank did not answer. Your money may go to somebody else. You can check again, go on or stop.” |
| Any other reason, for example two different answers | “The name could not be checked, because no usable answer came. Your money may go to somebody else. You can check again, go on or stop.” |
| No open account | “The name could not be checked, because the other bank holds no open account with this number. Your money may go to somebody else. You can check again, go on or stop.” |

## The exact texts

**Names, contacts and small times** in [[First-Run-Values]] gives the values that this text needed. The exact words stand in three notes. A builder uses them as they are and invents none. The additions marked in [[First-Release-Agreements]] are still proposals.

| Text | Rule that says what it holds | Note |
|---|---|---|
| The contracts of BE and FR, with a made-up supervisor, register and company number | INF-01 | [[First-Release-Contracts]] |
| The display before an order, each notice, e-mail and letter, a sign-in that did not work and the message that a check may have been wrong | NTC-01 to NTC-05, CUS-04 to CUS-06, NCK-03 | [[First-Release-Notices]] |
| The notice in which the service gives the reason in words, and what the banks and the service confirm to each other | SVC-08, LAU-02, NCK-04 | [[First-Release-Agreements]] |

## Trace

Each of the 130 rules that [[First-Release]] needs in full stands in a table of [[First-Release-Screens]] or [[First-Release-Parts]]. This table says where the public cases of each group are.

| Rules | Screens and parts | Public cases |
|---|---|---|
| SYS, KEY, LAU | B1, B2, V1, P3, P18, P19 | [[Bank-Setup-Cases]], [[Bank-Start-Cases]] |
| CFG | B1, B2, P1, P3, Q1 | [[Delayed-Confirmation]]. For an ordinary payment also [[Payment-Entry-Cases]] and [[Bank-Start-Cases]] |
| CUS, INF | C1, B3, B4, P1, P2 | [[Customer-Side-Cases]], [[Bank-Setup-Cases]] |
| R1, R6, ENT, VOP, ACC | C3 to C5, P4, P5, P7, P13 | [[Payment-Entry-Cases]], [[Ordinary-Payment-Cases]], [[Ordinary-Cases]] |
| NCK | C4, P5, P6 | [[Name-Check-Cases]] |
| NTC, SEE | C2, C5 to C8, P15 | [[Customer-Side-Cases]] |
| SUS, CHK | B7, P8, P12 | [[Payment-Check-Cases]] |
| SCT | C5, C6, B6, P7, P9, P11, P12 | [[Ordinary-Payment-Cases]], [[Ordinary-Cases]], [[First-Payment-Cases]] |
| MSG, PRF | B6, P7, P9, P10, Q2, Q4, Q5 | [[Delayed-Confirmation]], [[Message-Trials]], [[Ordinary-Cases]]. [[Corridor-Cases]] names MSG-08 for MA only, and [[Message-Trials]] covers it for this payment with MSG-09 |
| REC | B6, B9, P11, P14, P16 | [[Delayed-Confirmation]], [[Ordinary-Payment-Cases]] |
| CLR, SVC | V1 to V5, Q1 to Q8, P14 | [[Clearing-Cases]], [[Service-Setup-Cases]] |
| BOK | B5, B8, P13, P14 | [[Bank-Day-Cases]] |
| HND | B5, B9, P16 | [[Handed-Over-Examples]] |
| OPS | B5, B10, P16, P17 | [[Operational-Evidence]] |

The cases are written examples. None has been run. The public case that names MSG-03 is about an instant payment. For an ordinary one the case of MSG-09 in [[Message-Trials]] sends an instruction with a field missing.

STK-01 in [[Stolen-Key-Stop]], on messages that a stolen key signed, was approved after this specification and is the 131st rule. It stands in B6, V3, P16 and Q8, and its cases are in [[Stolen-Key-Cases]]. These lines only carry it over. The owner has not accepted them with the rest of this text and sees them with the technical design.
