# Screens of the first release

Accepted by the owner on 31 December 2026, see [[Decision-Log]]. This note says what each person of the first release sees and does. [[First-Release-Behaviour]] is the start, with the four runs, the choices for the owner and the words used. [[First-Release-Parts]] says what the software does behind the screens. A rule comes before this note. If the two differ, this note is wrong.

A *screen* is a set of facts and actions that belong together, not a drawing. The design decides on layout, colours and the number of pages. The program interface offers the functions of the staff in this note with the same rights, facts and words. Each screen has a number, and the last column of each table names the rules. Their public cases stand in the notes that **Trace** in [[First-Release-Behaviour]] names.

## For every screen

1. It shows the name of the bank or the service to which it belongs. Nothing on it comes from another bank (CFG-05).
2. The right is tested before anything is shown and again before each action. Without a right the answer is the same whether or not the thing exists (SEE-01, ENT-09).
3. Amounts show the currency and two decimal places. Times are those of Brussels, with the date. A figure names the moment for which it is true.
4. An action that the software has not yet recorded is never shown as done. If the answer is lost, the person finds the recorded state again and does not have to guess (MSG-02, REC-01).
5. Every text, warning, state and error can be read by a screen reader, and every action works with a keyboard alone. A state is never shown by colour only. A warning about a payee is announced before the button to go on can be used. This is a requirement of this note, see [[First-Release-Behaviour]].
6. No screen shows an internal result name such as ROUTE_UNAVAILABLE to a customer (ENT-09, NTC-03).

## Screens of a customer

Anna at BE and Marc at FR have the same screens, each at the own bank.

### C1. Sign in

| Sees | Does | Then | Rules |
|---|---|---|---|
| The bank, the way to use the device and the secret, and how to report a lost login by telephone at any hour, free of charge | Proves both elements | A session opens, and C2 is shown | CUS-05, CUS-06 |
| After one wrong element, a wrong identifier or a login of the other bank: the same words each time, that the sign-in did not work | Tries again | The bank records the attempt. It never says which element was wrong | CUS-05 |
| After the fifth wrong attempt in a row: that the login is blocked and until when. An unknown identifier and a login of the other bank get the same words after five attempts | Waits an hour. An attempt during it is refused and does not count | The holder of a real login gets a letter and an e-mail, which say that five more wrong attempts block it without an end | CUS-05 |
| If the login is blocked for another reason: only that it is blocked and how to reach the bank | Contacts the bank | See **Without a screen** | CUS-06 |
| If the provider of the sign-in is down, or the bank cannot write its records: that nobody can sign in at the moment, and how to report a lost login | Tries later | Operations are alerted. A report still blocks at once | CUS-05, OPS-01 |

A session ends when the person signs out, after five minutes without activity, when the login is blocked and when the right to the account ends. An order that reached the bank goes on.

### C2. Account

| Sees | Does | Then | Rules |
|---|---|---|---|
| The holder, the account number, *booked balance*, *not available* and *available*, all of one moment, with that moment | Opens a list, C3, C6 or C7 | | SEE-01, SEE-02 |
| *Entries*, newest first: reference, other party, amount, credit or debit, booking date, value date, charge. A correction names the entry that it corrects | Opens the payment of an entry | C6 | SEE-03 |
| *Payments*: each recorded order, also a refused one, with its state. If the bank can read its records and an order is not there: that none has reached the bank so far, and how to ask. Never that the payer should order again | Opens one | C6 | SEE-03, SEE-04 |
| For an amount that is held for an order: the order. For every other amount that cannot be used: one line with one sum and “not available” | Asks the bank | The answer is that the amount cannot be used yet | SEE-05 |
| If the figures are older than 60 seconds, or older than the last order or notice of this person: the last proven figures with their moment and the word that newer entries may be missing. If none can be proven: that they cannot be shown now, and how to reach the bank. For one payment: “We cannot show the state now”. After a restored copy no figure and no state is shown | | Operations are alerted | SEE-06 |

A payee sees only credits. Money that is on its way is not shown. If money waits at the bank of the payee and the notice of NTC-04 has gone out, the view shows the words of that notice, without an amount or a name.

### C3. New payment

