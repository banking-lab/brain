# Loss of a site

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note says how a bank goes on when the place where its store runs or its people work burns, floods, loses power or cannot be entered. [[Bank-Installation]] already says how a bank starts from a copy, and [[Failed-Banks]] what the others do when a bank stays silent. Missing were where the copies stand, who may leave the main place, how two places never act at once, how long it may last and who works from where. Sources and limits are in [[Site-Loss-Evidence]]. Public cases are in [[Site-Loss-Cases]]. Every place, bank and person in the lab is simulated.

**Words.** The *main place* is where the store runs that acts for the bank. The *second place* is where the bank can start its store again. A place is *lost* when it is destroyed, cannot be entered or cannot run the store. Whether it comes back does not matter for the word. *Installation*, *generation*, *outside record*, *reserve approver* and *closed* have the meaning that [[Bank-Installation]] gives them.

| Rule | Condition | Proposed decision |
|---|---|---|
| SIT-01 | A bank chooses or changes where its store, copies, outside record and people stand | No single event may take away all of them. Follow **What stands where**. |
| SIT-02 | The main place is lost, or nobody can say when it will work again | Decide by two people within 30 minutes whether the bank moves. Follow **Deciding to move**. |
| SIT-03 | The bank moves | Make sure that the main place cannot act any more, then start the second one. Follow **One place acts**. |
| SIT-04 | The bank is moving, or has moved | Tell others, take reports and keep every deadline from the first hour. Follow **What goes on meanwhile**. |
| SIT-05 | The bank has not opened four hours after the loss | The last decision maker decides what follows. Follow **If it takes too long**. |
| SIT-06 | People cannot work where they normally do | They work from the second place or another safe one with the same rights. Follow **Who works from where**. |
| SIT-07 | Only the second place is lost | The bank stays open as long as the outside record can be written. Follow **Loss of the second place**. |
| SIT-08 | The main place can be used again, or another one takes its role | Move back like in an upgrade, never by switching both on. Follow **Moving back**. |
| SIT-09 | A year has passed since the last test, or something important has changed | Move to the second place as a test. Follow **Testing**. |

## What stands where

1. *Main place.* The store that acts for the bank.
2. *Second place.* The outside record, a copy of the store that is at most 24 hours old, the software of the release in use and the means to run it. The outside record is locked apart from the copy, because whoever works on the store or a copy may not change it.
3. *Signing keys.* The owner keeps the secret part of its current key at both places, each in a store of keys that gives out signatures and never the key. The second one stays locked until a move. If a bank keeps it in one place only, the move needs a new key, and that takes longer.
4. *Distance.* No law that was read names a number of kilometres. The bank writes down why one event cannot reach both places. It looks at least at flooding, fire and explosions nearby, power, telephone and data lines, the roads that lead there, a closed area around one of the places, and people who work at both. Two places in one zone that can be flooded are not allowed.
5. *On paper.* Both places and each reserve approver hold the plan and the list of people, telephone numbers and second paths of the other banks and services, because the plan is needed when nothing else works. The list is a secret paper and is renewed every three months.
6. *People.* The two administrators, or the two reserve approvers, never both work at the same place on the same day without somebody of the other pair elsewhere. The last decision maker has a deputy who works somewhere else.
7. *Firms.* If a firm runs one of the places, the contract holds the same duties. The bank asks which other customers need the same place at the same time.

A run may declare that a bank has one place only. The loss of that place then ends in [[Failed-Banks]], and the run says so.

## Deciding to move

1. The safety of people comes first. Nobody goes back for a machine or a paper.
2. The first person of the bank who learns of it calls an administrator or a reserve approver from the list. That time is the *hour of the loss*. If nobody noticed at once, it is the earliest time at which the loss is proven.
3. Two people decide, each from the group of administrators and reserve approvers, and at least one of them is an administrator. If none can be reached, both reserve approvers decide, as in **Missing administrators** in [[Bank-Installation]]. They can decide by telephone after a call back to the numbers on the list. The decision, its time and its reason go into the outside record.
4. They decide to move if the main place is destroyed or closed by an authority, or if nobody can say within 30 minutes with a reason that it will work again within two hours of the loss.
5. The bank is closed from the hour of the loss, also if nobody has decided yet. **While a bank is closed** in [[Bank-Installation]] applies.

A short failure of power or of a line that ends before the decision is no move. The bank goes on with its newest store.

## One place acts

The worst result is not a closed bank but two that both send. A main place that seems dead can still run behind a cut line.

1. *Stop the main place.* The two people record one of three proofs: somebody has seen that it is destroyed or without power, its machines were switched off, or each service and each bank at the other end confirmed by the second path that it now refuses the old generation. Silence is no proof.
2. *If there is no proof*, the second place does not send, book or answer. It can prepare everything else. If the loss came with a break-in, or strangers could reach the machines, KEY-05 applies to the key as well.
3. *Start.* The second place starts a new generation from its copy. This is a restore, so SYS-08 and **Restored copy** apply in full, and KEY-08 for the keys.
4. *What is usually missing.* An event is in the outside record before anybody was told. So the record holds everything that a customer or a bank was told, and the lost interval can be explained from it, if it has no gap. An event that never reached it was told to nobody.
5. *Links.* A link check under KEY-07 follows for each service and bank before the first message.
6. *Open.* The bank opens as step 12 of **Restored copy** says, account by account if needed.
7. *If the main place wakes up*, every exit refuses it, because its generation is old. Whoever sees it switches it off and calls an administrator. Nothing that it recorded after the hour of the loss counts by itself. It is compared like any other source.

