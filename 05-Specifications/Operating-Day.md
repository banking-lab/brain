# The bank's operating day

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note follows the people who run a bank: how a day starts, how it is closed, how one operator hands over to the next, and what a month and a year add. The dated steps come from other rules, unless the list says otherwise, and this note puts them in one list so that none is forgotten. The start, the close, the handover and their times are new here. No law was searched for them, because each duty with a legal ground stands in the note that owns it. All choices are proposals. Public cases are in [[Operating-Day-Cases]].

For an ordinary payment between BE and FR in the first release, [[Bank-Day]] comes first. This note serves every other case and what those rules leave open.

**The main idea.** The start and the close are checks and no gates. Payments, freezes, refunds, notices and deadlines go on at any hour and never wait for a person to start or close the day. A check that is not done opens a case and stops nothing by itself. A check that finds an error can stop bookings, but only those that OWN-01 and OWN-04 name.

**Words.**

- A *business day* is defined in [[Counting-Periods]]. A *day of the books* is every calendar day of the bank's own time zone, from midnight up to the next midnight, also a Sunday. Instant payments book on such days too.
- The *cut* is the frozen state of the books at that midnight, as **Close and recover** in [[Book-Controls]] describes it.
- The *close operator* prepares the check of a cut. The *reviewer* is the independent reviewer of BKS-06. The reviewer has prepared no part of this check, and has proposed or entered no correction in it.
- A *shift* is a time for which the bank has named the people on duty.
- An *open item* is a case, an alert, a finding or decision that waits for a second person, a difference from a cut, or a dated step whose last day is today or has passed and that is not done.

**Rights.** The bank assigns the start of a day to one person, and the check of a cut, a month or a year to a close operator and a reviewer, as it assigns a case. They may then read the open items, the balances, the lists of dated steps, and the statements of the services and of FR for this task. That gives no right to book, to decide a case or about money, or to see a secret item. The comparison of stops whose reason stays secret is made by one person who may see them and checked by a second one with the same right. The close operator and the reviewer learn only that both agreed, or that there is a difference. That difference is a secret item, see **Handover**.

## Rules

| Rule | Condition | Proposed decision |
|---|---|---|
| DAY-01 | A business day of the bank starts | Follow **Start of the day**. |
| DAY-02 | A day of the books ends | Freeze the cut without a person and follow **Close**. |
| DAY-03 | A shift ends, or a person on duty leaves earlier | Follow **Handover**. |
| DAY-04 | A rule names a day, or an interval, for a step | Enter the step as **The list of dated steps** says. Show it to its owner at the start of the last business day on which it can be done, or at once if it arises later than that. If its last time passes, it is an overdue item under OPS-03. An earlier alert that another rule asks for stays. |
| DAY-05 | The cut is the last one of a calendar month or a calendar year | Do the close under DAY-02 and also **Month and year**. |
| DAY-06 | The check of a cut is late, cannot be made or finds a difference | Follow **If a close does not succeed**. |

## Start of the day

The operator who starts the day looks at these points before other work and records the answer to each.

1. *Calendar and clock.* Is today an open day of the ordinary service, and a business day of the banks with which this bank has open payments? Is the clock healthy?
2. *Version.* Which configuration version is in force, and does a new one start today?
3. *Links.* Do the services, the bank at the other end of the account at FR and the identity provider answer? Is the outside record of [[Bank-Installation]] up to date? Is there enough of the bank's own money at each service and at FR, and is a request for more late (LIQ-03, LIQ-05)?
4. *Cuts.* Which cuts have no result yet, and which are not proven? After a weekend there are several.
5. *Open items.* Which are overdue, which end today and which have no owner?
6. *Names.* At BE and FR: was every customer checked at once after each new or changed measure and at least once on each calendar day, as SUS-01 asks, and is each alert settled? No rule read here gives MA such a rhythm. As a local choice MA does the same, see [[Freeze-Lists]].
7. *People.* Is there a second operator for findings, a reviewer for the cuts, and somebody to reach for compliance and for each alert until the next start?

A point without a good answer is an open item with an owner. If a person is missing in point 7, the bank names one, not the operator. If nobody can be named, the item escalates. Nothing that needs no person waits for this list, and it is no approval of the day.

