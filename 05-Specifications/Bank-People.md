# Bank people

**Who may do what in a bank of the lab, who steps in, and how an auditor or an inspector sees the records.** Draft of 30 December 2026. Not approved. All people are invented. [[Bank-People-Evidence]] holds the sources and [[Bank-People-Cases]] the public cases.

Many notes give a task to somebody: an administrator, an operator, compliance, the last decision maker. This note joins them. It changes none of their rules, and where an approved text gives less, that text counts. The table of actors in [[Bank-Configuration]] still says what a customer, an agent and an operator may do.

A person who works for the bank and also has an account there has two separate roles. As a customer they have the rights of every customer. As staff they never act on that account.

## Words

- *Staff* are all people whom the bank lets work with its records, also those of another company that works for it.
- A *right* is a grant for one role, to one person, with a start and an end.
- *Management* is the body that leads the bank. It appoints people outside the software. The lab does not model its meetings.
- *Two people* has the meaning of [[Bank-Administrators]].
- *Close* to somebody has the meaning of point 1 of **Conflicts and own accounts**.
- The *internal auditor* belongs to the bank and checks it from inside. The *statutory auditor* is an outside accountant whom the law asks for. The *inspector* acts for the supervisor of the bank. Where another note only says *auditor*, it means the internal auditor, except in [[Outside-Requests]].

## Rules

| Rule | Condition | Proposed decision |
|---|---|---|
| STF-01 | A bank fills its roles | Name a person and a substitute for each and refuse the combinations that **Roles** forbids. |
| STF-02 | A person joins or changes post | Check the person first. Start new rights only after the old ones that do not fit have ended. Follow **Joining and changing**. |
| STF-03 | A person is absent | Somebody else with a right of their own takes over. Nobody uses another person's login. Follow **Absence**. |
| STF-04 | A person leaves | End every right with the last hour of work and keep the records. Follow **Leaving**. |
| STF-05 | A task concerns the person who should do it, or somebody close to them | This person does nothing on it and sees nothing of it as staff. Follow **Conflicts and own accounts**. |
| STF-06 | The internal auditor checks the bank | Let the auditor read everything the check needs, and change nothing. Follow **Internal auditor**. |
| STF-07 | A statutory auditor asks to see records | Show them at once after the appointment is proven. Follow **Statutory auditor**. |
| STF-08 | The supervisor inspects the bank | Prove who comes, then give full reading rights until the inspection ends. Follow **Inspector**. |

## Roles

| Role | Task | One person may not also be |
|---|---|---|
| Administrator, two | Rights, configuration and upgrades (SYS-02) | Anything else in this table |
| Reserve approver, two | Takes the place of a missing administrator (SYS-05) | Anything else in this table |
| Last decision maker, with a substitute | Decides what [[Account-Lifecycle]] and other notes send there, and confirms who the administrators are | Administrator, reserve approver, operator, compliance or internal auditor |
| Operator, four | Works on cases, proposes and confirms findings, prepares and reviews the cut of the books | Administrator, reserve approver, last decision maker, compliance or internal auditor |
| Clerk | Serves a person at a branch under [[Branch-Orders]] | The same as an operator. A clerk may be an operator, but not for a case about an order that they took |
| Compliance, five, one of them the head | Suspicions, names on lists, freezes, secret grounds, the risk level of customers | Administrator, reserve approver, last decision maker, operator, clerk or internal auditor |
| Desk for authorities, two at a time | Answers under [[Authority-Questions]] | Only people from compliance work there |
| Privacy officer, with a substitute | Requests under [[Personal-Data]] | Administrator, operator, clerk, internal auditor or head of compliance |
| Internal auditor, with a substitute | Checks all the others, and takes reports under [[Reporting-A-Wrong]] | Anything else in this table |