| Sees | Does | Then | Rules |
|---|---|---|---|
| Four fields: the account that pays, the name of the payee, the account number of the payee, the amount in EUR. The only service is *ordinary payment* | Fills them in, in any order, and corrects them as often as needed | The bank tests what it has, as a preview. Nothing is recorded as an order and nothing is held | ENT-09, R1 |
| At the name, the number or the amount, if it does not pass: which field is wrong and what the bank accepts there | Corrects it | The name and the number are used together | ENT-09, ENT-08, NTC-03 |
| If the account that pays cannot be used: the text of **Refusal** in [[Payment-Notices]] for this result. For a blocked account it is the first text of **What the customer is told** in [[Payment-Checks]], whatever the ground is | Contacts the bank | No screen, code or empty field shows a ground | ACC-01, NTC-03, SEE-05 |
| If the payment is not offered or not possible at the moment: that fact, and another service only if it is open | Stops or tries later | No other service takes its place without a new choice | R1, R6 |

The payer types *50*, *50.0* or *50.00* for the same amount. *1.000* is refused and never read as one thousand. If the screen accepts a comma or spaces, it shows the full amount before the authorisation. There is no scheduled payment. There is also no field for a text to the payee, no saved payee and no button that copies an earlier payment, see **What this text adds** in [[First-Release-Behaviour]].

### C4. Result of the name check

The check starts by itself as soon as the name and the number are there and the route is open. It is free. The payer waits at most five seconds.

| Result | Sees | Does | Rules |
|---|---|---|---|
| Match | That name and number belong together | Continues or stops | VOP-01 |
| Almost | The name that the other bank returned, that the money may go to somebody else, and what going on means for liability and a refund | Takes over the returned name, corrects the entry, continues or stops | VOP-02, ENT-07 |
| No match | The same warning, and no other name | Corrects the entry, continues or stops | VOP-03, ENT-07 |
| Not checked | That the name is not verified, and why if this is known, for example that the other bank holds no open account with this number. That the money may go to somebody else. Nothing that says that going on weakens the payer's rights | Asks again, continues or stops | VOP-04 |

- The payer can always go on. No result promises or excludes a refund.
- A new name or number starts a new check. A new amount does not.
- If two different answers come in time, neither counts. The result becomes *not checked*, also if another one was shown, and the payer chooses again (NCK-03).
- After a report about the key of the bank that answered, each check that is not yet authorised ends. The payer needs a new one, and it gives *not checked* until the end of the run (NCK-03).

### C5. Look and confirm

| Sees | Does | Then | Rules |
|---|---|---|---|
| Both parties: the own account, the name as entered, the number, the result of the check with its text | Goes back to C3 to change something | A change starts a new display | NTC-01 |
| The amount and the charges, €0.00 | | | NTC-01 |
| The day on which the order counts as received and the latest day of arrival, as dates, for an order placed before 16:00 and for one placed later | If a date is no longer right, looks at the new ones first | | NTC-01, SCT-01, SCT-02 |
| Until when the payer can ask to withdraw. An order placed on an open day before 16:00 cannot be withdrawn by the payer alone | Confirms with both elements. The confirmation is bound to the account, the payee, the amount and the service | The order reaches the bank with a key that the software makes. The answer is one of the rows in the next table | NTC-01, CFG-05, MSG-02 |

| Answer after the confirmation | Sees |
|---|---|
| Accepted | The first notice, see C7, and the payment in C6 |
| Refused | The text of **Refusal** in [[Payment-Notices]] for this result. It names the reason, how to correct it and that no money left the account. The same words lie in the mailbox |
| Refused or ended because of a check, a block or a restriction | Only the first text of **What the customer is told** in [[Payment-Checks]], with the reference and the order. No reason and nothing on how to correct it |
| No right to the account | The text for FORBIDDEN. Only the screen shows it, and no notice follows. It says that this attempt did nothing and that an earlier order may exist |
| Other terms under a key that was used before | That an order with this key exists, with its reference and state, and that this one did nothing |
| Still being decided | “We are still deciding on this order. It may still be paid” |
| No answer reached the screen, or the bank cannot write its records | That the order may still pay, and a way to look it up in C2. Trying again on the same screen sends the same order with the same key and never a second one. The key survives a reload of the screen, see **What this text adds** in [[First-Release-Behaviour]] |

To pay after a final refusal the payer starts again at C3, with a new check, a new confirmation and a new key.

