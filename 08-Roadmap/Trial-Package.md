# Trial package

Work order for the builders of the small trial · 31 December 2026. The owner allowed the trial on that day, see [[Decision-Log]]. [[First-Build]] holds its conditions, and this note says what the builders get. It allows nothing beyond the trial.

**Outdated and not handed over.** On 31 December 2026 at 16:29:16 UTC, after allowing the trial, the owner gave new principles for the design: a backend in Rust, an SDK and a command line in TypeScript, and containers and packages that a bank cannot change. They change the accepted technical design on which this package rests. Nobody builds from it. When the new design stands, the project proposes whether the trial changes with it, and this note is written again. The owner need not open the repository before that, because its 14 days would run.

## Get the package

Take this vault at the commit that the hand-over names, and run this from its root with a new folder outside the vault:

```
python3 -B scripts/trial_package.py ../trial-package
```

It needs a clean copy of that commit. It copies the parts listed at the end, notes the commit, prints the check value of each file and one value for the whole list. That last value must be the one in the hand-over. Put the folder into the repository of the trial and build from it alone. The rest of this vault is public and holds drafts, which do not count.

## What to build

Two banks, BE and FR, one clearing service, and as much of the lab as they need. All of it runs in the cloud session of the builders. The owner allowed this for the trial, although the design says one ordinary computer and no cloud. One writer makes the software and another the lab. Neither changes the work of the other. The writer of the software names in words what it needs from the lab.

| Step | Writer | Done when |
|---|---|---|
| 1. A store for each of the three parties with its own users and keys, the outside record of each bank, and the count | Software, the count by the lab | A user of one party cannot read the store of another. An entry that somebody changes in a store is found by comparing it with the outside record |
| 2. The clock and the network, with tests of their own | Lab | The clock stops at each window and each due time. A message can be held, lost and doubled as declared, and each of these is recorded |
| 3. One payment of €50 from Anna at BE to Marc at FR, with one pass of the service at 12:00 | Software | The books and positions are those of run 1, with one instruction and one settlement. An order of €250 and one of €0 are refused, and nothing is held for them |
| 4a. A try of its own from a fresh start: BE stops after *about to send* is recorded and before the receipt is recorded, and starts again before 12:00 | Both | The payment ends with the books of run 1, the instruction has left once, and the store of BE agrees with its outside record and the count |
| 4b. Another try from a fresh start: every copy of the advice to BE is lost until BE has the answer to its question | Both | The same end. BE asks once at 12:30 and books the settlement once from the answer. The later advice books nothing |
| 5. The report | Both | It names the time that the work took, the time and memory of a run, each failed attempt, each gap in the texts and what would have to change |

Each step ends with a commit that holds the programs, their tests, the raw results and the logs, because a session can end and lose its files.

## What is declared at the start

The trial has no set-up. Each try begins on Tuesday 2 March 2027 at 08:00 and ends on that day at 13:00. A script fills the stores with the start state, by ordinary events with their numbers:

- Both banks and the service are open, all flags for ordinary transfers are on, and the start of payments is confirmed. The programs still read the flags as CFG-02 asks.
- One current key for each sender and link is confirmed on both sides. They are made anew for each try and never stored in the repository.
- The opening positions of €1,000, €200 for Anna and €20 for Marc are booked as in the start state of [[First-Run-Plan]]. The two confirmations that BOK-03 asks for are declared.
- The two customers, their accounts and the right of each to order exist. A session of Anna is declared as valid.
- The lab gives as declared results: the name is a match, the consent of Anna is right, no name is on a list, and there is no sign of crime money, at BE before the sending and at FR before the credit. The banks record these results with the source *declared* and make no check themselves.

## What is left out

Leave these out, also where a text of the package speaks of them:

