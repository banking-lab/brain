# Faults in the running software

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

The vendor writes that the release in use has booked some Returns wrongly for three weeks. A stranger writes that a customer can see and use the account of somebody else. This note says what a bank does from the first word to the last corrected entry. All choices are proposals. Sources and limits are in [[System-Fault-Evidence]]. Public cases are in [[System-Fault-Cases]].

**What stays with other notes.** SYS-06 and SYS-07 change the release. EXC-07 to EXC-11 refund payments that nobody ordered. [[Data-Leaks]] decides about data that a stranger may have seen, and its part **Telling the supervisor** about reports on a failure. [[Lost-Logins]] deals with one stolen login. [[Wrong-Account-Payments]] deals with one payment that went to a wrong account, and the same questions to a customer apply here. ACC-26 and ACC-28 govern closed and restricted accounts. If one of them asks for something earlier or stricter, it wins.

**Words.**

- A *fault* is a way in which the running release breaks these rules and touches money, data, rights or evidence. A display error that touches none of them is an ordinary task. A *hole* is a fault that lets somebody do or see what they may not.
- The *open time* runs from the first moment at which the fault could have worked, until it is proven stopped.
- The *fault case* is the one case of the bank for this fault. The *fault list* is its list with one line for each booking, order, hold, message or paper that the fault may have touched.
- An *original source* is something that the faulty function did not make: the message as it was received, the item and position that the service states, the order as the customer authorised it, or the entry of another bank that runs without the fault. A copy of what the faulty function booked is none, also if it stands in the outside record.
- The *case lead* is an operator to whom the bank assigns the fault case. The last decision maker is the one of **When the rules leave a doubt** in [[Account-Lifecycle]].

## Rules

| Rule | Condition | Proposed decision |
|---|---|---|
| FIX-01 | Anybody reports a fault, or the bank sees a sign of one | Pass it on at once and open the fault case. Follow **The report**. |
| FIX-02 | A fault may be doing harm | Stop the smallest function that surely contains it, and do the due steps without that function. Follow **Stopping**. |
| FIX-03 | A fault case is open | Find every touched line by an original source. Follow **Finding what is wrong**. |
| FIX-04 | A line is proven wrong | Correct it once, in the favour of a customer at once. Follow **Correcting**. |
| FIX-05 | A release or a setting shall end the fault, or the vendor names the last day on which it repairs a release | Prove it on the known wrong cases before the function opens. Follow **Repair and opening**. |
| FIX-06 | A customer, another bank or an authority is touched | Tell them what concerns them. Close the case only when every line has its end. Follow **Telling and closing**. |

## The report

1. *Any place and any sender.* The report can come from the vendor, a customer, an employee, another bank or a stranger, by letter, at a branch or by telephone. Whoever receives it passes it on at once to the person who can be reached for alerts, at any hour. It is no complaint that can wait for 15 days, and no question about one login.
2. *The record* holds the words, the sender, the minute, and the release and function that are meant. It opens the fault case with an owner and an alert under OPS-03. From this moment OPS-05 holds the evidence for the function and the open time, so nothing of it is erased.
3. *Is it genuine?* The bank asks the vendor back through a contact that it recorded earlier, never through one in the report. A stranger has no such contact, so the bank tests what they say in a copy with invented data. Nobody tries it out on a real account. Waiting for either answer does not delay **Stopping**.
4. *No release from a report.* A file or link that comes with a report is never installed. A release comes only by SYS-06.
5. *The stranger.* The bank thanks, names a person to talk to and asks how it is done. It asks them not to look further, not to keep data of customers and not to make the hole public before it is closed. A report to the authority for such holes stays free. The bank gives them no data and promises nothing. What they have seen of real accounts is a sign of a leak under DLK-01. If they ask for money for their silence, the bank does not pay, and counsel decides on further steps.

## Stopping

