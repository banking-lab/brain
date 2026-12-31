# Data of the first release

Accepted by the owner on 31 December 2026, see [[Decision-Log]] · Third part of the technical design of [[First-Release]]. It follows [[First-Release-Architecture]], lets nobody build, and nothing here has been tried.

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
| Installation | S | Its ID, the state of the bank, each confirmed opening with its two people and the nine points, each closing and suspension, with the declared time, the expected opening and each later decision. The proof of the first administrator only as a value from which nobody can read it, with its end and use | SYS-01, LAU-01, LAU-05, LAU-06 |
| Declarations | A | What the run declares to this party: names that match, list L1, the sign of crime money, first money, calendar, people. For the service the opening positions and funding events. For the service in a rehearsal also what it holds back, doubles or leaves out, each used line with the mark *on purpose*. A real run refuses such a line, and a bank never gets one that says what will fail, except for the named step of a case run in [[First-Release-Judge]] | CHK-01, NCK-02, BOK-03, SVC-08 |
| Rehearsal | A | The number of the passed rehearsal, its steps in each direction, release and version of the messages, and the two people who confirmed it. The opening compares them with what is in use | LAU-01, LAU-03 |
| Tests before the opening | A | Each test sign-in and the test alert with its two recipients, and the result | LAU-01 |
| Words | A | The ID of the text, the filled words, who said and who heard them, the times, the answer, the matter. Only added, also for a word that was heard again | LAU-02, LAU-05, KEY-02 |
| Events | A | The number without a gap, event ID, kind, time of the event and of the entry, role and person, whether a program acted, item, values after the change, rule, version of the settings, reason, cause, result, one check value over all events before it | OPS-01, OPS-02 |
| Numbers | S | The last number of an event, the highest number of a start, how far the outside record is | OPS-01, LAU-06 |
| Proposals | S | For settings, rights, keys, flags, first money, the low mark, corrections, findings and the opening: who proposed, who approved or refused, when, and whether it lapsed with the right of its maker | SYS-02, CFG-07 |
| Settings | A | Each version with its parts and from when it counts | SYS-02, CFG-01 |
| Flags and links | S | For each direction the own flag and that of the other bank, the word that it comes from and its time. For each link its state, the result of the link check, the facts that each side confirmed with its people and times, and the agreed start | CFG-02, LAU-02, LAU-04, LAU-05 |
| People | S | Each person of the staff by provider and identifier, the role, each right with its start and end | SYS-01, SYS-02, CFG-05 |
| Customers | S | The declared facts, the contract version, when it was handed over, and its acceptance. The contact data, each with the time of its last change, because some calls may use only data that were not changed since then. New ones that a customer names are kept beside them with their time, and the software of this release does not use them. A mark stops everything to an address that was reported as wrong or at which a text reached somebody else | CUS-01, CUS-02, INF-01 |
| Accounts | S | The number, the holder, the state, the opening. Each block with its kind, begin and end: bank block, legal restriction, block of debits. Money that is set apart, with the restriction that asks for it | CUS-02, ACC-01, ACC-02, ACC-25 |
| Logins and sessions | S | Reports, wrong attempts and blocks by the identifier as it was entered, also if no login has it. The login with its state, the link to the provider, the activation with operator, device, time and place, wrong attempts, each block with its ground. Sessions with their kind, start, last use and end. No secret and no code | CUS-03 to CUS-06 |
| Entries | A | Each preview and each try to order: what was shown, the warning, the choice of the payer, each gate with its result. Also if the payer stops | ENT-09, NTC-01, VOP-01 to VOP-04 |
| Orders | S | The customer and the order key, every term, the login, the proof of the consent, the time of the acceptance, the day of receipt D, the last window, the state and the marks | ENT-08, ENT-10, MSG-02, SCT-01 |
| Holds | S | The order, the amount, begin and end | ACC-02 |
| Requests | S | Of a customer: a withdrawal with its time, way and decision, a denial or an unclear statement with each later statement, the finding of the bank, the deadline and, if the refund is held back, the owner, the next check and the proof of receipt, a complaint, a request to trace. Each by itself. For N26 the questions, when they went out, the time to answer and the answer with its papers. What compliance decides about it stands in the table Compliance | SCT-07, SCT-13, SCT-14, EXC-07, CHK-05 |
| Checks | A | For each order or credit the results on names and crime money, each with maker, time and list version | CHK-01, CHK-02, CHK-10 |
| Compliance | S | Each alert on a name or a sign, its ground, the decision with its people, a report with its proof, an instruction. Only the people of the check read it, also in the outside record | CHK-03 to CHK-12 |
| Own name checks | S | The check ID, the name and the number as entered, the login, when it was sent, each answer with its time, what was shown. The mark *test* for a declared question of a rehearsal, which has no login and does not count | NCK-01, NCK-03, VOP-01 to VOP-04 |
| Name checks for the other bank | A | The asking bank, the name, the number, the times, the answer, its reason and the version of the records. The mark *test* in the same way. The count for each number is worked out from the lines without it | NCK-02, NCK-05 |
| Bookings | A | The step, its rule and its payment, event or case, the settlement or event ID, the day of the booking, the wrong booking that a correction names. For each line the account, debit or credit, the amount, the item and the value date | BOK-01, BOK-02 |
| Items | S | For the payable, suspense, money of a former holder and exposure: the payment, the open amount, its origin | BOK-02 |
| Returns | S | Its own ID, the original, the amount, the last window, the state and the result. After a rejection a new one is made | SCT-06, SCT-12, CLR-08 |
| Free money | A | The amount after each step that changes it. The low mark with its two people | BOK-09, BOK-10 |
| Outgoing messages | S | The bytes, the envelope, each signature beside them with its key, the mark and each try to deliver | MSG-01, MSG-03, KEY-03 |
| Incoming messages | S | An ID of the arrival, the bytes, the time, the result of the signature, the state, the answer that was given | MSG-01, MSG-09 |
| Questions | S | The item or statement, each question with its ID and receipt, each answer, the next due time | SCT-21, MSG-05, SVC-07 |
| Statements | A | Each with its number and its lines | SVC-07 |
| Cuts | A | The frozen cut, each comparison, each proposed and each accepted result. A later result is an addition that names the earlier one | BOK-04, BOK-06, BOK-07 |
| Start of the day | A | Each question with its answer, person and time | BOK-05 |
| Notices | S | The payment, the login, the account or the closing of the bank, the kind, the ID and version of each text that it holds, because two texts for one event become one notice, or the kind *written by a person* with its writer and its second reader, the values of its fields, the text itself, the day on which it was due, the way, each try and its proof, the mark *repeat*, the number of a notice that it corrects | NTC-01 to NTC-06, CUS-04, CUS-05 |
| Cases | S | The event, its source, what it stopped, the owner, the assigned people, each date, the findings | HND-01 to HND-03, CFG-05 |
| Alerts | S | The fault or item, each stage with recipient, delivery, acknowledgement and resolution | OPS-03 |
| Due steps | S | The rule, the item, the time, the owner, whether only compliance may see it, done or not | BOK-08 |
| Freeze lists | A | Each version with its entries and from when it is in use | SUS-01 |
| Key list | S | For each own and foreign key: owner, link, fingerprint, public part and how it arrived, who confirmed it, start, end. For each stop of a key: every report with its time, its source and the person whom it suspects, the time from which it counts, its end with the people and reasons | KEY-01, KEY-02, STK-01 |
| Lists of a reported key | S | At the service each list that it gave, with its lines: the kind (item, cancellation, result, funding event or statement), the message ID, for a cancellation the item that it names, amount, account number of the payee, time of receipt, state and settlement ID, and for a statement its number, date, first and last position. Also for each line what the bank said about it, who heard it and when that was confirmed. At the bank the same lines with the entry of each of its two operators and their finding: for an own key *genuine*, *forged* or *cannot say*, for a key of the service *the same*, *never given by the service* or *not received here*. A report after the end of a stop begins a new stop with its own lists. The bank compares both ways and adds each message and booking that the list lacks as *not from the service*. Also whether the money of a forged item was asked back, once, with the answer. Nobody but the assigned people reads them | STK-01 |
| Retention | S | For each record when its period starts, each hold on it with begin and end | OPS-05 |

