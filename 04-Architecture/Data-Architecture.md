# Data architecture

Proposed on 31 December 2026 · Part of the new version of the technical design of [[First-Release]], after [[API-Contract]]. It lets nobody build.

This note says who owns which data, how it moves, how it is stored and how it ends. [[First-Release-Data]] still says what each table holds, which states exist and what counts together. That note was accepted and stays. What is added here is the form in PostgreSQL, the way of the batch jobs, copies, changes of the tables, and the test of a core of them.

## One owner for each fact

| Fact | Owner | Others get it by |
|---|---|---|
| Money of a customer, bookings | The bank program of that bank | The API, a job that reads, the events |
| What happened, in order | The events in the store, and the same events in the outside record | Reading. The recorder copies, nobody edits |
| Result of an item, position of a bank | The clearing service | A signed message |
| Name behind an account number | The bank that holds the account | The check link, one question at a time |
| Whether a sign-in was right | The provider | A proof for one use |
| Settings in force | The bank program | The API, by version |
| Secret keys | The signer | Nobody |
| What happened while the store was down | The desk, until the bank program has entered it | The hand-over at a start |
| Time | The clock of the lab | Asking |
| Telemetry | Nobody. It is a help and no record | See [[Observability-Architecture]] |

No fact has two owners. A copy says from where it comes and how far it reaches.

## The stores

| Store | Users of the database | Holds | Other ways in |
|---|---|---|---|
| `store-db` | `bank_app` writes. `bank_record`, for the recorder, reads the events. `bank_job`, for the worker, reads only the columns that its jobs need: no session, call or consent, and of an event not who caused it. `bank_judge`, for the reader of the judge, reads everything except what proves a login. `bank_remove` reads the periods and calls the functions that delete. `bank_change` makes and changes tables, only while the bank stands still. The keeper only makes the users | Everything of [[First-Release-Data]] | None |
| `record-db` | `recorder` adds. `record_read` reads. `record_remove` deletes | Events, numbers of the starts, the result of the first check of people | None |
| `desk-db` | `desk_app` writes. `desk_read` and `desk_remove` as above | Lines of the desk, the outage record, the list for the removers | None |

Each is a PostgreSQL server of its own with its own files, passwords and keeper. No program holds the password of a keeper. Each program gets its password as a file and connects with TLS.

**The place of the signer** is no database. It is a folder on the disk that only `signer` can read and write, with the secret part of each key and the highest number of a start, as [[First-Release-Data]] says. No copy ever takes this folder, because KEY-01 forbids a secret part in a readable copy. If a secret part is lost, nothing brings it back. KEY-01 then asks for a new key, and a new key needs a new link check, which this release does not offer during a run (LAU-04). So nothing more leaves on this link. If only the number of the start is lost, `signer` signs nothing until `bank` has given it a new one.

## How data is stored

| Kind | Form | Why |
|---|---|---|
| Money | A whole number of cents, `bigint`, never below zero in a line | No fraction can arise |
| Time | Milliseconds since 1970 in UTC, `bigint`, given by the program | The database would otherwise offer its own clock. No column has a time that the database fills in |
| Day | `date`, worked out by the program with the time zone of the bank | The version of the time zone data is part of the release |
| ID | Text that says nothing, with a short prefix for people, such as `pay_`. 128 random bits | An ID made from the time would tell when something happened |
| What was entered | Text exactly as typed, beside the understood value | A refusal has to be given again |
| Message | Its bytes as they were signed | A text that is written anew has another signature |
| State | Text with a list of allowed values | A person can read it, and the database refuses another word |
| Event | Its exact text in JSON, as bytes. The columns beside it only help to find it | Each table must be made again from the events alone, and a text that is written anew could have another check value |
| Token, code, cookie, value that has to come back | Only its SHA256 | Whoever reads the store cannot use it |

Tables lie in schemas by subject: `books`, `payments`, `messages`, `evidence`, `work`, `people`, and then `customers`, `checks`, `cases`, `notices`, `settings` and `keys`. A table marked **A** in [[First-Release-Data]] has no right to change for `bank_app`. In a table marked **S** only the named columns can change, and each row counts its states in `state_number`, which is the `ETag` of the API.

