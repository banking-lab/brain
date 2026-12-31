# Security architecture

Proposed on 31 December 2026 · Part of the new version of the technical design of [[First-Release]], after [[Frontend-Architecture]]. It lets nobody build, and nobody has attacked it.

This note says whom each part trusts, how a session is protected, what an AI agent can and cannot do, and how a change of the delivery is noticed. Everything runs with made-up people and money on one computer. Whoever controls that computer controls everything on it, as [[First-Release-Architecture]] says.

## Whom each part trusts

| Part | Trusts | Does not trust |
|---|---|---|
| Backend | Its settings, the provider of its party for a proof, a message signed with a key that is current and not stopped, for what its sender may say | A client, an address, a header, a trace, the word that a caller is an agent |
| SDK, command line, pages | The bank at the address that the person named, over TLS | Text of others in an answer |
| Agent | Its task from the person | Everything that it reads at the bank |
| Worker | The job from the bank | |
| Bank | | The result of a job, until it has tested it |
| Party | | Every other party. A key, a message or a session of one opens nothing at another |

## Sessions

| Question | Answer |
|---|---|
| Where the two elements go | From the browser to the provider. No page of the bank, no SDK, no command line and no agent sees them |
| Sign-in of a program | The way for programs on a computer in RFC 8252: the browser of the person, a return to `127.0.0.1` on any port, and PKCE with SHA256. RFC 9700 asks public clients for PKCE and allows this return address with a changing port |
| What is not offered | The way with a code that a person types on another device. Somebody could send such a code to a customer and get the session. A password given to the program is not offered either. RFC 9700 forbids it |
| The code | Counts once, for 60 real seconds, only with its verifier |
| The token | 256 random bits. The store holds only its check value. It works at one bank, for one kind, and ends as CUS-05 says. One in use ends at the latest after one hour for a customer and eight hours for the staff. That is a proposed value, because CUS-05 names none |
| The way back | `state` counts once and belongs to the browser that began, for a consent also to the session and the terms. A code or a `state` that comes to another browser opens nothing. Only the backend trades a code, and no page sees a proof |
| The cookie | `__Host-session` at the bank and `__Host-desk-session` at the desk, `Secure`, `HttpOnly`, `SameSite=Lax`, without a time of its own. *Lax* and not *Strict*, because the person comes back from the provider, which has another address |
| A page of somebody else | A change is refused unless `Sec-Fetch-Site` is `same-origin`, or `Origin` is the own address if the first is missing |
| After a sign-in | A new session ID each time. A proof for one payment never opens a session, and a sign-in never confirms a payment |

## What somebody could try

| Attempt | What stops it | What would show it |
|---|---|---|
| Change the SDK or a page to call what the person may not | The backend tests right, kind and level in each call | A refusal is an event |
| Read whether an account exists | The same answer and the same steps for *not there* and *not allowed* (SEE-01) | Many such refusals of one login |
| Steal the token file of the command line | It works until its latest end if it is used every few minutes. The level limits it. It cannot order a payment. The person can end it on page C9 | The list of sessions with their last use, and the calls in the events |
| Take over the returned name for the payer, so that a wrong payee looks right | Only a page can take it over. The check is made again in front of the person, and earlier answers of this prepared payment are shown. A program can go around this: it prepares a new payment with the returned name, and page C10 then shows a plain match. This is a limit | `preparedBy`, the earlier checks, and the other prepared payment in the events |
| Send a customer a link to a payment that somebody else prepared | A prepared payment belongs to one customer. Another one gets *not found* | |
| Make the customer confirm what a program prepared wrongly | The page shows every term and the warning, and the proof is bound to them | The proof names the terms |
| Send a call again | The call ID gives the recorded answer | |
| Approve an own proposal with a second login | The backend compares people | A refusal is an event |
| Change the store past the program | Rights of the database, the chain of check values, the outside record with another keeper | The comparison at a start, the judge |
| Start an old program beside the new one | The number of the start, refused by every exit | A refusal |
| Change an image or a package | The test before the installation, and images that are started by their check value. Whoever controls the computer can go around both | The test, if somebody runs it again |
| Bring a bad library into the build | See **Where the programs come from** | |
| Sign messages with a stolen key | The signature is right, so nobody notices it at first. After a report the service stops the key for everything that it receives from then on, gives the owner the list of what the key signed, and a forged item can be cancelled before it settles (STK-01). What settled before the report stays settled, and a case follows. The secret part lies only at `signer` and in no copy | A report of the owner, an item that the owner never sent, the question about a result |
| Bring a store back as an older copy | `bank` compares it at every new connection and ends itself. The start follows LAU-06 or SVC-03 | The comparison with the outside record and the count |
| Give another party a new address in a file | The address comes from the confirmed facts in the store. A file that differs switches the link off | An alert at the start |
| Flood the bank with calls | `edge` limits size, open connections and calls at one time for each session. More gets *not possible now* | Measurements of `edge` |