During the day the operator works in this order: harm that is happening now, such as a stolen login or a payment that can still be stopped; items whose last time comes first; then the oldest. The order changes no deadline.

## Close

1. **Freeze.** At midnight the bank freezes the cut without a person, on every calendar day. A posting belongs to the day on which it was booked. A message that arrived before midnight and was booked after it belongs to the later day. The cut names it as an item on its way.
2. **Collect.** For the same cut the bank asks each service for its position, and takes the *proof* of each change that it already has. That is the item or the confirmation with its settlement ID, the advice under MSG-08 for a payment that it sent, or the declared funding event. If BE or MA has an account at FR, FR gives it a statement of this account with the first balance, each entry and the last balance. It does so without being asked and without a person, for every calendar day and also on its closed days. This statement is a new proposal. COR-07 only says how FR books. If FR itself was restored, the statement names the interval that is not known. If the other side cuts in another time zone, name the bookings between the two moments.
3. **Compare.** Make the comparisons under **At a cut** in [[Bank-Own-Accounts]] and those of BKS-06. Start from the last *proven* cut and match each entry since then on its own, with a proof of the service or an entry in the statement of FR. Also match each proof and each entry of FR with a booking. One that has no partner is a difference, not a missing source. A last figure that fits is not enough, because two errors can hide each other.
4. **List.** Write down every open item with its owner, age and next date, also if all numbers agree.
5. **Result.** The close operator proposes one of three results. The reviewer looks at the evidence and accepts it or sends it back.

| Result | Meaning | Is the cut proven? |
|---|---|---|
| Agreed | Every comparison was made, and a named item explains every difference. For a service this means agreement with its position and with every proof that the bank holds | Yes |
| With differences | Every comparison was made. Differences that nobody can explain yet are open cases | Yes |
| Not proven | The position for this cut, a statement of FR since the last proven cut, or another source is missing | No. The cut stays an open item, and the bank assigns it again each business day until it gets one of the other results or a later cut is proven |

6. **By when.** Each cut has an accepted result by the end of the next business day of the bank, a proposed value. The cuts of closed days are checked on the same day, each for itself and in their order. If one is not proven, the comparisons that can be made for the next one are still made. A later cut that is proven also covers the time of an earlier one that is not, because each entry since the last proven cut was matched. The earlier cut keeps its result, and its open item ends.

A proven cut is never changed. A later correction is a new entry and a linked revision of the result, as [[Book-Controls]] says. A difference that a later cut explains ends in that later cut.

Nothing else waits for a result. Payments, refunds and statements for customers go on under their own rules.

## If a close does not succeed

- *A difference.* It becomes a case with an owner on the same day. If it concerns the account at FR, the bank asks FR on that day for the entry and its original, and again on each business day until FR has answered, as the **Outgoing inquiry sequence** in [[Message-Contracts]] says. If another rule already asks FR about this payment, its days count. The bank books nothing only to make numbers equal, and no difference is too small to count. A payment that was sent and whose result is not known yet can explain a difference of its amount at the service. It is named with the difference, and its investigation under SCT-21 or SCT-07 goes on as the one case. If the result does not explain the difference, a new case opens then. If the items of an account do not add up, or debits and credits differ, OWN-04 and OWN-01 say which bookings stop at once.
- *A missing statement.* Ask for it again at once. Make the comparisons that do not need it. If it is certain that it can never be supplied, the last decision maker can accept a new opening balance with an independent check, as **Close and recover** in [[Book-Controls]] allows. The new balance is the one that the service or FR states, nothing is booked to reach it, and the difference from the books stays a case with its amount. This goes further than that note, which speaks of an initial balance. Here the lost time stays not proven, also when later cuts are proven.
- *Late.* A cut without an accepted result is an overdue item under OPS-03, with its age counted from the last day.
- *Three business days late.* If a cut is still not proven, and no later one is, at the end of the third business day after the day on which its result was due, the last decision maker of **When the rules leave a doubt** in [[Account-Lifecycle]] decides by the end of the next business day what follows. If a product is to stay off, administrators do it under SYS-02. Three days and one day are proposed values.
- *A closed bank.* The cuts are frozen and checked as on any other day, because money on its way still moves. **While a bank is closed** in [[Bank-Installation]] names this step.
- *A restored copy.* **Restored copy** in [[Bank-Installation]] comes first. Each effect that is entered again or for the first time under step 5 there has its original date and so belongs to that day. For money that had not been booked before the failure this is the day on which it moved. When the interval is explained, each cut from its start up to that day is frozen again as a linked revision and gets a new result by the end of the next business day. The three business days above count from the day on which that result is due. If the outside record holds an earlier result for a cut, that result is kept, the two are compared, and a difference is a case. Until then the revision of these cuts is not proven.

