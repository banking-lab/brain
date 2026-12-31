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
| Origin | Made from the API files and never edited: the types by Orval, and one function for each operation by a small generator of our own over these types. The rest is written by hand and listed below |

| Entry | Holds |
|---|---|
| `@banking-lab/sdk` | `createClient`, the forms of an answer, help for money, call IDs and pages of a list |
| `@banking-lab/sdk/customer` | The operations of a customer |
| `@banking-lab/sdk/staff` | Those of the staff |
| `@banking-lab/sdk/desk` | Those of the desk |
| `@banking-lab/sdk/testing` | A `fetch` that answers from the examples in the API files, for tests without a bank |

The functions and commands of the clearing service come from the same generator and lie in a package of the lab. A bank does not get them.

```ts
import { createClient, newCallId } from "@banking-lab/sdk";
import { preparePayment, readPreparedPayment } from "@banking-lab/sdk/customer";

const client = createClient({ baseUrl: "https://be.bank.test", token: () => session.token });

const prepared = await preparePayment(client, {
  callId: newCallId(),
  body: { accountId, payeeName: "Marc Petit", payeeNumber: "FR7699999000010000000000115", amount: "50.00" },
});

if (prepared.kind === "problem") {
  console.error(prepared.problem.nextStep);
} else if (prepared.kind === "unknown") {
  console.error("Send it again with", prepared.callId);
} else if (prepared.data.fields.length > 0) {
  for (const field of prepared.data.fields) console.error(field.field, field.message);
} else {
  const { accountText, nameCheck, confirmLink } = prepared.data;
  const text = accountText ?? nameCheck?.text;
  if (text) console.log(text.paragraphs.join("\n"));
  console.log(confirmLink.href);
}
```

If no field is wrong, the example prints the text and the link, also after *almost* or *no match*. The person decides on the page behind the link. `ready` only says whether the terms can be shown already.

**Every answer has one of three forms**, and the compiler makes the caller look at each:

| `kind` | Means | Holds |
|---|---|---|
| `done` | The bank answered with a success | `data`, `state` for the next change, `requestId`, `outsideRecord` |
| `problem` | The bank answered that this call did nothing | `problem` with code, next step and whether to try again |
| `unknown` | No answer came, or one that cannot be read, or the bank says that the call may still count (`may-still-count`, `still-being-decided`, `internal`) | For a change the call ID to send again, and the problem if one came. A read becomes *unknown* only after `may-still-count` or a lost answer |

The SDK throws only if the caller made a mistake in the program, such as a missing address. A lost answer is no exception, because for a payment it is a normal case with its own words (MSG-02).

What the hand-written part does:

- *Session.* In a page it uses the cookie of the browser and holds nothing. In Node.js the caller gives a function that returns the token. `createClient` also takes a `fetch` in place of the usual one, for tests and for the director of the lab. The SDK never stores a token and never writes one into an error.
- *Call IDs.* The caller makes one for each intention. The SDK sends it unchanged in every repeat. It never makes one in secret, because a repeat with a new ID would be a second order.
- *Repeats.* A read is repeated at most twice after a lost connection. A change is repeated only if the caller asks for it, and always with the same ID.
- *State.* `state` from an answer goes into the next change. The caller does not handle `ETag`. The compiler asks for it where the API does.
- *Tracing.* The caller may give a function that adds `traceparent`. The SDK itself has no telemetry and sends nothing home.
- *Versions.* The SDK carries the lowest release of the backend that it needs and compares it with `Bank-Release` in each answer. The backend answers a version of the API that it no longer offers with `wrong-release`, and the field `install` names the lowest version of the package that fits.
- *Trust.* The SDK has no switch that turns off the test of a certificate. A program that needs another root gives it to its own runtime.

It holds no rule of the bank. It does not judge an amount, a limit, a day or an account number beyond the form in the API file.

## The command line

One npm package, `@banking-lab/cli`, with the command `bank`. It runs on Node.js 24 and 26.

```text
bank sign-in --url https://be.bank.test --level prepare --agent
bank accounts list
bank payments prepare --account-id acc_01 --payee-name "Marc Petit" --payee-number FR7699999000010000000000115 --amount 50.00
bank payments prepared prp_01
bank payments show pay_01 --output json
```

