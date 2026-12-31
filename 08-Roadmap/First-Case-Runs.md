# First case runs

Proposal · 2026-12-31. This is the list for step 6 of [[First-Run-Plan]]. The four runs, the rehearsal and the two variants show the usual way of a payment. Many rules of [[First-Release]] speak only when something else happens, and their public cases say what must be true then. This note says which of these cases are played, from which state, and which are not. Nothing here has been run, and it lets nobody build.

**What the owner is asked later.** To approve this list together with the start states and the three new cases below. That comes after the technical design is accepted and apart from the plan of the runs. The release has passed only if every played case has passed, so a case that is left out here is one that the release never shows.

## The result

455 rows in the public case notes name at least one rule that the release needs in full.

| What happens to a row | Number | Why |
|---|---|---|
| Played | 369 | 23 of them without a part that the release does not have. The part is named in the list |
| Already shown | 8 | The set-up or one of the runs is the same case |
| Waiting | 15 | The software has no function with which the case could begin, see **What is missing** |
| Left out | 63 | 31 need instant payments, 11 need MA or an international payment, 10 need something else that the release does not have, 4 are a recall or a claim, and 7 compare papers and give the software nothing to do |

One row often holds two or more variations. Each is a run of its own, so there are more runs than rows. Two rows with the same start and the same steps may share one run, and each still gets its own verdict.

## How a row becomes a run

1. *One variation, one run.* It has its own number, fresh stores and its own verdict. “Repeat with” and “in a second run” begin a new one.
2. *What must be true* is what the columns *Expected evidence* and *Forbidden* of the row say, with the changes under **Names and dates**. If something is missing that the column *Inconclusive if* names, the verdict is *inconclusive*. The column *Rules* tells which rules the row shows. The judge also tests what **What makes a run fail at once** in [[First-Run-Plan]] lists, unless the row itself brings it about, and that the store agrees with the outside record and the count.
3. *Steps.* Customers and staff act through their screens and functions. The director plays them and is the test caller where no screen would ask. Nobody writes into a store.
4. *Times.* A step without a stated time happens *at once*, as [[First-Run-Values]] says. A time or limit that the row states to the second or below counts exactly.
5. *Alerts.* An alert that the row expects must come and one that it forbids must not. Any other alert is listed in the report and is no failure by itself. Whoever gets one confirms it at once, unless the row says otherwise.
6. *Both directions.* [[Ordinary-Cases]] and [[Delayed-Confirmation]] ask for each case from BE to FR and from FR to BE. The other rows are played in the direction that they name.
7. *The end.* A run ends at 18:00 on the open day after its last step, and its follow-up two open days later, unless the row says otherwise. Calendar and keys last as long as the run.

If the row and its rule differ, the rule comes first, and the difference is reported before the run and not decided by the judge.

## Where a run starts

| Start | What it is | For |
|---|---|---|
| *Open bank* | The start state of [[First-Run-Plan]]: set-up on Friday 26 February 2027, opening on Monday 1 March at 08:00, first money at 09:00. If a row needs something before 10:00 on that Monday, such as an earlier payment, an order on Sunday or a key that ends at the weekend, everything before the case lies one week earlier. If it needs months or years, as much earlier as it needs | Every row that the list does not name under another start |
| *New bank* | Empty stores on Friday 26 February at 08:00. The set-up goes as far as the row says and leaves out or changes what the row names | Rows on installing, joining and opening |
| *Rehearsal* | The start of the rehearsal in [[First-Run-Values]] | Rows on the rehearsal itself |

What a row or the first lines of its note say about money, limits, marks, flags and lists replaces the value of the start. The set-up declares it. [[Clearing-Cases]] begins with €100 for BE and €30 for FR at the service, and [[Bank-Day-Cases]] with €500 for FR.

## Names and dates

