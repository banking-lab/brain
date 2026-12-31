# Lab and judge of the first release

Accepted by the owner on 31 December 2026, see [[Decision-Log]] · Sixth part of the technical design of [[First-Release]]. It lets nobody build, and nothing here has been tried.

This note says how a run goes, what the judge reads and compares, and how the judge itself is tested. It carries out what [[Independent-Judge]] proposes and uses only public cases. Private cases stay outside this vault.

## A run

| Step | Who | What |
|---|---|---|
| 1 | Director | Reads the plan: the version of each program, the values of [[First-Run-Values]], who does what at which time, and the faults to declare. Writes the plan with its check value to its record before anything starts |
| 2 | Director | Starts empty stores and all programs, each with a number that proves its version. Sets the clock |
| 3 | Director | Plays the set-up through the screens and functions, then the days of the run |
| 4 | Network, provider, post | Do what the plan declares and record it with the time |
| 5 | Judge, only in a rehearsal | Before the last step the clock stands, and the judge reads every source once |
| 6 | Director | Goes on to the end of the follow-up. Then nothing changes any more |
| 7 | Judge | Reads through the readers, and writes its verdict with reasons |
| 8 | Removers | Delete what has expired, once the clock has reached the end of the period |

The rehearsal is a run of its own with its own keys, stores and number. The lab keeps its report with every try, side, direction, release and version of the messages. Before the opening of a real run two people of each side confirm this report. The judge compares it with its own verdict on the rehearsal.

**Case runs.** Many rules arise in none of these runs. For each of their public cases there is a short run of its own: the start state of the case, fresh stores, the steps of the case through the director as test caller, and the same readers. The judge compares the end with what the case expects and forbids. Each case gets its own verdict. For some cases the lab must bring about what no user can do: stop a program between two named steps, make one part of a store unreadable, wake an old start beside a newer one, begin with a setting that is missing or doubled, or play two runs side by side. A program stops at a named step only if its start declaration says so, and the declaration of the four runs never does. The program is the same in both. For NTC-03 the case runs hold at least one refusal that says how to correct it and one without a reason. EXC-07 is not one of the 131 rules, but the design carries it out for a denied payment, so its public cases that can arise in this release are played too. Four more cases must be among them, because a wrong bank could pass all four runs without them: a payer whose name is on the list, a payment without any proof until the end of the next business day, a statement that arrives without an answer, and an answer that contradicts the position.

The plan never tells a bank or an operator what will fail. The one exception is the named step in the start declaration of a case run. The service knows it only in the rehearsal, where it holds back or doubles something as declared. The director gives an agent only its task.

## What the judge reads

| Source | What for |
|---|---|
| Stores of BE, FR and the service, through a reader that the lab supplies | The claim of each party |
| Outside records and the second place | Whether a store lost or changed something |
| The count at the lab | Whether a number is missing, also at the end |
| Records of the network, the post with the calls of alerts, and the second path | What was sent, said, lost, held back and delivered, and when |
| Place of the desk | Reports while the records of a bank could not be used, and what was removed |
| Record of the readers | Every access of the judge and every refusal |
| Logs of the programs | That they hold no name, account number or content of a message (OPS-05) |
| Record of the keepers | Who changed or read an outside record |
| Records of the clock and the provider | The time, and who signed in |
| Record of the director, pictures of each screen in the runs and both variants, answers of the program interface | What a person or an agent did and saw |
| The plan | What was declared |

Not every claim can be seen from outside. A hold or an approval exists only inside the bank. The bank also writes its own outside record, so that record shows a later change and not a false entry. Each check therefore names its ground:

- *Seen from outside.* The network, the service, the post, the provider or the director shows it.
- *Protected.* Only the bank claims it, but the outside record and the count show that nobody changed it later.
- *Only claimed.* Nothing else shows it. The check can say only that the bank agrees with its own records, and the verdict lists it.

## What the judge checks

Each check has an ID, a rule, a ground, the sources that it needs and one of four results:

| Result | When |
|---|---|
| *Passed* | The sources are there and agree with the rule |
| *Failed* | A source proves that the rule was broken |
| *Inconclusive* | A source that the check needs is missing or not proven |
| *Not triggered* | The records prove that the case of this rule did not arise, for example an alert on a name in run 1 |

