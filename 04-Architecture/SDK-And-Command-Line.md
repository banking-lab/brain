# SDK and command line

Proposed on 31 December 2026 · Part of the new version of the technical design of [[First-Release]], after [[API-Contract]]. It lets nobody build, and nothing here has been tried except what the last part names.

Everybody uses the same way: the pages and the command line call the SDK, and the SDK calls the API (DP3, DP9 and DP13 in [[Design-Principles]]). What a customer, an operator or an agent can do with one of them comes from the backend alone.

## The SDK

One npm package, `@banking-lab/sdk`. The name is a placeholder until the vendor owns an npm scope.

| Property | How |
|---|---|
| Runs everywhere | Only what Node.js and browsers both have: `fetch`, `URL`, `Headers`, `AbortSignal`, `crypto.randomUUID`. No import of a Node.js module and none of a browser object when it loads. No polyfill |
| Platforms | Node.js 24 and 26. Browsers in the sense of *Baseline, widely available* on the day of the release. Each release names the versions |
| Small | ES modules only, one function for each operation, no class with all functions, `sideEffects: false`, no code that runs on import |
| Typed | Written in TypeScript with the strictest settings. The package carries its types, and a check tests that they load in both kinds of projects |
| Dependencies | None at run time |
| Origin | The operations and types are made from the API files by a program and never edited. The part written by hand is only what the next table lists |

| Entry | Holds |
|---|---|
| `@banking-lab/sdk` | `createClient`, the forms of an answer, help for money, call IDs and pages of a list |
| `@banking-lab/sdk/customer` | The operations of a customer |
| `@banking-lab/sdk/staff` | Those of the staff |
| `@banking-lab/sdk/desk` | Those of the desk |
| `@banking-lab/sdk/service` | Those of the clearing service, only in the lab |
| `@banking-lab/sdk/testing` | A `fetch` that answers from recorded examples, for tests without a bank |

```ts
import { createClient, newCallId } from "@banking-lab/sdk";
import { preparePayment, readPreparedPayment } from "@banking-lab/sdk/customer";

const client = createClient({ baseUrl: "https://be.bank.test", token: () => session.token });

const prepared = await preparePayment(client, {
  callId: newCallId(),
  body: { accountId, payeeName: "Marc Dupont", payeeNumber: "FR7630006000011234567890189", amount: "50.00" },
});

if (prepared.kind === "problem") {
  console.error(prepared.problem.nextStep);
} else if (prepared.kind === "done") {
  console.log(prepared.data.confirmLink?.href);
}
```

**Every answer has one of three forms**, and the compiler makes the caller look at each:

| `kind` | Means | Holds |
|---|---|---|
| `done` | The bank answered with a success | `data`, `state` for the next change, `requestId`, `outsideRecord` |
| `problem` | The bank answered that it did not do it | `problem` with code, next step and whether to try again |
| `unknown` | No answer came, or one that cannot be read | For a change: that it may have counted, and the call ID to send again |

The SDK throws only if the caller made a mistake in the program, such as a missing address. A lost answer is no exception, because for a payment it is a normal case with its own words (MSG-02).

What the hand-written part does:

- *Session.* In a page it uses the cookie of the browser and holds nothing. In Node.js the caller gives a function that returns the token. The SDK never stores a token and never writes one into an error.
- *Call IDs.* The caller makes one for each intention. The SDK sends it unchanged in every repeat. It never makes one in secret, because a repeat with a new ID would be a second order.
- *Repeats.* A read is repeated at most twice after a lost connection. A change is repeated only if the caller asks for it, and always with the same ID.
- *State.* `state` from an answer goes into the next change. The caller does not handle `ETag`.
- *Tracing.* The caller may give a function that adds `traceparent`. The SDK itself has no telemetry and sends nothing home.
- *Versions.* If the backend says that it does not offer this version of the API, the answer is a problem with the version to install.

It holds no rule of the bank. It does not judge an amount, a limit, a day or an account number beyond the form in the API file.