The third command prints the result of the name check, the text that the payer has to read, and the link on which the payer confirms.

**The commands come from the API.** Each operation names its command in `x-cli`, such as `payments list`. Commands of the desk begin with `desk`, those of the service with `service`, so none stands for two operations. 110 of the 119 operations of a bank have a command. Nine have none: four of the sign-in in the browser, four that open, confirm and order a payment on a page, and the report of a fault, which `bank` sends by itself only if the person allowed it. A check fails if an operation has neither a command nor a reason here.

| Part of a call | On the command line |
|---|---|
| ID in the address | A value without a name, in the order of the address |
| Field of the call or of the query | `--` and its name with small letters and dashes: `payeeName` is `--payee-name` |
| Field inside a field | With a point: `--amount.cents 5000` |
| List | The option once for each entry |
| Call with a kind | The kind first: `bank proposals create right.remove --right-id ...` |
| Call ID, expected state | `--call-id`, `--state` |
| Everything at once | `--input file.json`, or `--input -` |

**For agents and scripts:**

| Need | How |
|---|---|
| Output that a program can read | `--output json` gives one object with `data`, `state`, `requestId` and `outsideRecord`. Without a terminal this is the default. It goes to *stdout*, everything else to *stderr* |
| Nobody approves what nobody read | A change that needs the state of a thing asks for `--state`. Without it the command fails and names the command that shows the thing. It never reads the state by itself |
| Errors that say what next | The problem of the API as JSON, with `nextStep` and `retry`. If it is not known whether a change counted, it says so and gives the call ID |
| No surprise | It never asks a question and never waits for a key. What is missing is an error that names the option. The one wait is `sign-in`, which waits at most five minutes for the browser and says so |
| Exit codes | 0 done, 1 refused by a rule, 2 wrong use, 3 sign in again, 4 not found, 5 changed meanwhile, 6 not possible now, 7 unknown whether it counted. `x-exit-codes` in the API file gives each problem code its number. A prepared payment with `ready: false` ends with 0, because the bank stored it. `ready`, `fields` and the text in the output say what is missing |
| Safe repeats | `--call-id` for every change. Without it the command makes one and prints it before it calls, so that a repeat after a break can use the same |
| What can I do | `bank whoami` lists the commands that this session can use at this moment |
| Try before it counts | `--dry-run` prints the call and sends nothing |
| Practice | `bank --practice` answers from the examples in the package, without a bank and without a sign-in. The object then also holds `practice: true`. An example answers only the call to which it belongs: the same content, or the same ID in the address. Any other input ends with exit code 2 and the list of the inputs that work, so a wrong name never seems to fit. If several fit, the first counts, and `--example almost` chooses another. An operation without an example says so |

**Documents in the package.** `bank docs` lists the topics, `bank docs payments` shows one, and `bank docs --search refund` finds one. `bank help payments prepare --output json` gives options, allowed values, rules, answers and an example. The files are plain Markdown in the package, with an `AGENTS.md` as the first page for an agent. They are made from the same commit as the program, so they are those of the installed version. No document is loaded from the internet.

**The session.** After `sign-in` the token lies in a file that only this user of the computer can read. It ends after five minutes without a call (CUS-05), and at the latest after one hour for a customer or eight hours for the staff. Until then a stolen file can be used, within the level of the session. The person can end it from page C9. `--session` names another file, so that two agents do not share one. The token never appears in an output, a log or an error. Whoever is the same user on the same computer can read the file. A key store of the operating system would protect it better, but each system has another one, and it does not exist in a container.

**The certificate of a bank in the lab.** `setup` makes a root certificate for each party and writes its public part to a file. `bank --ca-file be-root.pem` adds it for this program only, and `sign-in` remembers the path. Without it the error names the option. A browser needs the same file once, and the computer needs the name of the bank in its list of hosts. The guide in the package has both steps for each system. No option turns the test off.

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

[[API-Contract]] names what was tried: the generated types, the functions over them and the three forms of an answer, in a trial of about 100 lines that is no part of the product. How practice chooses an example was tried with the SDK and not with the command line. The packages, the documents in them and the command line do not exist yet.