- screens, sign-in, people who approve something, and every function for the staff
- notices, letters, e-mails, alerts and the post
- the statements of the service and the questions about them, the cuts and the dated steps of a bank, apart from the question under SCT-21
- the second place of the service, stolen keys, the link check, the check link and the second path
- rejections, Returns, refunds, cancellations, and with them MSG-06
- the readers, the judge, the director as a program and the removal of records

Of the desk only the list of what arrives while BE is down is needed. Where a transaction of the design also records a duty to send a notice, leave that part out and say so in the report. A program of the trial may not take part in a run of the release.

The public cases in the package show how a rule is meant. The trial has to pass the steps above, and no case that needs something left out. Which cases it passes besides is worth a line in the report.

## Rules of the work

- **A rule comes first**, then the accepted design, then the plan. The exceptions in this note come before the design. Some tables still have the heading *Proposed decision* or *Required decision*. Every rule in the package is approved. A program that differs from a rule is wrong.
- **Days.** D is the day on which an order counts as received. D+1 is the next open day. B is the first instant after D+1.
- **A gap or a contradiction.** Do not fill it. Write the rule, the place and what you tried into `GAPS.md`, go on with other parts, and say which part waits. The project that owns this vault reads the file and answers there. If a small assumption lets the work go on without touching a rule, name it in the same file and mark it in the program.
- **Data.** Only the invented data of the package. No real person, bank, account, key or address.
- **Cost.** Only the AI usage that the owner already pays for, free programs, and the session itself. Run the checks in the session and not in GitHub Actions. If the database or the containers of the design do not run there, stop, save what exists and report it.
- **Limit.** 14 days from the day on which the repository is open, with the check and the report. On the last day the work stops as it is. It also stops when the owner says so, or when a contradiction blocks every step. Delete nothing without the word of the owner.
- **Access.** Work only in the repository of the trial and read this vault. Do not make it public, invite anybody or change its settings.
- **The check.** A person or agent who wrote none of it takes a fresh copy of one named commit and runs the steps again. The result is an observation and no verdict on the first release.

Do not begin the judge, its controls or the rest of the release. They need another yes of the owner.

## Parts

The script reads this table. *Cases* counts the rows of the tables of a note that have a column *Inconclusive if*, as [[First-Case-Runs]] does. They are the played rows whose rules all belong to the trial.