### C6. One payment

It shows the reference, the payee as entered, the number, the amount, the charges, the time at which it was placed, the day of receipt, the latest day, the state with its time and what happened to the money. State and money stand apart. The words are those of **Words for a payment** in [[Payment-View]]. In the four runs they are:

| Moment | State | Money |
|---|---|---|
| Accepted, not sent | “Not executed yet” | “Held for this payment” €50 |
| Sent, no proven result | “Sent. The result is not known yet” | “Debited on” the day |
| Settled | “The bank of the payee has the money”, with the time of the settlement | “Debited on” the day |
| Rejected | “Did not take place”, with “The payment could not be carried out between the banks” | “Debited on” the day, and “Credited on” the day with €50.00 and that it came from the bank |

| The holder asks here | What the bank does | Rules |
|---|---|---|
| Where the money is | Starts a free trace at once, also if it was already asking for itself, and answers | SCT-14, REC-05 |
| To withdraw the order | Shows at once that it has the request, and what follows from it | SCT-02, NTC-02 |
| For the money back after the sending | Records it and gives it to a person | HND-01 |
| To report a payment that was not ordered | Records it at once and checks who reports. The refund does not wait for a decision under HND-02 | EXC-07 |

Each request is recorded with its time, and the holder gets a receipt (CFG-05). Only a withdrawal that arrives before the sending can stop an order, and only for an order under SCT-02. The page never says that the payee was credited and never asks the payer to order again.

### C7. Mailbox

| Sees | Does | Then | Rules |
|---|---|---|---|
| All notices, newest first, with date and subject | Opens, keeps or copies one | A notice cannot be changed or removed, also not by the bank. It stays for five years | NTC-05 |
| A new notice that names a wrong one | Reads both | The wrong one stays | NTC-06 |
| The contract | Opens or keeps a copy, free of charge | | INF-01 |

With each notice an e-mail says that something new is there. It names no amount, no other person and no account.

### C8. What the customers get to read in the runs

| Event | Who | Text holds | Rules |
|---|---|---|---|
| Accepted | Payer | Reference, payee as entered, number, €50.00, charges €0.00, time placed, day of receipt, latest day, that the amount is held at that time | NTC-02 |
| Sent | Payer | The same reference, payee and number, €50.00 debited, charges, value date, that the result is not known yet | NTC-02 |
| Settled | Payer | No notice. C6 shows it | NTC-02 |
| Rejected and credited | Payer | Reference, payee as entered, number, that the payment did not take place, “The payment could not be carried out between the banks”, €50.00 credited with the value date of the debit | NTC-02 |
| Credited | Payee | Reference, name of the payer as received, €50.00, charges €0.00, value date | NTC-04 |

- Acceptance and sending are two events and give two notices, also if they come one directly after the other.
- If the name check found a difference or gave no answer, each notice to the payer says so.
- If a check that was shown may have been wrong because a key was reported, the payer is told at once (NCK-03).

### Without a screen

| What | How | Rules |
|---|---|---|
| Become a customer and get the contract | At the bank with an operator, B3 | CUS-01, CUS-02, INF-01 |
| Get a login | In person, B4 | CUS-03, CUS-04 |
| Report a lost, stolen or known login | By telephone or at the bank, at any hour and free of charge. The bank blocks first and checks afterwards. The reporter gets a confirmation with the time, and the holder a proof of it on request for 18 months | CUS-06 |
| Hear that the bank blocked a login by itself | By letter or telephone, with the reason, unless that would endanger security or the law forbids it | CUS-06 |
| End a block whose ground was wrong or has ended | By telephone or at the bank, at any hour. After a call the bank calls back at a number that it had before the block and checks that it speaks to the holder. Two people end the block, and the same login works again | CUS-06 |
| Get a new login | In person. Until then the holder cannot order, and notices come by letter. After a block only for wrong attempts the device can stay, and the holder chooses a new secret | CUS-06 |
| Complain, report a death or say that a text was wrong | By telephone, by letter or at the bank. The bank gives a case number and says what happens next. Somebody without a right learns nothing about the account | HND-01 |

## Screens of the staff of a bank