## What comes in addition to First-Release-Data

The accepted note does not know a program of a customer. These tables are new, stand in the core below, and go to the owner with [[Platform-Changes]]:

| Table | Holds | Ends |
|---|---|---|
| Prepared payments | The draft as entered, who prepared it, the order key, the session in which the person opened it, the check that counts | 24 hours after the last change, unless it was ordered. That is a value for the owner |
| Terms | What the page showed, with its check value | With its prepared payment, or with the order |
| Consents | The terms, the session, what came back, the ID of the proof | The same |
| Received payments | Amount, settlement ID, both parties of a payment that arrived | With the payment |
| Calls | For each person and call ID the content as a check value, and the answer, also a refusal by a rule. A call that ended before the rule is not here | With the event of the call |
| Sign-ins | What a program asked for, the choice of the person, the code for one use | With the session. An unused one after 15 minutes |
| Sessions, new columns | Level, *by agent*, the latest end | As before |

*Ends* means that the content may go. The records of a run are then kept as [[First-Run-Values]] says for every record.

## What an event says, and what it never says

The content of every event begins with the ID of the run, the party, its number, its ID and its kind. A real bank has the ID of its installation in place of a run. The store holds run and party in one row that `setup` writes once, and it refuses an event that names others. [[First-Release-Data]] and OPS-01 ask for both, and nobody can add them later, because the chain covers the content.

Each table can be made again from the events, except the four technical values of [[First-Release-Data]] and these fields, which never enter an event:

- the ID of a proof of the provider
- the check value of a token, a code, a cookie or a value that has to come back, and the `code_challenge` of a program

The judge and the worker can read the content of events, and a content that stands in the chain cannot be cleaned. In place of a used proof the event names the consent or the sign-in that it belonged to, and that this one is used. If the tables are made again from the events, every session and every sign-in or consent that was still open has therefore ended. Its proof can then open nothing, and the people sign in again. The schema of each kind of event leaves these fields out, and a test looks for them in every stored event.

## The check value of an event

The form has a number, so that it can change later. Form 1 is SHA256 over these bytes, one after another:

1. the form as one byte, `01`
2. the 32 bytes of the check value before it, or 32 zero bytes for the first event
3. the number as eight bytes, the highest first
4. SHA256 of the event ID in UTF-8
5. SHA256 of the content, which is the exact stored text in UTF-8

An example, worked out alike by a program in Python and by the database: the first event has the ID `evt_1` and the content `{"run":"run_1","party":"BE","number":1,"eventId":"evt_1","kind":"bank-opened"}`. SHA256 of the content is `3a8ad3cc63582d97d1259f2dd5c7c9cb5c5042f5bb563ac10ab05b364e91eaeb`, and the check value is `b84084153497110cfe5781a33d4b2e7d141fc2bdca4462bc9b28b9ea7ebb2e65`.

The recorder copies the bytes and works out the value again. When the content is removed, number, ID, form and the check values stay, so the chain can still be tested.

## What the database refuses, tried

[bank-store.core.v1.sql](contracts/bank-store.core.v1.sql) holds the tables of one payment with these guards. Its head lists what is left out on purpose. The builders take it as it is, and write the other tables in the same form. [bank-store.core.v1.test.sql](contracts/bank-store.core.v1.test.sql) holds the tries. The builders run them at each change and add to them.

On 31 December 2026 both ran on PostgreSQL 16, because no server of version 18 was at hand. The file uses nothing that is new in 17 or 18, but the test has to run again on 18. 19 right steps passed, from the opening position to a payment that was sent, settled and refunded, one that arrived over suspense, a corrected booking, a settlement before its cover and the removal of an event. 64 wrong ones were refused, each with the code of its own reason:

- *Once.* A second first money for one account, also under another ID. A second debit, settlement of a payment, arrival of a payment, hold, instruction or booking of one ID from outside. A booking no longer counts if a correction undoes it whole, so the right one can follow. A correction of a part frees nothing, and one that is itself corrected frees nothing any more.
- *One entry, one order.* A second order from one prepared payment, an order key used again, a consent that would count twice. Such an order can be recorded as refused.
- *Complete.* A step without the payment or the ID from outside that it needs, a line on the payable, suspense, exposure or a former holder without its item, a line that does not name the payment of its booking, money for a customer without a payment outside the few steps that have none, a correction that names another payment, a booking whose lines are missing or do not add up, money for an unknown payment.
- *Never below zero.* A customer and every single item, also if its account as a whole is above zero. The settlement account may go below zero, because a proven settlement has to be booked even if its cover is booked later. The program raises an alert then. The position that may not be below zero is the one at the service.
- *Not too much.* For one payment the payer never gets back more than was debited, and the payee never more than arrived, whatever the booking is called and also if it goes to a former holder.
- *Events.* A number that skips one or was used, a broken chain, a wrong check value, a content that names another number, run or party.
- *Unchanged.* A booking, an event, the amount of an order, a message, the last number.
- *Messages and sessions.* A delivery without a signature, an isolated message without a reason, an agent in a session of a screen, a session of a program without a latest end.
- *Users.* The worker at a session, at the consent of an order and at the person behind an event, the recorder at an order, the judge at a proof.
- *Removal.* Before its end, during a hold, with a list that is too old, or by the bank program.

The guards do not test whether a step uses the accounts that **Usual bookings** in [[Bank-Day]] names. The tests of `domain` do.

The guards read all lines of an account each time. With two customers that costs nothing. With many it would, and a stored balance with its own proof would take its place.

## How a change is written

1. The step waits in one queue inside the bank program, before it opens a transaction. One step of a party runs at a time. In the review of this design steps that began together and waited in PostgreSQL failed about half the time under full load, because a *serializable* transaction that waited for a row is rolled back when the other one changes it.
2. The program opens a transaction in the mode *serializable* and locks the one row with the last number.
3. It reads what it needs, decides, and writes the change, the event with the next number, the messages and the due steps.
4. It commits. If PostgreSQL still asks to repeat the transaction, it starts again from step 2, at most five times. Nothing left the program before.
5. It leaves the queue, waits until the recorder says that the event stands outside, and only then answers, shows or sends. How far the outside record is stands in a row of its own, so this wait blocks nobody.

**What a person reads is a step too.** [[First-Release-Interface]] asks for an event for each call that shows something and for each refusal. Such a call goes through the same five steps. It reads and writes its event in one transaction, so an amount and the held amounts beside it always fit. A call that cannot be read as a call, and one of a program inside the party, is no event.

*Proposed exception.* An open page asks again every few seconds. A call with `Bank-Background: true` is an event only if it shows something that this session has not been shown yet. Otherwise the record would fill with repeats, and two equal runs would differ. This changes an accepted sentence and goes to the owner in [[Platform-Changes]].

## Batch jobs

[[Platform-Architecture]] says why a job is a due step. Here is its course:

| Step | Who | What |
|---|---|---|
| 1 | `bank` | At its time it takes the due step, freezes the number of the last event that the job covers, and gives it the state *given to the worker* |
| 2 | `worker` | Asks for a job, gets kind, ID, day, that number and the version of the settings |
| 3 | `worker` | Reads through `bank_job`, only what the events up to that number made |
| 4 | `worker` | Returns the result with the job ID and a check value |
| 5 | `bank` | Tests the form, that the job is still open and that the rule allows the result. For a comparison of the books it works out the totals again itself, because a wrong *agrees* passes a test of the form. Stores result, event and what follows from it, such as an alert or an item with an owner, in one transaction |

- *Twice.* The same result again gets the recorded answer. Another result for a job that is done is refused, with an alert.
- *Stopped in the middle.* The job is given out again after the worker connects anew, or after a declared real time without an answer. The clock treats this as a program that hangs ([[First-Release-Architecture]]).
- *Several at one instant.* They run in the order of their rule numbers, one after another.
- *Read the past.* A job must be able to see the store as it was at an event number. Bookings, events and messages are only added, so this is a filter. For a state that changes the job uses the values in the events and not the present row.
- *Nothing found* is a result too, with the number of things that were looked at. A job that did not run must not look like one that found nothing.