A balance is not stored. It is the sum of the bookings of an account up to an instant. The *available* amount is this sum without holds, without what is blocked and without what is set apart, and never below zero. If it would be, *not available* is the whole balance. A screen gets both from one transaction, so they always fit together (SEE-02, SEE-03).

## The other places of a bank

| Place | Holds |
|---|---|
| Outside record | Every event with its number, full values and check value. That includes orders with their terms, holds, bookings, messages, rights, blocks, freezes, reports, withdrawals, order keys, used consents, versions of the settings, used proofs and the key list without a secret part, as [[Bank-Administrators]] asks. The number of each start. In a part of its own the result of the check of who was appointed first. The last decision maker writes it there with the keeper. It has no number of an event and does not count in the comparison at a start (SYS-01) |
| Desk | At the service the reports, confirmations, requests and questions that its people wrote down. At every party the messages that arrived while the main program or the store was down, with their time. The outage record with one line for each answer that it gave. What waits for the bank: reports, blocks, denials, restrictions of an account and whatever else a refund under EXC-07 needs. The mark *about to send* while the outside record cannot be written. The list of periods and holds for the removers. Begin and end of each outage of the outside record. What LAU-06 asks for while the store must not be used: the finding, the state, the alert and the words that were said. For this case also the name and postal address of each customer with the mark for a wrong one, brought up to date with each change, and each letter N28 with its text, time and proof (LAU-05). The record of each removal |
| Signer | The secret part of each key, the highest number of a start |
| Count, at the lab | For each party: each number with its event ID, the count and the time of the last confirmation. No content |