Each person signs in with an own login of this bank and both elements. The session ends after five minutes without activity, as for a customer. After five wrong attempts in a row the login is blocked for one hour and operations are alerted. After five more it is blocked until two people end the block (CUS-05). A person sees only the screens of the own role. Whoever is a recipient of alerts also has the first row of B5, with no more of an alert than the role may see. The people of the service sign in in the same way. The list of the first people of the service is part of the run.

### B1. Set-up and settings, for administrators and reserve approvers

A reserve approver acts only where a rule names one: for the first appointments, and in place of a second administrator if none can act. The person who approves is never the one who proposed or the one who gets the right.

| Sees | Does | Then | Rules |
|---|---|---|---|
| On an empty bank only a field for the single-use proof. Without it nothing about the bank | Enters the proof, the link to the identity provider and the identifiers of the first administrator and both reserve approvers, then signs in through the link | The proof is void. If the sign-in fails, nothing is kept | SYS-01 |
| Whether the last decision maker has checked the identifiers. That person enters the result in the outside record, and this screen only shows it | Proposes the second administrator | A reserve approver approves both. If one identifier is wrong, everything done so far is void | SYS-01 |
| Each step that the first administrator did alone, marked | The second administrator approves it before the opening | A key, an administrator and a reserve approver are never named by one person | SYS-01 |
| The version of the settings in force, the next one and all earlier ones | Proposes a version, a right or its removal, or approves a proposal of somebody else | It starts at its approval or later. A version that was in force is never edited | SYS-02, CFG-01 |
| Every right with its last review | Confirms it or proposes its removal, which somebody else approves | A right that nobody confirms in time is suspended | SYS-02 |
| The keys of the bank and of the other sides: owner, link, fingerprint, start, end, who confirmed | Proposes, approves, compares or confirms one. The secret part is never shown | A key counts only after two people on each side have confirmed it | KEY-01, KEY-02 |
| Each link with its state and its last check | Decides on a link check with a second person and records the result | | LAU-04, NCK-04 |
| A button to suspend a right, a product or the whole bank | Uses it alone | It works at once. Ending it needs two people. Another administrator or a reserve approver reviews it by the end of the next business day | SYS-02, LAU-05 |

They see no account, order, notice or case (SEE-01).

### B2. Opening and joining, for administrators

| Sees | Does | Then | Rules |
|---|---|---|---|
| The nine points of **What must be there** in [[Bank-Start]], each with *recorded* or *missing* and what is missing | Works on the missing ones | | LAU-01 |
| The facts of the joining: names, IDs, addresses, fingerprints, contacts, message version, calendar, directions, own opening position, start as one instant | Compares them over the second path and confirms, as one of two people | The start counts only when all three sides have confirmed the same facts. A difference is shown to all three | LAU-02 |
| The same for the check link, only between the two banks and with its own start | Confirms, as one of two people | Until this link has started, the flag for sending to the other bank stays off | NCK-04 |
| The own flags and those of the other bank, each with the time from which it counts, who told it and who confirmed | Proposes or approves that an own flag goes off, for a time that has not passed. The bank tells the service and the other bank before that time. Confirms the word of the other bank | A flag that goes off needs no agreement of the others. It is off for them from the time that was named, or from the word if that comes later. To switch it on again all three sides confirm one time | SYS-02, LAU-02, CFG-02 |
| The steps of the rehearsal in each direction, every try as passed or not with its cause, and what the other sides recorded. No account and no payment | Confirms, as one of two people, the direction, release and message version that passed | A step that only one side can show is not passed | LAU-03 |
| That everything is there | Confirms an instant for the opening, as one of two people | At that instant the software tests all nine points again and opens, or stays closed and names what is missing | LAU-01 |
| Open, closed or suspended, since when, and whether the others have confirmed the word of it | If a word did not come through, asks an operator to confirm it over the second path | | LAU-05 |
| After a start, one of four results. *The same*, or only the number of the start differs: the bank goes on. *The store holds more events*: they are entered outside first, and the bank goes on. *One record cannot be read*: the bank stays closed and tries again. *Anything else*: the store is old or damaged, and the bank stays closed | Only for the last result: two people record the finding and the last proven time | The last decision maker, the service and the other bank are told | LAU-06 |

### B3. Admission, for two operators with the right to admit

