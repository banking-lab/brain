# Bank installation

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These rules follow one bank from an empty copy of the vendor software to its first customer, through an upgrade and back from a backup. The vendor decision in [[Decision-Log]] sets the boundary: each bank installs, configures and operates its own copy. Sources and limits are in [[Installation-Evidence]]. Public cases are in [[Installation-Cases]].

**Who decides what.** The vendor software enforces every rule here in the same way at each bank. Each bank chooses its people, its identity provider, its values and the day of an upgrade. What two banks or a simulated service must agree is marked as such. Questions for the owner are at the end.

**Words used here.**

- An *installation* is one bank's running copy with its own store. It has an ID that is never used again, also not after a new installation of the same bank. Each upgrade, each return to an earlier release and each restore starts a new *generation* of it with a higher number.
- An *administrator* sets up the installation. The role gives no right to see or change an order, an account or a case. The table of actors in [[Bank-Configuration]] still refuses those actions.
- Two *reserve approvers* are members of staff whom the bank names on the day of the installation, outside the software. They are neither administrators nor operators. They only act where this note names them.
- *Two people* means two different members of staff. The bank links each user account to one person in its staff records. Two accounts of one person count as one.
- The *outside record* is a second copy of what the bank decides, kept where nobody who works on the store can change it. It holds each event of OPS-01 with the content needed to repeat it: orders with their terms, holds and bookings with account, amount and value date, messages, rights, blocks, freezes, mandates, reports, withdrawals, order keys, used authorisations, configuration versions, used proofs and the list of signing keys in [[Bank-Keys]], without a secret part. The store records an event first. The event must then be in the outside record before a message leaves or anybody is told or shown the result. If the outside record cannot be written, the setting for a store failure in OPS-01 applies. Work that goes on is entered as soon as possible. The independent outage record of OPS-01 keeps the start and the end, and what was not entered later counts as unexplained. Access and disposal follow OPS-05.
- A *closed* bank accepts no new order, sends no order and allows no change by a person, apart from the steps that this note names. **While a bank is closed** says what goes on.

| Rule | Condition | Proposed decision |
|---|---|---|
| SYS-01 | An installation has no administrator yet | Accept one action only, the appointment of the first administrator. It needs the single-use proof that this bank created for this installation. Follow **First administrators**. |
| SYS-02 | An administrator grants or removes a right, prepares a configuration version or plans an upgrade | One person proposes and another approves. Follow **Changes by administrators**. |
| SYS-03 | A bank wants to serve its first customer | Stay closed until every item in **Opening the bank** is met and confirmed. Name each missing item. Whenever the bank is closed later, follow **While a bank is closed**. |
| SYS-04 | A person signs in, the bank changes its identity provider or that provider fails | Know a person by provider, identifier and version of the link together. Follow **Identity provider**. |
| SYS-05 | Only one administrator can act, or none | The reserve approvers take the place of the missing one. Nobody else can. Follow **Missing administrators**. |
| SYS-06 | A bank installs another release | Check the release and the store, let one generation act at a time and compare the store before and after. Follow **Upgrade**. |
| SYS-07 | A bank wants to go back to the earlier release | Use the store of the cut only if nothing but the upgrade itself and what the outside record holds under step 5 of **Upgrade** came after it. Later work is never dropped. Follow **Going back**. |
| SYS-08 | A bank starts from a copy that may be older than its last record | Stay closed until the lost interval is explained. Follow **Restored copy**. |
| SYS-09 | A bank joins a simulated service, opens an account at FR for its euros or puts first money into an account | Start only when both sides confirm the same facts and the link has passed KEY-07. Follow **Joining the other banks**. |
| SYS-10 | The vendor wants to help a bank or one of its services fails | No standing access. The bank keeps running without the vendor. Follow **Vendor**. |

## First administrators

1. The bank creates the proof itself when it installs. It is different for every installation. The vendor does not know it, and no release contains a default name or password.
2. Whoever reaches the installation without the proof gets a refusal that shows nothing about the bank.
3. With the proof the bank sets, in one step, the link to its identity provider and the identifiers there of the first administrator and both reserve approvers. The administrator then signs in once through the link. Only a successful sign-in completes the step. If it fails, nothing is kept and the proof can be used again until its end.
4. After a success the proof is void, also if the software starts again or an older copy is restored. The outside record holds who was appointed, when and for which installation, never the proof itself.
5. The first administrator proposes the second. One of the reserve approvers approves both appointments, after a sign-in through the link. The last decision maker makes sure, by a way that the first administrator does not control, that each of the two identifiers belongs to the person named in the bank's written appointment. The result is in the outside record. Without this check a first administrator could enter an accomplice who then approves everything. The same check follows every new proof. Until the bank opens, the first administrator may do everything else alone. Each such step is marked and needs the approval of the second administrator before the opening.