One test decides whether an event holds enough: every table of the store can be made again from the events alone. The four technical values are the exception.

## The stores of the service

It has the tables of a bank for its installation, declarations, rehearsal, words, events, numbers, proposals, settings with calendar and windows, people, sessions, messages, cases, alerts, due steps, key list and retention, and the lists of a reported key. These come in addition:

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
| Accepted | *Sent*, *ended as not executed*, *withdrawn* or *refused by law* | The sending, the last window, a withdrawal that came first, a refusal under SCT-13, or a denial by the verified holder, which leads to *ended as not executed* (HND-02) |
| Sent | *Settled*, *rejected*, *cancelled* or *never left* | A proof only |
| Rejected or cancelled | *Settled* | The confirmed end of a case that finds the first result false (SCT-18) |
| Rejected or cancelled by a message that the service never sent | *Cancelled*, without a second credit | The comparison and the cancellation that follows (STK-01) |
| Settled by a message that the service never sent | *Sent*, with a correction of the booking under BOK-02 | The comparison (STK-01). The questions go on |
| Settled | *Returned* | A Return that settled |
| Refused, ended, withdrawn, never left, returned | Nothing | |

*In doubt*, *held* and *money given back* are marks beside the state. They can come and go, or stand together. A second result that contradicts the first changes nothing by itself. It opens a case (SCT-18, REC-07).

| Outgoing message | Can become | By |
|---|---|---|
| Ready | *About to send*, or *not delivered any more* | The second test before the delivery, or one of the ends below |
| About to send | *Receipt proven* or *proven not left* | A proof |
| About to send, for a kind that is repeated | The same again with a new try | The interval of its rule |
| Receipt proven, for an item, an advice or a statement of the service | *About to send* | The receiver asks for it again (SVC-07) |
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
| Return, at the bank that sends it | Stored | *Sent* or *never left* |
| | Sent | *Settled* or *rejected* |
| Question | Asked | *Arrived*, *answered without a result*, *answered with a result* or *closed because the result is known* |
| | Arrived, answered without a result | *Answered without a result*, *answered with a result* or *closed because the result is known*. A late answer to an earlier question still counts |
| Notice | Due | *Tried by e-mail* or *tried by letter* |
| | Tried | *Tried* again, *proven* or *came back*. After an e-mail that failed a letter follows |
| | Came back | *Tried* on another way, or a case as NTC-05 says |
| | Due, but a field has no value | *Cannot be made*, with an alert, and the same line *due* again when the value is there or two people have entered it. No second line arises for one event, except a correction, and the database refuses one. The step that caused the notice counts all the same |
| Item at the service | Received | *Queued*, *isolated* or *rejected* |
| | Queued | *Settled*, *rejected* or *cancelled*. *Isolated* only if a report is entered whose time is not later than the receipt of the item (STK-01) |
| | Isolated | *Queued*, *rejected*, *cancelled* or *closed without effect* |
| Login | Prepared | *Active* or *ended* |
| | Active | *Blocked* or *ended* |
| | Blocked | *Active* or *ended* |
| Bank | New | *Open* or *closed because of its records* |
| | Open | *Suspended* or *closed because of its records* |
| | Closed | *Open*, *suspended* or *closed because of its records* |
| | Suspended | *Open*, *closed* or *closed because of its records* |
| | Closed because of its records | The state that it had before, only with the newest undamaged store |
| Case and alert | Open | *Ended*. The stage of an alert stands beside it |
| Proposal | Open | *Approved*, *refused* or *lapsed* |
| | Approved | *Used* or *lapsed* |
| Compliance alert | Open | *Released*, *refused* or *frozen*, by the people and at the times of CHK-03 to CHK-12 |
| Key | Announced | *Confirmed* or *ended* |
| | Confirmed | *Current*, *paused*, *stopped* or *ended* |
| | Current | *Paused*, *stopped* or *ended* |
| | Stopped, on a payment link after a report | *Current* again only when both proofs of STK-01 are recorded, or *ended* with the run |
| | Paused | The state that it had before, or *ended*. A reported key of the check link does not come back in this run, also if the report was wrong (NCK-03) |

