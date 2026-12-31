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
| `store-db` | `bank_app` writes. `bank_read` reads, for the recorder, the worker and the reader. `bank_remove` deletes what has expired. `bank_change` changes tables, only while the bank stands still | Everything of [[First-Release-Data]] | None |
| `record-db` | `recorder` adds. `record_read` reads. `record_remove` deletes | Events, numbers of the starts, the result of the first check of people | None |
| `desk-db` | `desk_app` writes. `desk_read` and `desk_remove` as above | Lines of the desk, the outage record, the list for the removers | None |

Each is a PostgreSQL server of its own with its own files, passwords and keeper. No program holds the password of a keeper. Each program gets its password as a file and connects with TLS.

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
| Full values of an event | JSON | Each table must be made again from the events alone |

Tables lie in schemas by subject: `books`, `payments`, `messages`, `evidence`, `work`, and then `people`, `customers`, `checks`, `cases`, `notices`, `settings` and `keys`. A table marked **A** in [[First-Release-Data]] has no right to change for `bank_app`. In a table marked **S** only the named columns can change, and each row counts its states in `state_number`, which is the `ETag` of the API.

## What the database refuses, tried

[bank-store.core.v1.sql](contracts/bank-store.core.v1.sql) holds the tables of one payment with these guards. The builders take it as it is, and write the other tables in the same form.

On 31 December 2026 it was loaded into PostgreSQL 16, because no server of version 18 was at hand. It uses nothing that is new in 17 or 18, but the test has to run again on 18. As the user `bank_app`, five right steps passed: accounts, first money, an order with its hold, the sending, and the money back after a rejection. 19 wrong ones were refused, each for its own reason:

- an order key or a proof used twice, a second first money for one ID, a second debit, a second instruction for one order
- a booking whose lines do not add up or are missing, more money back than was debited, a customer account or a payable below zero
- an event number that skips one or was used, an event that breaks the chain of check values
- changing a booking, an event, the amount of an order or a message, deleting an event, and moving the last number by hand

The guards read all lines of an account each time. With two customers that costs nothing. With many it would, and a stored balance with its own proof would take its place.

## How a change is written

1. The bank program opens a transaction in the mode *serializable* and locks the one row of numbers. From here on the steps of the party run one after another.
2. It reads what it needs, decides in the program, and writes the change, the event with the next number, the messages and the due steps.
3. It commits. If PostgreSQL asks to repeat the transaction, it starts again from step 1, at most five times. Nothing left the program before.
4. It waits until the recorder says that the event stands outside, and only then answers, shows or sends.

A read uses a transaction that only reads and sees one state of the store. An amount and the held amounts beside it therefore always fit.

## Batch jobs

[[Platform-Architecture]] says why a job is a due step. Here is its course:

| Step | Who | What |
|---|---|---|
| 1 | `bank` | At its time it takes the due step, freezes the number of the last event that the job covers, and gives it the state *given to the worker* |
| 2 | `worker` | Asks for a job, gets kind, ID, day, that number and the version of the settings |
| 3 | `worker` | Reads through `bank_read`, only what the events up to that number made |
| 4 | `worker` | Returns the result with the job ID and a check value |
| 5 | `bank` | Tests the form, that the job is still open and that the rule allows the result. Stores result, event and what follows from it, such as an alert or an item with an owner, in one transaction |

- *Twice.* The same result again gets the recorded answer. Another result for a job that is done is refused, with an alert.
- *Stopped in the middle.* The job is given out again after the worker connects anew, or after a declared real time without an answer. The clock treats this as a program that hangs ([[First-Release-Architecture]]).
- *Several at one instant.* They run in the order of their rule numbers, one after another.
- *Read the past.* A job must be able to see the store as it was at an event number. Bookings, events and messages are only added, so this is a filter. For a state that changes the job uses the values in the events and not the present row.
- *Nothing found* is a result too, with the number of things that were looked at. A job that did not run must not look like one that found nothing.

| Job | Reads | Returns |
|---|---|---|
| Start of the day (BOK-05) | Open cuts, items, due steps, health | The facts for the eight questions. People still answer them |
| Cut (BOK-04, BOK-06) | Bookings, items, the statement of the service | Balances, comparisons, each line without a partner |
| Comparison of customers (SUS-01) | Customers and one version of a freeze list | Each possible match, the count, whether all were compared |
| Missing answers (SVC-07, SCT-21) | Questions, statements | What is due. `bank` asks, the worker does not |
| Health (OPS-03, OPS-04, OPS-07) | Events, alerts, queues, the count of the lab | Overdue items, gaps, the oldest age |
| Retention (OPS-05) | Periods and holds | The list for the removers. It deletes nothing |

**Files of payments** come with a later release. Then a job kind makes the bytes of the file from stored payments, `bank` tests that each payment is in exactly one file, and the file leaves as a message with its own ID. The rules for it do not exist yet, see [[Platform-Architecture]].

## Personal data

| Class | Examples | Where it may be | Never |
|---|---|---|---|
| Secret | Keys, passwords, tokens, elements and codes of a sign-in | Signer, provider, secret files, the memory of a program | In a store, an event, a log, an address |
| Restricted | Grounds of a check, reports to an authority | The tables of compliance and the same part of the outside record | In a case, a notice, telemetry |
| Personal | Names, account numbers, addresses, amounts with a person, texts that somebody wrote | Store, outside record, desk, messages, screens | In telemetry, addresses of the API, file names |
| Technical | Opaque IDs, event numbers, kinds, times, counts | Everywhere | |

Everything in a run is made up. The classes are kept all the same, because a design that leaks made-up names would leak real ones.

## The end of data

[[First-Run-Values]] and **Removal** in [[First-Release-Data]] say when. In the form of this note: the job *retention* makes the list, the removers delete in their own place, and each leaves a line at the desk. The rows of an event keep number, ID and check value, and lose their content.

## Copies

A copy of a store is made by its keeper with the tools of PostgreSQL, at the times that a run declares, and is tested by putting it back in an empty server. LAU-06 decides whether a bank may start with it. A real bank would need a constant copy at a second place, and rules on how much it may lose. This release has none, and says so.

## Changing the tables

- Each change is a numbered file that `setup` runs once, as `bank_change`, and records with its check value. A file that was released is never edited.
- The bank program tests at its start that the store has exactly the version it needs, and otherwise does not start.
- After the first release a change comes in two steps: first add what is new, and take away what is old only in a later release. So one release back can still read the store.
- `setup` and the tests build the tables from nothing and also from the last release, and compare both.

## Contracts for data

| Contract | Form | State |
|---|---|---|
| Core of the store of a bank | [bank-store.core.v1.sql](contracts/bank-store.core.v1.sql) | Tried as said above |
| Messages between the parties | [messages.v1.schema.json](contracts/messages.v1.schema.json), made from [[First-Release-Messages]] | Tried with the three examples there |
| Kinds of events and their values | The builders write it, as [[First-Release-Interface]] says, as one JSON schema for each kind | To be made. The judge reads it but writes its own reader |
