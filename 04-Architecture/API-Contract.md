# API contract

Proposed on 31 December 2026 · Part of the new version of the technical design of [[First-Release]], after [[Platform-Architecture]]. It lets nobody build, and nothing here has run against a backend.

The owner asked for a versioned RESTful API whose description a machine can read, so that SDK code is made from it (DP13 in [[Design-Principles]]). Four files hold it. They are the contract, and this note says how to read and change them. [[First-Release-Interface]] still says who may do what, what each function records and what the rules ask. If a file differs from it or from a rule, the file is wrong.

| File | For | Operations |
|---|---|---|
| [bank-api.v1.yaml](contracts/bank-api.v1.yaml) | Customers and staff of a bank, their pages, commands and agents | 119 |
| [desk-api.v1.yaml](contracts/desk-api.v1.yaml) | The desk, which works without the store | 17 |
| [service-api.v1.yaml](contracts/service-api.v1.yaml) | The three people of the clearing service | 31 |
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
| 1. Party, session, kind | Cookie of a screen, or `Authorization` of a program | 401 `sign-in-again`. 403 `screen-only`, `level-too-low` or `not-by-agent` |
| 2. Right of the person | | 404 `not-found`, the same as for a thing that does not exist |
| 3. Call ID | `Idempotency-Key` | 400 if it is missing. The recorded answer if it was used for the same content. 422 `used-before` for other content. 409 while the first call is still being decided |
| 4. The thing exists | | 404 `not-found` |
| 5. Expected state | `If-Match` with the value from `ETag` | 428 if it is missing, 412 `state-changed` with the present state |
| 6. The rule | | 422 `refused`, with a reason that this person may read. The call ID is then used, and a repeat gets the same refusal |

A call that ends at one of the tests 1 to 5 leaves its ID free. Its refusal is still an event.

- Every answer that is not a success is a *problem* in the form of RFC 9457. It holds a code for programs, words for people, the next step, and whether the same call may be sent again.
- The form of a call is tested before test 1, because a call that cannot be read has no content to test. Its answer names only fields that the caller sent, so it tells nothing about the bank.
- For a change three kinds of answers have to be told apart:

| Answer | Means | The caller |
|---|---|---|
| `not-possible-now`, `bank-closed` | It is proven that nothing was stored. The call ID was not used up | Can stop, or send the same call later |
| `may-still-count`, `still-being-decided`, `internal`, an answer that nobody can read, or none | It counted, or it may still count | Says so to the person, looks it up, or sends the same call with the same ID. It never starts anew (MSG-02) |
| Every other problem | The bank decided, or tested, and did not do it | Reads the reason |

- The bank uses `may-still-count` when a change stands in the store and its entry in the outside record fails, when the store stopped during a commit, and when it cannot read its records. `readOrder` gives it for the last reason too. It says *not possible* only if it knows that it stored nothing.
- A read has no call ID and always shows the present state.
- The state number stands in `ETag` and also in the field `etag` of each thing that can be changed, so a list gives it too.
- An order has two answers that are no problem: a refusal that the bank recorded, and new terms because a day has changed. Both come with 200, because the bank did decide or answer.
- `Bank-Outside-Record: follows` says that a change is stored and its entry in the outside record comes later. Only what stops something can bring it, see [[First-Release-Interface]].

The name `Idempotency-Key` and the answers 400, 409 and 422 follow a draft of the IETF, version 09. It is no finished standard. If it changes, the contract stays as it is until a new version.

## Two people

40 kinds of steps need two people. All go through one thing, the *proposal*: `POST /v1/proposals`, then `/approval` or `/refusal` by somebody else. The field `kind` names the step, and each kind has its own fields, its proposer, its approver and its rules in the file. One way for all means that the test on two people is written once. The backend compares people and not logins.

The second half is sometimes no proposal: the answer to a finding, the confirmation of a restriction, the review of a suspension or of an open match, and a line of the desk that confirms another one. The lines of a reported key are special too. There each of two people enters what they heard alone, and a line counts only if both agree (STK-01).

