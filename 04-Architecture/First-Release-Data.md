# Data of the first release

Proposal · 2026-12-31 · Third part of the technical design of [[First-Release]]. It follows [[First-Release-Architecture]], lets nobody build, and nothing here has been tried.

This note says what each store holds, which states a thing can have, and which changes count together. A rule comes before it. Field names are plain words here, and the builder can shorten them.

## Shared by every table

- Every record has the run, the party and an ID that is never used again. IDs that the run declares, such as those of the staff, stay as declared. Any other ID says nothing about its content.
- Every time is an instant of the clock of the run, kept to the millisecond in UTC. The local date is worked out with the time zone of the bank.
- An amount that counts is a whole number of cents in EUR. What a person entered is kept as text beside it, also if it has three decimals, another currency or no number, because its refusal has to be given again for the same key.
- A record that is only added is marked **A**, one whose state can change is marked **S**. Each change of a state adds an event with the full values after it.
- Four technical values change without an event: the counter of the events, how far the outside record is, the last use of a session and the last sign of life. An event for them would never end.

## The store of a bank

| Table | Kind | Holds | Rules |
|---|---|---|---|
| Installation | S | Its ID, the state of the bank, each confirmed opening with its two people and the nine points, each closing and suspension. The proof of the first administrator only as a value from which nobody can read it, with its end and use | SYS-01, LAU-01, LAU-05, LAU-06 |
| Events | A | The number without a gap, event ID, kind, time of the event and of the entry, role and person, whether a program acted, item, values after the change, rule, version of the settings, reason, cause, result, one check value over all events before it | OPS-01, OPS-02 |
| Numbers | S | The last number of an event, the highest number of a start, how far the outside record is | OPS-01, LAU-06 |
| Proposals | S | For settings, rights, keys, flags, first money, the low mark, corrections, findings and the opening: who proposed, who approved or refused, when, and whether it lapsed with the right of its maker | SYS-02, CFG-07 |
| Settings | A | Each version with its parts and from when it counts | SYS-02, CFG-01 |
| Flags and links | S | For each direction the own flag and that of the other bank, the word that it comes from and its time. For each link its state and the result of the link check | CFG-02, LAU-02, LAU-04, LAU-05 |
| People | S | Each person of the staff by provider and identifier, the role, each right with its start and end | SYS-01, SYS-02, CFG-05 |
| Customers | S | The declared facts, the contract version and its acceptance | CUS-01, CUS-02, INF-01 |
| Accounts | S | The number, the holder, the state, the opening. Each block with its kind, begin and end: bank block, legal restriction, block of debits. Money that is set apart | CUS-02, ACC-01, ACC-02, ACC-25 |
| Logins and sessions | S | The login with its state, the link to the provider, the activation with operator, device, time and place, wrong attempts, each block with its ground. Sessions with their kind, start, last use and end. No secret and no code | CUS-03 to CUS-06 |
| Entries | A | Each preview and each try to order: what was shown, the warning, the choice of the payer, each gate with its result. Also if the payer stops | ENT-09, NTC-01, VOP-01 to VOP-04 |
| Orders | S | The customer and the order key, every term, the login, the proof of the consent, the time of the acceptance, the day of receipt D, the last window, the state and the marks | ENT-08, ENT-10, MSG-02, SCT-01 |
| Holds | S | The order, the amount, begin and end | ACC-02 |
| Requests | S | Of a customer: a withdrawal with its time, way and decision, a denial, a complaint, a request to trace. Each by itself | SCT-07, SCT-13, SCT-14, EXC-07 |
| Checks | A | For each order or credit the results on names and crime money, each with maker, time and list version | CHK-01, CHK-02, CHK-10 |
| Compliance | S | Each alert on a name or a sign, its ground, the decision with its people, a report with its proof, an instruction. Only the people of the check read it, also in the outside record | CHK-03 to CHK-12 |
| Own name checks | S | The check ID, the name and the number as entered, the login, when it was sent, each answer with its time, what was shown | NCK-01, NCK-03, VOP-01 to VOP-04 |
| Name checks for the other bank | A | The asking bank, the name, the number, the times, the answer, its reason and the version of the records. The count for each number is worked out from these lines | NCK-02, NCK-05 |
| Bookings | A | The step, its rule and its payment, event or case, the settlement or event ID, the day of the booking, the wrong booking that a correction names. For each line the account, debit or credit, the amount, the item and the value date | BOK-01, BOK-02 |
| Items | S | For the payable, suspense, money of a former holder and exposure: the payment, the open amount, its origin | BOK-02 |
| Free money | A | The amount after each step that changes it. The low mark with its two people | BOK-09, BOK-10 |
| Outgoing messages | S | The bytes, the envelope, each signature beside them with its key, the mark and each try to deliver | MSG-01, MSG-03, KEY-03 |
| Incoming messages | S | An ID of the arrival, the bytes, the time, the result of the signature, the state, the answer that was given | MSG-01, MSG-09 |
| Questions | S | The item or statement, each question with its ID and receipt, each answer, the next due time | SCT-21, MSG-05, SVC-07 |
| Statements | A | Each with its number and its lines | SVC-07 |
| Cuts | A | The frozen cut, each comparison, each proposed and each accepted result. A later result is an addition that names the earlier one | BOK-04, BOK-06, BOK-07 |
| Start of the day | A | Each question with its answer, person and time | BOK-05 |
| Notices | S | The payment, or the login, the kind, the ID and version of the text, the text itself, the way, each try and its proof, the mark *repeat*, the number of a notice that it corrects | NTC-01 to NTC-06, CUS-04, CUS-05 |
| Cases | S | The event, its source, what it stopped, the owner, the assigned people, each date, the findings | HND-01 to HND-03, CFG-05 |
| Alerts | S | The fault or item, each stage with recipient, delivery, acknowledgement and resolution | OPS-03 |
| Due steps | S | The rule, the item, the time, the owner, whether only compliance may see it, done or not | BOK-08 |
| Freeze lists | A | Each version with its entries and from when it is in use | SUS-01 |
| Key list | S | For each own and foreign key: owner, link, fingerprint, public part, who confirmed it, start, end, a report | KEY-01, KEY-02 |
| Retention | S | For each record when its period starts, each hold on it with begin and end | OPS-05 |

