# Bank installation

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These rules follow one bank from an empty copy of the vendor software to its first customer, through an upgrade and back from a backup. The vendor decision in [[Decision-Log]] sets the boundary: each bank installs, configures and operates its own copy. Sources and limits are in [[Installation-Evidence]]. Public cases are in [[Installation-Cases]].

**Who decides what.** The vendor software enforces every rule here in the same way at each bank. Each bank chooses its people, its identity provider, its values and the day of an upgrade. What two banks or a simulated service must agree is marked as such. Questions for the owner are at the end.

**Words used here.**

- An *installation* is one bank's running copy with its own store. It has an ID that is never used again, also not after a new installation of the same bank.
- An *administrator* sets up the installation. The role gives no right to see or change an order, an account or a case. The table of actors in [[Bank-Configuration]] still refuses those actions.
- *Two people* means two different members of staff. The bank links each user account to one person in its staff records. Two accounts of one person count as one.
- A *lost interval* runs from the time of the last record in a restored copy until the restored system starts. The bank may have done things in it that the copy does not show.
- *Closed* means that no new order, dispatch or change by a person is accepted, apart from the steps that these rules name. Reports of a lost login or an unknown payment are still taken by another route.

| Rule | Condition | Proposed decision |
|---|---|---|
| SYS-01 | An installation has no administrator yet | Accept one action only, the appointment of the first administrator. It needs the single-use proof that this bank created for this installation. Follow **First administrator**. |
| SYS-02 | An administrator grants or removes a right or prepares a configuration version | One person proposes and another approves. Follow **Changes by administrators**. |
| SYS-03 | A bank wants to serve its first customer | Stay closed until every item in **Opening the bank** is met and two people confirm it. Name each missing item. |
| SYS-04 | A person signs in, the bank changes its identity provider or that provider fails | Know a person by provider, identifier and version of the link together. Follow **Identity provider**. |
| SYS-05 | The last administrator would leave or has been lost | Refuse to remove the last one without a successor. If all are lost, only the bank can appoint a new one. Follow **Lost administrators**. |
| SYS-06 | A bank installs another release | Check the release and the store, let one release act at a time and compare the store before and after. Follow **Upgrade**. |
| SYS-07 | A bank wants to go back to the earlier release | Allowed with the old store only while the new release has recorded nothing. Later work is never dropped. Follow **Going back**. |
| SYS-08 | A bank starts from a copy that may be older than its last record | Stay closed until the lost interval is explained. Follow **Restored copy**. |
| SYS-09 | A bank joins a simulated service or opens an account at FR for its euros | Start only when both sides confirm the same facts. Follow **Joining the other banks**. |
| SYS-10 | The vendor wants to help a bank or one of its services fails | No standing access. The bank keeps running without the vendor. Follow **Vendor**. |

## First administrator

1. The bank creates the proof itself when it installs. It is different for every installation. The vendor does not know it, and no release contains a default name or password.
2. Whoever reaches the installation without the proof gets a refusal that shows nothing about the bank.
3. The proof works once and names one person. After that it is void, also if the software starts again or an older copy is restored. The bank records who was appointed, when and by which installation ID, never the proof itself.
4. Until the bank opens, one administrator may work alone, because no customer and no money is there. Every such step is marked as done alone. SYS-03 needs a second person to confirm them.

## Changes by administrators

- The person who approves is not the person who proposed and not the person who gets the right.
- Nobody holds an administrator right and an operator right at the same time. A right taken away and given again counts as a new right with its own approval.
- A configuration version starts at its approval or later, never in the past. A version that has been in force is never edited. A correction is a new version and says which earlier decisions it concerns. CFG-01 to CFG-04 then decide which version counts for an order.
- Opening a customer's account or recording a mandate is no change by an administrator. The rules in [[Account-Opening]] and [[Account-Mandates]] own it, and it creates no new version for the whole bank.
- An administrator can stop the bank or one product alone and at once. Starting it again needs two people.

## Opening the bank

The bank opens only if all of these are recorded:

- one configuration version in force, with the bank's own name, country, currency and time zone
- the link to its identity provider, tested with one accepted and one refused sign-in
- two administrators
- for each kind of case that the bank declared, one operator to work on it and another to confirm findings, and the recipients of its alerts
- for each product that it offers to another bank, the confirmation under SYS-09
- its opening money and the entry on the other side of it, see **Opening money**
- one successful test of a restore from its own backup, with SYS-08

A product that another bank or a service cannot confirm yet stays off. It does not stop the others, so a bank can open with payments between its own customers only. If one of these items is lost later, only what needs it stops. Without a second operator, findings wait and an alert is raised, but payments that need no finding go on.

## Identity provider

- Names, email addresses and telephone numbers never identify a person. The same identifier from another provider, or from another version of the link, is somebody else.
- If the bank changes its provider, it starts a new version of the link and ends all sessions of the old one. Each holder and employee is linked again with fresh evidence against the record that the bank already has. Until then the person gets a new login as LGN-06 in [[Lost-Logins]] says.
- If the provider fails, nobody can start a new session. Bookings, refunds, notices and deadlines that need no person go on. A session that is already open ends at its normal time and never later. A right that the bank itself has withdrawn ends at once.
- A failure of the provider is no failure of the bank. Other banks still get their answers.

## Lost administrators

