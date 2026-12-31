# Platform architecture

Proposed on 31 December 2026 · First part of the new version of the technical design of [[First-Release]]. It lets nobody build, the owner has not accepted it, and nothing here has been tried.

The owner gave [[Design-Principles]] after accepting the first version of the design. This note says what the vendor delivers, which programs run, what a bank may set, and how the parts reach each other. An approved rule comes before it. [[First-Release-Architecture]] still counts for the steps of a payment, the steps that wait for a time, start and stop, failures and the rights in a store. This note replaces there the language, the way a screen reaches the bank program, and the list of containers.

## The parts in one view

```mermaid
flowchart TB
  person["Customer or staff, or an agent for them"] --> web["Frontend, TypeScript"]
  person --> cli["Command line, TypeScript"]
  web --> sdk["SDK, TypeScript"]
  cli --> sdk
  sdk --> api["REST API, version 1"]
  api --> bank["Backend, Rust"]
  worker["Worker for batch jobs, Rust"] --> bank
  bank --> store[("PostgreSQL")]
```

| Layer | Made from | Reaches | Never |
|---|---|---|---|
| API description | OpenAPI files in this vault, see [[API-Contract]] | | Is changed to fit a program that already exists |
| Backend | The approved rules and the API description | Its own stores and the programs of its party | Trusts a check that a client made |
| SDK | Generated from the API description, with a small part written by hand | The API only | Holds a rule of the bank, or a value that a rule sets |
| Command line | The SDK | The SDK only | Asks for an element of a login, or sends a request of its own |
| Frontend | The SDK | The SDK only, and the page of the provider for a sign-in | Decides a right, or shows a result that the backend did not record |
| Worker | The same Rust workspace as the backend | The internal functions for jobs | Writes into a store |

One API serves people, programs and agents. What a caller may do depends on the person, the right and the kind of the session. The backend tests all three in every call. Whoever changes the SDK, the command line or a page on their own computer gains nothing.

## Who does what

| | Vendor | Bank |
|---|---|---|
| Program text | Writes it, tests it and keeps it | Gets none, and changes nothing |
| Delivery | Two container images, two npm packages, the deployment files, and a signed list of all of them | Checks the list, installs, and starts them |
| Differences between banks | Offers settings and a brand folder, each with a check | Chooses the values |
| Database, telemetry, network | Names the tested version of each | Runs them and holds their passwords and copies |
| Own programs of a bank | Gives them the same SDK and API as everybody | May write them outside the product, with the rights of a person of its staff |

BE and FR install the same delivery. The clearing service, the lab and the judge are no product for a bank and are not in it.

## The delivery

| Item | Form | Holds |
|---|---|---|
| `backend` | Container image | All Rust programs of a bank. Each container starts one of them |
| `frontend` | Container image | The pages for customers and staff, and a web server that is the one address of the bank |
| `sdk` | npm package | The SDK with its types and the documents of this version |
| `cli` | npm package | The command `bank`, with the documents of this version |
| `deployment` | Folder | A Compose file, a file of technical settings with every key explained, an example of a brand folder, and a schema for both |
| `DELIVERY.json` and its signature | Files | Version, commit, version of the API, the check value of each item, the list of all libraries with their licences, and the tested versions of PostgreSQL and the telemetry collector |

*They cannot change the code.* Nobody can stop the owner of a computer from changing a file on it. The design does four other things:

1. An image is started by its check value and never by a name such as *latest*. Its files are read-only, and its programs do not run as the administrator of the container.
2. The program `setup verify` tests every item against the signed list before the first start and at each start. If one differs, the bank program does not start and says which.
3. Every program tells its release and commit when it connects. The bank program refuses another release.
4. The backend trusts no client. A changed SDK is only another client.

The packages and images are given to the lab as files. Nothing is published on npm or in a public registry unless the owner allows it. Before anything is published, the vendor must own the name of the npm scope. Otherwise a stranger could publish a package with the same name.

## The programs and their containers

A bank runs these. Every program in Rust comes from the one image `backend`, and has its own container, user, secrets and network.

| Container | Image | Runs | Its work |
|---|---|---|---|
| `edge` | `frontend` | Always | Serves the pages. Passes `/v1` to `bank` and `/desk/v1` to `desk`. Holds no right and no secret apart from its certificate |
| `bank` | `backend` | Always | The rules, the books and the API. The only program that changes the store |
| `worker` | `backend` | Always | Works out batch jobs that `bank` hands to it |
| `courier` | `backend` | Always | Takes and delivers messages |
| `recorder` | `backend` | Always | Enters the events in the outside record |
| `signer` | `backend` | Always | Holds the secret keys and signs |
| `desk` | `backend` | Always | Works without the store, and sends the alerts when another program stops |
| `remover`, three of them | `backend` | When due | Deletes in one place what has expired |
| `setup` | `backend` | Once | Tests the delivery, makes certificates, and brings the tables of a store to this release |
| `store-db`, `record-db`, `desk-db` | PostgreSQL | Always | The three places of [[First-Release-Architecture]], each with its own keeper |
| `telemetry` | OpenTelemetry Collector | Always | Takes measurements, traces and logs, removes what must not leave, and passes them on |

There is no cache. SEE-06 lets a figure be at most 60 seconds old, two customers cause no load, and a cache would be one more place that can disagree with the books. A measurement that misses a stated limit would be the reason to add one.

There is no message broker, as before. There is no program *cron* either, see the next part.

*If `edge` fails,* people reach neither pages nor the API. `desk` therefore also has an address of its own, so that staff can still record a report with the command line. A report by telephone does not wait for the page.