A balance is not stored. It is the sum of the bookings of an account up to an instant. The *available* amount is this sum without holds, without what is blocked and without what is set apart. A screen gets both from one transaction, so they always fit together (SEE-02, SEE-03).

## The other places of a bank

| Place | Holds |
|---|---|
| Outside record | Every event with its number, full values and check value. That includes orders with their terms, holds, bookings, messages, rights, blocks, freezes, reports, withdrawals, order keys, used consents, versions of the settings, used proofs and the key list without a secret part, as [[Bank-Administrators]] asks. The number of each start. In a part of its own the result of the check of who was appointed first. The last decision maker writes it there with the keeper. It has no number of an event and does not count in the comparison at a start (SYS-01) |
| Desk | The outage record with one line for each answer that it gave. The reports, blocks and denials that wait for the bank. The mark *about to send* while the outside record cannot be written.  The record of each removal |
| Signer | The secret part of each key, the highest number of a start |
| Count, at the lab | For each party: each number with its event ID, the count and the time of the last confirmation. No content |

One test decides whether an event holds enough: every table of the store can be made again from the events alone. The four technical values are the exception.

## The stores of the service

It has the tables of a bank for its installation, events, numbers, proposals, settings with calendar and windows, people, sessions, messages, cases, alerts, due steps, key list and retention. These come in addition:

| Table | Kind | Holds | Rules |
|---|---|---|---|
| Members | S | Each bank with its direction, version, times and flags, and the word that each flag comes from | SVC-02, CFG-02 |
| Items | S | The original or Return with its last window, the time of the receipt, its place in the queue, the state, the one result, the settlement ID | CLR-01 to CLR-05 |
| Positions | S | For each bank the present amount. It equals the sum of the changes | CLR-04 |
| Changes of a position | A | Each settlement and funding event with its ID, direction, amount, time, the references of the item and the position after it | CLR-04, SVC-06, BOK-06 |
| Passes | A | The window, the start, the items that were tried in their order, the end | CLR-07 |
| Statements | A | The number without a gap for each bank, the first and the last position, the lines | SVC-06 |
| Requests to cancel, isolated messages | S | The request or message, its finding with two people, its end | SVC-04, CLR-05 |

