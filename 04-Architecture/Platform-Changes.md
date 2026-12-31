# Platform changes

Proposed on 31 December 2026. This note lists what the new version of the technical design changes in texts that the owner accepted, what stays, and what the owner decides. It changes nothing by itself. [[Principles-And-Accepted-Design]] compares the principles with the earlier version. This note says how the new one settles each point.

## What changes

| Accepted text | It says | New |
|---|---|---|
| [[First-Release-Design-Choices]], languages | TypeScript for the banks, the service, the lab and the screens | Rust for the bank, and proposed for service and lab. TypeScript for SDK, command line and pages. The judge stays in Python |
| [[First-Release-Architecture]], programs, and who may reach whom | The bank program serves the screens | A container `edge` serves the pages and passes calls on. `worker`, `setup` and a telemetry collector come in addition. The table of connections in [[Backend-Architecture]] takes the place of the old one for the programs of a party |
| [[First-Release-Architecture]], a program that starts again | The whole party takes a new number | The same, except for the new `worker`, `edge` and `telemetry`, which hold nothing |
| [[First-Release-Interface]], form of a call | Functions with a JSON body, without names and version | The API files of [[API-Contract]]. The tests are the same. The answer *may still pay* gets a code of its own for every change |
| [[First-Release-Interface]], each call that shows something is an event | Without an exception | A call that a page repeats by itself is an event only if it shows something new |
| [[First-Release-Interface]], functions for customers | Only a screen can call them | A program can too, except to open, confirm and order a payment, and to choose *go on* or *take over the name* |
| [[First-Release-Interface]], B10 | The auditor reads only on a screen | Also by program. OPS-04 asks for a record of each access and names no screen |
| [[First-Release-Interface]], order key | The caller gives it | The bank makes it with the prepared payment, and the caller sends it. One prepared payment gives at most one order |
| [[First-Release-Data]] | Knows no prepared payment, no call and no level of a session | Seven additions, listed in [[Data-Architecture]] |
| [[First-Release-Screens]], program interface | Customers have none | The same as above. Two new pages, C9 and C10, and a warning one minute before a session ends, with new words in [[Frontend-Architecture]] |
| [[First-Release-Behaviour]] and [[First-Release-Screens]], agents | An agent can do what its operator can do | A level that the person chooses at the sign-in. An agent cannot give the second half of a step for two, and cannot record that somebody proved who they are or what a payer said |
| [[First-Run-Values]] | Names none of these | Three new values, see **For the owner** |
| [[First-Run-Plan]] and [[First-Release-Judge]] | The director plays customers and staff through screens and functions. Nothing tests a level or an agent | See **What the judge has to test** |
| [[First-Build]] and [[Trial-Package]] | A trial in TypeScript without screens and sign-in | See **The small trial** |

The check of the first appointments in B9 stays outside every program, also outside the command line. SYS-01 wants it where the first administrator cannot reach it.

## What stays

- the 131 approved rules, without a change of a word
- the notices, agreements and words of the second path
- [[First-Release-Data]] apart from the additions above, [[First-Release-Messages]] and [[First-Release-Trace]]
- the course of a payment, the clock, start and stop, and what happens in a failure in [[First-Release-Architecture]]
- the made-up provider, PostgreSQL, one computer, and the separation of builder and judge

## One sentence for the contracts

The contract says that the confirmation counts for what the screen shows. That still fits, because every payment is confirmed on a page. It also says that the bank does not offer an account that another person uses for the customer. It says nothing about a program or an AI agent of the customer. Proposed for part 7 on the safe use of the login:

> You can let a program on your computer, also one with artificial intelligence, look at your account and prepare payments. You alone confirm a payment, on our page. Never give your device or your secret to a program or to another person. What a program has read, it can pass on.

Whether the law of Belgium or France asks for more in such a case was not studied. In the lab it is a careful text. A real bank would need an answer first.

## What the judge has to test

A bank could ignore the level of a session and still pass every accepted check. Proposed:

- The level, *by program* and *by agent* stand in each session and each event, so the judge can read them.
- New checks: no event above the level of its session, no second half of a step by an agent, no confirmation without a session of a screen, and nothing in the telemetry that must not be there.
- One more faulty version of the software: a bank that ignores the level.
- Run 1 goes by the command line, with the confirmation on page C10. Runs 2 to 4 go on the pages. The operator task is done by an agent with the command line. The case runs use the API.

These lines are written into [[First-Release-Checks]], [[First-Case-Runs]] and [[First-Run-Plan]] only after the owner has accepted them. [[First-Release-Checks]] itself is not accepted yet.

## The small trial

The owner allowed a small trial on 31 December 2026, see [[Decision-Log]]. The proposal is to keep it small and to change it with the design: the steps 0 to 3 of [[Build-Quality]]. The new trial is another one than the owner allowed, so it needs a new yes.

| Allowed on 31 December | In the new form |
|---|---|
| One payment as in run 1, two banks, the service with one pass, clock and network | Stays |
| One restart and one lost confirmation | Stay, as tries 3 and 4. A lost answer to the order comes in addition |
| An order of €250 and one of €0 are refused | Stays |
| No screens and no sign-in | No pages. A sign-in and a confirmation by API, with a provider of the lab that answers without a person. Otherwise the builders would need a back door |
| TypeScript | Rust for the programs, TypeScript for the SDK |
| | New: the SDK from the API files, practice mode of the command line, the check link to a program of the lab, and the measurements of steps 0 and 3 |
| AI agents in a project of their own, a new private repository that the owner creates | Stays |
| In a cloud session, as an exception from *one ordinary computer* | Stays. Every figure then holds for this session only. The computer for the whole release is not named yet, and the owner names it before that question |
| At the latest 14 days after the repository is open, then a report as it stands | Stays. The work is larger than before, so it may end unfinished. The report then says which step was reached |
| Only AI usage that is already paid for, no other paid service, checks not in GitHub Actions | Stays |
| Different writers for software and lab, who read this vault and write only in their repository | Stays |
| One message stops it, and nothing is deleted without the word of the owner | Stays |
| Not the whole release, not the judge | Stays |

*What it does not tell.* It has no page, no staff, no opening and no worker, so it says little about the effort of the whole release.

## For the owner

| Choice | Proposed | Otherwise |
|---|---|---|
| The new version as a whole, with the changes above | Accept it after the review by the roles | The first version cannot stand beside the new principles |
| Languages of service, lab and judge, which the principles do not name | Service and lab in Rust, judge in Python | All in TypeScript as accepted. The builders then need more languages in the backend |
| What is built first | The small trial in its new form. Then a report and a new question | The whole release at once. The effort and the speed are still unknown |
| Three values | A session of a program ends at the latest after one hour for a customer and eight hours for the staff. A prepared payment ends 24 hours after its last change. An old version of the API works 12 months after the next one | Other values. No approved rule names one. The third matters only once somebody outside uses the API |
| An agent that nobody declared | Accept it as a limit. The person is asked at each sign-in of a program | Refuse a second approval to every program. Then an operator without an agent also has to approve on a page |
| How a failed check is stopped | The free plan with the way in [[Build-Quality]] | A paid plan of GitHub, which can force it. Its price was not looked up |
| Publishing the packages on npm | Not now. Files only | It needs a name that the owner registers, and makes the packages public |

## What is not known

- whether all containers fit on one ordinary computer
- how much work the building is
- how long eight days of a run take with the outside record after each step
- whether a customer understands page C9
- who holds the key that signs a delivery, and how a bank gets the public part. This is decided before step 7