1. *Two for one step.* Even when the table allows a person two roles, the same person never fills both sides of a step that asks for two people.
2. *How few are enough.* Two administrators, two reserve approvers, the last decision maker and the substitute, four operators, five from compliance and the internal auditor with a substitute are 17 people. The privacy officer and the substitute can come from compliance, and the clerks from the operators. In compliance a doubtful name on a list can take two people for the decision and two others for a later check (SUS-11). Among the operators one may have taken the order as clerk, and two others then propose and confirm. In both groups one more person covers one absence or one conflict, and not two at the same time. This count comes from reading the notes on 30 December 2026 and is a proposal. It says nothing about working hours. Four operators do not fill a day and a night.
3. *Before the opening.* The bank names all of them and their substitutes. **Opening the bank** in [[Bank-Installation]] then also asks for this list. A substitute needs a right of their own from the start. The substitute of the internal auditor can be somebody from outside whom management appoints, with the same limits.
4. *When a number falls below the table.* The bank goes on. An alert reaches the last decision maker and the substitute, who ask management for a new person. If both are away, it goes to management. A step that needs two people waits for them, but its last day does not move. If the last day comes first, the rule that owns the step says what happens then. If it says nothing, management names a person in writing for this step before that day. This person fits the table and gets a right of their own under SYS-02. For a step of compliance management learns only that a person is needed. One person never takes both parts.
5. *On call.* Compliance and the desk can be reached at any hour, because names on lists, instant payments and authorities do not wait. For a fault [[System-Faults]] asks for at least two people at any hour, one of them an administrator. Question 78 in [[Owner-Choices]] asks about operators at night.
6. *Other notes.* A rule may ask for more than this table. The rule then counts. A move after the loss of a site asks for administrators and reserve approvers at different places ([[Site-Loss]]).
7. *The first release* runs with the people that [[Bank-Day]], [[Bank-Start]] and [[First-Run-Values]] name. They are fewer, and one of them may hold more tasks than this table allows. The table is a draft for the later releases and changes nothing there. The approved [[Payment-Checks]] let only those who decide see a secret ground, and [[Bank-Day]] only compliance. As long as these texts stand, the reading rights of STF-06 and STF-08 do not reach the secret items there. A wider right needs a new review and a new approval of both.
8. *Lists and leaks.* The people for lists in [[Freeze-Lists]] and the lead in [[Data-Leaks]] come from compliance, as a proposal. The deputy of the privacy officer decides about a leak at night. Whoever caused a leak or is suspected of it takes no part in it. The case lead in [[System-Faults]] is one of the operators, and the two people who judge a change in [[Outside-Changes]] keep the limits named there.

The law sets no such numbers. It asks for separate control functions, and at BE an internal audit that has no other task. The French order lets a bank that is too small join permanent and periodic checks in one person (S766 Article 18). Question 120 in [[Owner-Choices]] asks whether a small bank of the lab may join roles.

Two functions that the law asks for have no place in this table: the management of risks, and permanent checks apart from compliance. No note of the lab gives them a task yet, so they stay outside. A real bank needs them. BE names risk management as a function of its own, and MA names both.

## Joining and changing

1. *Before the first right.* The bank checks who the person is and whether they are fit for this task. It repeats the check before a new kind of task. The result goes to the staff record outside the software. The software records only that the check was passed, when and by whom.
2. *One person, one login.* The login belongs to one person and is never shared or passed on. People of another company who work for the bank each get their own.
3. *Grant.* SYS-02 applies: one administrator proposes and another approves. The right starts at the earliest on the first day of work. It names the role and, for a fixed task, its end. If the person has said that a customer is close to them, compliance enters that before the start.
4. *Changing post.* Every old right that the new role forbids ends before the new one starts. No moment exists in which both hold. Open items go to the next person as **Handover** in [[Operating-Day]] says.
5. *What stays behind.* The person confirms nothing that they proposed in the old post. Secret things that they learned stay secret.
6. *An own area.* Whoever moves to internal audit does not check their former area for the first 12 months. Moroccan rules ask for this. For BE and FR it is a proposal.
7. *Interval.* At least every six months two administrators look through all rights, together with the person who leads each area. A right that nobody confirms is suspended, as SYS-02 says. The reserve approvers look through the rights of the administrators. The last decision maker looks whether both reserve approvers still are the right people.