## What counts together

Each line is one transaction with its events. If one part cannot be done, nothing of it is. Every step that touches the settlement account, the payable, suspense or a hold for an ordinary order also works out the free money anew. So does the end of an order whose hold stays (BOK-09).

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
| Record that an instruction never left | The same as for a rejection, once it is not delivered any more. That can be before its last window. After a verified denial this is the refund, and the instruction is never delivered (EXC-07) |
| Ask the customer with N26 | The question with its case, the notice, the task to telephone, the due step for the answer one hour before the last time to send, and the one for the decision 30 minutes before it (CHK-05) |
| Take a notice of a result that was already read out | If it agrees, the receipt and the link to the recorded word, and no booking. If it differs, it is isolated with an alert (STK-01) |
| Credit a payee | The incoming message, or the recorded word of two people of the service while its key is stopped, the result of the comparison, the credit with its value date against the settlement account, the duty to send the notice |
| Put money into suspense, or take it out | The reason or its end, the booking, the item, the due step |
| Send a Return, and record that it settled | At its bank: the item in suspense and the message. If it never left because its last window passed, a new Return with a new last window once the bank can send again. Later its end against the settlement account. At the payer's bank: the settlement account, first against an exposure for this payment, then to the payer, or where ACC-26 says for a restricted or closed account, with the duty to send the notice N09, or N12 if the payer already had the money back |
| Give money back under EXC-07, before the result or after the settlement, or under SCT-18 while no result is proven | Under EXC-07 it reads again that a **ground for a refund** in [[First-Release-Interface]] is there and that the refund is not held back. Under SCT-18 it reads the recorded decision and again that no result is proven. This step goes on without the outside record as the other one does. It gives back only what the payer has not got back yet, with the value date of the debit: the exposure, the credit, the mark *money given back*, the notice. For a restricted or closed account ACC-26 says where the money goes. If nothing is missing, the step ends as done (EXC-07) |
| Record or end a restriction of an account | The restriction with its kind, source, start and end, the amount that it sets apart or that it is not known yet, the person who confirmed it, the case. Orders that are not sent are tested again before they go on (ACC-01, ACC-02, ACC-25) |
| Close an account | The state, the end of each order that was not sent, the end of the sessions of a holder without another account, the debt to the former holder in place of the balance and of the held money. An amount that a restriction sets apart, and a hold that CHK-07, CHK-08 or **Limit** in [[Account-Change-Basics]] keeps, stay on this debt with their ground, the case that stays open for it (ACC-26, BOK-02) |
| End an order that was not sent, also after a denial by the verified holder | The state, the end of the hold unless CHK-07, CHK-08 or **Limit** in [[Account-Change-Basics]] keeps it, the notice if it may be sent, the review unless the refusal was lawful |
| Correct a booking | The proposal with its two people, the new booking that names the wrong one |
| Freeze a cut | The number of the last event that belongs to the day, the balances of all accounts and the open items |
| Block a login | The block, the end of its sessions, the duty to tell the holder. After a report or a suspicion also the mark *in doubt* on the orders concerned and the case. Wrong attempts alone put no order in doubt (CUS-06) |
| End an isolated message | The finding with its people, the new state |
| Switch an own flag off | The approval, the flag and its time |
| Tell the others that an own flag goes off | The message to the service, the duty to say W03 to the other bank |
| Count a word of another party | The word, the flag or state that it names, the confirmation. What counts is the word that was given last, whatever time it names. A word that was given earlier than the last counted one on the same matter changes nothing, and the answer names the state that counts. If both were given at the same time, *off* and *closed* count. The matters are open or closed, sending, and receiving. A repeat keeps the time at which the word was first given, also over the second path |
| Switch a flag on again | The confirmations of all three sides for one time |
| Open a bank | The nine points, the two people, the state, the word to the others |
| Close or suspend a bank, or end this | The approval if one is needed, the state, the word to the others |
| Open the service | The two people, both opening positions with their changes and notices |
| Make the statement at midnight, and the last one | The statement with its number |
| End the follow-up | Each open item with the person who gets it (OPS-03) |
| Ask for a cancellation | The case and its reason, the request as a message with the mark *ready*, the due step for its answer (HND-02) |
| Stop a reported key | The report with its time, the state of the key, the case, the alert, the due step for the list after 30 minutes and the duty to call the owner. A later report joins the case. The side that hears W06 records the same, and hearing W24 ends it there |
| Isolate an item under a stopped key | Its line is added to the list, with the duty to tell the owner at once |
| Find that a result was false | The finding of the comparison, the state, and the booking: after a false rejection that is followed by a settlement the exposure against the settlement account, after a false settlement the correction of the payable, after false money for a payee a discrepancy with an owner and nothing from the payee |
| Receive the true settlement of money that a false notice had already credited | The proof, the end of the discrepancy. No booking for the payee, no second credit and no second notice (STK-01) |
| Record the cancellation or advice for a forged item | The line of the list. The bank books nothing for a cancellation. For a settlement it keeps a discrepancy with an owner (REC-07) |
| Ask for the money of a forged item, or hear this request | The mark *asked once*, the answer. At the bank that hears it an alert to compliance at once (CHK-12) |
| Record what a bank says about its items | The two operators and the two people of the service, the time at which this was complete, and its effect: a finding, a cancellation or an answer |
| End the stop of a key | Both proofs with their people, the time, the duty to tell the other side |
| Settle at the service | The one result, the settlement ID, both positions, both changes, the item for the payee's bank, the advice |
| Reject or cancel at the service | The one result with its reason, the notice to the sending bank |
| Enter a funding event at the service | The two people, the position, the notice. For a bank on a link whose service key is stopped the due step to say it within 30 minutes (STK-01) |
| End a pass | One statement for each bank with its number. For a bank on a link whose service key is stopped the due step to say the results within 30 minutes, and at midnight the one to read out the statement by 10:00 of the next open day, or at the end of the run if that comes first. If nobody has, the people of the service get an alert, and the cut stays *not proven*. The call ends the question for the missing statement |