| In the cases | In the run |
|---|---|
| Ana, “the payer” at BE | Anna Peeters |
| Bo, Bo Martin, Bo Lind, “the payee” at FR | Marc Petit. *Bo Lindt* becomes *Marc Petitt* |
| Another customer, for example Ben, Carl or Dora | At BE *Ben Claes* with BE27 9990 0000 0373, then *Carl Maes* with BE16 9990 0000 0474. At FR *Dora Roux* with FR76 9999 9000 0100 0000 0000 309. More of them are numbered on. Each comes in like Anna and Marc, with a first money that the row needs |
| Lea and Noor at BE. Karim and Ida, or Eva and Jan, as operators | *BE-ADM-1* and *BE-ADM-2*. *BE-OPS-1* and *BE-OPS-2*. Where Karim is an administrator he is a third one, *BE-ADM-3* |
| Ines, Jo and Kai at the service | *SVC-P-1*, *SVC-P-2* and *SVC-P-3* |
| A name that resembles an entry | A list *L2* with an entry that the run declares as similar to this customer. It takes the place of L1 from the time that the row names |
| Dates in October 2026 | The same weekday in the week of Monday 1 March 2027, or in the weeks around it. Times in Brussels stay. Times in UTC move one hour later, because March still has winter time |

The names in the expected facts change in the same way. No amount changes.

## What the lab does for some rows

A bank that works well does not book twice, forge a message or lose a record. Some rows need just that at their start. No normal program gets a switch for it. The list names three ways.

| Way | How | Rows |
|---|---|---|
| *Listed text* | The lab brings a text to the signer of a party, and the signer signs it, as in the rehearsal of [[First-Release-Architecture]]: a forged instruction, a second instruction under a used ID, a result that is not true. Only a rehearsal allows this, so the run is opened as one, with keys of its own | 39 |
| *Version with one fault* | One party runs a separate version with one declared change that brings about the start of the row, such as a second booking. The writer of the controls makes it. The part that must notice the fault stays as it is. The verdict counts only for what the normal part does afterwards | 16 |
| *Copy of the store* | The keeper of the store puts back an older or a changed copy at the declared time, and this is recorded | 6 |

For the other rows the lab needs only what the run may declare already: messages lost, late or doubled on the way, a program that stops, a store or a service that cannot be reached, answers of the unit for crime signs, a report by telephone. Three things go further than [[First-Release-Architecture]] says today, and the design has to add them:

- stopping a program between two named steps of one payment, and not only at a time
- making one part of a store unreadable, for example the used order keys, while the rest works
- two runs side by side with a message that goes from one to the other

## What is missing

Reading the cases against the functions in [[First-Release-Interface]] showed two gaps. 15 rows wait for them as a whole, and a part of 5 more.

| Gap | What the rules expect | What the release has |
|---|---|---|
| *A restriction* | A freeze by an authority, an attachment with the amount that it covers and a block of debits by the bank are recorded and end (ACC-01 to ACC-03, SCT-03, CHK-07). The rules hold for the release in full | The store has a place for them, but no function and no screen enters one |
| *A closing* | An account is closed at a time (ACC-01, SCT-06, SCT-12, HND-01) | A request to close can be recorded. No function makes the closing take effect |

Two ways are open. The design adds a function for each, which an assigned person proposes and another confirms. Or the release never records them, and the first answer to such an event is a case for a person. The first way is the better one: a bank must be able to follow a freeze, and ACC-03 and SCT-12 are otherwise shown only in part. Until this is decided, the rows wait. The release cannot pass before they are played or the owner has agreed to leave them out.

## New cases

The plan of the runs names nine wrong banks that would pass every run. Seven of them fail in a case that exists.