| Sees | Does | Then | Rules |
|---|---|---|---|
| The fields of **What the run declares** in [[First-Customers]] | The first enters them | | CUS-01 |
| The entry beside the declaration of the run | The second confirms or refuses. Nobody confirms an own entry | The bank compares the name with the freeze lists and records the version | CUS-01, SUS-01 |
| That the person is admitted, or that nobody is admitted and a case is open | Tells the person only that the bank cannot open the account now | | CUS-01 |
| The contract, its version and when it was handed over | Records the acceptance | One account opens in one step, with €0. The number is shown only now | CUS-02, INF-01 |

### B4. Login visit, for an operator with the right to admit

| Sees | Does | Then | Rules |
|---|---|---|---|
| The record of the holder and the document that the declaration names | Compares both with the person. With a doubt ends the visit | A case opens, and nothing is handed over | CUS-03 |
| That a device was linked and a secret was chosen, never the secret | Lets the person do both alone | | CUS-03 |
| Whether the account is open, no other login is active and no doubt is recorded | Starts the activation | The login works only after the record is stored. A letter tells the holder when and where it was activated | CUS-04 |
| A report about a login | Records it with its time and the time that the reporter names, and blocks at once | All sessions of this login end. Orders of that time wait, and a case opens | CUS-06 |
| For the operator who is assigned to the case of this login: the orders that wait because of the report | Asks the holder which ones are theirs, by letter or telephone, never through the login or by contact data that was changed since that time | A denied one ends or is refunded under its rule | CUS-06 |
| A block, its ground and whether the ground has ended. The waiting orders only for the assigned operator and a second one whom the owner of the case adds | These two people end it at once if the ground was wrong or has ended and nobody else can know the login. They record that no doubt about the waiting orders is left | The same login works again, and the orders go on if there is time | CUS-06 |

### B5. Work list and alerts, for operators and every other recipient of an alert

| Sees | Does | Then | Rules |
|---|---|---|---|
| Alerts sent to this person, with age and the limit that is running | Confirms the receipt, becomes the owner, adds another operator, records the resolution with its evidence | A confirmation only starts the next limit. If a limit passes, the next person gets the alert. It ends when its fault or item has ended | OPS-03, CFG-05 |
| A form for an event: what happened, who reports it, when the bank learned of it, the account, order or login that it names | Records it, also without proof | An event with a full rule follows this rule: a login CUS-06, a key of the check link NCK-03, a denied payment EXC-07. For every other one the software opens one case, stops what the table in [[Handed-Over-Cases]] names, gives a case number and calls the decision maker | HND-01 |
| An employee whose login is blocked after ten wrong attempts | Two people end the block | The login works again | CUS-05 |
| Cases and tasks that are assigned to this person, with the earliest date by which something is due | Opens one | B6 for a payment | CFG-05, HND-02, BOK-08 |
| The own dated steps, each with its last time. The people whom [[Bank-Day]] names see all of them. For a restricted ground there is only a case number and the next time | Does the step under its rule | | BOK-08 |
| On an open day the eight questions of **Start of the day** in [[Bank-Day]], until all are answered | A declared person records each answer. Compliance answers yes or no to the one on names | After 10:00 a missing start is overdue. A bad answer becomes an item with an owner. Payments do not wait for it | BOK-05 |
| A statement of the service that is missing, each question for it and whether its arrival is proven | After a proven arrival decides whether to ask again | | SVC-07, MSG-05 |
| A login with more than ten checks of a name in 24 hours that led to no order, or a word of the other bank about many questions for one number | A named operator decides on the same day whether the login is misused. For many questions of the other bank an operator tells it once for that day by the recorded contact | The checks still run, and the payer sees their results | NCK-05 |
| After a report about a key of the check link: the checks made with it and the payments that followed, or the names that were given | Tells the other bank at once by the recorded contact. Reads the list on the same day. Decides by the end of the next business day whether a check that led to a wrong payee counts as not done | Each payer concerned is told | NCK-03 |

### B6. Case of a payment, for the operator to whom it is assigned

This is the screen of the operator task.