1. *Who.* One administrator stops the function alone and at once under SYS-02. At least two people can be reached for this alert at any hour, one of them an administrator. If a report describes a way to other people's money or data, or wrong bookings that can still go on, and it can be true, the stop comes before the confirmation and the test. The last decision maker decides within 24 hours, and then on each business day, to keep, narrow or end the stop, and records why. Administrators carry this out by a proposal and an approval under SYS-02. Both times are proposed values.
2. *What.* The smallest function that surely contains the fault. If its limits are not known, the stop is wider. A hole in the view or in the login ends all sessions that use it and closes the view too. If the bank cannot say who is safe, all logins of customers stop. Operators keep theirs, unless the hole lies there. Closing the bank alone is not enough. **While a bank is closed** in [[Bank-Installation]] does not say that looking stops, and it lets Returns, refunds and credits go on.
3. *What never stops.* The ways to report a theft, to block a login and to ask for help. Freezes, stops and alerts. The clocks of all rules.
4. *Due steps without the function.* The stop holds the function and not the duty. For each Return, credit or refund that falls due, one operator prepares the step from an original source and another one confirms it, before the last window or day. The bank's own booking service then books it once, as a single step, with the usual link and with the ID that the stopped function would use. Nobody types a journal by hand, as CFG-05 says. Two people then compare the entry in the books with the prepared step. Only if the service books such a step wrongly does it stop as well. A due Return then leaves on time and stands in the outside record, as step 5 of **Upgrade** in [[Bank-Installation]] says, and the last decision maker decides on the same day how a customer gets a refund that is due. Before the function opens again, everything that waited in it is compared with these steps, so that none is done twice. If the view or the logins are stopped, texts that are due, and the orders that a customer is asked to check, reach the customer as *Other notices* in [[Lost-Logins]] says.
5. *Orders on their way.* An unsent order that needs the stopped function waits with its hold. Every other order goes on. If its time limit passes, it ends unsent, its hold is lifted once and the payer is told. The bank caused this delay, and *Compensation* under INF-10 decides what it owes. If an order carries a sign that somebody used the hole, CFG-06 decides. For an order that was sent, the question under SCT-21 goes on, and no second payment is made.
6. *Other banks.* If they may run the same release or may have received wrong messages, they hear on the same day which function and which time are meant. The bank uses the second path of [[Bank-Keys]]. It does not wait for the vendor to do so.

## Finding what is wrong

1. *The sign.* The vendor or the bank writes down how a wrong line can be recognised. The vendor can explain it but sees no customer data, as SYS-10 says. A number from the vendor is a claim. The bank searches itself.
2. *The open time.* It begins with the installation of the release that brought the fault, unless a test shows another moment. The bank also tests the last business day before it. If a touched line is found there, it looks further back.
3. *The search* compares each booking of the function in the open time with an original source. Two lists that the same software made prove only that nothing is missing, not that it is right (OPS-04). An *agreed* cut proves no line either, because money at the wrong customer leaves the totals unchanged.
4. *One line* goes into the fault list for each touched item, with the original source, what was booked, what is right, the difference, the customer, and the state of the account. A complaint, a finding or a case about the same item joins this line. For a customer under a secret stop the common list shows only that compliance holds a line. Its content is seen by compliance alone.
5. *Three results and a mark.* A line is *right*, *wrong* or *unproven*. *Unproven* means that no original source is left, and never counts as right. Any line can also have the mark *could be seen*, which means that data could be looked at, also if no record of a look exists.
6. *What follows from it.* For each wrong line look for the next steps that rested on it: an order refused for lack of money, a statement, a copy of data, an answer to an authority, a payment to a creditor, an heir or a public fund, the end of an account, a report of a suspicion. Each is a line of its own.
7. *Days.* The first list covers everybody who may lack money. It is ready by the end of the next business day after the stop or the confirmation of the report, whichever came first, and these days start at the latest 24 hours after the report. The whole list is ready by the end of the fifth business day. Both are proposed values. If a list is late, the last decision maker takes that into account in the daily decision on the stop.
8. *Orders through a hole* can look normal. The bank lists each customer from whose account somebody could have ordered, and asks each of them to look at the orders of the open time and to report any that they did not give.

## Correcting

**Each correction once.** A correction is a new linked entry with the ID of its line, the account and its role, such as the credit that Ana lacks, the debit of Ben, or the money that came back from another bank. The service refuses a second entry with the same three. So a new release, an operator and a complaint cannot correct the same thing twice. A correction that was itself wrong gets a line of its own. No old entry changes, and the statement shows the correction as INF-07 says. A release never moves money by itself. The accounts of the bank are put right as **Items** in [[Bank-Own-Accounts]] says, with its independent reviewer.

**Order of work.** First customers who lack money, then creditors, heirs and authorities who acted on a wrong number, then what the bank lacks. The order moves no last day.

| What was wrong | Correction |
|---|---|
| A customer got too little, nothing, or the money went to somebody else | The bank credits the missing amount on the day on which the line is proven, with the value date of a right booking, against suspense if the money still lies there and otherwise against its exposure. It never waits for the other customer. For a restricted or closed account ACC-26 or ACC-27 applies |
| A customer got too much, or money of somebody else, and the account is open | The bank asks as in point 2 of **The payee's bank** in [[Wrong-Account-Payments]] and debits only with agreement, once, and at most what is still there from this credit. Own money counts as spent first. Money that comes in later is not touched, but the customer can offer more. The bank blocks nothing while it asks, as [[Wrong-Account-Payments]] says, unless a suspicion or a restriction does. Without agreement by the end of the 14th business day after the question the exposure stays, and EXC-13 decides. Question 79 in [[Owner-Choices]] asks whether a term of the contract may replace the agreement or allow a block |
| The same on a restricted, closing or closed account | ACC-28 |
| The same on a joint account | Each holder is asked, and the debit needs the signatures that the account needs. The exposure is no debt of one holder |
| Another bank got too much through a Return | The service isolates an ordinary Return for a wrong amount or a second one, so no money moved. A right Return is still due if none has settled, but the service isolates it too as long as the wrong one waits. The bank asks the service at once to settle its finding on the wrong one and sends the right one after that, before its last day. If a wrong one was settled or booked all the same, the bank asks the other bank over the agreed channel. A Return has no Recall in the rules of this lab |
| A payment that nobody ordered, because somebody used the hole | EXC-07 for each payment on its own, EXC-11 at MA, and EXC-12 if the payee is a customer of the same bank. The bank notices it when the search or the customer shows a sign for this payment, and not already with the report about the hole. For every order in the open time that could have used the hole, the login record alone does not prove that the customer gave it |
| An order was refused, or a day was missed, because of the wrong balance | The customer is told and can order again. The bank looks for the harm itself, and *Compensation* under INF-10 decides |
| A creditor, an heir or a public fund was paid on a wrong number | Too little: the missing amount is credited to the account once, as in the first row. What the creditor, the fund or each heir by their share lacks is paid out of it and never in addition to it, under the rule that owned the payment. Too much: the bank bears it, asks for it back and takes it from nobody else. If a protected amount or a freeze is touched, REVIEW decides first |
| Unproven | The customer keeps what is booked, and is asked what they know. If the customer denies a payment, EXC-07, or EXC-11 at MA, comes first. If the customer says that money is missing and nothing speaks against it, the last decision maker decides within ten business days after the customer said so, a proposed value |