## Handover

1. The person who leaves writes a list of the open items of the shift. For each it says what happened, what was promised to whom, what comes next, by when, and what must not be done, such as sending again.
2. The next person accepts each item by name. The bank assigns the item to this person at that moment, who is then its owner. An item that nobody accepted stays with the person who leaves.
3. If that person can no longer be reached, or no next person came, the bank raises an alert at once for each such item that has none. An alert that is already running keeps its course under **Course of an alert** in [[Operational-Evidence]], also if somebody had acknowledged it. Its running limit then leads to the next recipient. An acceptance does not move that limit either. If somebody else acknowledges the alert later, that person becomes the owner, as [[Bank-Configuration]] says, and the earlier owner is told. The bank's list of recipients follows the shift, so a new alert does not start with the person who has left. No item is without an owner or a running alert at any time.
4. The first deadline and the age of an item never start again. A promise to a customer or another bank binds the bank and not the person.
5. A handover gives no right. The next person needs a current grant. Whoever proposed a finding cannot confirm it in a later shift either. A proposal of the person who left still counts, because the end of a shift ends no grant. If the grant itself ended or is suspended, CFG-07 applies, and **Absence** in [[Bank-People]] says what happens to an unconfirmed proposal.
6. *Secret items.* A report of a suspicion, and a stop whose reason stays secret, are handed over only between people who may see them. The common list shows that an item of compliance exists, its next date and who can be reached. It shows neither the customer, nor the reason, nor the rule. The same holds for the list of dated steps.
7. *The last shift before closed days.* The list also names everything whose last time falls into the closed days and who can be reached for it. Instant payments, alerts on names and reports of a stolen login come on those days too. The ordinary service can also have windows on a day on which this bank is closed. It says whether the money for the closed days has come (LIQ-04).

## The list of dated steps

The bank keeps one list for the whole bank. Each entry names the rule, the account or case, the last day and the owner. The bank makes the entry without a person when the rule starts to run. The rule that owns a step decides its day. If it does not say what a closed day changes, [[Counting-Periods]] applies, so a step that the bank must do by a closed day is done on the business day before it.

After a restore or an upgrade the list is made again from the rules, accounts and cases and compared with the earlier one. A missing entry is an open item.

The table shows the steps with a rhythm or a far date that were found on 30 December 2026. It is a guide and may be incomplete. If a rule names a step that is missing here, the rule counts and the table is corrected. Steps that follow within a few days of one event are not repeated.

