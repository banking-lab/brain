# Platform changes

Proposed on 31 December 2026. This note lists what the new version of the technical design changes in texts that the owner accepted, what stays, and what the owner decides. It changes nothing by itself. [[Principles-And-Accepted-Design]] compares the principles with the earlier version. This note says how the new one settles each point.

## What changes

| Accepted text | It says | New |
|---|---|---|
| [[First-Release-Design-Choices]], languages | TypeScript for the banks, the service, the lab and the screens | Rust for the bank, and proposed for service and lab. TypeScript for SDK, command line and pages. The judge stays in Python |
| [[First-Release-Architecture]], programs of a bank | The bank program serves the screens | A container `edge` serves the pages and passes calls on. `worker`, `setup` and a telemetry collector come in addition |
| [[First-Release-Interface]], form of a call | Functions with a JSON body, without names and version | The API files of [[API-Contract]]. The tests, answers and rights are the same |
| [[First-Release-Interface]], functions for customers | Only a screen can call them | A program can too, except for the choice to go on after a warning about the name, the confirmation and the order |
| [[First-Release-Interface]], B10 | The auditor reads only on a screen | Also by program. OPS-04 asks for a record of each access and names no screen |
| [[First-Release-Screens]], program interface | Customers have none | The same as above. Two new pages, C9 and C10, with new words in [[Frontend-Architecture]] |
| [[First-Release-Behaviour]] and [[First-Release-Screens]], agents | An agent can do what its operator can do | A level that the person chooses at the sign-in. A session of an agent cannot give a second approval |
| [[First-Run-Plan]] and [[First-Release-Judge]] | The director plays customers and staff through screens and functions | The director also uses the command line. The logs that the judge reads now include telemetry. Whether a run is played both ways is open |
| [[First-Build]] and [[Trial-Package]] | A trial in TypeScript without screens | See **For the owner** |

The check of the first appointments in B9 stays outside every program, also outside the command line. SYS-01 wants it where the first administrator cannot reach it.

## What stays

- the 131 approved rules, without a change of a word
- the notices, agreements and words of the second path
- [[First-Release-Data]], [[First-Release-Messages]] and [[First-Release-Trace]], apart from the form that [[Data-Architecture]] adds
- the course of a payment, the clock, start and stop, and what happens in a failure in [[First-Release-Architecture]]
- the made-up provider, PostgreSQL, one computer, and the separation of builder and judge

## One sentence for the contracts

The contract says that the confirmation counts for what the screen shows. That still fits, because every payment is confirmed on a page. It also says that the bank does not offer an account that another person uses for the customer. It says nothing about a program or an AI agent of the customer. Proposed for part 7 on the safe use of the login:

> You can let a program on your computer, also one with artificial intelligence, look at your account and prepare payments. You alone confirm a payment, on our page. Never give your device or your secret to a program or to another person. What a program has read, it can pass on.

Whether the law of Belgium or France asks for more in such a case was not studied. In the lab it is a careful text. A real bank would need an answer first.

## For the owner

| Choice | Proposed | Otherwise |
|---|---|---|
| The new version as a whole, with the changes above | Accept it after the review by the roles | The first version cannot stand beside the new principles |
| Languages of service, lab and judge, which the principles do not name | Service and lab in Rust, judge in Python | All in TypeScript as accepted. The builders then need more languages in the backend |
| What is built first | The steps 0 to 3 of [[Build-Quality]] as the new small trial: a measurement of the computer, the SDK with practice answers, the rules of one payment, and run 1 by API. Then a report and a new question | The whole release at once. The effort and the speed are still unknown |
| How a failed check is stopped | The free plan with the way in [[Build-Quality]] | A paid plan of GitHub, which can force it. Its price was not looked up |
| How long an old version of the API works | 12 months after the next one | Shorter or longer. It matters only once somebody outside uses the API |
| Publishing the packages on npm | Not now. Files only | It needs a name that the owner registers, and makes the packages public |

## What is not known

- whether all containers fit on one ordinary computer
- how much work the building is
- how long eight days of a run take with the outside record after each step
- whether a customer understands page C9