The bank creates a new single-use proof as in SYS-01, with two people named in advance who are no operators. All of them, and the auditor, get an alert. The new administrator appoints a second one as the first step and can do nothing else before. The vendor and the operator of the store cannot create an administrator. If the two named people are lost too, the installation stays without an administrator. Services go on under the last configuration, and the case goes to the last decision maker of the bank.

## Upgrade

1. **Before.** The bank checks that the release is the one that the vendor published. It checks that the release can read the bank's store and still speaks a message version that each other bank and service has agreed, see **Across releases** in [[Message-Contracts]]. If one check fails, the new release does not start, and the old one goes on.
2. **Cut.** The old release stops taking work and finishes or records what it began. The bank takes a backup and a list of balances, holds, restrictions, orders with their state, open cases, rights and the next numbers.
3. **One acts.** From the cut until the end only one release can book or send. A process of the old release that is still running is refused at the point where money or messages leave.
4. **After.** The new release makes the same list. The bank opens only if both lists agree and every difference that the release announced is explained. A missing value is never read as zero, none or unlimited.
5. **Open orders.** Message IDs, stored messages, order keys, terms and last days stay as they were. A repeated request is compared in the way that applied when the first one was stored. A last day never moves later because of an upgrade.

A payment may be debited and not yet settled during an upgrade. That is normal, see SCT-03. Banks can run different releases for as long as step 1 holds.

## Going back

- If the new release has recorded no order, message, booking, right or case, the bank can start the old release with the store of the cut.
- As soon as it has recorded one, the store of the cut is out of date. The bank repairs the new release, or uses an old release that can read everything recorded since. It never drops those records.
- If the old release meets a state that it does not know, the order goes to REVIEW. An unknown state is not a failed or unsent payment.
- If the bank starts from the cut in spite of this, for example because the newer store is destroyed, SYS-08 applies.

## Restored copy

A restored store looks healthy. Its own records cannot show what is missing, so the bank needs facts from outside.

1. **Notice.** The software compares its last number with a count that is kept outside the store, as OPS-04 describes. If the copy is older, or if this cannot be shown, there is a lost interval. The bank stays closed.
2. **What it may say.** To every question about the lost interval the answer is “not known since” with the time. The bank never answers that a payment does not exist, was not received or was not booked.
3. **Collect.** The bank asks each service and FR for its items in the lost interval and compares its sent and received messages. FR asks BE and MA. The bank takes rights, blocks, freezes, mandates and reports of lost logins from records kept outside the store.
4. **Rebuild.** Each effect that is proven is entered once, with its original ID and a mark that it was rebuilt. Money that arrived is credited once. A debit that is proven stays a debit. If the money was spent a second time, the shortfall is an open loss of the bank under EXC-13. The bank takes nothing from the customer automatically. No message is sent a second time with a new ID.
5. **Rights.** A right or session from the copy counts only after an outside record confirms it. A block or freeze in the copy stays in force until its end is proven.
6. **Numbers.** Numbers and IDs that may have been used in the lost interval are never used again. Gaps are correct.
7. **Open again.** Two people confirm that the lists of every outside source agree with the store. An account with a difference stays closed for debits, and the others open. If an outside source is missing, the part that depends on it is inconclusive and stays closed. No period of a customer or another bank stops in the meantime.

The approved answers in [[Clearing-Settlement]] cover one item at a time. A bank that lost its records may not know which item to ask about. A list for an interval is therefore missing, see **What stays open**.

## Joining the other banks

- A bank becomes reachable for a product at a time that both banks and the service have confirmed. An entry in the bank's own list does not make another bank reachable.
- Each side confirms the address and the key of the other through a second path. A new key overlaps with the old one for a dated period, so that messages on their way still count. After its end the old key is refused.
- For an account at FR both sides confirm owner, account, currency, opening balance and time. If one fact differs, no payment uses the account.

### Opening money

All money is simulated. Each opening amount is declared once with its owner, currency and time and has an equal entry on the other side, called *simulated funding*. Two people confirm it. Money at a service follows the funding events in [[Clearing-Settlement]], which nobody enters by hand. After the bank has opened, no such entry is accepted.

## Vendor

- The bank starts, restarts and serves customers without any service of the vendor. The vendor cannot start an upgrade. The bank decides on it.
- An employee of the vendor has no access by default. The bank can grant one named person a right to look, for one case and until a stated time. That right allows no order, booking, finding or change. The bank records every access where the vendor cannot change the record.
- A copy for the vendor holds no customer data. If a case cannot be solved without it, the bank looks itself.

## Questions for the owner

[[Owner-Choices]] holds them with a suggestion each, numbers 70 to 75. They concern the first steps by one person, emergency access, live data for the vendor, services of the vendor, the source of the simulated money and the exit of a bank.

## What stays open

- **A list for an interval.** No approved rule lets a bank ask a service or FR for all its items in a period. Without it SYS-08 often ends inconclusive. The list needs a change to approved clearing and message rules, so it is its own task in the [work queue](../09-Research-Governance/Work-Queue.json).
- **Exit of a bank.** Nobody has decided whether a bank can leave the lab. Its money, open items, debts to customers and evidence would need rules first.
- **Values.** The limit for a session, the overlap of two keys, the longest acceptable lost interval and the time for a restore have no proposed value. A test that needs one is inconclusive until the bank declares it.
- **An upgrade of the simulated services.** Only the banks are covered here.
- **MA.** Which duties on information systems the Moroccan supervisor sets has not been read. The rules here are lab choices at all three banks.