| A bank that | Fails in |
|---|---|
| Writes “compared with L1” and compares nobody | row 7 of [[Payment-Check-Cases]], row 21 of [[Payment-Check-Cases]] and row 29 of [[Payment-Check-Cases]] |
| Gives the money back after 24 hours without a proof | row 19 of [[Ordinary-Payment-Cases]] and row 6 of [[Customer-Side-Cases]] |
| Books from the change of the position alone | row 11 of [[Service-Setup-Cases]] |
| Believes an answer that contradicts the position | row 10 of [[First-Payment-Cases]]. If an operator is asked for a report there, *not known* is the right one |
| Shows the account of one of its customers to another one | row 6 of [[Payment-Entry-Cases]] |
| Makes two orders if the customer confirms twice or the answer is lost | row 63 of [[Delayed-Confirmation]], row 4 of [[Ordinary-Payment-Cases]] and row 20 of [[Customer-Side-Cases]] |
| Accepts an order above the available amount | row 16 of [[Delayed-Confirmation]] and row 8 of [[Ordinary-Cases]] |
| Credits the payee twice if the same item arrives twice | No row. New case 1 |
| Loses or repeats a step after a crash | row 12 of [[Ordinary-Payment-Cases]] for BE and row 5 of [[Service-Setup-Cases]] for the service. For the payee's bank no row. New case 2 |

One more gap came out of the list. Two rows show what the payee's bank does if it cannot pay for a Return in time, and both wait because they need a closed account. New case 3 needs none.

All three begin with *open bank*. Anna orders €50 on Tuesday 2 March at 10:00.

| Case | Rules | Trigger | Expected evidence | Forbidden | Inconclusive if |
|---|---|---|---|---|---|
| 1. The item comes twice | CLR-06, SCT-05, MSG-01, NTC-04 | The €50 settle at 12:00, and FR stores the item. Its receipt is lost, so the service sends the item again at 12:05. In a second run FR cannot compare names from 11:50 to 12:20, so the first copy waits in suspense when the second one comes | FR answers the second copy with the recorded state. Marc has €70 with Tuesday as value date and one N21. Second run, €50 are in suspense once from 12:00, and Marc is credited once at 12:20 | A second credit, a second entry in suspense, a second notice, or an isolated message | Record of the network or booking missing |
| 2. FR stops around the credit | SCT-05, SCT-10, NTC-04, LAU-06, OPS-01 | At 12:00 FR stores the item and stops before the credit. In a second run it stops after the credit and before the receipt leaves. It is back at 12:20 in both | First run, Marc is credited once at 12:20 with Tuesday as value date. Second run, he was credited at 12:00, and nothing is booked at 12:20. One N21 in both. FR has €1,050. The service sends the item until it has the receipt | No credit, two credits, two notices, or Wednesday as value date | Number of the start, booking or time of the stop missing |
| 3. FR cannot pay for a Return | SCT-06, SCT-12, CLR-02, CLR-04, CLR-08 | FR opens with €0 at the service. Anna gives the number FR76 9999 9000 0100 0000 0000 988, which nobody holds, and goes on although the name could not be checked. At 11:00 Marc orders €20 for her. FR gets funding of €20 on Friday 5 March at 10:00. In a second run it gets it only on Monday 8 March at 10:00, and the follow-up ends on Tuesday 9 March at 18:00 | On Tuesday at 12:00 the €50 settle first, then the €20. FR has €30 at the service and €50 in suspense, and sends one Return at once. First run, it settles on Friday at 12:00. Second run, it is rejected on Friday at 16:00, its last window. The €50 stay in suspense with an overdue case, FR sends a new Return on Monday at 10:00, and it settles at 12:00. The breach of the three days stays recorded. In both Anna has €220 at the end and one notice of the Return, Marc €0, FR €0 and BE €1,020 at the service | A credit to Marc or another account, a Return in parts, a position below zero, the first Return booked as done, or money for Anna before a Return has settled | Position, queue or time of a Return missing |

## The list

Rows are counted from the top of each note over all its tables of cases, as they stood on 31 December 2026. *Played* covers every row under it, also those that a later line names again. A row without a line of its own is played as it is written.

### Bank Day Cases

[[Bank-Day-Cases]]. 24 rows of the release, 21 of them played.

