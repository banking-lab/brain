# Observability architecture

Proposed on 31 December 2026 · Part of the new version of the technical design of [[First-Release]], after [[Backend-Architecture]]. It lets nobody build.

The owner wants every layer to be easy to observe (DP7 in [[Design-Principles]]). This note says what each layer tells about itself, what it must not tell, and who reads it.

## Two kinds of records

| | Evidence | Telemetry |
|---|---|---|
| What | Events, outside record, count, outage record, alerts | Logs, measurements, traces |
| For | Proving what happened. The judge reads it | Finding out why something is slow or broken |
| May be lost | Never (OPS-01) | Yes. Nothing waits for it |
| Personal data | Yes, with rights | No (OPS-05) |
| Time | The clock of the run | The time of the computer, with the time of the run beside it |

No rule, no answer and no verdict on the work of a bank rests on telemetry. The judge gets a copy of it after a run and searches it for one thing only: what must not be in it (OPS-05). [[First-Release-Judge]] speaks of the logs of the programs in the same sense. If the collector is away, slow or full, the bank works on, and only a counter says how much was lost (OPS-07). OPS-09 asks to prove this by runs with telemetry on, off and out of reach.

## What each layer tells

| Layer | Logs | Measurements | Traces | The question it answers |
|---|---|---|---|---|
| Frontend | Faults of a page, with the name of the page and the release | How long until the page can be used, how long an answer took, lost answers | It starts none. It sends the ID of the answer | Did the person see a fault that the backend did not? |
| SDK | Nothing by itself. A hook gives each call to the program that uses it | Through the hook | It can pass on a trace of its caller | Which call of my program was slow? |
| Command line | `--verbose` on *stderr* | None sent | The same | What was sent, and what came back? |
| `edge` | Calls with method, name of the operation, answer, duration | Calls, errors, open connections | Passes on | Do calls reach the bank at all? |
| `bank`, `desk` | Start, stop, faults, repeats of transactions | Per operation: calls, answers by kind, duration. Waiting for the outside record. Repeats. Due steps that are late | One for each call, message and due step, with a part for each rule group, transaction and call to another program | Where does the time go, and which part fails? |
| `worker` | Begin and end of a job with its count | Duration, things looked at, tries | One for each job | Did the job run, and on how much? |
| `courier`, `recorder`, `signer`, `remover` | Faults | Length of the queue, oldest age, tries | A part of the trace that gave the work | Is something stuck? |
| Stores | Faults without values | Connections, locks, size, duration of a commit | Through the program that asks | Is the store the reason? |
| Containers | | Memory, processor, files | | Does one computer carry it? |

## What may be in it

A list in the crate `telemetry` names every field that can leave a program. A field that is not on it does not compile into a log line. Free text is not on it.

| Allowed | Forbidden |
|---|---|
| Opaque IDs of payments, messages, cases, events, jobs. Name of an operation, a rule, a program. Kind of an answer. Numbers and durations. Release and commit | Names, account numbers, amounts, texts that somebody typed, the content of a message, tokens, codes, call IDs, addresses of pages with a value in them, the ground of a check, whether a person has an account |

- *Checks by compliance.* A payment ID beside the name of a rule could tell operations that somebody is suspected. Every step of a CHK or SUS rule therefore has one name in telemetry, *check*, with no kind, result or duration of its own, and it is there for every payment.
- *PostgreSQL and nginx* write logs of their own, and the list above does not reach them. In the review a refused row put a name and an account number into the log of the server. PostgreSQL therefore runs with `log_error_verbosity = terse`, `log_min_error_statement = panic`, `log_parameter_max_length_on_error = 0` and `log_statement = none`. Even so a wrong value can stand in the first line of an error, so `store` tests every value before it reaches SQL. nginx writes no address of a call, because the address of a return holds a code. Its error log stays in the container at the level *crit* and does not go to the collector.
- The collector drops every field that is not on the same list. This is a second net and no reason to be careless in the first.
- A test sends a payment with names and numbers that occur nowhere else, and then looks for them in everything that left the programs, and in the logs of PostgreSQL and nginx. It also brings about a refused row and a broken call.
- Labels of a measurement have few values. An ID is never a label (OPS-08).

## Traces and borders

A call from outside starts a new trace. A `traceparent` of the caller is kept as an untrusted link (OPS-02). It is never used to find a payment and gives no right.

A trace ends at the border of a party. Messages between BE, FR and the service have no field for it, and none is added, because a bank must not learn about the inside of another. Whoever runs the lab can follow one payment across the parties by the message ID, which all of them log.

## How it gets there

Each program sends OTLP, the protocol of OpenTelemetry, to the collector of its party. It has a queue with a fixed size, never waits for the collector, and counts what it throws away. Faults, start and stop also go to the own output of the container, by the same list of fields. So a program that cannot start, or that starts while the collector is away, still says why.

| Figure | How it is taken |
|---|---|
| Of a Rust program | It sends them, also its own memory and processor time, which it reads from the system of its container |
| Of PostgreSQL | The collector asks each server as a user that sees only statistics, with its receiver for PostgreSQL |
| Of nginx | The collector asks its page of counts, with its receiver for nginx. Per operation `bank` counts, not nginx |
| Of a container that is no program of ours | In the lab the command that measures the computer writes them down. No collector gets the socket of Docker, because it would have every right on the computer |

The plain build of the collector has no receivers for PostgreSQL and nginx. The delivery therefore names the build *contrib*.

**How long it is kept.** In the lab the container for the pictures belongs to one run. The lab copies its content for the judge and deletes the container and its files with the records of the run, 90 days after its end at the latest. The remover of the lab does it. At a bank the store of the bank decides. The proposal is 30 days.

| | In the lab | At a real bank |
|---|---|---|
| Collector | One for each party, part of the delivery | The same |
| Stores and pictures | One container `grafana/otel-lgtm` for the whole lab, with Prometheus, Loki, Tempo and Grafana. Its makers say that it is for development, demonstrations and tests | What the bank already has. OTLP is an open form |
| Who sees it | Whoever runs the lab. No bank, no agent of a task and no judge | Operations of the bank |

The delivery holds the pictures as files: one page for each layer, one for a payment by its message ID, and one for the budget of the computer.

## Alerts

The alerts of the approved rules come from the bank program and the desk (OPS-03), and never from Grafana. They have people, limits and a proof. Telemetry adds none for the staff of a bank. In the lab a rule on the pictures may tell the person who runs it that memory is short or that a program restarts.

## Goals

No approved rule sets a speed. The clock of a run stands while a program works, so a run cannot show one either. The builders therefore measure these in real time and report them. They pass or fail nothing until the owner sets a goal (OPS-08, OPS-09):

- the time of each operation at one and at ten calls at once, as median, 95th and 99th part of a hundred
- the time of a whole day of a run, and of the eight days
- memory and processor of each container, at rest and at the highest
- the same with telemetry off and with a collector that hangs