## Changes by administrators

- The person who approves is not the person who proposed, not the person who gets the right and not the one who carries out an upgrade. A reserve approver approves if no other administrator can.
- Nobody holds an administrator right and an operator right at the same time.
- One administrator can suspend any right, one product or the whole bank alone and at once. A suspended bank is closed, so **While a bank is closed** applies. For a suspended product **An emergency** in [[Withdrawn-Products]] says how long it can last. Ending the suspension needs a proposal and an approval. A suspension of an administrator alerts both reserve approvers. The suspended person cannot propose or approve anything about it. The two reserve approvers together can end it, suspend the other administrator as well, or both. Nobody can suspend a reserve approver through the software.
- A configuration version starts at its approval or later, never in the past. A version that has been in force is never edited. A correction is a new version and says which earlier decisions it concerns. CFG-01 to CFG-04 then decide which version counts for an order.
- Opening a customer's account or recording a mandate is no change by an administrator. The rules in [[Account-Opening]] and [[Account-Mandates]] own it, and it creates no new version for the whole bank.
- The bank looks through all rights at a fixed interval that it declares. A right that nobody confirms is suspended.

## Opening the bank

The bank opens only if all of these are recorded:

- one configuration version in force, with the bank's own name, country, currency and time zone. It also holds every value without which an order goes to REVIEW: the limit of the bank for one order, or the statement that there is none, the calendar of open days, and for each product that is on the entry in the directory and the flags for sending and receiving
- the link to its identity provider, tested with one accepted and one refused sign-in
- two administrators, and two reserve approvers whose identifiers the last decision maker has confirmed
- an auditor, who receives the alerts that this note names and gets no other right by this
- for each kind of case that the bank declared, one operator to work on it and another to confirm findings, and the recipients of its alerts
- the people whom daily work needs: somebody for compliance, a close operator and another person to review the cuts, and the last decision maker of **When the rules leave a doubt** in [[Account-Lifecycle]]
- for each product that it offers to another bank, the confirmation under SYS-09 and what KEY-07 asks for
- its own internal accounts in [[Bank-Own-Accounts]], except those that wait for another bank or a service under SYS-09, with a zero balance or, where OWN-03 allows one, an opening amount under SYS-09
- the outside record, with a proven complete copy of all events so far
- one successful test of a restore from its own backup, with SYS-08
- a second place with a first test of the move under SIT-09 in [[Site-Loss]], or the statement of the run that the bank has one place only

Two administrators confirm the opening. Accounts for the first customers can be opened under OPN-08 before it. These customers cannot order until the bank is open.

A product that another bank or a service cannot confirm yet stays off. It does not stop the others, so a bank can open with payments between its own customers only and join another bank later. If one of these items is lost after the opening, only what needs it stops. Without a second operator, findings wait and an alert is raised, but payments that need no finding go on.

## While a bank is closed

A closed bank still owes what other rules demand. These steps go on, and all of them reach the outside record:

- the steps on signing keys in [[Bank-Keys]]: creating one, making it known, pausing it, ending a pause and the link check. None of them moves money
- receiving messages, orders to withdraw, reports, denials and complaints, by another route if the software cannot take them
- blocks, freezes and suspensions, at once
- refunds, restorations, hold releases, notices and answers to other banks on the day that their rule names. After a restore the limits in **Restored copy** apply
- alerts, the work of operators on open cases, and the cuts with their checks under [[Operating-Day]]
- requests for more money at the services and at FR under [[Settlement-Money]]
- steps on money that is already on its way: the credit of money that settled, the debit in place of a hold once a success is proven, a Return on its due day, and the questions about a missing result under SCT-21, INS-10 and REC-03. During an upgrade they wait in the outside record as step 5 of **Upgrade** says, and none may miss its due day for that reason. A Return whose last day ends before the opening goes out in time for the 16:00 window of that day, like a refund that is due, and stands in the outside record under that step

A question of the service whether an instant transfer can be accepted gets a refusal at once, because a closed bank cannot promise to make the money usable in time. If the bank had already agreed before it closed, it credits the money as soon as it can.

Every closing is a case with an owner and an alert under OPS-03. If it lasts beyond the limit that the bank declares, the last decision maker decides on the next step and tells every affected customer. If the main place of the bank is lost, [[Site-Loss]] sets this limit and the steps. No period of a customer or of another bank stops because the bank is closed. If the bank never comes back, [[Failed-Banks]] says what the others do.