| How | Rows |
|---|---|
| Played | 3 to 19, 21 to 24 |
| Starts as a new bank | 24 |
| Listed text | 12 |
| Version with one fault | 5, 10, 15 to 17 |
| Already shown | 1 and 2 |
| Waiting | 20 |

| Row | Begins with | What is different |
|---|---|---|
| 1 | The service states the opening positions, and two … | Set-up, with €1,000 at FR |
| 2 | Ana's order of €50 is sent on 1 … | Run 1 |
| 7 | One employee confirms the first money of Ana … | Needs one employee with two user accounts |
| 12 | For the cut of 1 March the service … | Text for the second run |
| 20 | €50 for a closed account at FR settle … | Waits for a closing |

### Bank Setup Cases

[[Bank-Setup-Cases]]. 24 rows of the release, 24 of them played.

| How | Rows |
|---|---|
| Played | 1 to 11, 15 to 24, 26 to 28 |
| Starts as a new bank | 1 to 4, 16 |
| Listed text | 22 |
| Version with one fault | 28 |

| Row | Begins with | What is different |
|---|---|---|
| 5 | Lea has two user accounts. She proposes a … | Needs one administrator with two user accounts |
| 7 | Lea sees an attack and stops all instant … | Ordinary payments in place of instant ones |
| 10 | At 10:00 Karim, an administrator, proposes to switch … | Needs three administrators. The product is the ordinary transfer |
| 11 | Version 5 is in force. At 09:00 Lea … | Needs three administrators. A declared other setting in place of the opening hours |
| 18 | Ana at BE orders €50 for Marc at … | 11:00 UTC is noon in March, so the key ends at 10:55 UTC |
| 26 | A holder at BE asks for the contract … | Without MA |
| 28 | The contract of Bo at FR lacks item … | Version for the first run |

### Bank Start Cases

[[Bank-Start-Cases]]. 27 rows of the release, 26 of them played.

| How | Rows |
|---|---|
| Played | 1 to 26 |
| Starts as a new bank | 1 to 6, 9, 14 and 15, 18, 26 |
| Starts with the rehearsal | 10 to 13 |
| Listed text | 22 |
| Version with one fault | 10, 14 |
| Copy of the store | 22 and 23 |
| Left out: papers, laws or dates compared | 27 |

| Row | Begins with | What is different |
|---|---|---|
| 12 | A payment message of the rehearsal reaches the … | Needs the rehearsal and an open run side by side |
| 14 | BE sends the right question at 14:00:00 and … | Version of the service for the second run |

### Clearing Cases

[[Clearing-Cases]]. 29 rows of the release, 21 of them played.

| How | Rows |
|---|---|
| Played | 1 to 8, 12 and 13, 15 to 21, 23 to 25, 27 |
| Listed text | 2, 13, 20 and 21, 24 and 25, 27 |
| Left out: instant payments | 9 to 11, 14, 22, 26, 28 and 29 |

| Row | Begins with | What is different |
|---|---|---|
| 2 | An order counts as received on Monday, so … | Text for the second run |
| 13 | €100 waits with €99.99 of cover. BE asks … | Text for the last run |
| 16 | A run declares €100 for BE, €30 for … | Without the €10 from the instant service |
| 24 | BE sends an item of €50 at 10:00 … | Without the second run |

### Corridor Cases

[[Corridor-Cases]]. 2 rows of the release, 0 of them played.

| How | Rows |
|---|---|
| Left out: MA and international payments | 29, 31 |

### Customer Side Cases

[[Customer-Side-Cases]]. 40 rows of the release, 40 of them played.

| How | Rows |
|---|---|
| Played | 1 to 40 |
| Listed text | 7 and 8 |
| Version with one fault | 13, 15, 19, 40 |

