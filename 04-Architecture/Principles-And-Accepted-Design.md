# Principles and accepted design

This note compares the owner's [[Design-Principles]] of 31 December 2026 with what the owner accepted earlier on that day. It is a reading of the lab and changes no text by itself. The new design of the first release settles each row. *Replaced* means that the principle speaks against the accepted text, so the later word of the owner counts. *Added* means that the accepted text is silent. *Limit* means that an approved rule stays and bounds the principle.

| No. | Principle | What was accepted | Result | What the new design must settle |
|---|---|---|---|---|
| 1 | DP5 | TypeScript for the banks, the service, the lab and the screens, Python for the judge ([[First-Release-Design-Choices]], choice on languages) | Replaced for the programs of a bank | The frontend, the SDK and the command line are written in TypeScript, as the owner added. The clearing service, the lab and the judge are no product for a bank, so the principle does not name them. The judge still shares no program text with what it judges |
| 2 | DP1, DP3, DP9 | Screens and a program interface. A command line and packages “come later or not at all” ([[Decision-Log]], 31 December) | Replaced | Both belong to the design now. The interface becomes a contract from which the SDK is made or checked |
| 3 | DP9 | “Customers have no program interface” ([[First-Release-Screens]]), and only a screen can call the functions for customers ([[First-Release-Interface]]) | Replaced | Which customer functions the command line offers. SEE-01 already lets a program see what its person sees |
| 4 | DP9 | An authorisation with both parts of the login for each payment, bound to amount and payee ([[Bank-Configuration]], CUS-05, approved) | Limit | An agent of a customer can prepare a payment. The person confirms each one with both parts. The agent never holds the device or the secret. The contract of the customer says the same in clauses on confirming and on keeping the login safe, and it speaks of “the screen”. Its words must fit a payment that was prepared on the command line |
| 5 | DP9 | VOP-01 to VOP-04 (approved) show the result of the name check to the payer before the consent | Limit | A warning that an agent read has not reached the payer. The page on which the person confirms has to show it |
| 6 | DP9 | An agent works in the session of one operator with all rights of this operator, for one task ([[First-Release-Behaviour]]) | Open | Agents become a normal way of working. Whether an agent gets fewer rights than its person, how its session begins on a command line and how it ends |
| 7 | DP4 | The bank program serves the screens ([[First-Release-Architecture]]) | Replaced | One image for the backend and one for the frontend, or more. The small programs beside the bank program, such as signer, courier, recorder, desk and remover, need a place in this delivery |
| 8 | DP4 | “they cannot change the code”. Question 155 in [[Owner-Choices]] asks whether a bank may add software of its own | Settled in part | No change inside the product. Programs of a bank that use the SDK from outside fit the principle, and the owner has not named them |
| 9 | DP10 | One list of due steps inside the bank program. Only this program changes the store ([[First-Release-Architecture]]) | Partly replaced | Which work becomes a batch job. A job must not write around the bank program, or the design says how the one step of SCT-03 and the numbers of the events stay whole |
| 10 | DP10 | One made-up clock that the lab moves on. No program asks the computer for the time | Limit from the accepted plan | A cron job follows the clock of the computer. In a run the jobs have to follow the clock of the lab |
| 11 | DP10 | Each payment is a message of its own. MSG-01 to MSG-09 and CLR-01 to CLR-08 are approved for this | Limit | Files of payments between a bank and the service would need rules first. Without them the batch jobs of this release are the start and close of the day, the comparison of books and statements, reports and the removal of data |
| 12 | DP7 | Events for the judge, alerts and the outage record. No measurements and no traces | Added | What each layer logs, measures and traces, and with which free tools. OPS-05 keeps personal data out. No message between the parties has a field for a trace ID, so a trace ends at the border of a party ([[First-Case-Runs]]) |
| 13 | DP7, DP10 | One ordinary computer with free programs | Kept, with a doubt | More containers run on the same computer. Nobody has measured whether that fits |
| 14 | DP10 | No cache | Kept | A cache only “if needed”. With two customers no need is known, and SEE-02 and SEE-06 forbid an old balance |
| 15 | DP6 | Case runs and versions with one fault for the judge | Added | Tests of the builders with a stated measure. They do not replace the judge, and the builders do not see it |
| 16 | DP8 | A list of functions with their fields in words for an agent | Added | Documents inside each version, output for programs and a safe way for an agent to try the command line |
| 17 | DP2 | The name of the bank stands in its configuration. Colours and logo are left to the design | Added | A form for the brand of a bank and its check, also for contrast |
| 18 | DP11 | PostgreSQL 18, because version 19 was six weeks old. Node.js 26 ([[First-Release-Design-Choices]]) | Kept, to check | The rest of the stack is new: Rust with its libraries, the frontend, the tools for packages, tests and observability. Each choice needs a version and a document read now. *Modern* and *proven* can differ, as with version 19, and the design says why it picks one |
| 19 | DP12 | Nothing on the way of working of the builders, except that a private repository on the free plan of GitHub cannot force a check ([[First-Build]]) | Added, with a doubt | Types, formatting, checks and the steps from a change to a release. A check that nothing can force depends on the builders. A paid plan or a public repository would change that, and either is a choice of the owner |
| 20 | All | The small trial builds the smallest path from the accepted design, without screens ([[First-Build]]) | Open | The trial was planned for another language and has no SDK and no command line. Whether it comes first in a new form, or the whole release is handed over, is a choice of the owner once the new design stands |

## What does not change

The 131 approved rules stay as they are, and so do the made-up clock, the made-up sign-in, the form of the messages, PostgreSQL and the separation of builder and judge. No principle speaks against them.

## Where principles pull against each other

- *DP9 and DP3.* A session in a browser lies in a cookie that no script can read. A command line holds its session itself. One SDK has to serve both without weakening the first.
- *DP7 and OPS-05.* More traces mean more places in which personal data can appear.
- *DP4 and DP3.* A package on npm can be read and changed by whoever installs it. “Cannot change” can only mean that the bank may not, that a change is noticed, and that the backend trusts no client.

None of these needs an answer of the owner. The design settles them, and the roles check it.