The second place holds the number of the last start and of the last record, and nothing else (SVC-03).

## States and their changes

The program refuses a change of these things that is not listed here and raises a fault. A hold, a block, a session, a right and a period only begin and end, and end once. A flag changes with the word or the approval that [[Bank-Start]] and SYS-02 ask for. A request is open until its decision, and a due step until it is done or its item has ended.

| Order | Can become | By |
|---|---|---|
| Recorded | *Refused* or *accepted* | The decision. An undecided one is finished from the record after a crash |
| Accepted | *Sent*, *ended as not executed*, *withdrawn* or *refused by law* | The sending, the last window, a withdrawal that came first, a refusal under SCT-13 |
| Sent | *Settled*, *rejected*, *cancelled* or *never left* | A proof only |
| Rejected or cancelled | *Settled* | The confirmed end of a case that finds the first result false (SCT-18) |
| Settled | *Returned* | A Return that settled |
| Refused, ended, withdrawn, never left, returned | Nothing | |

*In doubt*, *held* and *money given back* are marks beside the state. They can come and go, or stand together. A second result that contradicts the first changes nothing by itself. It opens a case (SCT-18, REC-07).

| Outgoing message | Can become | By |
|---|---|---|
| Ready | *About to send*, or *not delivered any more* | The second test before the delivery, or one of the ends below |
| About to send | *Receipt proven* or *proven not left* | A proof |
| About to send, for a kind that is repeated | The same again with a new try | The interval of its rule |
| Receipt proven, for an item or a statement of the service | *About to send* | The receiver asks for it again (SVC-07) |
| Proven not left | *Ready*, or *not delivered any more* | Its last window is still open and nothing holds the delivery, or one of the ends below |

An instruction is not delivered any more once its last window has passed, once the payer has the money back, or once it is established that nobody validly ordered it (**After a crash** in [[Ordinary-Transfers]]).

| Thing | From | To |
|---|---|---|
| Incoming message | Stored | *Passed*, *isolated* or *closed as a repeat* |
| | Passed. The signature and the first test of the ID are right, and nothing more is said | *Worked on* or *isolated* after a later test (MSG-09) |
| | Isolated | *Passed* after a finding, *closed as a repeat* or *closed without effect* |
| Own name check | Asked | *Match*, *almost*, *no match*, *not checked* or *ended because the entry changed* |
| | Match, almost, no match | *Not checked* after a second answer in time, *ended by a report about the key*, *used by an order* or *left*. After such a report the payer needs a new check |
| | Not checked | *Used by an order* or *left* |
| Question | Asked | *Arrived*, *answered without a result*, *answered with a result* or *closed because the result is known* |
| | Arrived, answered without a result | *Answered without a result*, *answered with a result* or *closed because the result is known*. A late answer to an earlier question still counts |
| Notice | Due | *Tried by e-mail* or *tried by letter* |
| | Tried | *Tried* again, *proven* or *came back*. After an e-mail that failed a letter follows |
| | Came back | *Tried* on another way, or a case as NTC-05 says |
| Item at the service | Received | *Queued*, *isolated* or *rejected* |
| | Queued | *Settled*, *rejected* or *cancelled* |
| | Isolated | *Queued*, *rejected*, *cancelled* or *closed without effect* |
| Login | Prepared | *Active* or *ended* |
| | Active | *Blocked* or *ended* |
| | Blocked | *Active* or *ended* |
| Bank | New | *Open* or *closed because of its records* |
| | Open | *Closed*, *suspended* or *closed because of its records* |
| | Closed | *Open*, *suspended* or *closed because of its records* |
| | Suspended | *Open*, *closed* or *closed because of its records* |
| | Closed because of its records | The state that it had before, only with the newest undamaged store |
| Case and alert | Open | *Ended*. The stage of an alert stands beside it |
| Proposal | Open | *Approved*, *refused* or *lapsed* |
| | Approved | *Used* or *lapsed* |
| Compliance alert | Open | *Released*, *refused* or *frozen*, by the people and at the times of CHK-03 to CHK-12 |
| Key | Announced | *Confirmed* or *ended* |
| | Confirmed | *Current*, *paused* or *ended* |
| | Current | *Paused* or *ended* |
| | Paused | The state that it had before, or *ended* |

