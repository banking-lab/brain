# Bank administrators

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These rules say who may set up a bank's own copy of the vendor software: the first administrator, the change of a right or a setting by two people, a missing administrator, and what happens to open work when somebody loses a right. Each bank decides on its people. The software enforces the rules in the same way at every bank. Sources and limits are in [[Installation-Evidence]]. Public cases are in [[Bank-Setup-Cases]].

**What this set leaves to others.** These points are drafts in other notes and not part of an approval of this set:

- opening a bank, a closed bank, the identity provider, an upgrade, a restored copy and the access of the vendor, in [[Bank-Installation]]
- a change of the settings between a quote and the sending, which is CFG-04, and a customer who loses the right to an account, which is CFG-06
- the end of a product, in [[Withdrawn-Products]]
- the opening of an account and a mandate, in [[Account-Opening]] and [[Account-Mandates]].

If such a point occurs and its draft is not approved, the case goes to REVIEW, and every time limit goes on running.

**Words used here.**

- An *installation* is one bank's running copy with its own store. It has an ID that is never used again, also not after a new installation of the same bank. Each upgrade, each return to an earlier release and each restore starts a new *generation* of it with a higher number.
- An *administrator* sets up the installation. The role gives no right to see or change an order, an account or a case. The table of actors in [[Bank-Configuration]] still refuses those actions.
- Two *reserve approvers* are members of staff whom the bank names on the day of the installation, outside the software. They are neither administrators nor operators. They only act where this note names them.
- *Two people* means two different members of staff. The bank links each user account to one person in its staff records. Two accounts of one person count as one.
- The *outside record* is a second copy of what the bank decides, kept where nobody who works on the store can change it. It holds each event of OPS-01 with the content needed to repeat it: orders with their terms, holds and bookings with account, amount and value date, messages, rights, blocks, freezes, mandates, reports, withdrawals, order keys, used authorisations, configuration versions, used proofs and the list of signing keys in [[Signing-Keys]], without a secret part. The store records an event first. The event must then be in the outside record before a message leaves or anybody is told or shown the result. If the outside record cannot be written, the setting for a store failure in OPS-01 applies. Work that goes on is entered as soon as possible. The independent outage record of OPS-01 keeps the start and the end, and what was not entered later counts as unexplained. Access and disposal follow OPS-05.
- The *last decision maker* is the person at the bank to whom [[Operational-Evidence]] or a rule here sends a decision that nobody else could take. The bank names the person before the installation.

| Rule | Condition | Proposed decision |
|---|---|---|
| SYS-01 | An installation has no administrator yet | Accept one action only, the appointment of the first administrator. It needs the single-use proof that this bank created for this installation. Follow **First administrators**. |
| SYS-02 | An administrator grants or removes a right, prepares a configuration version or plans an upgrade | One person proposes and another approves. Follow **Changes by administrators**. |
| SYS-05 | Only one administrator can act, or none | The reserve approvers take the place of the missing one. Nobody else can. Follow **Missing administrators**. |
| CFG-07 | An employee, agent or service loses its grant with a task open | The bank's duty and its clocks continue. Deny any action not durably decided before the loss, including retries. Keep effects already decided. An approval that has not been used lapses with its approver's grant and needs a fresh one. Reassign to one currently authorised owner. If nobody qualifies, escalate immediately. Automatic hold releases, notices and alerts still run through the service. |

## First administrators

1. The bank creates the proof itself when it installs. It is different for every installation. The vendor does not know it, and no release contains a default name or password.
2. Whoever reaches the installation without the proof gets a refusal that shows nothing about the bank.
3. With the proof the bank sets, in one step, the link to its identity provider and the identifiers there of the first administrator and both reserve approvers. The administrator then signs in once through the link. Only a successful sign-in completes the step. If it fails, nothing is kept and the proof can be used again until its end.
4. After a success the proof is void, also if the software starts again or an older copy is restored. The outside record holds who was appointed, when and for which installation, never the proof itself.
5. The first administrator proposes the second. One of the reserve approvers approves both appointments, after a sign-in through the link. The last decision maker makes sure, by a way that the first administrator does not control, that each of the two identifiers belongs to the person named in the bank's written appointment. The result is in the outside record. Without this check a first administrator could enter an accomplice who then approves everything. The same check follows every new proof. Until the bank opens, the first administrator may do everything else alone, except creating a signing key under KEY-01. Each such step is marked and needs the approval of the second administrator before the opening.
6. If the proof reaches its end unused, the bank creates a new one for the same installation, and the old one is void. If two people use a proof at the same time, the step that was completed first counts, and the other is refused.

## Changes by administrators

- The person who approves is not the person who proposed, not the person who gets the right and not the one who carries out an upgrade. A reserve approver approves if no other administrator can.
- A proposal that nobody has approved lapses when the person who made it loses the right or is suspended. Somebody else can propose the same again. An unused approval lapses in the same way under CFG-07.
- Nobody holds an administrator right and an operator right at the same time.
- One administrator can suspend any right, one product or the whole bank alone and at once. A suspended bank accepts no new order and sends none. [[Bank-Installation]] says what goes on meanwhile, and [[Withdrawn-Products]] how long the suspension of a product can last. Ending the suspension needs a proposal and an approval. A suspension of an administrator alerts both reserve approvers. The suspended person cannot propose or approve anything about it. The two reserve approvers together can end it, suspend the other administrator as well, or both. Nobody can suspend a reserve approver through the software.
- A configuration version starts at its approval or later, never in the past. A version that has been in force is never edited. A correction is a new version and says which earlier decisions it concerns. CFG-01 to CFG-03 then decide which version counts for an order.
- Opening a customer's account or recording a mandate is no change by an administrator. The rules in [[Account-Opening]] and [[Account-Mandates]] own it, and it creates no new version for the whole bank.
- The bank looks through all rights at a fixed interval that it declares. A right that nobody confirms is suspended.

## Missing administrators

- *One can act.* A reserve approver approves the proposals of that administrator, first of all the appointment of another one. If the last administrator wants to leave, the right ends when the successor has signed in.
- *None can act.* Both reserve approvers together create a new single-use proof as in SYS-01. They do this at the installation itself and need no sign-in. A lost identity provider counts as this case too, because nobody can then sign in. The last decision maker checks who they are and records it in the outside record. The new administrator can only appoint a second one, whom a reserve approver approves, before doing anything else.
- *A reserve approver is missing.* Two administrators name another one. The remaining reserve approver gets an alert and can object. An objection goes to the last decision maker of the bank. A reserve approver whose login is stolen, or who acts against the bank, counts as missing once the last decision maker has recorded this in the outside record. The right ends in that step. A stolen login is blocked before that, at the report.
- *Fewer than two administrators can act and a reserve approver is missing.* The last decision maker names the missing reserve approvers outside the software and records why. Until then the services go on under the last configuration.

Each use of this part alerts all administrators, the reserve approvers and the auditor. The vendor and whoever runs the store cannot create an administrator.

## Choices and values

The sources ask that one person alone cannot approve a change, that every person has one identity and that access is recorded. They bind banks in the Union. Everything else here is a choice of this lab, above all these points:

- one person sets up an empty bank alone until it opens, and others confirm every step afterwards. Question 70 in [[Owner-Choices]] names the other way
- two people named in advance step in when administrators are missing. This is question 71
- one administrator can stop a right, a product or the bank alone, but not start it again
- an open proposal and an unused approval lapse with the right of the person.

The bank declares how long an unused proof lasts and how often it looks through all rights. No value is proposed. A test that needs one is inconclusive until the bank declares it. Which duties the Moroccan supervisor sets on information systems has not been read.