| Sees | Does | Then | Rules |
|---|---|---|---|
| The case number and the payment: reference, both parties, amount, state, times, last window, the first instant after the last day (B). Nothing about a ground of a check | Reads | Each access is recorded | SEE-01, SEE-04, OPS-05 |
| Each question that was asked, its ID, whether its arrival is proven, and each answer with its time | Requests one linked question when the task is due: an earlier question has arrived and brought no result, or its arrival stays uncertain and the service does not remove duplicates. While the arrival of a linked question is not proven, no other is requested. If it brings no result either, the next task comes at the next due time | The software sends it and shows the answer | SCT-21, MSG-05 |
| The answer, beside the entry of the service for this item | Reads | The software follows the table of answers in [[Ordinary-Transfers]]. *Settled* with an entry that agrees, *rejected* and *cancelled* are booked. *Waiting*, *isolated* and *no such item* are recorded and book nothing. Only a contradiction goes to REC-07 | SCT-21, SCT-05, SCT-04, REC-07 |
| What is proven, by which record, and what is not | Proposes a finding, which is the report of the task: *settled*, *rejected*, *cancelled* or *not known*, with the record that proves it | It is stored with the case and changes no state. The four results are an addition of this text | CFG-05, OPS-04 |
| After a proven rejection or cancellation, or an order that never left: the review of what the bank owes the payer, with the facts, times and what the payer was told | Proposes a finding: whether anything more is owed, why and since when. Another assigned operator confirms or refuses it | It is assessed again at each new fact. A finding that more is owed pays nothing and stays an open item | CFG-05, SCT-04, SCT-14 |
| That nobody can solve the case, or that it needs somebody else | Escalates | The next person gets it. The dates stay | CFG-05, HND-02 |
| An own instruction that the service has isolated, beside what the bank stored | Two operators confirm to the service over the second path whether it is genuine | | KEY-03 |
| Of the balance only what the case needs | | | SEE-01 |
| For an isolated message: its bytes, sender, time and reason | Proposes a finding with its evidence, or confirms one of somebody else | The software carries out the end of **Life of an isolated message** in [[Message-Contracts]] | MSG-09, KEY-03 |
| After a report about a key between the bank and the service: the list of the service with each item that carries the key, beside what the bank stored or booked | Two operators record for each line whether it is genuine, forged or cannot be said, and tell the service over the second path | A forged original that waits is cancelled. A Return cannot be. Everything else follows [[Stolen-Key-Stop]] | STK-01 |

There is no button to send a payment again, to book, to give money back, to change an order or to close the case without a result. A request for one is refused and recorded.

### B7. Checks, for compliance

| Sees | Does | Then | Rules |
|---|---|---|---|
| The daily comparison of customers with the freeze lists: version, time, whether it is complete | Settles each alert on the same day | | SUS-01 |
| For each assigned alert: the payment, both parties, its state and times, what of the account the check needs, and the restricted record | Disproves or confirms it with the reason, or records a suspicion. A sign of crime money on an order is decided at the latest 30 minutes before the last window. At FR an unusual order leads to a question to the customer, which names no check | The order or the money goes on or stays, as [[Payment-Checks]] says | SEE-01, CHK-03 to CHK-05, CHK-10 to CHK-12 |
| A suspicion, its report and the proof that the report arrived | Sends the report. If the unit is silent, two people decide at the latest 30 minutes before the last window whether to send or to refuse, and record why | Nothing is sent before the arrival is proven. An order that may go is sent one minute before the last window and not earlier. A decision after that moment still counts if the order can be sent by the last window. An instruction of the unit is followed | CHK-06, CHK-08 |
| An opposition of the unit with its dates | Enters it | The hold stays as long as it lasts | CHK-07 |
| An alert on a name that is still open at the end of the day | Asks the authority on the next business day and every fifth one after it. A second person reviews it every tenth. After a confirmed name two people check whether the payer is linked to it | Time alone clears nothing | CHK-04 |

In the four runs no check ends with an alert. The screen is still needed, because a check that does not work or an alert must have somewhere to go. Nobody else sees the ground.

### B8. Books and cut, for the close operator, the reviewer and those who confirm first money

| Sees | Does | Then | Rules |
|---|---|---|---|
| For each cut: every comparison of **What must agree** in [[Bank-Day]], each line without a partner, all open items. Of a restricted item only the amount, the age and a case number | The close operator proposes *agreed*, *with differences* or *not proven* | | BOK-04, BOK-06 |
| The proposal and the evidence | The reviewer accepts it or sends it back by the end of the next open day. The reviewer is not the close operator, has proposed no correction and has confirmed no first money of this cut | The accepted result is never changed. What is learned later is added | BOK-06, BOK-07 |
| The free money, the low mark and the alert below it | | It stops no order | BOK-09, BOK-10 |
| A wrong booking | One person proposes a correction, another confirms it, but not the close operator who explained the difference. None takes money from a customer | | BOK-02 |

