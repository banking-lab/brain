# Build quality

Proposed on 31 December 2026 · Last part of the new version of the technical design of [[First-Release]]. It lets nobody build.

These are the requirements for whoever builds: how the repository is laid out, which tests every part has, what stops a change, and how a release is made (DP6, DP8, DP11 and DP12 in [[Design-Principles]]). [[Platform-Stack]] names the tools and versions.

## One repository for product and lab

```text
contracts/        the files of this vault at a named commit, never edited here
backend/          Cargo workspace of the bank
service/          the clearing service
lab/              clock, network, post, provider, count, director
packages/sdk      npm package
packages/cli      npm package
packages/ui       parts and texts of the pages
apps/customer     pages for customers
apps/staff        pages for the staff
apps/service      pages for the people of the service
images/           one file for each image
deployment/       Compose files, settings, example of a brand
tests/            tests over several parts
docs/             for builders, with decisions in short notes
AGENTS.md         the first page for an agent that builds
```

Software and lab have different writers. A file of owners says who reviews which folder. The judge and its controls lie in other repositories that these writers cannot read, see [[First-Build]].

**One command for each job,** the same on a computer and in CI: `just setup`, `just check` (everything that is fast), `just test`, `just e2e`, `just up` (starts one party or all), `just contracts` (makes the code from the contracts), `just release`. A builder needs no other one on the first day. `just setup` from an empty computer to a green `just check` is itself a test.

## The rules for the program text

| | Rust | TypeScript |
|---|---|---|
| Types | Edition 2024. A type of its own for each kind of ID, for money, day and instant | `strict`, `exactOptionalPropertyTypes`, `noUncheckedIndexedAccess`, `noImplicitOverride`, `verbatimModuleSyntax`, `isolatedDeclarations` for packages. `isolatedDeclarations` counts for the files that people and our own generator write, and `tsc` tests it. The packages are built without this setting, because the builder of the packages follows the types into the files of Orval |
| Form | `rustfmt`, without own settings | Prettier, without own settings |
| Checks | Clippy with every warning as an error. Forbidden: `unsafe`, `unwrap`, `expect`, `panic`, access by index without a test, arithmetic that can overflow, fractions, the clock of the computer | ESLint with the strictest sets of typescript-eslint that use types, and the rules for React. Forbidden: `any`, a cast without a reason, a promise that nobody waits for, the clock of the computer for something of the bank, HTML from an answer |
| Borders | A test that a crate uses only what it may | A lint that pages reach the API only through the SDK |
| Dead text | Unused parts and libraries stop the build | The same |

An exception stands in the line where it is needed, with its reason. A program lists all of them, and the review reads the list.

**Two versions of TypeScript.** The compiler is version 7. The checks of ESLint that use types cannot work with it yet, because they need an interface that version 7.0 did not have. They run with version 6 beside it, as the makers of TypeScript advise. Both must accept the program text. When typescript-eslint supports 7, version 6 goes.

## Tests

| Level | Tests | Runs |
|---|---|---|
| Rule | Each function of `domain` against the public cases of its rule, with their numbers. Each edge of a time or an amount, one step before, at, and after | At each change, in seconds |
| Property | Made-up sequences of steps: the books always add up, no money arises, a repeat changes nothing, no state outside the table | At each change with few, every night with many |
| Store | Real PostgreSQL 18, never a copy that imitates it. Each thing that the database refuses, with the reason for which it is refused, each transaction that must be repeated, each change of the tables | At each change |
| Contract | The backend against the API file in both directions, each message against its schema, each text against its ID and version. The files themselves: a command stands once, `security` fits `x-session`, each header is in the generated code, each example fits its schema, each operation with `x-agent: refused` refuses an agent | At each change |
| Part | SDK in Node.js and in three browsers. Command line as a process with its output and exit code. Each page in each state, with keyboard and axe | At each change |
| Together | All containers of two banks, the service and the lab. The four runs of [[First-Run-Plan]] by page and by command line, as far as each can | Before a change counts, at least run 1. All every night |
| Break | Stop each program between two steps, each store away, each message lost, twice, late or changed. At a bank and at the service: a store that is older than the outside record or the second place, the other way round, also while `bank` goes on running, a count that is higher than the store, a database that is empty, two starts at the same moment, a program of an older start at each exit | Every night, and before a release |
| Attack | The list in [[Security-Architecture]] | Every night, and before a release |
| First hour | From an empty folder with only the delivery: install, sign in, prepare a payment, with the documents of the package alone | Before a release |