## What the database refuses by itself

- a set of booking lines whose debits and credits differ
- more money back to the payer of one payment than was debited, whatever the bookings are called
- a second credit to the payee for one original payment
- a second booking on the settlement account for one settlement ID or funding event, and a second debit for one order. A correction that names the wrong booking is the exception
- a second first money for one account, and a second hold for one order
- a customer account, a payable, an item or a position below zero
- the same order key twice for one customer, and the same event number twice
- a second *passed* message with the same service, sender, receiver and message ID. Every other arrival is stored under an ID of its own
- a number of an event that does not follow the last one. The outside record answers *done* if the same number comes again with the same ID and check value
- a change or a deletion in a table marked A, except by the remover of this place

These tests do not replace the rules in the program. They catch a mistake in it.

## Removal

[[First-Run-Values]] keeps every record for 90 days after the end of the follow-up. The remover of each place then deletes the content there within seven days, with every copy. The remover of the lab does the same with the records of the lab, the pictures, the plan and the working copy of the judge. An open case, alert or correction holds its records until it has ended (OPS-05). A hold that ends later gives seven more days.

The start of each period and each hold lie in the table *Retention*. The bank program writes this list to the desk too, with the number of the last event that it covers. Every remover reads it there. If the list cannot be read or does not reach the last event, nothing is deleted (OPS-05). For each removal it adds a line at the desk with the event ID and number, the version of the plan, start and end of the period, the result of the test for holds, and the time. It can add such a line and never change one. The number, the event ID and the check value of an event stay, so that the chain can still be tested where a neighbour was held longer.

The contract promises notices for five years and the proof of a report for 18 months. A run keeps them for 90 days only and then ends. That is a limit of the lab and no broken promise for the judge.

## What stands elsewhere

- The kinds of events stand in [[First-Release-Interface]].
- The text of each notice comes from [[First-Release-Notices]] and [[First-Release-Contracts]], N26 to N29 from [[First-Release-Supplement]]. If the records cannot be used, N28 goes out as a letter without a number from the desk. The software makes N25, the result of a trace, from the proven state. This store keeps its ID and version.
