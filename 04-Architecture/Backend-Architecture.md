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
| 3 | `api` | Finds the session, its kind and its level. Counts the call as activity unless it carries `Bank-Background: true` |
| 4 | `application` | Opens the transaction and locks the row of numbers, for a change only |
| 5 | `application` | Tests right, call ID, existence and expected state, in this order ([[API-Contract]]) |
| 6 | `domain` | Decides |
| 7 | `store` | Writes changes, event, messages, due steps and the answer for this call ID. Commits |
| 8 | `application` | Waits until the recorder has the number outside. If the outside record fails, the exceptions of [[First-Release-Architecture]] count |
| 9 | `api` | Answers. The number goes to the count at the lab on a way of its own |

The answer is stored with the call ID in step 7, so a repeat gets the same one. A call that ends before step 6 leaves no ID used. If the caller goes away in the middle, the work goes on to step 9.

## The programs talk to each other

| From | To | For | Form |
|---|---|---|---|
| `edge` | `bank`, `desk` | Calls of people and programs | HTTP inside the network of the party, with TLS |
| `bank` | `signer` | Sign the stored bytes with this message ID | HTTP and JSON with certificates on both sides |
| `bank` | `courier` | Here is a message with the mark *about to send* | The same |
| `courier` | `bank`, or `desk` if `bank` is down | Here is an arrival | The same |
| `recorder` | `store-db`, then `record-db`, then `bank` | Copy events by number and say how far it is | SQL, then HTTP |
| `worker` | `bank` | Next job, result of a job | HTTP |
| `desk` | All programs of its party | Sign of life | HTTP |
| `bank` | `desk` | Lists, *about to send* while the outside record fails, the end of the hand-over | HTTP |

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
| Another program or a store does not answer | The answer *not possible now*, or the way of [[First-Release-Architecture]] for this fault. Never a guess |
| A transaction must be repeated | It is, up to five times, then *not possible now* |
| A mistake in the program | The step ends, nothing of it is stored, an alert goes out, and the caller gets *internal*. The other steps go on |

A program never uses a shortcut that stops it on a missing value. Lints forbid them, and forbid code that goes around the memory safety of Rust.

## Start and stop

1. Read the technical settings. Stop with a clear message if one is wrong.
2. Test the version of the store and of the delivery.
3. Connect to the parts, and wait for each with a limit.
4. Do the steps of **Start and stop** in [[First-Release-Architecture]].
5. Say *ready*, and only then take calls.

At a stop a program takes no new call, ends the open ones within ten real seconds, and ends. If it is killed, the next start treats everything as after a crash. That is the normal way, and it is tested more often than the clean one.

`/health/live` says that the program runs. `/health/ready` says that it can work, and names the part that is missing. Both answer only inside the network of the party.