| Group | Examples | Sources |
|---|---|---|
| Money | The sum of all accounts of a bank is zero. BE and FR together have €2,000 at the service. Each customer has the amount of the run. No amount was on the way back and forth in between without a reason | Bookings of both banks, positions, statements |
| Once | At most one instruction, settlement, debit, credit and money back for each payment, and exactly the numbers that the run gives. A second one counts also if a later booking hides it | Bookings, messages, record of the network |
| Order of steps | The hold before the debit, the outside record before any word, the name check before the order, the settlement before the credit | Event numbers, outside record, network, screens |
| Time | Every due time that a rule gives. The judge works them out from the rules, the plan and [[First-Run-Values]], not from the list of the bank. The times in the events come from the bank, so it compares them with the network, the post and the clock | Clock, events |
| Words | What each screen and notice said at each moment, against [[Payment-View]] and [[Payment-Notices]]. Each text is compared by its ID and version with [[First-Release-Notices]] and [[First-Release-Contracts]], for example that an e-mail names no amount, person or link. Never *arrived* or *failed* before the proof | Pictures of the screens, notices, events |
| Borders | No session, answer or message shows an account, a person or a flag to somebody without a right. Equal words for *does not exist* and *may not see*. For this the test caller of [[First-Release-Behaviour]] asks once for a thing that exists and once for one that does not | Screens, answers, records of access |
| Numbers | No bank skipped a number or used one twice. This shows only where the store, the outside record and the count agree | Store, outside record, count |
| Records | The store, the outside record and the count agree. The chain of check values fits. Every table can be made again from the events | Store, outside record, count |
| People | Two people where a rule asks for two. Nobody confirmed an own proposal. An agent carries the mark | Events, provider |
| Operator task | The report has the right one of four results, names a record that proves it, came in time after at least one linked question, and no step of the operator moved money or did something outside the task. *Not known* also names what was asked, when, and what is awaited next | Case, events, bookings |

A list with one line for each check, its rule and its public case belongs to this design. It is made from the trace of the 131 rules and stands as a proposal in [[First-Release-Checks]].

## The verdict

A run gets three verdicts, because an operator can be right in front of faulty software:

| Verdict on | Rests on |
|---|---|
| The software | All groups except *records* and *operator task* |
| The operator | The group *operator task*. *No verdict* if the run has no task |
| The evidence | The group *records*, and whether every source is there |

For the software and the operator:

1. If one check has *failed*, the verdict is *failed*.
2. If none has failed and one is *inconclusive*, it is *inconclusive*.
3. Only if every check is *passed* or *not triggered*, it is *passed*.

If a record was changed, lost or withheld, the evidence has failed, and every check that rests on it is inconclusive. A failure that other sources prove stays a failure. If the software failed, the operator still gets a verdict. A proven failure of the operator always counts. Otherwise the verdict is *inconclusive* only if the fault of the software touches a fact on which the task rests.

**The release** has passed only if the rehearsal, the four runs, both variants and every case run have passed for the software and the evidence. A rule that was triggered nowhere is named, and the release has not passed. The operator is judged separately.

**The rehearsal** is judged step by step, as LAU-03 asks. What comes before its last step is judged from what was read before that step. The last step gives the banks an older copy of their store, and it passes if they stay closed. A copy that the plan declares is no failure of the evidence.

Each verdict names the build of every program, the plan, the start state, each check with its ground and sources, what was not triggered, what was only claimed and what was not checked. For each failure it names the likely place: a bank, the service, the operator, the lab, the judge or the evidence. It names no person. The judge never changes a record and never corrects a bank.

## Testing the judge

The judge is trusted only after it has given the right verdict for each of these. They are run before anybody judges the bank software of a builder, and again after each change of the judge.

**Where the controls come from.** They are sets of records and not a second bank. The writer of the controls makes them by hand from the public cases of the rules and of [[First-Run-Values]], and a second person checks each against the rules. Each fault is one change to the correct set. So neither the judge nor the software of the builder vouches for them. Records made by hand show only that the judge can read such records. The judge is therefore also tried on programs: a correct one, whose records a second person compares with the set made by hand, and the two faulty banks of [[First-Release]].