## Identity provider

- Names, email addresses and telephone numbers never identify a person. The same identifier from another provider, or from another version of the link, is somebody else.
- To change its provider the bank first adds the new link beside the old one. Two administrators and both reserve approvers are linked with fresh evidence and sign in through the new link. Only then does the bank end the old link with all its sessions. If fewer can sign in, the old link stays.
- Each other employee and each holder is linked again with fresh evidence against the record that the bank already has. A holder gets a new login as LGN-06 in [[Lost-Logins]] says.
- A customer, agent or signer gets the first login as [[First-Logins]] says. In the step of the activation the bank links the identifier at the provider to the person whom it checked, never by a search for the name.
- If the provider fails, nobody can start a new session. Bookings, refunds, notices and deadlines that need no person go on. A session that is already open ends at its normal time and never later. A right that the bank itself has withdrawn ends at once. A step that needs an operator waits with an alert, and its period runs on. A block after a report never waits. The bank keeps a way to enter it that does not need the provider, and that way can only block.
- If the provider is lost for good, or a restored copy knows only a link that has ended, nobody can sign in to add another. This counts as *None can act* in **Missing administrators**. The new proof then sets a new link, and the old one gives no access any more.
- A failure of the provider is no failure of the bank. Other banks still get their answers.

## Missing administrators

- *One can act.* A reserve approver approves the proposals of that administrator, first of all the appointment of another one. If the last administrator wants to leave, the right ends when the successor has signed in.
- *None can act.* Both reserve approvers together create a new single-use proof as in SYS-01. They do this at the installation itself and need no sign-in. The last decision maker checks who they are and records it in the outside record. The new administrator can only appoint a second one, whom a reserve approver approves, before doing anything else.
- *A reserve approver is missing.* Two administrators name another one. The remaining reserve approver gets an alert and can object. An objection goes to the last decision maker of the bank. A reserve approver whose login is stolen, or who acts against the bank, counts as missing once the last decision maker has recorded this in the outside record. The right ends in that step. A stolen login is blocked before that, at the report.
- *Fewer than two administrators can act and a reserve approver is missing.* The last decision maker names the missing reserve approvers outside the software and records why. Until then the services go on under the last configuration.

Each use of this part alerts all administrators, the reserve approvers and the auditor. The vendor and whoever runs the store cannot create an administrator.

## Upgrade

1. **Before.** The change is proposed and approved under SYS-02. The bank checks that the release is the one that the vendor published. It checks that the release can read the bank's store and still speaks a message version that each other bank and service has agreed, see **Across releases** in [[Message-Contracts]]. If one check fails, the new release does not start, and the old one goes on.
2. **Cut.** The bank closes. The old release finishes or records what it began. The bank takes a backup and a list of all balances, holds, suspense items, restrictions, limits used, orders and messages with their state and keys, open cases, alerts and losses, rights and the next numbers.
3. **One generation acts.** From the cut until the end only the newest generation can book or send. Every exit for money or messages refuses an older one, also if an old process wakes up later.
4. **After.** The new release makes the same list before it books or enters anything else. The link checks of KEY-07 follow and count as a step of the upgrade. The bank opens only if both lists agree and every difference that the release announced is explained. A missing value is never read as zero, none or unlimited.
5. **What happened meanwhile.** Everything taken or done during the upgrade stands in the outside record, such as messages, reports, denials, blocks, withdrawals and refunds that were due. Each is entered once in whichever release will open, after the lists and before it opens. The receipt of a message is confirmed to another bank or service only when the outside record holds it.
6. **Open orders.** Message IDs, stored messages, order keys, terms and last days stay as they were. A repeated request is compared in the way that applied when the first one was stored. A last day never moves later because of an upgrade. SCT-03 decides whether a stored message may be sent again.

A payment may be debited and not yet settled during an upgrade. That is normal, see SCT-03. This draft lets banks run different releases for as long as step 1 holds.

## Going back

- If the new release has recorded nothing except the steps of the upgrade and the entries under step 5, the bank can start the old release with the store of the cut. Everything that stands in the outside record under step 5 is entered there once, with its original ID, before the bank opens. The return is recorded. Numbers go on above the highest one that either release used.
- As soon as the new release has recorded anything beyond that, even a refusal of an order, the store of the cut is out of date. The bank repairs the new release, or uses an old release that can read everything recorded since. It never drops those records.
- If the old release meets a state that it does not know, the order goes to REVIEW. An unknown state is not a failed or unsent payment.
- If the bank starts from the cut in spite of this, for example because the newer store is destroyed, SYS-08 applies.