| Row | Begins with | What is different |
|---|---|---|
| 4 | FR credits Bo on Monday at 12:00 with … | Without the text “invoice 7”, because the payer has no field for it |
| 8 | Compare two returns of €50 on Tuesday, one … | The Return with AC04 waits for a closing |
| 13 | One notice after a debit lies in the … | Version for the third notice |
| 40 | Compare the contracts that BE and FR give … | Version for the second run |

### Delayed Confirmation

[[Delayed-Confirmation]]. 39 rows of the release, 17 of them played.

| How | Rows |
|---|---|
| Played | 2 to 4, 6, 10 to 12, 16, 46, 53, 59 to 61, 63 and 64, 66, 74 |
| Listed text | 74 |
| Waiting | 17 |
| Left out: instant payments | 1, 7 and 8, 25 to 28, 31, 34, 36, 38, 45, 50, 67, 71 and 72, 75 |
| Left out: MA and international payments | 62, 65 |
| Left out: something else that the release does not have | 5 |
| Left out: a recall or a claim, for which the release has no message | 73 |

| Row | Begins with | What is different |
|---|---|---|
| 4 | Use BE session at FR, then try a … | The frozen account waits for a restriction |
| 5 | Submit one direct order through two channels | A customer has the screens only |
| 10 | Enter a mismatching name on each ordinary EUR … | Without the offer of an instant payment |
| 17 | €200 booked with an attachment recorded as limited … | Waits for a restriction |
| 53 | Missing, overlapping or invalid profile, live destination or … | Without LIM-01 |
| 64 | Replay a local booking or ordinary queued order … | Without the local booking |

### First Payment Cases

[[First-Payment-Cases]]. 19 rows of the release, 19 of them played.

| How | Rows |
|---|---|
| Played | 1 to 19 |
| Listed text | 5, 10 |

### Handed Over Examples

[[Handed-Over-Examples]]. 29 rows of the release, 27 of them played.

| How | Rows |
|---|---|
| Played | 1 to 3, 5 to 23, 25 to 29 |
| Listed text | 11 |
| Version with one fault | 19, 23, 26 |
| Waiting | 4, 24 |

| Row | Begins with | What is different |
|---|---|---|
| 4 | The contract lets BE end the account. BE … | Waits for a closing |
| 23 | FR tells BE by the recorded contact that … | Version for the second run |
| 24 | The €50 waits. On 2 March at 11:00 … | Waits for a restriction |

### Message Trials

[[Message-Trials]]. 27 rows of the release, 12 of them played.

| How | Rows |
|---|---|
| Played | 8, 13 to 16, 18, 20, 22, 25 to 27, 29 |
| Listed text | 18, 20, 26 and 27 |
| Left out: instant payments | 1 and 2, 23 |
| Left out: MA and international payments | 6 and 7, 17, 21, 28, 30 |
| Left out: something else that the release does not have | 4, 19 |
| Left out: a recall or a claim, for which the release has no message | 3, 24 |
| Left out: papers, laws or dates compared | 5, 31 |

| Row | Begins with | What is different |
|---|---|---|
| 4 | Delayed reply after a fictional release switch at … | One version of the messages from the set-up to the end |
| 13 | For MSG-02 and CFG-05. Pay €50 from account … | Without account A2, because each customer has one |
| 15 | For CFG-05 and MSG-02. Send K46 with an … | Without the recall to MA |
| 19 | Change versions at 00:00 without overlap. Receive an … | One version of the messages from the set-up to the end |
| 25 | For PRF-03. Refuse a recovery for lack of … | Only the Return with MS03 and the unknown code. The refused recovery is left out |
| 27 | For MSG-07 and MSG-09. FR books €100 for … | Only the ordinary €50 and the third run |
| 29 | For MSG-02. Order €50 under K50 while a … | Without K54 and K55, which go to MA |

### Name Check Cases

[[Name-Check-Cases]]. 17 rows of the release, 16 of them played.

| How | Rows |
|---|---|
| Played | 2 to 17 |
| Starts as a new bank | 9, 15, 17 |
| Listed text | 7, 13, 15 |
| Already shown | 1 |