| Job | Reads | Returns |
|---|---|---|
| Start of the day (BOK-05) | Open cuts, items, due steps, health | The facts for the eight questions. People still answer them |
| Comparison of a cut (BOK-04, BOK-06, BOK-07) | The frozen cut, bookings, items, the statement of the service | Each comparison of **What must agree** in [[Bank-Day]], each line without a partner |
| Comparison of customers (SUS-01) | Customers and one version of a freeze list, every day | Each possible match, the count, whether all were compared |
| Retention (OPS-05) | Periods and holds | The list for the removers. It deletes nothing |

**A cut has two moments.** At midnight of every calendar day `bank` itself freezes it in one transaction: the number of the last event of the day, the balances and the open items. The comparison is a job of its own that starts when the statement of the service is there, or when it is late. It has its own last event, because the statement arrives after the freeze.

**What stays in the bank program.** Work of each minute does not go to the worker: overdue items, signs of life, gaps in the events and missing answers (OPS-03, OPS-04, OPS-07, SVC-07, SCT-21). If the worker hangs, `bank` must notice it, so it cannot rest on the worker.

**Files of payments** come with a later release. Then a job kind makes the bytes of the file from stored payments, `bank` tests that each payment is in exactly one file, and the file leaves as a message with its own ID. The rules for it do not exist yet, see [[Platform-Architecture]].

## Personal data

| Class | Examples | Where it may be | Never |
|---|---|---|---|
| Secret | Keys, passwords, tokens, elements and codes of a sign-in | Signer, provider, secret files, the memory of a program | In a store, an event, a log, an address |
| Restricted | Grounds of a check, reports to an authority | The tables of compliance and the same part of the outside record | In a case, a notice, telemetry |
| Personal | Names, account numbers, addresses, amounts with a person, texts that somebody wrote | Store, outside record, desk, messages, screens | In telemetry, addresses of the API, file names, the logs of PostgreSQL and nginx |
| Technical | Opaque IDs, event numbers, kinds, times, counts | Everywhere | |

Everything in a run is made up. The classes are kept all the same, because a design that leaks made-up names would leak real ones.

## The end of data

[[First-Run-Values]] and **Removal** in [[First-Release-Data]] say when. In the form of this note:

1. The job *retention* works out what has expired. `bank` stores the list with an event of its own, and the list carries the number of this event. So it reaches the last event, although storing it makes one. `bank` gives it to the desk.
2. A remover reads the list there. In the store it calls one function for each kind of record. The function tests that no event has come since, that the period has ended and that nothing holds the record. Otherwise it refuses, and a new list is made.
3. The function empties the content. Of an event the number, ID, form and check values stay. The remover has no other right to change anything.
4. It leaves its line at the desk.

The function for events was tried. Those for the other kinds of records follow its form.

## Copies

A copy of a store is made by its keeper with the tools of PostgreSQL, at the times that a run declares, and is tested by putting it back in an empty server. It never holds the folder of `signer` or the folder of the secrets. LAU-06 decides whether a bank may start with it. A real bank would need a constant copy at a second place, and rules on how much it may lose. This release has none, and says so.

## Changing the tables

- Each change is a numbered file that `setup` runs once, as `bank_change`, and records with its check value. A file that was released is never edited.
- After the first release a change comes in two steps: first add what is new, and take away what is old only in a later release.
- Each release names the lowest and the highest version of the store with which it works. The bank program does not start with any other. Going back is allowed only within these, and only as SYS-07 in [[Bank-Installation]] says, which is a draft. The first release has no earlier one, so nothing goes back in it.
- `setup` and the tests build the tables from nothing and also from the last release, and compare both.

## Contracts for data

| Contract | Form | State |
|---|---|---|
| Core of the store of a bank | [bank-store.core.v1.sql](contracts/bank-store.core.v1.sql) | Tried as said above, with [its tries](contracts/bank-store.core.v1.test.sql) |
| Messages between the parties | [messages.v1.schema.json](contracts/messages.v1.schema.json), made from [[First-Release-Messages]] | Tried with the three examples there, and with 8 right and 11 wrong messages: a name in an answer that is no *almost*, an *almost* without a name, a state without its proof |
| Kinds of events and their values | The builders write it, as [[First-Release-Interface]] says, as one JSON schema for each kind | To be made. The judge reads it but writes its own reader |