## Restored copy

A restored store looks healthy. Its own records cannot show what is missing, so the bank needs facts from outside.

1. **Notice.** The bank starts a new generation, and every exit refuses the old one. The *lost interval* begins at the last time for which the outside count proves the copy complete, and ends when the restored system starts. Equal counts prove nothing after that time. If no time can be proven, it begins with the first record. An event that is in the copy and not in the outside record was told to nobody, unless the outside record had an outage then. It is marked as such and goes to REVIEW. An outage whose events were not all entered later belongs to the lost interval, and step 6 applies to it.
2. **What it may say.** To every question that touches the lost interval the answer is “not known since” with the time. The bank never answers that a payment does not exist, was not received or was not booked. This comes before every rule in another note that draws a conclusion from a record that is not there, such as UNF-02, UNF-03 and BRO-05. For the lost interval a missing record is no fact until steps 4 to 6 have explained it. A restart with the undamaged newest store is no restore, and the rules on a restart in the other notes stay as they are.
3. **Who works.** Rights from the copy do not count. The reserve approvers compare the rights of two administrators with the outside record and confirm them. These two confirm those of the operators in the same way. If the outside record of rights is missing, SYS-05 applies. No signing key of the copy counts before KEY-08 is done.
4. **Collect.** Operators compare the copy with the outside record, with the sent and received messages, with the items at each service and with FR. FR asks BE and MA.
5. **Rebuild.** The service enters each proven effect once, with its original ID, date and value date and a mark that it was rebuilt. This includes local payments, refunds, withdrawals, denials, new accounts, limits used, closings and configuration versions. Money that arrived is credited once. A debit that is proven stays a debit. If the money was spent a second time, the shortfall is an open loss of the bank under EXC-13. The bank takes nothing from the customer automatically. If a proven debit is larger than the balance and no second spending is proven, a credit may be missing. The balance then stops at zero. The rest is recorded as a named item with an owner in the account *Unexplained amounts* of [[Bank-Own-Accounts]], neither an overdraft nor a loss of the bank. Only a credit that belongs to the lost interval clears it, up to its amount, and the rest of that credit reaches the customer. Money that arrives after the restored system started is credited in full. If the interval is explained and an amount is left, it becomes an open loss under EXC-13.
6. **Missing numbers.** Every event number in the lost interval needs its content. Outside lists that agree are not enough, because a payment inside the bank appears in none of them. While one number is unexplained, each account and order that it can concern stays in REVIEW. If nothing narrows it down, that is every account.
7. **Money that looks unsent.** An order, a return, a payout, a positive answer to a recall or any other payment that the copy shows as unsent is sent only after proof that it was neither sent nor withdrawn nor stopped in the lost interval. An approval of a return or payout does not replace this proof, and a new approval does not either. The payer can prove by a confirmation given after the restored system started that the order was not withdrawn and still stands.
   For a linked Return under SCT-06 one proof is not needed, namely that it was not already sent, because the service isolates a second one for the same original. The step that sends it checks freezes, other restrictions and suspicions again, and **Closed under a restriction** in [[Account-Lifecycle]] comes first where a legal restriction could reach the money. If a stop or another use of the money in the lost interval cannot be excluded, the last decision maker decides early enough for the last window of the Return, at 16:00 on its last day, and records the grounds. If that window has already passed, the bank does this at once.
   If the proof is still missing at the **Time limit** in [[Stopped-Payments]], the order is never sent. If it is proven that it was not sent, it ends as unsent and the customer is told at once. Its hold is lifted once, unless an opposition or a restriction keeps it under its own rule. Otherwise it counts as sent without a result, and the customer is told that it may already have been paid and that a second order could pay twice. It is not called refused. For an ordinary transfer SCT-07 and SCT-18 apply, and a hold that is still there ends in place of the restoration. For an international order of BE or MA, UNF-03 applies. For an instant transfer INS-18 applies. For a payment inside the bank, and at FR for an international order, the hold stays until the bank's own book is explained, with the review in step 12.
   A return as a new payment or a payout to a former holder has no such limit. It becomes a case with an owner on the day of the restore. The bank asks the receiving bank whether the money arrived, and tells whoever is owed the money that the result is open. The last decision maker looks at it at the interval of step 12.