| Note | Part |
|---|---|
| [[First-Release-Design-Choices]] | section: For the owner |
| [[First-Release-Design-Choices]] | section: Words |
| [[First-Release-Design-Choices]] | section: Choices for the builder |
| [[First-Release-Design-Choices]] | section: What follows from them |
| [[First-Release-Architecture]] | section: The programs |
| [[First-Release-Architecture]] | section: Who may reach whom |
| [[First-Release-Architecture]] | section: One payment through the programs |
| [[First-Release-Architecture]] | section: Steps that wait for a time |
| [[First-Release-Architecture]] | section: Start and stop |
| [[First-Release-Architecture]] | section: When something fails |
| [[First-Release-Architecture]] | section: Rights in a store |
| [[First-Release-Data]] | section: Shared by every table |
| [[First-Release-Data]] | section: The store of a bank |
| [[First-Release-Data]] | section: The other places of a bank |
| [[First-Release-Data]] | section: The stores of the service |
| [[First-Release-Data]] | section: States and their changes |
| [[First-Release-Data]] | section: What counts together |
| [[First-Release-Data]] | section: What the database refuses by itself |
| [[First-Release-Messages]] | section: Three layers |
| [[First-Release-Messages]] | section: Kinds of messages |
| [[First-Release-Messages]] | section: Sending |
| [[First-Release-Messages]] | section: Receiving |
| [[First-Release-Messages]] | section: What is repeated, and what a repeat gets |
| [[First-Release-Messages]] | section: Examples |
| [[First-Release-Interface]] | section: The form of a call |
| [[First-Release-Interface]] | section: The answers to an order |
| [[First-Release-Interface]] | section: Functions for customers |
| [[First-Release-Interface]] | section: The kinds of events |
| [[First-Run-Plan]] | section: How a fact is read |
| [[First-Run-Plan]] | section: What is the same in every run |
| [[First-Run-Plan]] | section: Run 1. A payment |
| [[First-Run-Values]] | section: Time |
| [[First-Run-Values]] | section: Money |
| [[First-Run-Values]] | section: The two customers |
| [[First-Run-Values]] | section: Settings of the banks |
| [[First-Run-Values]] | section: Checks |
| [[First-Run-Values]] | section: The four runs |
| [[First-Run-Values]] | section: Names, contacts and small times |
| [[Bank-Configuration]] | rules: CFG-02 |
| [[Bank-Day]] | passage: Words. |
| [[Bank-Day]] | section: The accounts |
| [[Bank-Day]] | rules: BOK-01, BOK-02, BOK-03 |
| [[Bank-Day]] | section: Items and corrections |
| [[Bank-Day]] | section: First money |
| [[Customer-Accounts]] | rules: ACC-02, ACC-03 |
| [[Payment-Entry]] | rules: ENT-08 |
| [[Payment-Entry]] | section: The eight gates |
| [[Ordinary-Transfers]] | passage: Words. |
| [[Ordinary-Transfers]] | rules: ENT-10, SCT-01, SCT-03, SCT-05, SCT-08, SCT-09, SCT-10, SCT-21 |
| [[Ordinary-Transfers]] | section: From the order to the sending |
| [[Ordinary-Transfers]] | section: From the sending to the end |
| [[Ordinary-Transfers]] | section: Asking for a missing result |
| [[Ordinary-Transfers]] | section: Calendar and records |
| [[Payment-Recovery]] | rules: REC-05 |
| [[Message-Contracts]] | rules: MSG-01, MSG-02, MSG-03, MSG-04, MSG-05, MSG-08, PRF-02 |
| [[Message-Contracts]] | section: External ordinary mapping |
| [[Message-Contracts]] | section: Local semantic records |
| [[Message-Contracts]] | section: Shared identity sequence |
| [[Message-Contracts]] | section: Outgoing inquiry sequence |
| [[Signing-Keys]] | passage: Words used here. |
| [[Signing-Keys]] | rules: KEY-03 |
| [[Signing-Keys]] | section: Signing and checking |
| [[Clearing-Settlement]] | passage: Words used here. |
| [[Clearing-Settlement]] | passage: Opening money and funding. |
| [[Clearing-Settlement]] | passage: Which items are accepted. |
| [[Clearing-Settlement]] | rules: CLR-01, CLR-04, CLR-06, CLR-07 |
| [[Clearing-Settlement]] | section: Ordinary service |
| [[Clearing-Settlement]] | section: Both services |
| [[Bank-Start]] | passage: Words used here. |
| [[Bank-Start]] | rules: LAU-06 |
| [[Bank-Start]] | section: Starting again |
| [[Operational-Evidence]] | rules: OPS-01, OPS-04 |
| [[Bank-Day-Cases]] | cases: 3, 5, 6, 7 |
| [[Bank-Setup-Cases]] | cases: 18, 19, 20, 21, 22, 23 |
| [[Bank-Start-Cases]] | cases: 21, 23, 24, 25 |
| [[Clearing-Cases]] | cases: 1, 2, 5, 8, 12, 16, 19 |
| [[Delayed-Confirmation]] | cases: 5, 16, 17, 64, 74 |
| [[First-Payment-Cases]] | cases: 1, 2, 4, 6, 7, 8, 10, 11, 12, 13 |
| [[Operational-Evidence]] | cases: 1, 4 |
| [[Ordinary-Cases]] | cases: 2, 5, 6, 7, 8, 9, 16, 24 |
| [[Ordinary-Payment-Cases]] | cases: 2, 3, 4, 8, 9, 12, 22, 24, 25, 26, 30 |