## Absence

1. *Planned.* The person hands over before the absence, as **Handover** in [[Operating-Day]] says.
2. *Unplanned.* The bank gives each open item to a substitute on the day on which it learns of the absence. If there is none, point 3 of **Handover** applies. All clocks run on.
3. *The right.* If the absence will last, or has lasted, more than ten business days, an administrator suspends the person's rights. The end of the suspension needs a proposal and an approval, and somebody checks first that the person still has the same task. A reserve approver cannot be suspended. Whoever fills this role counts as missing instead, and SYS-05 names another one.
4. *What the person had begun.* An approval that has not been used lapses with the right (CFG-07). The same holds here for a proposal that nobody has confirmed. The next operator reads it, decides whether to make it their own, and another one confirms. A step that was already decided stays.
5. *No borrowed login.* Nobody signs in as the absent person, also not with their permission and also not to meet a last day. Such an attempt is an alert to the internal auditor and an administrator.
6. *The last decision maker.* The substitute has the same powers and the same limits. If both are away, management names a third person in writing until one is back. The records show who decided. For a release after the loss of a site **One place acts** in [[Site-Loss]] comes first. It gives a deputy less and names a new person in its own way.

## Leaving

1. *The end.* Every right ends with the last hour of work, or earlier when the person no longer needs it. If the bank dismisses somebody, or a recorded fact points to misuse of the job or of the access, one administrator suspends all rights at once, before the person is told. If compliance suspects crime money, point 9 of **Conflicts and own accounts** comes first. SYS-05 comes first for a reserve approver, and for the last administrator who leaves in an ordinary way. If the last administrator is dismissed or misuses the access, both reserve approvers together end the right. **None can act** in SYS-05 follows. That they end the right before the new proof is used adds to the approved SYS-05 and needs an approval of its own.
2. *Beyond the software.* On the same day the person gives back devices and papers. The bank removes them from the contacts at the services, the other banks and authorities. If the person was a contact for keys, the other side confirms the new one over the second path in [[Signing-Keys]].
3. *Open work.* It goes to others as for an absence.
4. *What stays.* The records show for as long as they are kept who did what. The person's identifier is never given to somebody else. The duty to keep secrets goes on.
5. *The person's account.* It is untouched. No rule ends the account of a customer because their job ended.

## Conflicts and own accounts

