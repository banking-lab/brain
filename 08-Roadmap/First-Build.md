# Start of building

Proposal · 2026-12-31. This note prepares the question whether the first release may be built. The owner has not been asked yet. It allows nothing: no program, no new repository, no access and no cost.

The project that owns this vault writes the specification and does not build. Whoever builds gets the texts below and works in other repositories.

## What must be true before the question

| Condition | State on 31 December 2026 |
|---|---|
| Every rule that the release needs in full is approved | Yes, 131 of 131. Run `python3 -B scripts/release.py` |
| The functional specification and its supplement are accepted | Yes, see [[Decision-Log]] |
| The technical design is accepted | Yes, see [[Decision-Log]] |
| The plan of the runs, its values and the list of case runs are approved | No. OQ005 in [[Owner-Questions]] asks for it |
| There is one line for each check of the judge | Drafted in [[First-Release-Checks]] |
| It is decided where the programs lie, who can read them and who writes them | No, see below |

## What is built

Four things by four writers, as **Who may know what** in [[First-Release-Judge]] asks. Nobody holds two of these roles.

| Work | Holds | Writer must not see |
|---|---|---|
| Software | The bank with its screens, the clearing service, and the versions with one fault that [[First-Case-Runs]] lists | The program of the judge, its controls |
| Lab | Clock, network, post, provider of logins, director | The program of the judge |
| Judge | The program that reads the records and gives the verdict | The program of the software, the records of the controls |
| Controls | Sets of records with a known right verdict | The programs of the judge and of the software |

An AI agent can take a role. Then its session gets only the repositories of this role. Two sessions of the same account are separate only if each is given its own access. A text that asks an agent not to look is no separation.

## Choices for the owner

### 1. How far the first permission goes

| Way | What it means | For | Against |
|---|---|---|---|
| A small trial first, recommended | Only the smallest path is built: three stores, the service with one pass, one payment as in run 1 through functions without screens, the clock and the network. Then a report on the work, the speed and what did not fit, and a new question | The effort and the speed are unknown, and nobody has tried whether one computer is enough. The trial answers both before much is spent | Parts of it may be written again. It shows no release and passes no run |
| The whole first release | All four works until every run and case run has passed | One question less | The effort is unknown, so nobody can say how long it takes or what it costs |
| Not yet | Work goes on only in this vault | No cost | The specification stays untested |

The trial uses only made-up data. It ends with its report also if it does not work. It is no reason to change a rule, but it may show that the design has to change. Then the owner hears of it before the design is changed.

### 2. Where the programs lie and who can read them

| Way | What it means | For | Against |
|---|---|---|---|
| Three new repositories, recommended | One for software and lab, which can be public. One for the judge and one for the controls, both private | Each writer can be given exactly what the table allows | On the free plan of GitHub a private repository has no protected branches (see below), so a check cannot be forced there |
| One new repository | Everything together | Least work | The builder can read the judge and its controls, which the accepted design forbids |
| The programs in this vault | No new repository | Nothing to set up | The vault holds specifications only, and everybody who writes a rule could change the program |

For the trial one repository, that of software and lab, is enough. The two private ones are created when the judge begins. Whether the evaluation repository of the lab could hold the judge or the controls has not been looked at, because this project has no access to it.

If software and lab share a repository, one writer can read the work of the other. The accepted design allows this. The network, clock and post of the lab still need tests of their own, because an error there can hide an error of a bank.

### 3. Who writes and what it may cost

The owner names who takes each role, or says that AI agents do. A limit belongs to the permission: how many days or how much use of a paid service the trial may take before it stops and reports. No number is proposed here, because nobody has measured anything.

## What a builder gets

1. One fixed commit of this vault. A later change counts only after the builder has been told of it.
2. The 131 rules that [[First-Release]] lists, with their public cases. Other rules in the same notes are drafts and are not built.
3. The accepted specification: [[First-Release-Behaviour]], [[First-Release-Screens]], [[First-Release-Parts]], [[First-Release-Supplement]], [[First-Release-Contracts]], [[First-Release-Notices]] and [[First-Release-Agreements]].
4. The accepted design: [[First-Release-Design-Choices]] with the notes that it names, and [[First-Release-Checks]].
5. [[First-Run-Values]], [[First-Run-Plan]] and [[First-Case-Runs]], once they are approved.

This vault is public, so a builder can also read its drafts. The list above says what counts.

**A gap or a contradiction.** The builder does not fill it. It becomes an issue in this repository with the rule, the place and what was tried. Work on other parts goes on. If the answer needs a new choice, the owner decides.

**Changes.** An approved rule stays as it is until the owner approves another text. A program that differs from a rule is wrong, also if it seems to work better.

## The trial

| Step | Done when |
|---|---|
| 1. Three stores with their own users and keys, the outside record and the count of a bank | A user of one party cannot read the store of another. An entry that somebody changes is found |
| 2. The clock and the network of the lab, with tests of their own | The clock stops at each window. A message can be held, lost and doubled as declared |
| 3. One payment of €50 from BE to FR with one pass of the service | The books, positions and message counts equal those of run 1 in [[First-Run-Plan]]. The name check, the login and the crime signs are answered by the lab |
| 4. One stop between two steps at BE and one lost advice | Nothing is sent or booked twice after the restart |
| 5. The report | It names the time that the work took, the time of a run, the use of the computer, each gap in the specification and what would have to change |

The person who checks the trial did not write it. Without the judge its result is an observation and no verdict.

## Risks

- The trial leaves out what may cost most work: well over a hundred functions, the screens, the staff, the evidence rules and some 400 case rows. Its measure can therefore be too low.
- Whoever controls the account on GitHub can read all repositories and can change who reads them. The separation of the roles holds only as long as this person keeps to it.
- Agents of the same kind can read a rule wrongly in the same way, also in separate repositories.
- The specification has only been read. Building will find gaps, and each one can delay the work until a rule or a choice is approved.
- A passed release says nothing about the law, about real customers or about safety in real use.

## Source

GitHub says that protected branches exist in public repositories on its free plans and in private ones only on paid plans, and that the free plan for organisations has unlimited private repositories ([About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), [GitHub's plans](https://docs.github.com/en/get-started/learning-about-github/githubs-plans), read on 31 December 2026 in copies of 27 December). Which plan the organisation of the lab has was not checked.