**From which step a level counts.** The steps stand under **In which order to build**. A level that cannot run yet stops nothing.

| Level | From step |
|---|---|
| Contract: the files and the SDK | 1. The backend against them from 3 |
| Part: SDK and `bank --practice` | 1. The whole command line and the pages from 4 |
| Rule, property | 2 |
| Store, and *break* for the parts that exist | 3 |
| Together: run 1 before a change counts | 3. Runs 2 to 4 from 5 |
| Attack | 4. From 3 the calls without a session, with a wrong one, and with a false way back |
| First hour | 1 with practice, 4 with a bank, 6 from the delivery |

**What 100 percent means.**

- *Unit tests.* Every line, function and region of Rust, and every line, function, statement and branch of TypeScript that a person wrote is run by a unit test. Rust does not measure branches with its stable version, so regions stand in for them.
- *Integration tests.* Every operation of the API with each answer that its file names, every message kind, every due step and job, every line of the tables of states, and every connection between two programs is run by a test with the real parts.
- *What does not count.* Generated files and the first lines of a program that only connect parts. One file lists them with a reason. A change of this file needs its own review.
- *Does the test notice?* A figure of 100 percent only says that a line ran. So a program changes the text of `domain` in small ways and looks whether a test fails. A change that no test notices is a finding. This runs for each changed function, and for all every week.
- *Each rule* has at least one test that fails if the rule is taken out. A list from rule to test is made by program and compared with the 131 rules.

A test that fails now and then counts as failed. It is not repeated until it passes.

These tests do not replace the judge. The builders do not see the judge, and the judge does not count their tests.

## From a change to main

1. One change does one thing, on a branch that lives for days and not weeks. It names the rule or the part of this design that it carries out.
2. The test comes with the change, and for a mistake it comes first and fails.
3. `just check` runs before each commit.
4. CI runs everything of the table that says *at each change*, from a clean start, with the versions of the lock files.
5. Somebody who did not write it reads the whole change. An AI agent can do this in a session of its own that has not seen the reasons of the writer. For `domain`, sign-in, rights, keys, the store and the build it needs a second reader.
6. Only when both are green at the same commit does it go to main, as one commit.
7. A change of a contract does not start here. It starts in the vault, with its rule, and comes as a new commit of `contracts/`.

**How a failed check stops a change.** A private repository on the free plan of GitHub cannot force a check before a merge. Three things are done instead, and none of them needs a paid plan:

- Only a program merges. It asks GitHub for the result at exactly this commit and refuses without it. The rule for builders forbids every other way.
- After each merge everything runs again on main. If it fails, the next change may only be the repair.
- A release is made only by the build itself. It runs every test again at its commit, and makes no delivery if one fails. So a failed check can reach main by a mistake, but it does not reach a bank by this way.

*In the small trial* no check runs in GitHub Actions, so there is no result to ask for. There the merging program runs the checks itself, in a clean copy at exactly this commit, and merges only if all pass. It stores the commit, the commands, their output and the time beside the change, in the folder `checks/` of the repository.

The second way is a paid plan, which can force it. That is a choice of the owner in [[Platform-Changes]].

## CI

| Rule | Why |
|---|---|
| Each step is named by its full commit, the right of the build is only to read, and no secret is given to a change from outside | A changed step could otherwise take over the build |
| Every version comes from a lock file or a check value. Also those of Rust, Node.js, PostgreSQL and the images | The same commit gives the same result |
| Parts that do not depend on each other run at the same time, and only what a change touches runs at once | A builder should wait minutes and not an hour. The free plan has 2,000 minutes a month for private repositories |
| The time of each step is recorded, and one that grows by a fifth is a finding | Slow tests are skipped sooner or later |
| New versions of libraries come as changes of their own once a week, a fix of a weakness at once | |