## Sessions, and what an agent may do

| | Screen | Program |
|---|---|---|
| Begins | In the browser at `/v1/sign-in`, through the provider | The same page in the browser, opened by the command line. A code comes back to `127.0.0.1`, and the program trades it once for a token |
| Held as | A cookie that no script can read, for this address only | A token in the header |
| Both elements of the login | Shown to the provider only | The same. No program ever sees one |
| Ends | Sign-out, five minutes without a call of the person, a block, the end of the right (CUS-05), or when the person ends it from a page | The same, and at the latest after one hour for a customer and eight hours for the staff |
| Can | Everything that the person may | Everything except to open, confirm and order a payment, and to choose *go on* or *take over the name* after a warning |

CUS-05 names no longest life for a session that is in use. One call every four minutes would keep a stolen token alive for ever, so one hour and eight hours are proposed as values for the owner. `GET /v1/sessions` shows a person all open sessions, and `DELETE /v1/sessions/{sessionId}` ends one, also from page C9.

A call that repeats by itself carries `Bank-Background: true`, and the bank does not count it as activity. Otherwise an open page or a program that follows a state would keep a session alive, against CUS-05.

A session of a screen is also protected against pages of others: the cookie goes only to the own address, and a change needs the header that a browser adds to say where the call comes from. The desk has the same address and a cookie with a name of its own, so a sign-in at one does not end the other.

**The level.** `startSignIn` stores what a program asks for and leads the browser to page C9. There `readSignInRequest` shows which program asks, and `chooseSignIn` takes the level from the person: *read*, *prepare* or *act*. The program can wish, and only the person decides. For an agent of a customer the page proposes *prepare*. An agent of an operator needs *act* for the operator task. Only the browser that began can read or answer the request. The backend tests the level in each call.

**An agent** has no login. The person says on this page that an agent uses the session, also if the program did not say so, and every event then carries *by program* and *by agent*. If nobody says so, nobody can tell. An agent that nobody declared can therefore still approve. That is a limit and no protection.

`x-agent` says for each operation whether a session of an agent may call it. The backend refuses it with `not-by-agent` in two groups, and one test is made from this field for all of them:

- *The second half of a step for two*, and both entries of a line of a reported key. Two people are asked because two people should look, and two agents of the same kind could make the same mistake.
- *What proves who a person is or what the payer said* (`recordIdentityCheck`, `recordPayerStatement`, and such a line at the desk), because a refund that is due runs at once after it (EXC-07). The desk refuses `payment-denied` to an agent for this reason.

## How a payment is ordered

| Step | On a page | With the command line or an agent |
|---|---|---|
| Prepare | `preparePayment` | The same. The bank gives a `confirmLink` |
| Name check | Answer and warning on the page. The payer chooses | The answer comes with its text. The program can correct the entry or stop. *Go on* and *take over the name* are refused to it |
| Open | Not needed for an entry that the person typed here | The person opens the link and signs in there. `openPreparedPayment` makes the entry one of this session and asks for the name again |
| Terms | `showTerms` | A program can read them too, but they count for no confirmation |
| Confirm | `startConsent` leads to the provider, and the browser comes back to `finishConsent` | Only on the page |
| Order | `orderPayment` with the number of the terms, the ID of the consent and the `orderKey` | Only on the page. The program follows the prepared payment and sees `paymentId` as soon as the bank has decided |

**The way back.** The provider returns a code and the value `state`. The backend, and nobody else, tests that `state` belongs to this session and these terms, trades the code for the proof and keeps it. The page then reads the prepared payment and finds `consent`. A proof never reaches a page. If the person stopped or an element was wrong, `consent.given` is false, and the page says that nothing was ordered. The way back from a sign-in is bound in the same way to the browser that began it.