| How often | Steps |
|---|---|
| Within a day | Questions about a missing result of an ordinary payment (SCT-21). Alerts for a payment without a result (SCT-07, REC-08). The evaluation of overdue items at the declared interval (OPS-03) |
| At once and every calendar day | Names of all customers against the lists, the alerts of that day and the test of the comparison (SUS-01, SUS-02, LST-04, LST-08). The report of MA on a changed list within eight hours, at every hour (LST-07). What goes on while no source of a list can be reached (LST-05). All of these are secret items. The cut and the statements for it (DAY-02). The reports on new payments that a prosecutor asked for, as a secret item (AUQ-07). An open leak of data: whether it was one, the danger, the notice, the message and the reports to the supervisor, in hours that also run on closed days, for secret data as a secret item (DLK-02, DLK-04 to DLK-08). The first look of the last decision maker at the stop of a faulty function, within 24 hours (FIX-02) |
| Every business day | The start of the day and the result of the cuts. The look at the places where schemes and services announce changes, and once a week at the official journals (CHG-01). The letters at the address of a closed branch, for thirteen months (PRD-08). As long as they are open: the decision to keep, narrow or end the stop of a faulty function (FIX-02), a doubt about a holder (OPN-11), a login that the bank blocked (LGN-02), any other stop (SUS-10), the question whether compliance allows the bank to ask a payee (EXC-06, EXC-12), a check of who denies a payment, and whether they may, that lasts longer than the refund deadline (EXC-09), a late decision about a denied payment at MA (EXC-11), a late decision about a power (MND-07), a late complaint (CPL-05), a book of FR that cannot be read (UNF-03), a message to a customer who ordered at a branch while the system was down (BRO-05). Items that lack cover on the day of their last window, and returns on the day before it (LIQ-06, LIQ-08) |
| Every fifth business day | The question to the authority about a freeze (SUS-11, SUS-12). The list of open items when an account at FR ends, and after 60 business days the decision of the managements on each (COE-04). The question about a return without a result and the question to the Moroccan authority about money that waits (UNF-05, UNF-08). The question about a payment without a result counts common business days instead (UNF-04, UNF-09). The question to the exchange office about rejected money (UNF-10). The question to the authority about a bank that stays silent (FBK-01). A product or an amount that was stopped in an emergency (PRD-06) |
| Every ten business or working days | The look of the last decision maker at a freeze that the authority has not settled (SUS-11, SUS-12) and at a doubt between rules that a court or authority must settle (**When the rules leave a doubt** in [[Account-Lifecycle]]). The question whether a message about a leak still has to wait (DLK-06, DLK-07) |
| Every month | The look for incidents in systems that came back with one cause (DLK-08) |
| Every month, on the day of the case | An exposure that cannot be decided yet (EXC-13). Money of an ended account at FR that a law holds back, and a claim between the two banks without an agreement (COE-05, COE-06). A release that the vendor no longer repairs (FIX-05). The question to an association whose board reported no election, and a quarrel between two boards (ASC-06, ASC-07). A payment or a return without a result after its day 15 (UNF-04, UNF-05, UNF-09). Rejected money at MA after a no or after 15 working days without an answer (UNF-10). An exposure after a payment that succeeded late (UNF-06). Money that belongs with a bank that has stopped for good (FBK-04, FBK-06). A company with a missing paper, a missing entry in the register, an owner who died or a merger at FR that is not proven (BUS-09, BUS-10). A question to a trader, at most three times (TRD-07, TRD-10). A period that waits for an illness (PER-03). A question to a private person without an answer, at most three times (DAT-07), except about an expired document at FR (DAT-03). The proof of a new name that an office still has to issue, for at most six months (DAT-04). The question whether an inspector still needs a right that has no last day, at the end of the month, as a secret item (STF-08) |
| Every three months | The missing basis for payments of a holder at MA who has moved abroad (DAT-05) |
| Every month, by a fixed day | The statement for each account by the fifth business day of the next month (INF-07) |
| Every year, by a fixed day | The overview of charges: 31 January at FR, the last day of February at BE, two months after the end of the year at MA (INF-08). The calendars of the next year by 30 September, see **Month and year** |
| At least once a year | The look at the comparison of names (LST-08). The report on complaints to the management (**Learning from complaints** in [[Customer-Complaints]]). The move to the second place as a test, and every three months a new list of people and telephone numbers for it (SIT-01, SIT-09). New here as a proposal: a look whether a law has adjusted a limit that a rule uses, such as the one behind END-03 |
| Every year, on the day of the account or case | The registers for a company or a trader (BUS-09, TRD-10). An unused account of a company, first after twelve months (BUS-12). The letter to a holder whose only product has ended (PRD-04). The message about an unused account and the register of deaths at FR (DRM-03). The search for a former holder (FHM-03) and compliance after a no on the public fund (FHM-05). Money of a person whose identity was never proven (OPN-12). The look at the data of a private person who is yearly, begun six months before the year ends (DAT-01) |
| Every five years, on the day of the person | The look at the data of every other private person, begun six months before the end (DAT-01) |
| Once, on a far date | The steps of the plan for a change that somebody outside dates, its decision day ten business days before the start and the end of its last old period (CHG-02, CHG-03, CHG-07). The last day on which the vendor repairs a release (FIX-05). The end of a freeze measure that runs out, read after its last moment also on a closed day, and at FR the tenth open day of a name of the Security Council (LST-01, LST-06), as secret items. The erasure of data in the month after their last period, after a hold, or 90 days after an erasure in an old backup (PDA-06). The second look at the register one month after a change of a director (MND-05). The reminder 30 days before a power ends (MND-03). For an association, the question 30 days before the term of its board ends, the review six months after it and, at FR, the look for a new receipt three months after an election (ASC-06). At MA the question about the final receipt 60 days after the provisional one (ASC-01). The question to a company whose ground “start” ends 24 months after its founding (TAX-06). The first answer about a tax residence after 60 days, the second question within 30 days after that and the last answer 30 days after its receipt (DAT-06, TAX-05). The alerts 30 and seven days before a signing key ends, and its end after at most twelve months (KEY-04). The notice six months before the ten years of an unused account end (DRM-03). An exposure that is one year old goes to the management (EXC-13), and so does money that belongs with a failed bank (FBK-04). The end of the time for which evidence is kept (OPS-05). The end of a running foreign contract, six months after the second letter about a last payment, and the end of the link 14 months after the last payment with a withdrawn product (PRD-02, PRD-05). The answer to an authority and the end of its watch on payments, as a secret item (AUQ-04, AUQ-07) |
| Every ten years, on the day of the case | The look whether less data about somebody whose money is still owed or lies at a public fund is enough (PDA-06) |
| At least every six months | The look through all rights (SYS-02, STF-02) |
| At an interval that the bank declares | The independent count (OPS-04). The accounts that stay closed after a restore (SYS-08) |