## What goes on meanwhile

| What | By when | How |
|---|---|---|
| Tell each bank and service with an open link that the bank is closed, until when and which second path works | Within 45 minutes of the loss, so before an hour of silence under FBK-02 has passed | By the second path of SYS-09. A new time is announced before the old one ends |
| Take reports of a stolen login, orders to stop a payment, denials and withdrawals | From the first hour, on every day | By a telephone line that does not end at the main place. The report counts from the time of the call and goes into the outside record |
| Tell customers | Within two hours, on the website and at the branches, the same words for all | What does not work, how to report a stolen login, that orders already given are not lost, that nobody should give an order again elsewhere without asking, and when the next news comes. No cause that helps an attacker, and nothing about a single customer |
| Refunds, answers and notices that are due | On their own day | **While a bank is closed** in [[Bank-Installation]]. No deadline moves because a place was lost |
| Payments on the way | As their rules say | What settled at a service stays settled. The bank credits it after the start with the value date of the settlement |
| New orders | Not before the opening | Refused, also at a branch, as BRO-05 says. Nobody keeps signed forms for later |
| Report to the supervisor | As DLK-08 says | A loss of a place is an incident in the systems of the bank, also if no data reached a stranger. Papers or machines that strangers could take are also a possible leak under DLK-01 |

## If it takes too long

1. The bank sets for itself how long it may be out, as the law of all three countries asks. The proposed value is four hours from the loss until it opens at the second place, on every day. A bank with fewer people can declare a longer time before a run, but not during it.
2. After four hours the last decision maker decides and records one of these: go on with a new time, open only what is already explained, or ask for help from outside. The decision is taken again every four hours, and at night at least by 08:00.
3. After 24 hours the management decides what customers are told about money that they need at once. A bank that has no copy that works any more says so at once. [[Failed-Banks]] then applies at the others, as soon as an authority or the bank itself declares it.
4. A payment whose last window passed meanwhile is not sent later. SCT-04 and **When an order can no longer be sent** in [[Ordinary-Transfers]] decide, and the bank looks at what it owes for the delay.

## Who works from where

1. A person keeps the rights and limits that they have. A place gives no right and takes none away. **Two people** stays two people, also when few are there.
2. People can work from the second place, from a branch or from home, if they sign in through the identity provider of the bank and nobody else can see the screen. Findings on alerts under [[Stopped-Payments]], requests of an authority and other secret items are worked on only at a place of the bank, or by a person whom compliance has named for it beforehand.
3. Papers that were at the main place count as lost until somebody has them again. The bank lists what stood there and asks for a new copy where a rule needs the paper.
4. The first four tasks to be filled are, in this order: an administrator, a person for reports of stolen logins, two operators for findings, and somebody for compliance. If one is missing, **Start of the day** in [[Operating-Day]] says how a deputy is named.
5. A person who was hurt, or cannot be reached, is replaced as if they were absent. Their login is not used by anybody else.

## Loss of the second place

1. The outside record can no longer be written there. The setting for a store failure in OPS-01 applies at once. A bank that stops for it is closed.
2. Before the loss the bank can prepare a third place that takes over the outside record alone. It counts only after two people have compared the last number and the count with the store.
3. Two people set up a new second place within ten business days, with a full copy and an outside record that is proven complete. Until then the bank has one place. An alert stays open, and the management knows.
4. If papers or copies stood there, DLK-01 asks whether a stranger could get them.

## Moving back

1. A move back is planned. Two people propose and approve it under SYS-02, for a time without a window or a close, and never within 24 hours of the opening at the second place.
2. The steps **Cut**, **One generation acts** and **After** of **Upgrade** in [[Bank-Installation]] apply, with the same release at both places. The new place starts from the store of the second one, never from what was left at the main place.
3. Before the bank opens, the outside record and a fresh copy stand at the other place again. If the bank stays where it is, the second place becomes the main one and another second place is chosen under SIT-01.
4. The old store of the main place is kept as evidence under OPS-05 and cannot be started.

## Testing

1. At least once a year, and after a change of a place, of the way copies are made or of the people on the list, the bank moves to the second place and works there for one business day with a payment in each direction, a report of a stolen login and a close. In the lab this is a run of its own.
2. The test measures the time from the declared loss to the opening, the age of the copy, the events that were missing and the people who could not be reached.
3. A second test uses only the paper list, at a time that was not announced to the people on it.
4. The result goes to the management. If the four hours were missed, or something could not be explained, that is an open case with an owner, and the test is repeated within three months.
5. A test never touches real reports or deadlines. They go on at the main place, or the test ends at once.

## Not settled yet

- The 30 minutes, 45 minutes, two hours, four hours, 24 hours, three months and ten business days are proposals. The law asks each bank to set its own.
- Whether the second store follows the first one all the time or starts from a copy is question 133 in [[Owner-Choices]]. The rules above hold for both. A store that follows makes the copy newer and the move faster, and it can also copy a mistake within seconds.
- How long a bank may be out is question 132.
- What a simulated service does when it loses its own place is not covered. No rule of the services names a second place.
- What the bank owes a customer who had a loss because the bank was out was not researched.