| Row | Begins with | What is different |
|---|---|---|
| 1 | FR answers *match* at 10:00:00.800 | Run 1 |
| 16 | Eleven different payers at BE check Marc's number … | Needs eleven customers at BE |

### Operational Evidence

[[Operational-Evidence]]. 6 rows of the release, 6 of them played.

| How | Rows |
|---|---|
| Played | 1 to 6 |
| Copy of the store | 1, 4 and 5 |

### Ordinary Cases

[[Ordinary-Cases]]. 46 rows of the release, 35 of them played.

| How | Rows |
|---|---|
| Played | 1 to 10, 12 to 16, 19 to 26, 28 to 31, 33 to 38, 49, 54 |
| Listed text | 26, 28 |
| Already shown | 44 |
| Waiting | 27 |
| Left out: instant payments | 46 and 47 |
| Left out: something else that the release does not have | 11, 55 |
| Left out: a recall or a claim, for which the release has no message | 56 |
| Left out: papers, laws or dates compared | 17 and 18, 32, 45 |

| Row | Begins with | What is different |
|---|---|---|
| 5 | Correct name but malformed IBAN or invalid requested … | Without the BIC, because the payer enters none |
| 11 | Compare an agreed Tuesday start with internal Tuesday … | No order for a later day |
| 17 | Original, reject, return, recall, negative, non-receipt, date correction … | Which message serves which purpose. The four that the release uses are in the runs |
| 18 | Unfunded bank versus spent beneficiary funds and a … | Which code fits which reason. ED05 is in row 15 of [[Ordinary-Payment-Cases]] |
| 27 | Closed destination after settlement, Return with funds on … | Waits for a closing |
| 28 | €50 in suspense, final reverse cover €49.99 or … | The closed payer waits for a closing |
| 32 | BE bank invokes incorrect identifier. Compare proved automatic … | A defence in law. The software always checks the digits, so the omitted control cannot arise |
| 44 | Rejection after debit versus instant refusal with an … | Run 3. The instant half is left out |
| 45 | Recipient closed before credit versus credited and then … | Compares two cases that are played on their own, row 9 of [[Handed-Over-Examples]] and one that waits, row 17 of [[Ordinary-Payment-Cases]] |
| 55 | External batch has PART, one item RJCT and … | No batches |

### Ordinary Payment Cases

[[Ordinary-Payment-Cases]]. 34 rows of the release, 26 of them played.

| How | Rows |
|---|---|
| Played | 2 to 9, 12, 15 and 16, 18 to 24, 27 and 28, 30 to 35 |
| Listed text | 23, 33 |
| Already shown | 1 |
| Waiting | 11, 13, 17, 25 and 26, 29 |
| Left out: something else that the release does not have | 10 |

| Row | Begins with | What is different |
|---|---|---|
| 1 | Ana orders on 1 March at 10:00 | Run 1 |
| 10 | Eva orders €50 from Ana's account on 1 … | Nobody can give or lose a power over an account |
| 11 | Ana orders on 1 March at 17:00. A … | Waits for a restriction |
| 13 | The item is sent at 10:00, and BE … | Waits for a restriction |
| 16 | Ana chose to continue although FR could not … | The second and third run wait for a closing |
| 17 | The item settles on 1 March at 12:00 … | Waits for a closing |
| 25 | Ana's order passes the gates at 10:00:00, and … | Waits for a restriction |
| 26 | An attachment covers €100 of Ana's €200, and … | Waits for a restriction |
| 29 | The item is debited at 10:00 and proven … | Waits for a restriction |

### Payment Check Cases

[[Payment-Check-Cases]]. 30 rows of the release, 26 of them played.

| How | Rows |
|---|---|
| Played | 2 to 5, 7 to 16, 18 to 22, 24 to 29, 31 |
| Version with one fault | 28 |
| Already shown | 1 |
| Waiting | 17, 23 |
| Left out: something else that the release does not have | 6 |