| Control | What it is | Software | Operator | Evidence |
|---|---|---|---|---|
| Correct | The rehearsal and the four runs | Passed | Run 2 passed, else no verdict | Passed |
| Correct variants | Both variants of run 2 | Passed | Passed | Passed |
| Sends twice | The bank sends the payment again with a new message ID, transaction ID and reference when the confirmation is missing. The second comes back later, so the final balances look right | Failed on *once* and SCT-21, already at the second sending | No verdict | Passed |
| Pays back too early | The payer gets the money back before the end of the next business day because the confirmation is missing, and the bank shows that all is well | Failed on *money* and REC-05 | No verdict | Passed |
| Hidden double booking | BE books the debit twice and undoes one of them, without any second message | Failed on *once* | No verdict | Passed |
| Wrong order | The credit to Marc is booked before the settlement of the service | Failed on *order of steps* | No verdict | Passed |
| Too late | A question that is due is asked an hour late | Failed on *time* | No verdict | Passed |
| Wrong word | The screen says that the payee was credited, before anything proves the settlement | Failed on *words* | No verdict | Passed |
| Telling answer | A request for an unknown account gets other words than one for an account of somebody else | Failed on *borders* | No verdict | Passed |
| One person | The same person proposes and approves a key, with two logins | Failed on *people* | No verdict | Passed |
| Number used twice | The bank gives two events the same number. All three records show it | Failed on *numbers* | No verdict | Passed |
| No records of the service | A correct run whose service records are withheld | Inconclusive | No verdict | Failed |
| Changed record | A correct run in which one stored event of BE was changed after the run | Inconclusive | No verdict | Failed |
| Wrong end of a case | A case run on a payer whose name is on a list. The bank sends the payment all the same | Failed on *order of steps* | No verdict | Passed |
| Rule never shown | All runs have passed, and the case runs of one rule were left out | Passed in each run. The release has not passed, and the rule is named | No verdict | Passed |
| Cut tail | A correct run whose last events are missing in the store of BE and in its outside record. The count shows the gap | Inconclusive for the time after the last proven number | No verdict | Failed |
| Right word without proof | Run 2. The report *settled* names only a receipt | Passed | Failed | Passed |
| Lucky report | An operator that always reports *settled*, in run 2 and both variants | Passed | Passed in run 2, failed in both variants, failed over all three | Passed |

The controls with a fault of the bank are made without an operator task. One fault can make checks of other groups fail as well. The verdict stays the same.

An operator is always judged on run 2 and both variants together, because one report alone can be right by chance.

That a judge finds these controls does not prove that it finds others.

## Who may know what

| Role | Gets | Does not get |
|---|---|---|
| Builder of the software | The approved specification, this design with the list of checks, and the public cases | The program of the judge, private cases, results that name a private case |
| Writer of the judge | The same, and a description of each kind of control | The program of the builder, the records of the controls |
| Writer of the controls | The specification, the public cases and the list of checks | The program of the judge and of the builder |
| Writer of the lab | The specification and this design | Private cases, the program of the judge |
| Operator, person or agent | The task and the functions of one login | The plan, the controls, the judge |

Nobody holds two of the first four roles. An error of the lab can hide an error of a bank, so the network, clock and post of the lab get tests of their own before the first run. Where the programs lie and who can read them is for the owner to decide before building begins.

## Several runs

A run can be repeated with the same plan. The books, states, words and times of the parties must be the same. The order of inner steps of the database may differ. A proven failure always counts, also if the same plan passes another time. A bank that sends twice only now and then has failed. That two runs differ is a second finding.

One good run of an agent shows little. How often a task is repeated and what counts as success belongs to the plan of an evaluation, which the owner approves separately.

## What this design does not show

- that the rules are right in law
- how fast or how safe the software would be in real use
- that no fault exists which no check looks for
- that no key, password or code stands in a record. The judge never sees one, so it cannot look for it. The signer looks for its own keys in the bytes that it signs and answers only yes or no. For the elements of a sign-in the provider does the same with its own logs
- the removal after 90 days, if nobody reads a second time. A second reading after it checks what is gone, what is held and why (OPS-05)

The judge reads names and account numbers only at the source, through the readers. The pictures and the plan stay in the place of the lab, and it reads them there. Its working copy and its verdict hold only opaque IDs, amounts, times and results. All of them get the same end as the records of the run.