**The cuts.** For each day in the open time on which a line was wrong, the close operator makes one linked revision that names all lines of the fault list, as **Close and recover** in [[Book-Controls]] says. The old result stays. The months in the open time get a revised check. Both are accepted by the end of the fifth business day after the whole list, a proposed value. A new cut that agrees does not replace this.

## Repair and opening

1. A new release or setting comes by SYS-06 or SYS-02. Its start does not wait for the end of the search, and the search does not wait for it. The upgrade keeps the fault list as it is and changes no old booking.
2. *Proof.* Before the function opens, the new release books the known wrong cases in a copy with invented data. For a hole it must refuse the described way and its variants. All must come out right, and so must the cases of the same function that were right before. A test of the vendor alone is not enough.
3. One administrator proposes to open the function and another approves it. For the first five business days, a proposed value, one operator compares each booking of a function that books with an original source on the same day.
4. *The new release is bad too.* The function stays off. SYS-07 decides whether an older release can run. An older release with a known hole runs only with the function of the hole switched off. If both are bad, people do the due steps as in **Stopping**, and the daily decision on the stop also says whether the bank refuses the product to new orders.
5. A stop on a report that proves false ends as soon as the test in the copy shows that the described way does not work, and the vendor or a second person confirms it. Administrators then end it under SYS-02. If the test shows nothing either way, the daily decision applies.
6. *End of support.* The bank enters the last day on which the vendor repairs a release as a dated step under DAY-04, on the day on which it learns of it, and plans an upgrade that ends before it. If the release still runs after that day, the last decision maker looks at it on the next business day and then every month, a proposed value: which faults are known, what is switched off for them, and when the upgrade comes. A new fault that can touch money, data or rights and that nobody repairs keeps its function off. The report, the test and the stop stay in the record.

## Telling and closing

1. *A touched customer* learns on the day of the correction what was booked wrongly, what is right, what the bank has done, and how to report harm or complain. A debit is explained before it is made. If an earlier paper was wrong, such as a statement that the customer used elsewhere, a corrected one is offered free of charge. INF-10 says how.
2. *A customer who lacks money and asks earlier* hears that the bank looks into a mistake of its own, and by which day.
3. *The hole* is described to the public only when it is closed. Before that a customer still learns everything needed to protect the own account.
4. *Data that could be seen* follow [[Data-Leaks]]. So does money booked at the wrong customer, because it shows one customer the payment of another. DLK-01 then starts at the latest when the first such line is found. For a hole its 24 hours for the question whether there was a leak begin with the report. No record of a look is no proof that nobody looked.
5. *Authorities.* An answer that rested on a wrong line is corrected under AUQ-08. Compliance decides whether a report of a suspicion must be corrected, and tells nobody else. A customer under a secret stop gets a missing amount as early as everybody else. Compliance decides about its use, about a debit and about the words. The size of the failure is judged under DLK-08.
6. *The vendor* gets the result of the test and no customer data.
7. *The end.* The case closes when every line is right, corrected, an exposure with its own case, or decided as unproven, when each line that could be seen is handed to [[Data-Leaks]], when the revisions of the cuts are accepted, and when the function runs or is switched off for good. The case lead proposes the end, and a person who worked on no line confirms it. The record then holds the cause, the time between fault, report and stop, and what would have shown the fault earlier.

## What stays open

- Question 79 in [[Owner-Choices]] on taking back a wrong credit.
- Question 77 there decides whether the reports on the failure of a whole system stay in the lab.
- *Payment law.* Whether a Return booked wrongly inside the bank counts as a payment carried out badly was not settled. The bank credits on the day of the proof, so the answer changes no day here. It can change who bears a harm.
- *The stranger at FR and MA.* No text on the protection of a person who reports a hole was read for these two countries.