**One entry, one order.** The bank makes the order key together with the prepared payment, so every tab, every repeat and every return from the provider sends the same one. As soon as the bank has decided on an order, accepted or refused, another key gets `already-ordered` with the first payment. A corrected order is a new prepared payment, as MSG-02 and [[Payment-Entry]] ask for a new order. If only the days have changed, nothing was decided and the same key goes on.

**The name check.** [[Payment-Entry]] ends an entry and its check when the payer leaves or signs out. That stays. What a program typed is only a draft. The check that counts is always made in the session in which the person confirms. The page also shows every earlier answer that was no match, with the name that was asked. Otherwise a program could take over the returned name, and the payer would see only a match (ENT-07, VOP-02).

This keeps CUS-05, CFG-05 and VOP-01 to VOP-04 as they are approved. The price is that the person signs in on the page and then confirms once more with both elements, also if the program already had a session. A shorter way would need a change of an approved rule.

A prepared payment holds no money. It ends 24 hours after the last change unless it was ordered. This is a new value for the owner.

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
| `x-agent` | Whether a session of an agent may call it |
| `x-exit-codes` | At the list of problem codes: the exit code of the command line for each |

If `x-session` names only *screen*, the field `security` allows only the cookie. A check compares the two in every operation. Another check asks that a command stands only once in all files.

Some fields are needed only for one kind of a thing, such as the item that a word of a bank is about. The files say so as a condition. The backend tests it and answers 400. The types of the SDK show such a field as one that may be missing, because Orval cannot carry a condition into a type.

A check can therefore ask whether each rule, screen and command has its operation. On 31 December, 100 of the 131 approved rules had one in the files for people, and every screen had one. The other 31 work inside, without a call of a person, such as SCT-03 and the messages between the parties.

## Examples

The files hold 28 examples, 21 of answers and 7 of calls, for the path of a payment, from the sign-in to the order, with the people and values of run 1. They show a name that matches, one that almost matches, a wrong number, an accepted and a refused order and changed days. Each was read against the texts and tested against its schema. The example of an answer has the name of the example of the call to which it belongs. Practice mode and the test `fetch` answer from them. An operation without an example says so there and invents nothing. Its example comes with the step of [[Build-Quality]] that builds it.

## What was tried

All on 31 December 2026, with the files as they stand here:

- The four files passed the checker of Redocly without an error.
- Orval 8.57.0 made types from the three files for people. Its functions alone do not give the SDK that [[SDK-And-Command-Line]] shows: they know no client, no call ID as a field and no form of an answer.
- A small program of 50 lines therefore made one function for each operation over these types. TypeScript 6 compiled them with every setting of [[Build-Quality]], also `isolatedDeclarations`. The example of [[SDK-And-Command-Line]] compiled. A change without a call ID and an order with a wrong field did not.
- The example ran against a trial of practice mode with a name that matches, one that almost matches, a wrong number and a name without an example. It printed the result with the link, the warning with the link, the field, and the list of the examples.
- The SDK ordered a payment with a `fetch` that kept cookies, set `Origin` and followed the ways back, against a small imitation of the bank. With a token only, and without `Origin`, the order was refused.
- The types of a package were made with tsdown 0.23.13 and without `isolatedDeclarations`.
- Seven answers were played to this trial: `may-still-count`, `internal`, `still-being-decided`, a lost and an unreadable answer became *unknown* with the call ID. `not-possible-now` and `refused` became a problem.
- In an earlier build with Rolldown a page that used one function of the bank got one function, 178 bytes.

No backend, no page and no command exists yet. That the description fits the rules was read and not tested.

Two settings of Orval are needed. Without `headers: true` it leaves out every header of the file, also the call ID and the expected state that a call must carry, and says nothing. The code compiles all the same. Without `urlEncodeParameters: true` a value in an address is not made safe. CI therefore compares the headers of each operation in the file with the types of the generated code.

## Sources

[[Platform-Stack]] lists the standards and products with the day on which they were read.