## The command line

One npm package, `@banking-lab/cli`, with the command `bank`. It runs on Node.js 24 and 26.

```text
bank sign-in --url https://be.bank.test --level prepare --agent
bank accounts list
bank payments prepare --account acc_01 --name "Marc Dupont" --number FR7630006000011234567890189 --amount 50.00
bank payments prepared prp_01
bank payments show pay_01 --output json
```

The third command prints the result of the name check, the text that the payer has to read, and the link on which the payer confirms.

**The commands come from the API.** Each operation names its command in `x-cli`, such as `payments list`. Fields of the call become options, or `--input file.json` holds the whole call. 105 of the 110 operations of a bank have a command. Five have none: the two pages of the sign-in, the two steps of the confirmation that belong to a page, and the report of a fault, which `bank` sends by itself only if the person allowed it. A check fails if an operation has neither a command nor a reason here.

**For agents and scripts:**

| Need | How |
|---|---|
| Output that a program can read | `--output json` gives exactly the data of the API. Without a terminal this is the default. Data goes to *stdout*, everything else to *stderr* |
| Errors that say what next | The problem of the API as JSON, with `nextStep` and `retry` |
| No surprise | It never asks a question and never waits for a key. What is missing is an error that names the option. The one wait is `sign-in`, which waits at most five minutes for the browser and says so |
| Exit codes | 0 done, 1 refused by a rule, 2 wrong use, 3 sign in again, 4 not found, 5 changed meanwhile, 6 not possible now, 7 unknown whether it counted |
| Safe repeats | `--call-id` for every change. Without it the command makes one and prints it before it calls, so that a repeat after a break can use the same |
| What can I do | `bank whoami` lists the commands that this session can use at this moment |
| Try before it counts | `--dry-run` prints the call and sends nothing |
| Practice | `bank --practice` answers from recorded examples in the package, without a bank and without a sign-in. Every line of it is marked *practice* |

**Documents in the package.** `bank docs` lists the topics, `bank docs payments` shows one, and `bank docs --search refund` finds one. `bank help payments prepare --output json` gives options, allowed values, rules, answers and an example. The files are plain Markdown in the package, with an `AGENTS.md` as the first page for an agent. They are made from the same commit as the program, so they are those of the installed version. No document is loaded from the internet.

**The session.** After `sign-in` the token lies in a file that only this user of the computer can read. It ends after five minutes without a call (CUS-05), so a stolen file is of use only for a short time. `--session` names another file, so that two agents do not share one. The token never appears in an output, a log or an error. Whoever is the same user on the same computer can read the file. A key store of the operating system would protect it better, but each system has another one, and it does not exist in a container.

**What the command line refuses to do.** It takes no element of a login, not even as a hidden input. It does not hide a warning of the bank. It does not keep an account number or a name on the disk.

## The first ten minutes

| Who | Does | Sees |
|---|---|---|
| A developer | Installs the SDK, runs the example of the first page with the test `fetch` | A prepared payment, without a bank |
| A person with an agent | Installs the command line, runs `bank --practice payments prepare ...`, then `bank sign-in` | The same commands, first with examples and then at the bank |
| An agent | Reads `AGENTS.md`, calls `bank whoami` and `bank help ... --output json` | What it may do, each field, and what an error means |

A test plays each of these from an empty folder at every release, with the packages that go to the banks.

## Versions

The SDK and the command line have the version of the product. Each says which version of the API it needs. A new version that takes a function away, or changes a type so that a program no longer compiles, raises the first number. Each release has a list of changes made from the changes themselves, and says what a caller has to do.

## What is not in it

- a server of its own for agents (MCP). The command line serves them. If one is wanted later, it can be made from the same API file
- an SDK for another language. The API file allows anybody to make one
- a way for a customer or an agent to order a payment without a page of the bank. An approved rule asks for both elements for each payment, and only the provider may see them

## What was tried

[[API-Contract]] names the test of the generated code. The hand-written part, the packages and the command line do not exist yet.
