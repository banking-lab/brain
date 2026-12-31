# Backend architecture

Proposed on 31 December 2026 · Part of the new version of the technical design of [[First-Release]], after [[Data-Architecture]]. It lets nobody build.

This note says how the Rust programs of a bank are built inside, how they talk to each other, and how a call runs through them. [[First-Release-Architecture]] still says what each program does and may reach.

## The workspace

One Cargo workspace holds every Rust program. The parts below are crates. A crate may use only what stands to its right, and a check tests this.

| Crate | Holds | May use |
|---|---|---|
| `domain` | The approved rules as functions and types: states, money, dates, gates, bookings, due times. No network, no store, no clock, no logs, nothing that waits | Only small libraries for types and dates |
| `application` | One function for each operation, message and due step: load, decide, store. The borders to the outside as traits | `domain` |
| `messages` | Reading, writing and testing the messages between the parties | `domain` |
| `store` | The SQL, one module for each schema | `application`, `domain` |
| `api` | The HTTP side of the bank and the desk: calls, answers, problems, sessions | `application`, `domain` |
| `parts` | The clients to signer, courier, provider, clock, post, count | `application`, `messages` |
| `telemetry` | Logs, measurements and traces, and the list of what may be in them | |
| `programs/*` | One small program for each container. It reads the settings, connects the crates and starts | All |

The service has `service-domain`, `service-application` and programs of its own, and shares `messages`, `telemetry` and the types for money and time. The lab has programs of its own and shares only `telemetry`. If software and lab shared the reading of messages, one mistake could hide in both.

## Decide first, then store

A rule is a function without side effects:

```rust
pub fn accept_order(
    order: &CheckedOrder,
    account: &AccountView,
    settings: &Settings,
    now: Instant,
) -> Result<Accepted, Refusal>;
```

- The time, the settings and everything read come in as values. The same input always gives the same result, so a rule is tested in microseconds without a store.
- `Accepted` holds the changes, the bookings, the event, the messages and the due steps. `application` hands all of it to the store in one transaction. No other way leads to the store.
- `Refusal` names the result, the rule and the text. It is an event too.
- A state that is not allowed has no value. An order that was accepted always has a proof, a day of receipt and a last window, because its type asks for them.
- `Cents` is a type of its own. It cannot be mixed with a number, and an addition that would overflow is an error and never a wrong sum.
- The rules of [[First-Release-Trace]] name the part that carries them out. Each function names its rule in its document line, and a program lists rules without a function and functions without a rule.

## A call, step by step

| Step | Where | What |
|---|---|---|
| 1 | `edge` | Ends TLS, limits the size of a call to 64 KiB and passes it on |
| 2 | `api` | Reads the call strictly. An unknown field is refused. Starts a trace of its own |
| 3 | `api` | Finds the session, its kind and its level |
| 4 | `application` | Waits in the queue of the party, then opens the transaction |
| 5 | `application` | Tests session, right, call ID, existence and expected state, in this order ([[API-Contract]]). Counts the call as activity unless it carries `Bank-Background: true` |
| 6 | `domain` | Decides, for a change |
| 7 | `store` | Writes changes, event, messages, due steps and, for a change, the answer for this call ID. Commits. A refusal by the rule of step 6 is stored in the same way with its call ID, and an order also as *refused*. A read, and a refusal before step 6, write only their event |
| 8 | `application` | Leaves the queue and waits until the recorder has the number outside. If the outside record fails, the exceptions of [[First-Release-Architecture]] count. A change without an exception gets `may-still-count` |
| 9 | `api` | Answers. The number goes to the count at the lab on a way of its own |

The answer is stored with the call ID in step 7, so a repeat gets the same one. A call that ends before step 6 leaves its ID free, as [[First-Release-Interface]] says, and its refusal is an event all the same. `already-ordered` and `not-by-agent` belong to these. If the caller goes away in the middle, the work goes on to step 9.

## The programs talk to each other

A connection that is not in this table does not exist. It takes the place of **Who may reach whom** in [[First-Release-Architecture]] for the programs of a party, and keeps its borders.