*The service* has the same containers without `worker` for customers' work, with an image of its own. *The lab* has one image with the clock, the network, the second path, the post, the count, the provider, the readers and the director. Both are written in Rust, and their pages in TypeScript, so that the builders use two languages and not four. The judge stays in Python, because it shall share no program text with what it judges. The owner has not named a language for these three. This is a proposal.

## Batch jobs

A real bank runs work at fixed times: the start of the day, the comparison of the books, files for payments. The owner asked for such jobs in containers and in Rust. Here is how they fit with the rule that only the bank program changes the store:

1. `bank` keeps one list of due steps, for single payments and for jobs. A job is a due step whose work goes to `worker`. No second schedule exists that could differ from it.
2. `worker` asks `bank` for the next job and gets its kind, its ID, its date and the number of the last event that it covers.
3. `worker` reads through a user of the database that can only read, works, and returns the result to `bank`.
4. `bank` tests the result under the rule of the step, and stores it with its event in one transaction. The same job ID a second time gets the recorded answer.

If `worker` stops in the middle, nothing is half done. The job is given out again. In a run the jobs follow the clock of the lab, because `bank` looks up what is due there. At a real bank the clock would be a time service, and nothing else would change.

| Job | When | Rules |
|---|---|---|
| Start of the day | Before the business day, as [[Bank-Day]] says | BOK-05 |
| Cut of the books and its three comparisons | At the end of the business day | BOK-04, BOK-06, BOK-07 |
| Comparison of all customers with a new freeze list | When a version comes into use | SUS-01 |
| Search for missing statements and questions that are due | At their times | SVC-07, SCT-21 |
| Overdue items, the health of each part and the count of events | At each evaluation | OPS-03, OPS-04, OPS-07 |
| What has expired | After the end of the retention | OPS-05 |

The last one is done by the three removers, each in its own place.

**Files of payments** between a bank and the service are not in this release. Each payment is a message of its own, and no approved rule says what a file may hold, when it leaves, or what happens if one line of it is wrong. The way is ready: a job with a kind of its own makes the bytes, `bank` stores them as an outgoing message, and `courier` delivers them. Rules come first.

## What a bank may set

| Kind | Examples | Where | Who | Checked |
|---|---|---|---|---|
| Settings of the bank | Name, products, calendar, people, rights, flags, keys, values of the rules | In the store, by version and time | Two administrators, through the API | The rules decide, above all CFG-01 and SYS-02 |
| Technical settings | Addresses, the place of a secret file, limits of memory, how much the logs say | One file, read at the start | Whoever runs the computers of the bank | A schema. An unknown key, a missing one or a value outside its range stops the start and names the key |
| Brand | Logo, colours, a font, contact lines, the address of the bank's own help page | One folder, read by `edge` at the start | The bank | `bank brand check`, and the same test at the start |

- A secret is a file that only its program can read. It never stands in the technical settings, in a variable of the environment or in the image.
- A technical setting never changes what a rule decides. If a value of a rule could be set in both places, two people could be bypassed.
- The brand cannot change a text of a notice, a warning or a contract, hide a line, or add a script. The name on every page comes from the settings of the bank and not from the brand, so a page cannot name another bank than its contract.
- A missing or wrong brand never closes a bank. The pages then use a plain look, and an alert says so.

[[Frontend-Architecture]] has the fields of the brand.

## Versions and updates

The product has one version for all its items, such as 1.4.2, in the sense of [Semantic Versioning](https://semver.org/). The API has a version of its own, the *1* in `/v1`. [[API-Contract]] says when it changes.

An update within this release is not offered during a run. LAU-01 and LAU-03 tie the opening of a bank to the release that passed the rehearsal. A new version therefore starts with a new installation and a new rehearsal. An update of a bank that is open needs rules that nobody has written: who allows it, whether customers are told, and which rehearsal is enough.

Three things are built from the start all the same, because adding them later would be dear:

- Each change of the tables is a numbered step that `setup` runs once and records. A step is never edited after its release.
- A release can read the messages and records of the release before it.
- The SDK and the command line say which version of the API they need, and the backend says which it offers. If they do not fit, the caller gets an error with the version to install.

## What the lab gets on one computer

About 14 containers for each bank, a few less for the service, and six to nine for the lab run on one computer. One container with Grafana and its stores shows the telemetry of all parties. It is made for tests and not for a real bank, see [[Observability-Architecture]]. Nobody has measured whether an ordinary computer carries this. The first thing that is built therefore measures it, see **What happens next** below.

## How later releases grow

| Later | Is added | Stays |
|---|---|---|
| Bank MA and payments with Morocco | Rules, a currency, a kind of link, message types | Images, API style, SDK, command line, jobs |
| Instant payments | A path in `bank` and `courier` with its own time limits | The list of due steps and the event with each step |
| Files, direct debits, salaries | Job kinds and message kinds | `worker` and `courier` |
| Many customers | A second `bank` container is not possible while the events of a party are counted one after another. The part *One after the other* in [[First-Release-Design-Choices]] would be designed anew | The API and everything outside it |

The fourth row is the dearest limit of this design. It is kept because OPS-01 asks for numbers without a gap, and because the first release has two customers. It decides nothing for a real bank.

## What this changes for the owner

[[Platform-Changes]] lists every accepted text that this version changes and each choice that is the owner's.

## What happens next

The parts of this version come one by one: [[Platform-Stack]], [[API-Contract]] with the SDK and the command line in [[SDK-And-Command-Line]], [[Data-Architecture]], [[Backend-Architecture]], [[Observability-Architecture]], [[Frontend-Architecture]], [[Security-Architecture]], and [[Build-Quality]] for tests and the way to a release. The roles of [[Design-Review]] read each part. Then the owner decides on the whole.

**What nobody knows yet.** How much memory these containers need together, how long a run of eight days takes, and how much work building is. The first step of the builders should answer the first two, before anything else is built.