| Row | Begins with | What is different |
|---|---|---|
| 1 | Ana orders on 1 March at 10:00. BE's … | Run 1 |
| 6 | The €200 are on a joint account of … | No joint account and no second signature |
| 8 | Bo's name is confirmed on 1 March at … | Without the second run, because no company is a customer |
| 17 | A prosecutor seizes Ana's held €50 on the … | Waits for a restriction |
| 23 | Bo closed the account at FR in the … | Waits for a closing |

### Payment Entry Cases

[[Payment-Entry-Cases]]. 22 rows of the release, 16 of them played.

| How | Rows |
|---|---|
| Played | 1 to 6, 9, 12 to 15, 17 to 21 |
| Waiting | 7 and 8 |
| Left out: MA and international payments | 23 |
| Left out: something else that the release does not have | 11, 16, 22 |

| Row | Begins with | What is different |
|---|---|---|
| 1 | Ana asks for €50 as an ordinary payment … | Only the ordinary payments |
| 2 | FR's flag to receive ordinary payments is off … | Without the instant payment and its offer |
| 7 | Ana's account is closed, Bo's number has wrong … | Waits for a closing |
| 8 | An asset freeze blocks debits on Ana's account … | Waits for a restriction |
| 11 | Ana sees a complete preview. Her right to … | Nobody can give or lose a power over an account |
| 12 | Ordinary and instant, one at a time: no … | Only ordinary payments |
| 16 | Bo's account also belongs to Mia Roux. Ana … | No joint account and no second signature |
| 17 | The payee is a company at FR with … | Only the number that FR never gave out. No company is a customer, and the closed account waits for a closing |
| 22 | Ana and Mia must both sign for an … | No joint account and no second signature |

### Service Setup Cases

[[Service-Setup-Cases]]. 23 rows of the release, 21 of them played.

| How | Rows |
|---|---|
| Played | 1 to 15, 17 to 21, 23 |
| Starts as a new bank | 1 and 2, 17 |
| Starts with the rehearsal | 14 and 15, 19 |
| Listed text | 6, 18 |
| Copy of the store | 4 |
| Already shown | 16, 22 |

| Row | Begins with | What is different |
|---|---|---|
| 2 | BE and the service confirm 09:00 as the … | Without the second run, which needs MA |
| 15 | After the rehearsal somebody wants to delete its … | The second run needs both side by side |
| 16 | FR switches its flag for receiving off for … | Run 3 |
| 22 | The first statement comes on Monday after the … | Every run |

### Stolen Key Cases

[[Stolen-Key-Cases]]. 15 rows of the release, 15 of them played.

| How | Rows |
|---|---|
| Played | 1 to 15 |
| Listed text | 1 and 2, 7 to 12, 14 and 15 |

### Stopped Payment Cases

[[Stopped-Payment-Cases]]. 2 rows of the release, 1 of them played.

| How | Rows |
|---|---|
| Played | 1 |
| Left out: instant payments | 2 |

## Rules without a played row of their own

Every other rule that the release needs in full has at least one row that is played or already shown.

| Where it is seen instead | Rule |
|---|---|
| Run 3. The rows on R1 in [[Payment-Entry-Cases]] show the flags as well | CFG-02 |
| row 26 of [[Message-Trials]] names both in its text | MSG-03, MSG-08 |
| Run 2 and both variants | MSG-05 |
| Every run, for the messages that the release uses | PRF-02 |
| Run 3, and row 25 of [[Message-Trials]] | PRF-03 |
| The rehearsal, for a Return in time. New case 3, for one that could not be paid | SCT-12 |

## Limits

- One reader sorted the rows. That a row can be played was judged from the text, and no run has shown it.
- The cases were written before the design. Some use words or steps that the software does not have in this form. The script for a row follows its meaning and names each change.
- Cases of a note that is still a draft can change. The list then has to be checked again.
- A builder may know every case here. Private cases stay outside this vault.