| From | To | For | Form |
|---|---|---|---|
| Browser, command line, program of the bank | `edge` | Pages, and calls of people and programs | HTTPS |
| Browser | Provider of the party | Both elements of a login | HTTPS |
| Command line of the staff | `desk`, at its own address | The desk while `edge` is down | HTTPS |
| `edge` | `bank`, `desk` | Passing calls on | HTTP with TLS |
| `bank` | `store-db` | Its work, as `bank_app` | SQL |
| `bank` | `signer` | Sign the stored bytes with this message ID | HTTP and JSON with certificates on both sides |
| `bank` | `courier` | Here is a message with the mark *about to send* | The same |
| `bank` | `recorder` | At a start: the highest number of a start and of an event outside, the check values for the comparison, and *enter this start*. `bank` has no way of its own into the outside record | The same |
| `bank` | `desk` | Lists, *about to send* while the outside record fails, the end of the hand-over | The same |
| `bank` | Clock, count, provider, network, post, second path | The time, the number of each event, the proof for a code and a block of a login, words. A new start goes to the network, the post and the count, and only `bank` tells it. The network also says what became of a message | The API of the lab |
| `courier` | `bank`, or `desk` if `bank` is down | Here is an arrival | HTTP and JSON with certificates |
| `courier` | Network, post, clock | Messages, letters and e-mails, the time | The API of the lab |
| `recorder` | `store-db` as `bank_record`, `record-db`, then `bank` | Copy events by number and say how far it is | SQL, then HTTP |
| `recorder`, `signer`, `worker` | Clock | The time, and *ready* or *working* | The API of the lab |
| `worker` | `bank` | Next job, result of a job | HTTP with certificates |
| `worker` | `store-db` as `bank_job` | Reading for a job | SQL |
| `desk` | `desk-db`, all programs of its party, clock, provider, post, count | Its lines, signs of life, the time, sign-in and block of a login, calls of an alert and, while the store must not be used, the letter N28 | SQL, HTTP, the API of the lab |
| `remover`, each of the three | Its own database, `desk`, the count | Deleting, the list and its line, that it did | SQL, HTTP |
| `setup` | The three databases, as their keeper for the users and as `bank_change` for the tables, the secret files, the files of the bank | Making users, tables and secrets, and testing them | SQL, files. Only while the bank stands still |
| Director of the lab | `bank`, `courier`, `recorder`, `signer`, `desk`, `worker` | Only at their start and only in a run: what the run declares to this party, and for a case run the step at which the program ends itself. It lies in a file that the director writes before the start. A real run refuses a named step | File |
| Director of the lab | `edge`, the provider | Calls as the people of the run, as from a browser | HTTPS |
| Director of the lab | Docker | Starts and stops the containers | The tools of the computer |
| `signer` | A file of its own that the start program and the other side of a link can read | The public part of each key that it made | File |
| All programs, databases and `edge` | `telemetry` of the party | Logs, measurements, traces | OTLP. For the databases and nginx the collector asks them |
| `telemetry` | The place where the bank or the lab looks at it | Passing on | OTLP |

`edge`, `signer` and `recorder` reach nothing outside the party except the clock. The reader of the judge is a program of the lab and reads the three places as `bank_judge` and the readers of the other two.

Each program has a certificate that `setup` makes for one party. It names the program. The receiver has a list of who may call what. This inner way is no public contract, because one release always holds both sides.

## Waiting and time

- No program reads the time of the computer for a decision. `domain` has no way to ask. A lint forbids the functions of the libraries that would.
- Two things use real time and only these: how long a program waits for another one, and how long something took, for telemetry. Both have one place in the code each.
- A wait that ends is never a proof. After it the state is *unknown*, and the rule for the uncertain moment counts.
- The list of due steps is read again at each tick of the clock. The program keeps no timer of its own.

## Errors

| Kind | What happens |
|---|---|
| A rule refuses | An answer with the reason, and an event |
| Another program or a store does not answer | *Not possible now* only if no commit had begun. If the store stops during the commit, nobody knows whether it counted, and the answer is `may-still-count`. The same holds if the records cannot be read. Otherwise the way of [[First-Release-Architecture]] for this fault. Never a guess |
| A transaction must be repeated | It is, up to five times, then *not possible now*, because PostgreSQL said each time that nothing was stored |
| A mistake in the program | The step ends, nothing of it is stored, an alert goes out, and the caller gets *internal*. The other steps go on. The program writes the fault also to its own output, so that it can be found if the collector is away |

A program never uses a shortcut that stops it on a missing value. Lints forbid them, and forbid code that goes around the memory safety of Rust.

## Start and stop

1. Read the technical settings. Stop with a clear message on the own output of the container if one is wrong.
2. Test the version of the store and of the delivery.
3. Connect to the parts, and wait for each with a limit.
4. Do the steps of **Start and stop** in [[First-Release-Architecture]].
5. Say *ready*, and only then take calls.

**What a restart of one container means.** [[First-Release-Architecture]] says that the whole party takes a new number if one of its programs starts again. For the containers that are new here:

| Container | A new number for the party | Why |
|---|---|---|
| `bank`, `courier`, `recorder`, `signer`, `desk` | Yes, as accepted. `bank` notices that one of them was away, ends itself and starts again | Each could hold something of the older start |
| `worker` | No. `bank` gives the open job out again | It writes nothing, and a result counts once for its job |
| `edge`, `telemetry` | No | They hold nothing |
| `remover`, `setup` | No. They run once and end | |
| `store-db`, `record-db`, `desk-db` | No, if it comes back with the same content. **When something fails** in the accepted note says what happens meanwhile. If it comes back with other content, see below | |

**A database that comes back is compared first.** It could be an older copy, and [[Bank-Start]] would find that only at a start of `bank`. So `bank` keeps in memory the run, the party, the last number and the last check value that it wrote. On every new connection to `store-db` it compares the four before the next step. If they differ, it ends itself. The party then starts with a new number, and LAU-06 at a bank or SVC-03 at the service decides whether it may go on. If the connection broke during a commit, the last number may be higher by this one step, and `bank` looks at that event before it goes on. `recorder` does the same with `record-db`: a last number below the one that it entered ends the party in the same way. `desk` does it with its last line.

At a bank Docker starts a container again that ended by itself, and never one that somebody stopped. In a run Docker starts none again. The director does it, so that the record says why.

At a stop a program takes no new call, ends the open ones within ten real seconds, and ends. If it is killed, the next start treats everything as after a crash. That is the normal way, and it is tested more often than the clean one.

`/health/live` says that the program runs. `/health/ready` says that it can work, and names the part that is missing. Both answer only inside the network of the party.