1. *Who is close.* A spouse or partner, a child, a parent, a brother or sister, everybody in the same household, a business partner, and a company that the person or one of these owns, controls or leads. Also anybody else who the person says could sway them. A tie that ended less than a year ago still counts. This list is a proposal.
2. *Say it.* A person names the customers who are close to them when they start, when a new tie arises and when a task reaches them. They need not explain the tie. Only compliance sees the list.
3. *The own account.* The bank knows the accounts of its staff. It refuses to the person every staff access to an account that they hold, may order from, or for which they act. They use the view and the login of a customer. An order of their own is checked like any other, by others.
4. *Somebody close.* The bank refuses the task and gives it to another person. The refused person learns only that this task goes to somebody else, not what is in it. Point 6 is stricter for secret items. If they have already seen it, they stop, and the next person looks again at what they did.
5. *At the counter.* A clerk takes no order from somebody close and is not the second employee for it. If nobody else is there, the bank offers another branch, another time today or the login.
6. *Compliance and the desk.* A match, an alert, a report or a request of an authority goes to somebody without a tie before anybody is told of it. Nobody tells the person who was passed over, because the message alone would show that something exists. Whoever asks gets the same sentence, whether or not a task was moved: “Tasks are given out by the plan of the day.” From 10 July 2027 EU law keeps staff with such a tie away from these tasks for that customer. Here it holds from the start, also at MA. That the change stays hidden is a choice of the lab.
7. *The last decision maker.* The substitute decides. If both have a conflict, management names a third person in writing for this one case.
8. *A tie that nobody named.* If it comes out later, two people without a tie look again at every step that the person took on that customer. A step stands or is corrected under its own rule. Nothing is void only because of the tie. The internal auditor learns of it.
9. *A suspicion about a member of staff.* A person from compliance without a tie works on it, as a secret item. Neither the person nor their superior learns of it. If it concerns the head of compliance, another member of compliance takes the place of the head. Compliance alone decides whether and when a right of the person is limited, and weighs that a sudden limit can warn them. The administrator who does it gets no reason. SYS-02 asks somebody to review each suspension by the end of the next business day. For this one compliance confirms to the reviewer only that a recorded decision exists. The reviewer records that, and compliance keeps the reason. This adds to the approved SYS-02 and needs an approval of its own. The person hears of an ordinary change of tasks, and nothing false.
10. *Reporting a wrong.* Each bank has ways to report a breach, also without a name. [[Reporting-A-Wrong]] says who takes the report, by when it is answered, who may learn the name and what protects the person who reported. A dismissal, a transfer or another step against anybody at work waits until WRG-06 there has released it. A danger under point 1 of **Leaving** does not wait, and neither does an end that a rule orders for everybody.

## Internal auditor

1. *What is checked.* A check has a subject, a start, an end and a name. The auditor chooses the subject. No one whom the check concerns can refuse or narrow it.
2. *Reading.* From the start to the end of the check the auditor reads everything of this bank that the subject needs, also closed accounts, secret grounds, reports of a suspicion, requests of authorities and the outside record. Each reading is recorded with the check. A note that names who may see a secret item includes the auditor during such a check. Data of another bank stays closed, also what this bank has not received from it.
3. *Nothing else.* The auditor enters, confirms, releases, corrects and approves nothing. The auditor also does not write the rules or the controls that they will check, but may say what is weak.
4. *A customer who asks.* A look by the auditor is not among the looks that point 5 of **The copy** in [[Personal-Data]] lists. The same holds for STF-07, STF-08 and the desk for authorities.
5. *Secret items.* A copy in the audit file names no customer and no report. The report of the check does not say that a report on a customer exists. Compliance learns that the auditor read its items. If the check concerns compliance itself, the last decision maker learns it instead.
6. *The result.* It goes to management and to the last decision maker. For a report that concerns management, *All of management* in [[Reporting-A-Wrong]] says who gets it. Each finding has an owner and a day. The bank enters both in its list of dated steps. A finding changes no booking and no case. If something is wrong, an operator opens a case, and the ordinary rule corrects it.
7. *Alerts.* The alerts that [[Bank-Installation]] and other notes send to the auditor come at any time, also without a check. To read more than the alert the auditor starts a check, which can be done at once and alone.

## Statutory auditor

1. *Appointment.* At BE the bank needs the agreement of its supervisor and asks at least two months before the appointment is proposed. At MA it needs the approval of Bank Al-Maghrib. How FR gets its auditor was not read. Without a proven appointment nobody gets access, whatever paper they show.
2. *Access.* The bank gives the auditor a reading right of its own. At BE and FR the law lets the auditor look at any time at all books, letters, contracts and minutes, on the spot, and ask for explanations. The bank does the same at MA, as a local choice. Nobody at the bank asks why.
3. *Helpers.* The auditor names them in writing. Each gets an own login and the same right. A person whom the auditor has not named gets nothing.
4. *Confirming balances.* The auditor may ask customers and other banks to confirm what the books say. The bank passes on the letter unchanged and does not steer the answer.
5. *Reports of a suspicion.* The bank gives the rules, the numbers and the proof that controls work. A single report, and whether one exists, goes to REVIEW first. The French law says that secrecy cannot be held against the auditor, but also forbids telling others than the named authorities. At BE and MA no exception for the auditor was found. A report of a wrong inside the bank has the same answer, see **The name** in [[Reporting-A-Wrong]].
6. *To the supervisor.* The auditor may owe the supervisor a report. The bank neither prevents it nor asks to see it.
7. *The end.* The right ends with the mandate or when a helper is withdrawn. What was read stays recorded.