If the minutes of the month run out, work waits or the tests run on the computer of the owner. Nothing is bought.

## A release

1. The version is chosen by what changed: a break raises the first number, something new the second, a repair the third.
2. The build makes the images and packages from one commit, tests them again in their final form, writes the list of parts and `DELIVERY.json`, and signs it.
3. The release has a list of changes for people, with what a caller, a bank and a developer has to do.
4. The documents inside the packages and the pages of the API are made from the same commit.
5. A second build of the same commit is compared with the first. Differences are explained or removed.
6. The judge runs against exactly these images. A release that the judge has not seen is called *not judged*.

There is no place in the cloud to which it is deployed. A bank installs the delivery itself.

**Taking one back.** The first release has none before it. Later each release names the versions of the store with which it works, see [[Data-Architecture]]. The rules on going back are drafts.

## In which order to build

| Step | Builds | It is good when |
|---|---|---|
| 0 | The repository, all checks on an empty program, and a first measurement: all containers of two banks, the service and the lab, empty, and the smallest loop: store an event, enter it outside, tell the count, let the clock go on, 10,000 times | The memory at rest and the time of one loop are known, and `just setup` works on an empty computer |
| 1 | `contracts/`, the SDK with the generator of our own, the test `fetch`, and of the command line only `bank --practice` for the path of a payment | A developer and an agent prepare a payment without a bank, and the example of the SDK compiles |
| 2 | `domain` for one payment, with the public cases of the 45 rules that **The small trial** in [[Platform-Changes]] names | Every case passes, and every change that a program makes in it is noticed |
| 3 | One payment by API. The next part lists what it needs | All tries of the next part pass. The memory and the time of step 0 are measured again with the real parts |
| 4 | Provider with its page, the whole command line, C1 to C7, C9, C10 | A person prepares with the command line and confirms on the page |
| 5 | The worker and the day, statements, notices, cases, alerts, the staff | Runs 2 to 4 and the operator task |
| 6 | Set-up through the functions, two people, keys, opening, service people, desk | The rehearsal |
| 7 | Everything else of the 131 rules, the case runs, the attack and break tests, the signed delivery. Before it somebody decides who holds the key that signs and how a bank gets its public part, for which [[Release-Origin]] has a draft | The whole table of tests is green, and the delivery installs from an empty folder |

Each step ends with a delivery that starts, and with a short report: what was harder than thought, which text of this design did not fit, and how long it took. A text that does not fit is reported in a file `GAPS.md` and never filled by a guess.

### What step 3 needs

A part that is missing is played by a program of the lab at the same border. No program of a bank has a switch that accepts a declared session, consent or name.

| Part | Its smallest form in step 3 |
|---|---|
| `bank` of BE and of FR | The operations of a sign-in and of the path of a payment, from `startSignIn` to `readOrder`, `listAccounts` and `readPayment`. The due steps for the sending, the last window and the question |
| `setup` | `setup secrets` and `setup stores` as in [[Platform-Architecture]]. The databases and the certificates between the programs need both |
| `store-db`, `record-db`, `recorder` | The core of the store with its guards. The outside record for its events |
| `signer`, `courier` | Whole for instruction, receipt, item, advice, question and answer. `signer` starts before the start state is written. It makes its own key and writes only the public part to a file. That is the one thing that leaves it |
| `edge` | Passing calls on, without pages |
| `desk` | Only the list of what arrives while `bank` is down |
| Clearing service | One program with its own store: receives, runs one pass at 12:00, settles, sends item and advice, answers a question. No people and no second place |
| Clock, network, count | Whole. The network can hold, lose and double a message as declared |
| Provider of BE | The same addresses as later. In place of its page it answers at once for the declared login, so the director needs no person. The bank sees no difference and goes through the whole way back |
| Name check | Over the check link. A program of the lab answers it for FR with *match* |
| Lists for the checks | The run declares them as in the release: no name is on the list, and there is no sign of crime money. `domain` compares with them |
| Start state | A program of the lab writes it into empty stores before `bank` starts, by ordinary events: both banks and the service open, all flags for ordinary transfers on, one key for each link, confirmed as if by its people, with the public part from the file of each signer, the opening positions, first money, both customers with their logins. It is in no delivery, and it refuses a store that has an event |
| Director | A script that calls the API as Anna, by the SDK, and starts and stops containers. In Node.js the SDK knows only a token, and an order needs the cookie of a screen. The director therefore gives `createClient` a `fetch` of its own that behaves like one browser: it keeps the cookies, sets `Origin` and follows the ways to the provider and back. It lies in the lab and in no package. The bank tests everything as for a person, and no switch makes this easier |