8. **Order keys.** A key that the store does not know may have been used in the lost interval. If the outside record of keys is complete, it decides. If not, the answer is REVIEW, as MSG-02 says for unreadable history. No other bank can help, because it never sees the key. This holds only if the payer's authorisation was given before the restored system started or its time is not proven. A new key with an authorisation given after that start is a first use. A key that the payer says was used before stays in REVIEW, whatever the time of its authorisation. Before the bank accepts such a new key, the customer is told that an earlier order may still pay.
9. **Rights of customers.** A block, freeze or suspension in the copy stays in force until its end is proven. A login or mandate counts once the outside record shows that nothing ended it.
10. **Refunds that are due.** A refund with a legal last day is booked on that day unless an outside source proves that it was already paid. If it turns out to be a second one, it is an open loss under EXC-13. A hold ends when its own rule says so, also without a result where INS-18 or UNF-03 says this. The end of a hold proves nothing about the payment. If it is proven that the bank had the confirmation in time and debited the payer, step 5 applies. If only the settlement is proven while the hold still stands under its own rule, the hold becomes the debit once, as without a restore. If the hold has already ended, INS-19 applies to an instant transfer, SCT-18 to an ordinary one, and step 5 of **No proof of the booking** in [[Unfinished-Payments]] to an international one.
11. **Numbers.** Numbers and IDs that may have been used in the lost interval are never used again. The gap in new numbers is correct. It does not explain a missing number under step 6.
12. **Open again.** Two operators confirm each finding on a payment, and two administrators confirm the lists. Accounts that are fully explained open. The others stay closed for debits and still receive money. Each of them is a case with an owner. The last decision maker looks at it at an interval that the bank declares and tells the customer.

The approved answers in [[Clearing-Settlement]] cover one item at a time. A bank that lost its records may not know which item to ask about. A list for an interval is therefore missing, see **What stays open**.

## Joining the other banks

- A bank becomes reachable for a product at a time that both banks and the service have confirmed. An entry in the bank's own list does not make another bank reachable.
- Each side confirms the address and the signing key of the other through a second path. [[Bank-Keys]] says who creates a key, how it changes, what follows a theft and what shows that a new link works. No product starts before that.
- For an account at FR both sides confirm owner, account, currency, opening balance and time. If one fact differs, no payment uses the account.

### First money

All money is simulated. An account of a customer or a bank starts at zero. It can get one amount when it is first used, before or after the opening of the bank. The amount is declared with its owner, currency and time and has an equal entry on the other side, called *simulated funding*. Two operators confirm it, and the service books it. One of them enters it. The other did not and is the independent person whom BKS-06 asks for. A customer reads “First money” with the day and the amount, and gets no notice of its own for it. Before a bank has operators, its two administrators confirm amounts for the bank's own accounts only. One of them enters it, and the other is the independent person. A second amount for the same account is refused. The accounts of BE and MA at FR can get more later, but only through a request under [[Settlement-Money]].

Money at a clearing service follows the opening position and the funding events in [[Clearing-Settlement]], also later ones. The opening position is the first amount of the bank's own account for that service, and no second one is entered for it. The bank's own books follow each such event automatically. Nobody enters it by hand.

## Vendor

- The bank starts, restarts and serves customers without any service of the vendor. The vendor cannot start an upgrade. The bank decides on it.
- An employee of the vendor has no access by default. The bank can grant one named person a right to look, for one case and until a stated time, under SYS-02. That right allows no order, booking, finding or change. The bank records every access where the vendor cannot change the record.
- A copy for the vendor holds no customer data. If a case cannot be solved without it, the bank looks itself.

## Questions for the owner

[[Owner-Choices]] holds them with a suggestion each, numbers 70 to 75, 82 and 83. They concern the first steps by one person, emergency access, live data for the vendor, services of the vendor, the source of the simulated money, the exit of a bank, accounts that cannot be explained after a restore and the loss after a stolen key.

## What stays open

- **A list for an interval.** No approved rule lets a bank ask a service or FR for all its items in a period. Without it SYS-08 often ends inconclusive. The list needs a change to approved clearing and message rules, so it is its own task in the [work queue](../09-Research-Governance/Work-Queue.json).
- **Exit of a bank.** Nobody has decided whether a bank can leave the lab, or end one service or its account at FR and stay. Its money, open items, debts to customers and evidence would need rules first.
- **Values.** The limit for a session, the end of an unused proof, the interval for looking through rights, the longest closing without a decision, the interval for looking at accounts that stay closed and the time for a restore have no proposed value. Only after the loss of a site does [[Site-Loss]] propose times. A test that needs one is inconclusive until the bank declares it.
- **An upgrade of the simulated services.** Only the banks are covered here.
- **MA.** The duties on information systems that the Moroccan supervisor sets have been read only in part, see [[Site-Loss-Evidence]]. The rules here are lab choices at all three banks.