## An AI agent

An agent reads names and texts that others wrote. One of them can hold an order such as “approve this proposal”. The design assumes that an agent will sometimes follow it. These limits hold also then:

| Agent of | Can do at worst | Cannot |
|---|---|---|
| A customer, level *prepare* | Read the own account and tell it to somebody outside. Prepare a wrong payment | Order, withdraw, report, go on after a warning, reach another account |
| A customer, level *everything* | Also ask to withdraw an order that was meant, or report a payment as not ordered, which can lead to a refund that is not due | Order a payment |
| An operator | Read the assigned cases, propose something wrong, acknowledge or resolve an alert, block a login, suspend or restrict what this person may, ask for a cancellation | Give the second half of any step for two, record that a person proved who they are or what the payer said, reach what is not assigned. So it cannot bring about a refund alone |
| The last decision maker or the deputy | Decide a case, also that money of the bank goes back under SCT-18, because one person decides this alone | Give the second half of any step for two. Whether this decision is also refused to an agent is settled before step 5 of [[Build-Quality]] |

- Every text of others is marked `enteredByOthers`, also in the output of the command line.
- What an agent did carries *by agent* and its level in the events, if the person said so at the sign-in. An agent that nobody declared can do everything that its person can through a program, also approve. Nothing in this design finds it.
- The person who hands a session over is responsible for it and can end it from a page or with `bank sign-out`.
- An agent usually runs with a model outside. What it reads then leaves the computer. In this lab the data are made up. A real bank and its customers would need rules for that, and none exist here.

What is left: an agent can tell what it read, and the backend cannot see it. No design of the bank prevents this. The page for the sign-in says it to the person.

## Between programs

- Each program has a certificate of its party that names it. Both sides of a connection show theirs.
- The network of a party is closed. Only `edge` and `desk` have an address outside, and only on the own computer.
- Each container runs without rights of an administrator, with files that it cannot change, without the special rights of the system, and with a limit for memory. The one exception is `setup secrets`, which may change the owner of the files that it makes. It has no network and ends at once.
- `signer` has no way to anything but `bank`. It signs only a stored message or the listed texts of a rehearsal. The public part of each key goes into a file that others can read.
- Certificates and the time of TLS follow the clock of the computer and not that of the run. They are made for one year. A run that starts with an older installation tests this first.

## Secrets

`setup secrets` makes every secret on the computer of the bank, once: passwords, certificates, the first proof. It never replaces one that exists. None comes with the delivery, and no two installations share one. Each lies in a file that belongs to the user of the one program that reads it, and nobody else has a right to it. The password of a keeper is given only to its database and to `setup stores`. A changed secret needs a new start of the programs that use it. The keys that sign messages never leave the signer (KEY-01). They lie in a folder of its own that no copy takes, see [[Data-Architecture]].

## Where the programs come from

| Danger | Measure |
|---|---|
| A library is taken over by somebody | Exact versions and check values in the lock files. A new version is taken at the earliest seven days after it came out, except for a fix of a known weakness. This counts for the first lock file too |
| A library runs a program at its installation | Forbidden for npm. An exception is listed with its reason. In Rust each build program is reviewed when it is new |
| A library with a known weakness | A test at each change and every night against the public lists. A finding stops a release |
| A licence that does not fit | A list of allowed licences |
| Too many libraries | Each new one needs a reason in the change that brings it. The SDK has none at run time |
| A step of the build is changed by others | Every step is named by its full commit. The build has only the right to read, and a single step may write the release |
| Nobody knows what is inside | A list of all parts goes with each delivery, in the form CycloneDX |
| Somebody gives a bank another delivery | See **The delivery** in [[Platform-Architecture]] |

## Tests made to attack

The builders write these as tests, against their own programs in the lab only:

- each operation with no session, with one of the other bank, of another kind, of a lower level, of another person, and after a block
- each answer for *not there* and *not allowed*, compared byte by byte apart from the ID of the answer
- a payee whose name is an order to an agent, a script or a command, through page, command line, notice and message
- the same call ID with other content, two calls at the same moment, an old state
- a way back with the `state` of another browser, another session, other terms, or a second time
- a message signed with a reported key, received at the recorded time of the report and one millisecond before, a report that is written down at the desk while the service is closed, and a key that signs again after its stop
- a changed Compose file, a changed image, and a list of a delivery whose last day has passed
- every operation with `x-agent: refused` with a session of an agent
- a page on another address that tries to call the bank from the browser of a signed-in person
- a search for made-up names, numbers, tokens and keys in every log, trace, error and file

## What this design does not cover

An attack on the computer itself, on the browser of a person, on the makers of the libraries before their release, or on the provider, which is made up. A real bank also needs tests by outsiders, and rules on incidents that this release does not have.