**Left out in step 3:** pages, staff, everything with two people, `worker`, notices, letters, alerts, statements and the questions about them, cuts, rejections, Returns, refunds, cancellations, stolen keys, the link check, the second path, readers, judge and removal. A step of the design that also records a duty to send a notice leaves this part out, and the report says so.

**The tries of step 3,** each from a fresh start on Tuesday 2 March 2027 from 08:00 to 13:00:

1. €50 from Anna to Marc. The books and positions are those of run 1, with one instruction and one settlement.
2. An order of €250 and one of €0. The first is refused because of the money and the second in the form. Nothing is held.
3. BE stops after *about to send* is recorded and before the receipt is recorded, and starts again before 12:00. The end is that of run 1, and the instruction left once.
4. Every copy of the advice to BE is lost until BE has the answer to its question. BE asks once at 12:30 and books the settlement once from the answer. The later advice books nothing.
5. The answer to the order is lost, and the same order is sent again, also from a second session of Anna. One order, one hold.
6. `store-db` stops and comes back with an older copy while `bank` runs. `bank` ends itself, writes nothing into the copy and stays closed after its new start. `setup stores` on an empty `store-db` beside a filled `record-db` stops as well.
7. A stop between any two steps of the payment, one try for each. It is a test of the builders.

*How a program stops at a step.* As the accepted design says for case runs: the declaration for the start of a program names the step, and the program ends itself there. A real run refuses such a declaration. For try 3 the network holds the message, and the director stops the container meanwhile, so it also works without this way.

*What this leaves unknown.* Steps 0 to 3 hold no page, no staff, no opening and no worker. They show whether the core works and how fast it is, and say little about the effort of the whole release.

### What later steps still have to settle

The second review of this design found these. None of them stops the steps 0 to 3. A builder does not fill them. The design is completed here before the step begins.

| Step | Open |
|---|---|
| 0 | Whether Docker finds an image by its check value after it was loaded from a file, with the older and the newer storage of images. The version of Docker Compose |
| 4 | How page C9 knows whether a customer or somebody of the staff signs in, and where the list of sessions stands, because it needs a session |
| 4 | That a payment stays marked as prepared by a program after the person corrected it, and who asked for each name check |
| 4 | A source for the texts S13, S14 and S18, and what a person sees after a failed way back in place of a raw problem |
| 4 | The options of the seven commands with a field `kind`, and of lists of objects |
| 5 | A step for money that is known only from a statement or a case and goes to suspense. A second comparison when a statement comes late |
| 5 | Whether an agent of the last decision maker may decide alone that money of the bank goes back (SCT-18) |
| 6 | The page of the sign-in at `desk` while `edge` is down |
| 6 | The conditions of `x-agent` in a form that a program can read |
| 7 | Where the remover gets the time, because a wrong time deletes too early. Every kind of record in the table of the retention |
| 7 | Who holds the key that signs. How a bank gets its public part and the script that tests the delivery: [[Release-Origin]] has a draft in REL-01 to REL-06, which the owner has not approved |
