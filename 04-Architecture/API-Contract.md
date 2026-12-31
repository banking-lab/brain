# API contract

Proposed on 31 December 2026 · Part of the new version of the technical design of [[First-Release]], after [[Platform-Architecture]]. It lets nobody build, and nothing here has run against a backend.

The owner asked for a versioned RESTful API whose description a machine can read, so that SDK code is made from it (DP13 in [[Design-Principles]]). Four files hold it. They are the contract, and this note says how to read and change them. [[First-Release-Interface]] still says who may do what, what each function records and what the rules ask. If a file differs from it or from a rule, the file is wrong.

| File | For | Operations |
|---|---|---|
| [bank-api.v1.yaml](contracts/bank-api.v1.yaml) | Customers and staff of a bank, their pages, commands and agents | 110 |
| [desk-api.v1.yaml](contracts/desk-api.v1.yaml) | The desk, which works without the store | 12 |
| [service-api.v1.yaml](contracts/service-api.v1.yaml) | The three people of the clearing service | 26 |
| [lab-api.v1.yaml](contracts/lab-api.v1.yaml) | The programs of a party and the lab: clock, network, post, count, provider, second path | 18 |

The messages between banks and the service are no API. [[First-Release-Messages]] describes them.

The form is OpenAPI 3.1.1. Version 3.2 has been out since September 2025, but the tools that make code from it are not all ready, and nothing here needs it.

## How the source flows

1. A change starts in one of these files, in this vault, with its rule.
2. The builders take the file at a named commit. The SDK code, its types, the names of the commands, the reference pages and the test data come from it by program.
3. The backend writes its own description from its program text. A check compares it with the file, in both directions. An operation, field, answer or limit that only one side has stops the build.
4. A second check calls the running backend with calls made from the file, and tests each answer against it.

The backend is therefore written by hand against the contract and never the other way round. A tool that writes the description from the backend alone would make every mistake of the backend a part of the contract.

## Style

| Question | Rule |
|---|---|
| Address | `/v1/` and then things in the plural, such as `/v1/payments/{paymentId}`. No verb in an address |
| Methods | GET reads and changes nothing. POST makes something new. PUT replaces one thing. DELETE ends one. PATCH is not used |
| Names | Fields in camelCase, answers of a rule in the form of the rule, such as `INSUFFICIENT_FUNDS` |
| Money | `{"cents": 5000, "currency": "EUR"}`. Never a fraction. What a person typed stays a text beside it |
| Time | UTC with milliseconds, from the clock of the run. A day is a date of the bank |
| IDs | Opaque. An account number or a name never stands in an address, because addresses end up in logs (OPS-05) |
| Lists | `items`, `nextCursor` and `asOf`. At most 200 lines |
| Text of others | `{"text": "...", "enteredByOthers": true}`. A program treats it as data and never as an instruction |
| Fixed texts | With ID, version and language, so that a judge can compare them. A client shows them unchanged |
| Unknown fields | The backend refuses one in a call. A client ignores one in an answer |

## How a call is tested

The order is that of [[First-Release-Interface]]. This table says how HTTP carries it.

| Test | In the call | If it fails |
|---|---|---|
| 1. Party, session, kind | Cookie of a screen, or `Authorization` of a program | 401 `sign-in-again`. 403 `screen-only` or `level-too-low` |
| 2. Right of the person | | 404 `not-found`, the same as for a thing that does not exist |
| 3. Call ID | `Idempotency-Key` | 400 if it is missing. The recorded answer if it was used for the same content. 422 `used-before` for other content. 409 while the first call is still being decided |
| 4. The thing exists | | 404 `not-found` |
| 5. Expected state | `If-Match` with the value from `ETag` | 428 if it is missing, 412 `state-changed` with the present state |
| 6. The rule | | 422 `refused`, with a reason that this person may read |

- Every answer that is not a success is a *problem* in the form of RFC 9457. It holds a code for programs, words for people, the next step, and whether the same call may be sent again.
- The form of a call is tested before test 1, because a call that cannot be read has no content to test. Its answer names only fields that the caller sent, so it tells nothing about the bank.
- A 5xx answer, or none, means for a change that nobody knows whether it counted. The caller sends the same call with the same ID.
- A read has no call ID and always shows the present state.
- An order has two answers that are no problem: a refusal that the bank recorded, and new terms because a day has changed. Both come with 200, because the bank did decide or answer.
- `Bank-Outside-Record: follows` says that a change is stored and its entry in the outside record comes later. Only what stops something can bring it, see [[First-Release-Interface]].

The name `Idempotency-Key` and the answers 400, 409 and 422 follow a draft of the IETF, version 09. It is no finished standard. If it changes, the contract stays as it is until a new version.

## Two people