An accountant who audits a *customer* and asks this bank about a balance is somebody else. This note gives them no access. **Auditor** in [[Outside-Requests]] says what they get.

## Inspector

1. *Who comes.* The desk of [[Authority-Questions]] receives the inspector. It checks the card and the written mission by a call to a number that the supervisor publishes itself. A person from outside whom the supervisor has commissioned has the same standing if the supervisor confirms the name. Until then the bank shows nothing, is polite and does not obstruct.
2. *What they see.* Everything of this bank that they ask for, also secret grounds, reports of a suspicion and the records of the auditors. The bank cannot hold its secrecy against its supervisor. A report under [[Reporting-A-Wrong]] is shown without the name of the person who reported, and without the name of the person accused as long as **The name** there hides it. A request in writing without a visit has the same answer, through the desk.
3. *How.* Each inspector gets an own login that can only read. The bank also gives copies and explanations. What the inspector asks for and gets is recorded, and only the desk, compliance and the internal auditor see that record. If the software stands still, the bank shows the outside record.
4. *Talks.* The inspector chooses whom to speak with. Nobody has to be present for the bank, and nobody asks the person afterwards what was said. The person may tell the truth about everything that they know, also about secret items.
5. *No order through the login.* An inspector enters and changes nothing. If the supervisor orders something, such as the stop of a product, it comes as a decision to the bank. An administrator carries it out under SYS-02.
6. *Until when.* The right ends on the day in the mission. The supervisor can name a later day. If the mission names none, the desk asks at the end of every month, as a secret item in the list of dated steps, whether the right is still needed. The inspector's word that the inspection has ended ends it at once.
7. *Customers and other banks.* Nobody tells them of the inspection. If a customer asks whether an authority looked at their data, the one text in [[Authority-Questions]] applies. No inspector sees the store of another bank through this one.
8. *The report.* It goes to management. The auditors may see it if the supervisor allows it or a law says so. Nobody passes it on to somebody outside without the agreement of the supervisor. At FR the law says so, and at BE for a report that the supervisor has marked as confidential. For the rest and at MA it is a local choice.
9. *Nothing disappears.* From the notice of an inspection until its end the bank erases nothing that the inspection may need, as point 5 of **Receipt** in [[Authority-Questions]] says for a request. For a report of a wrong at MA **How long it stays** in [[Reporting-A-Wrong]] names an exception.

## If the record of rights fails

If the bank cannot tell whether a right is in force, it acts as if there were none. A step that waits for this is an open item. After a restore, **Restored copy** in [[Bank-Installation]] decides which rights count. If nobody can prove who took a step, the step is not deleted. Two people who had no part in it look at it, and the internal auditor learns of it.

## What stays open

- Whether a small bank may join roles, question 120, and whether staff may hold an account at their own bank, question 121, both in [[Owner-Choices]].
- Whether a statutory auditor may read a single report of a suspicion. That needs a local lawyer at each bank.
- Whether a later change of the French order on internal control (S766) names more roles. It was read only as published in 2014.
- Whether an inspector may see the secret items that the approved [[Payment-Checks]] and [[Bank-Day]] close to all but a few. The law lets no bank refuse its supervisor, so this belongs to the next review of both.
- Pay, working time and dismissal. They stay outside the lab.
- How the bank covers every hour with these people. That depends on question 78 in [[Owner-Choices]].