The first money of a customer is confirmed here by the two people whom the run names, one after the other. They see only the declared ID, account, amount and time. For the low mark one person proposes the amount and another confirms it. They see only the free money and the mark (BOK-03, BOK-10). Whoever is also the last decision maker reads what **People** in [[Bank-Day]] allows for a cut.

### B9. Decisions, for the last decision maker, the deputy and the decision maker of a case

For a case under HND-01 nobody here gets a view of the account or the payment. An assigned operator puts the facts that the decision needs in the case as a proposed finding. For a cut they may read what **People** in [[Bank-Day]] allows.

| Sees | Does | Then | Rules |
|---|---|---|---|
| Cases under HND-01, also what the bank owes while no result is proven: the event, its source, what was stopped, what goes on, the earliest date | Decides only what an approved rule or the table of dates allows, with the facts and the reason. Nobody decides an own case. A decision that takes money from a customer needs a second person | What was stopped goes on or ends. The deputy is called one business day before a date | HND-01, HND-02, HND-03, SCT-07 |
| The identifiers of the first administrator and both reserve approvers beside the written appointment. This stands in the outside record and not in a screen that the first administrator could open or change | The last decision maker checks each identifier there | Nobody can approve before this | SYS-01 |
| A closing after the opening, with its length | After the declared time decides what happens next and tells the customers. Looks again on every open day | | LAU-05 |
| A cut that is not proven or has no accepted result three open days after its due day | Records the cause and what is done | | BOK-07 |

### B10. Records, for the auditor

The auditor sees the alerts that a rule names and nothing else, and changes nothing. Each access and each refusal is recorded (OPS-04, OPS-05). The judge has no screen and no login. It reads the records where they are stored, which is an addition of this text.

## The program interface

Banks and service offer the actions of B1 to B9 and V1 to V5 by program. For each action it gives the same facts, asks for the same confirmation of a second person and refuses in the same cases as the screen. The check of identifiers in B9 is not in it. An agent works in the session of one operator and can do what this operator can do. It cannot confirm what the same login proposed. Each action is recorded with the login and the mark *by program*. Customers have no program interface.

## Screens of the service

The three people of the service work for no bank. They never see a balance of a customer. They see the content of an item only in V3.

| Screen | Sees | Does | Rules |
|---|---|---|---|
| V1. Start and members | Each item of **The start** in [[Service-Setup]], *confirmed* or *missing*. The list of banks with their direction, version, time and flags | Two people confirm the opening, an entry, a new time and the steps of the rehearsal. The software or one person enters the word of a bank that it opens, closes or switches a flag off. For a reason of security two of them switch a flag off, record the reason and tell both banks at once over the second path | SVC-01, SVC-02, LAU-02, LAU-03, LAU-05 |
| V2. Items and passes | Each item with its receipt, place, last window and result, each pass, both positions | Nothing. No person moves an item or money | CLR-01 to CLR-08 |
| V3. Isolated messages | The bytes, the sender, the reason, the last window of the item | One proposes a finding and another confirms it. The third person is called one hour before the last window, or at once if less than an hour is left | SVC-04, CLR-05 |
| V3. Reported key | The report, the list of what the key signed, what the bank said about each line | One person records a report, and the key stops at once. Two give the list to the owner within 30 minutes, record what two operators of the bank say, and end the stop only with both proofs. While the key of the service is stopped, two people tell the bank its results over the second path | STK-01 |
| V4. Store and end | The last start, the numbers in the store and in the second place, notices without proven delivery | Two people record that a store is lost and tell the banks, or confirm the last statement of the run | SVC-03, SVC-05 |
| V5. Alerts | The same as B5 shows of an alert, for example a notice whose arrival is not proven | Confirms the receipt and records the resolution. The three are called in a fixed order | OPS-03 |

Two people of the service also confirm keys and the link checks, as B1 describes for a bank (KEY-01, KEY-02, LAU-04).