40 kinds of steps need two people. All go through one thing, the *proposal*: `POST /v1/proposals`, then `/approval` or `/refusal` by somebody else. The field `kind` names the step, and each kind has its own fields, its proposer, its approver and its rules in the file. One way for all means that the test on two people is written once. The backend compares people and not logins.

The lines of a reported key are the exception. There each of two people enters what they heard alone, and a line counts only if both agree (STK-01).

## Sessions, and what an agent may do

| | Screen | Program |
|---|---|---|
| Begins | In the browser at `/v1/sign-in`, through the provider | The same page in the browser, opened by the command line. A code comes back to `127.0.0.1`, and the program trades it once for a token |
| Held as | A cookie that no script can read, for this address only | A token in the header |
| Both elements of the login | Shown to the provider only | The same. No program ever sees one |
| Ends | Sign-out, five minutes without a call, a block, the end of the right (CUS-05) | The same |
| Can | Everything that the person may | Everything except the confirmation of a payment and the choice to go on after a warning about a name |

A session of a screen is also protected against pages of others: the cookie goes only to the own address, and a change needs the header that a browser adds to say where the call comes from.

**The level.** On the sign-in page the person sees which program asks, and chooses what the session may do: *read*, *prepare* or *act*. The program can wish, and only the person decides. For an agent of a customer the page proposes *prepare*. An agent of an operator needs *act* for the operator task. The backend tests the level in each call.

**An agent** has no login. The person says at the sign-in that an agent uses the session, and every event then carries *by program* and *by agent*. If the person does not say so, nobody can tell. That is a limit and no protection. A session of an agent cannot give the second approval of a proposal. Two people are asked because two people should look, and two agents of the same kind could make the same mistake.

## How a payment is ordered

| Step | On a page | With the command line or an agent |
|---|---|---|
| Prepare | `preparePayment` | The same |
| Name check | Answer and warning on the page | The answer comes with its text. The program shows it to the person, and cannot choose *go on* |
| Terms | `showTerms` | The same, to look at |
| Confirm | The person proves both elements at the provider. The proof is bound to account, payee, amount and the number of the page | The bank gives a link with the prepared payment. The person opens it, signs in there, reads the warning and the terms, and confirms |
| Order | `orderPayment` | Only the page can send it. The program follows the prepared payment and sees `paymentId` as soon as the person has ordered |

This keeps CUS-05, CFG-05 and VOP-01 to VOP-04 as they are approved. The price is that the person signs in on the page and then confirms once more with both elements, also if the program already had a session. A shorter way would need a change of an approved rule.

## Versions

The number in the address changes only if a caller must change something.

| A new version 2 is needed | Version 1 can take it |
|---|---|
| An operation, a field of an answer or an allowed value of a call goes away | A new operation |
| A field of a call becomes necessary, or a limit becomes tighter | A new field of a call that may be left out |
| A field changes its type or its meaning | A new field of an answer |
| A new answer of a rule in a list that callers must handle completely, unless the file says that the list grows | A new kind of proposal |
| A new status code for a case that had another one | A better text for a person |

- A program compares every change with the last released file. If the change breaks a caller, the build stops until the version is raised or the change is taken back.
- When version 2 comes, version 1 works for at least 12 more months. This is a proposal, and no rule asks for it. `GET /v1/release` names the day on which a version ends, and each answer of an old version carries the header `Sunset` of RFC 8594.
- The version inside the file, such as 1.2.0, counts the additions. Before the first release it carries *draft*.
- Lists that grow carry a sentence that says so in the file. A client treats an unknown value as *other* and shows the text that came with it.

A change of an approved rule can break a caller although no field changes, for example a new limit. Such a change comes with a new release and a line in its list of changes.

## What each operation carries beside the standard

| Field | Says |
|---|---|
| `x-rules` | The approved rules that it carries out |
| `x-screen` | The screens of [[First-Release-Screens]] that use it |
| `x-person` | Who may call it. The backend decides by the right and not by this text |
| `x-session`, `x-level` | Which kind of session and which level it needs |
| `x-cli` | The command that calls it |
| `x-second-person` | That it is one half of a step for two |

A check can therefore ask whether each rule, screen and command has its operation. On 31 December 100 of the 131 approved rules had one in the files for people, and every screen had one. The other 31 work inside, without a call of a person, such as SCT-03 and the messages between the parties.

## What was tried

On 31 December 2026 the four files passed the checker of Redocly without an error. Orval 8.57.0 made TypeScript code from all four, and TypeScript 6 compiled it without an error with `strict`, `exactOptionalPropertyTypes` and `noUncheckedIndexedAccess`. In a build with Rolldown a page that uses one function of the bank got one function, 178 bytes. No backend, no page and no command exists yet. That the description fits the rules was read and not tested.

## Sources

[[Platform-Stack]] lists the standards and products with the day on which they were read.