## Month and year

The bank assigns both checks to a close operator and a reviewer.

**Month.** The check has a result by the fifth business day of the next month, the day of the statements. It needs the last cut of the month or a later one as a proven cut. With a later one, the balances at the end of the month are those of the later cut less what was booked in between. Without either, the check is not proven and stays open.

1. Each account has one statement, also one without an entry, and an account that closed has its last one.
2. The balances at the end of all statements equal the customer accounts in the books, separately for each currency.
3. The start of each statement equals the end of the one before.

The statements go out by their own last day, also if the check has no result. A statement shows what was booked. If a mistake is found later, the next statement shows the correction and names the old entry. If the account has closed, INF-10 decides how the former holder learns of it, and ACC-26 what happens to the money.

*After a restore.* If an account is not explained yet, a normal statement for the month of the lost interval or a later month would present a gap or an unproven balance as a fact. For other accounts nothing changes. This is an exception from the form of INF-07. By the same last day the bank sends what is proven, names the interval that is not known and says that the complete statement follows. It sends that one within five business days after the interval is explained, a proposed value.

**Year.** The last cut of a year is also the last cut of December. The check has a result by the end of January, a proposed value.

1. The overviews of charges are ready for every customer, also for an account that closed during the year. Each goes out by its own day.
2. The bank lists the open items that are older than one year with the reason and the next date. An exposure follows EXC-13. For any other item the last decision maker takes a new look. Age alone ends no item and writes off nothing.
3. Every yearly step of the year is done or is an open item.
4. All accounts of the bank go on with their balances. Losses, positions and simulated funding are not set back to zero, because the lab has no account for capital or a result, see [[Bank-Own-Accounts]].

*Next year's calendars.* By 30 September, a proposed value, a configuration version is in force that holds the open days of T2, the closed days of each country and the time zone data for the whole next year. It is prepared and approved under SYS-02. Long periods, such as 40 business days for a complaint at MA, reach into the next year from November on, and a date without a calendar goes to REVIEW. If a holiday is fixed or changed later, a new version follows at once. If the person must act by a day that was already told, that day never becomes earlier by it. If the bank must act for the person, it never becomes later.

A real bank would also draw up yearly accounts, have them audited and report to authorities. That stays outside unless question 77 in [[Owner-Choices]] is answered with yes.

## What stays open

- Whether a bank has people on duty at night and on closed days, or only people who can be reached, is question 78 in [[Owner-Choices]]. SUS-02 needs somebody for compliance on every calendar day at BE and FR. A test needs the declared times.
- The number of people is not fixed. The check of a cut needs a close operator and a reviewer. A finding needs two operators, who can be the same two people.
- No rule lets a bank ask a service for all items of a time. If the bank lost the proof of two equal payments, one in and one out, and booked neither, the position fits and nobody sees the mistake. So *agreed* does not replace the complete statement that BKS-06 asks for. The task `interval-list` in the [work queue](../09-Research-Governance/Work-Queue.json) waits for the owner, because it changes approved rules.
- No rule of the services says by when they state their position for a cut. Until one does, a position that is missing at the end of the next business day makes the cut not proven.