## What counts together

Each line is one transaction with its events. If one part cannot be done, nothing of it is. Every step that touches the settlement account, the payable, suspense or a hold for an ordinary order also works out the free money anew (BOK-09).

| Step | In the same transaction |
|---|---|
| Open an account | The account, its number, the use of the accepted contract |
| Activate a login | The activation with its people, the state, the letter as a due notice |
| Enter first money or funding | The proposal with its two people or the notice of the service, the booking, once for each ID |
| Accept an order | The order, the use of the order key and of the consent, the hold, D and the last window, the duty to send the first notice, the due step for the last window |
| Send | The end of the hold, the debit, the payable, the message with the mark *ready*, the duty to send the second notice, the due steps for questions |
| Prepare the delivery | The second test of the window, of a doubt about the right to order and of everything else that holds, the signature, the mark *about to send* |
| Record a settlement | The proof, the state, the end of the payable against the settlement account, the end of open questions |
| Record a rejection or cancellation | The proof, the state, the end of the payable. The money goes back once with the value date of the debit. If it was given back before, the payable ends against the exposure instead. For a blocked or closed account ACC-26 says where it goes. The duty to send the third notice, the review as a case |
| Record that an instruction never left | The same as for a rejection, once it is not delivered any more. That can be before its last window |
| Credit a payee | The incoming message, the result of the comparison, the credit with its value date against the settlement account, the duty to send the notice |
| Put money into suspense, or take it out | The reason or its end, the booking, the item, the due step |
| Send a Return, and record that it settled | At its bank: the item in suspense and the message. Later its end against the settlement account. At the payer's bank: the settlement account, first against an exposure for this payment, then to the payer |
| Give money back before the result | The exposure, the credit, the mark *money given back* |
| End an order that was not sent | The state, the end of the hold unless CHK-07, CHK-08 or **Limit** in [[Account-Change-Basics]] keeps it, the notice if it may be sent, the review unless the refusal was lawful |
| Correct a booking | The proposal with its two people, the new booking that names the wrong one |
| Freeze a cut | The number of the last event that belongs to the day, the balances of all accounts and the open items |
| Block a login | The block, the end of its sessions, the duty to tell the holder. After a report or a suspicion also the mark *in doubt* on the orders concerned and the case. Wrong attempts alone put no order in doubt (CUS-06) |
| End an isolated message | The finding with its people, the new state |
| Change a flag | The word or the approval, the flag and its time |
| Settle at the service | The one result, the settlement ID, both positions, both changes, the item for the payee's bank, the advice |
| Reject or cancel at the service | The one result with its reason, the notice to the sending bank |
| End a pass | One statement for each bank with its number |

## What the database refuses by itself

- a set of booking lines whose debits and credits differ
- a second booking of the same kind for one payment, settlement ID or funding event, unless it is a correction that names the wrong booking
- a second first money for one account, and a second hold for one order
- a customer account, a payable, an item or a position below zero
- the same order key twice for one customer, and the same event number twice
- a second *passed* message with the same service, sender, receiver and message ID. Every other arrival is stored under an ID of its own
- a number of an event that does not follow the last one
- a change or a deletion in a table marked A, except by the remover

These tests do not replace the rules in the program. They catch a mistake in it.

## Removal

[[First-Run-Values]] keeps every record for 90 days after the end of the follow-up. The remover then deletes the content within seven days, in the store, the outside record, the desk, every copy, the records of the lab with the pictures and the plan, and the working copy of the judge. An open case, alert or correction holds its records until it has ended (OPS-05). A hold that ends later gives seven more days.

The start of each period and each hold lie in the table *Retention*, which the remover only reads. For each removal it adds a line at the desk with the event ID and number, the version of the plan, start and end of the period, the result of the test for holds, and the time. It can add such a line and never change one. The number, the event ID and the check value of an event stay, so that the chain can still be tested where a neighbour was held longer.

## What stands elsewhere

- The kinds of events stand in [[First-Release-Interface]].
- The text of each notice comes from the note on the texts of the first release, which is being written. This store keeps its ID and version.
