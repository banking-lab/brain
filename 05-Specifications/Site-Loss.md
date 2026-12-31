# Loss of a site

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note says how a bank goes on when the place where its store runs or its people work burns, floods, loses power or cannot be entered. [[Bank-Installation]] already says how a bank starts from a copy, and [[Failed-Banks]] what the others do when a bank stays silent. Missing were where the copies stand, who may leave the main place, how two places never act at once, how long it may last and who works from where. Sources and limits are in [[Site-Loss-Evidence]]. Public cases are in [[Site-Loss-Cases]]. Every place, bank and person in the lab is simulated.

**No part of the first release.** In the first release a bank has one place that can open, and LAU-06 in [[Bank-Start]] keeps it closed after an older copy. SIT-09 is then no condition for its opening. The rules here count only in a run that declares them together with SYS-08, KEY-04, KEY-07 and KEY-08. In such a run steps 7 to 10 of **One place acts** take the place of what LAU-06 says on an older copy, but only for the copy that a released move starts at the second place. The bank can then book in it, ask questions from it and open it as **Restored copy** says. A lost outside record is replaced under SIT-07, and the next start is compared with the new one. An older copy that starts in any other way stays closed. Everything else in [[Bank-Start]] still counts for an ordinary payment between BE and FR.

**Words.** The *main place* is where the store runs that acts for the bank. The *second place* is where the bank can start its store again. A place is *lost* when it is destroyed, cannot be entered or cannot run the store. Whether it comes back does not matter for the word. *Installation*, *generation*, *outside record* and *reserve approver* have the meaning that [[Bank-Administrators]] gives them, and *closed* that of [[Bank-Installation]]. The *outage list* holds what people record while the store does not run or stands still, see **The outage list**.

| Rule | Condition | Proposed decision |
|---|---|---|
| SIT-01 | A bank chooses or changes where its store, copies, outside record and people stand | No single event may take away all of them. Follow **What stands where**. |
| SIT-02 | The main place is lost, or nobody can say when it will work again | Decide by two people within 30 minutes of the discovery whether the bank moves. Follow **Deciding to move**. |
| SIT-03 | The bank moves, or its store cannot reach the outside record | Make sure that the main place cannot act any more, then start the second one if the bank moves. Follow **One place acts**. |
| SIT-04 | The bank is moving, or has moved | Tell others, take reports and keep every deadline from the first hour. Follow **What goes on meanwhile** and **The outage list**. |
| SIT-05 | The bank has not opened four hours after the loss | The last decision maker decides what follows. Follow **If it takes too long**. |
| SIT-06 | People cannot work where they normally do | They work from the second place or another safe one with the same rights. Follow **Who works from where**. |
| SIT-07 | Only the second place is lost, or the bank has moved and has no other place left | The bank stays open as long as the outside record can be written. Follow **Loss of the second place**. |
| SIT-08 | The main place can be used again, or another one takes its role | Move back like in an upgrade, never by switching both on. Follow **Moving back**. |
| SIT-09 | A bank wants to open for the first time, a year has passed since the last test, or something important has changed | Move to the second place as a test. Follow **Testing**. |

## What stands where

1. *Main place.* The store that acts for the bank.
2. *Second place.* The outside record, a copy of the store that is at most 24 hours old, the software of the release in use and the means to run it. The outside record is locked apart from the copy, because whoever works on the store or a copy may not change it. The independent outage record of OPS-01 stands apart from both.
3. *Signing keys.* A secret part never leaves the place where it was created, as KEY-01 says. The second place therefore creates its own *reserve key* for each link. Its public part is made known beforehand under **Making a key known** in [[Signing-Keys]], but without a start. Until a move it is announced, stays locked and signs nothing. A bank without a reserve key needs a new one after the loss, and that takes longer. When a bank joins the ordinary service, or sets up its second place later, all three sides also confirm under LAU-02 the reserve key and the address of the second place for each link. They confirm that both count from the instant that the bank and the other side of that link name in a move. A side that is silent on that day then holds up only its own link.
4. *Distance.* No text that was read gives a number of kilometres for every bank. For banks that Belgium counts as systemically important its supervisor names 15 kilometres as an aim, and 100 against disasters of a whole region, and lets a bank depart from both with reasons (S778). The banks of the lab are not systemically important. That is a declared assumption. The bank writes down why one event cannot reach both places. It looks at least at flooding, fire and explosions nearby, power, telephone and data lines, the roads that lead there, a closed area around one of the places, and people who work at both. Two places in one zone that can be flooded are not allowed.
5. *On paper.* Both places and each reserve approver hold the plan and the list of people, telephone numbers and second paths of the other banks and services, because the plan is needed when nothing else works. In the same way the contact of this bank that every other bank and service has recorded for the second path works without the main place. The list is a secret paper and is renewed every three months.
6. *People.* The two administrators, or the two reserve approvers, never both work at the same place on the same day without somebody of the other pair elsewhere. The last decision maker has a deputy who works somewhere else. **One place acts** says what a deputy may not do.
7. *Firms.* If a firm runs one of the places, the contract holds the same duties. The bank asks which other customers need the same place at the same time.
8. *Signing in.* The identity provider, or a second one that is prepared under **Identity provider** in [[Bank-Installation]], can be reached without the main place. Otherwise nobody could sign in at the second place.

A run may declare that a bank has one place only. At MA such a run tests a breach of the duty in circular 4/W/2014, Article 90 (S442), and says so. The loss of that place then ends in [[Failed-Banks]], and the run says so.

## The outage list

1. *What it holds.* What people do or hear while the store does not run or stands still: decisions, reports of a stolen login, orders to stop a payment, refunds and answers. Each entry has an ID of its own, with the person and the time.
2. *Where it stands.* In two copies at different places, and neither depends on the main place. It is no part of the outside record. Its entries are no missing events, so LAU-06 does not take a healthy store for an older copy because of them.
3. *Two lists.* If a cut line leaves a list on each side, two people compare the lists that they can reach before the store books or sends again. A list that is found later is compared like any other source.
4. *Into the store once.* Each entry goes into the store under its ID after the start, before the bank delivers anything or opens, or the store goes on. The store refuses a second one. From there it reaches the outside record like any other event, as **While a bank is closed** in [[Bank-Installation]] asks. Under **Restored copy** the list is a source outside the store.
5. *A lost list.* If both copies are lost, what they may have held counts as unexplained.
6. *Secret entries,* such as a suspicion or a tip, stand in a part that only compliance reads.

## Deciding to move

1. The safety of people comes first. Nobody goes back for a machine or a paper.
2. The first person of the bank who learns of it calls an administrator or a reserve approver from the list. The time at which this person learned of it is the *discovery*. The *hour of the loss* is the earliest time at which the loss is proven. It can be earlier, for example at night.
3. Two people decide, each from the group of administrators and reserve approvers, and at least one of them is an administrator. If none can be reached, both reserve approvers decide, as in **Missing administrators** in [[Bank-Administrators]]. They can decide by telephone after a call back to the numbers on the list. The decision, its time and its reason go into the outage list. It counts only when the last decision maker has released it, see **One place acts**.
4. They decide to move if the main place is destroyed or closed by an authority, or if nobody can say within 30 minutes of the discovery, with a reason, that it will work again within two hours of it. If a promised return does not happen, they decide anew at once.
5. The bank is closed from the hour of the loss, also if nobody has decided yet. **While a bank is closed** in [[Bank-Installation]] applies.

A short failure of power or of a line that ends before the decision is no move. The bank goes on with its newest store.

If the main place comes back after the decision, but before the second place has booked or sent anything, two people can call off the move, and the last decision maker releases that too. The newest store is better than a copy. If a key of the main place has already ended for a link, that link needs a new key first.

## One place acts

The worst result is not a closed bank but two that both send. A main place that seems dead can still run behind a cut line.

1. *One release.* A cut line can leave two people on each side who both think that the other place is lost. One pair wants to move, and the other wants a new outside record. Neither step counts before the last decision maker has released it and recorded that the other was not released. A release gives one of three *permissions*: the main place goes on, it gets a new outside record, or the bank moves. Each release is recorded where the management and the deputy can read it, and people at both places if they can be reached, before anybody is told. These records are the only proof of a permission, and only the last decision maker, the deputy or the management writes them. The outage list holds at most a copy. If the records of the releases cannot be read, the main place counts as holding the permission.
   Before the first release in an outage nobody holds a permission. The store has then stopped by itself under step 2, or stops when step 3 shuts its outside record, so a move needs no further proof. After that only one permission stands at any time. Another one is given only after the place that held the last one has stopped. That is proven by the first proof of step 4, or by two people there who are called back and say that its store has stopped. A deputy can release a move if the last decision maker cannot be reached, but only with the first proof. After such a move a deputy can also release the new outside record, because no main place is left. A deputy releases nothing else. A permission that the main place goes on, or gets a new outside record, ends when the outage is over and this is recorded.
   If the last decision maker is known to be unable to act, or cannot be reached for 24 hours, the management names another one and records it. From then on the earlier one releases nothing. The new one first asks both places which permission stands. A place that does not answer counts as holding it, unless the record of the releases shows otherwise. As long as it counts as holding it, only the first proof lets the bank move. Until somebody can release, the bank stays closed.
2. *A store without its outside record.* A bank with two places declares as its setting for a store failure in OPS-01 that all work in the store stops while the outside record cannot be written. It also names the class that stays stopped once this step has ended the general stop. The store books nothing and tells nobody a result. What another rule owes on its day goes on as in **While a bank is closed** in [[Bank-Installation]]. The general stop ends in one of two ways. Either the outside record takes the events of this store again. Then the store goes on without a call, because a released move would have shut the record. If the outage list has entries, they are entered first. Or the last decision maker has released that the main place goes on, and tells it so after a call back to the number on the list. In this call the main place also hears the entries of the outage list and enters them before it goes on. Secret ones go only to somebody from compliance there. It hears later entries at once in the same way. This holds only for a store that runs. If its software starts again before the outside record can be read, the bank stays closed, as step 5 of **Starting again** in [[Bank-Start]] says.
3. *Shut the outside record.* From the release of a move the outside record takes nothing more from the main place.
4. *Prove that the main place has stopped.* One of two proofs is recorded for every link. The first holds for all links and for the bank's own book: somebody has seen that the machines are destroyed or switched off. The record names this person and the time, and a source outside the bank, such as the fire service, is better. The second holds for one link only: the other side has confirmed the change of key in step 5. Silence is no proof. Without the first proof the bank's own book can start as well, because the main place holds no permission any more and its store has stopped under step 2.
5. *Change the key on every link*, whichever proof there is, because the key of the main place never comes to the second one. Two people of the bank and two of the other side take part, and none of them proposed the reserve key. The other side calls back the contact that it has recorded, so a stranger who calls cannot end or start a key. Both name one instant in UTC at which the old key ends, the reserve key starts and the address of the second place counts, and the end of the reserve key at most twelve months later. The overlap of KEY-04 does not apply here. From that instant the other side isolates whatever the main place still sends. What it had already accepted keeps its place.
6. *A link without a changed key* stays shut. The second place sends nothing over it and answers nothing there. The other links and the bank's own book do not wait for it. If something is due there, the last decision maker decides before its last window what the bank does instead, and records it. The bank still owes the money on its day. If the loss came with a break-in, or strangers could reach the machines, KEY-05 applies to the keys as well.
7. *Start.* The second place starts a new generation from its copy. This is a restore, so SYS-08 and **Restored copy** apply in full, and KEY-08 for the keys.
8. *What is usually missing.* An event is in the outside record before anybody was told. So the record and the outage list together hold everything that a customer or a bank was told, and the lost interval can be explained from it, if it has no gap. An event that never reached it was told to nobody, unless the outside record had an outage then.
9. *Links.* A link check under KEY-07 with the new key follows for each service and bank before the first other message.
10. *Open.* The bank opens as step 12 of **Restored copy** says, account by account if needed. Before that it takes in every version of the freeze lists since the copy and compares under LST-05.
11. *If the main place wakes up*, its keys have ended and the outside record refuses it. Where a link has not changed its key yet, step 5 follows at once. If the first proof was wrong, that is an open case with an owner. Whoever sees it switches it off and calls an administrator. Nothing that it recorded after the hour of the loss counts by itself. It is compared like any other source.

## What goes on meanwhile

| What | By when | How |
|---|---|---|
| Tell each bank and service with an open link that the bank is closed | At once after the discovery, before anybody has decided about a move, as **Telling the others** in [[Bank-Start]] asks | By the second path, only the closing and its time. When the bank opens again, it tells them in the same way |
| Tell them until when, and which second path works | Within 45 minutes of the discovery. If the loss was noticed at once, this is before an hour of silence under FBK-02 has passed | By the second path of SYS-09. A new time is announced before the old one ends |
| Take reports of a stolen login, orders to stop a payment, denials and withdrawals | From the first hour, on every day | By a telephone line that does not end at the main place. The report counts from the time of the call and goes into the outage list. A login is blocked at once at the identity provider |
| Tell customers | Within two hours of the discovery, on the website and at the branches, the same words for all | What does not work, how to report a stolen login, that the bank still has the orders already given and will tell each customer what became of theirs, that nobody should give an order again elsewhere without asking, and when the next news comes. No cause that helps an attacker, and nothing about a single customer |
| Refunds, answers and notices that are due | On their own day | **While a bank is closed** in [[Bank-Installation]]. No deadline moves because a place was lost |
| Payments on the way | As their rules say | What settled at a service stays settled. The bank credits it after the start with the value date of the settlement |
| New orders | Not before the opening | Refused, also at a branch, as BRO-05 says. Nobody keeps signed forms for later |
| Report to the supervisor | As DLK-08 says | A loss of a place is an incident in the systems of the bank, also if no data reached a stranger. Papers or machines that strangers could take are also a possible leak under DLK-01 |

## If it takes too long

1. The bank sets for itself how long it may be out, as the law of all three countries asks. The proposed value is four hours from the loss until it opens at the second place, on every day. A bank with fewer people can declare a longer time before a run, but not during it.
2. After four hours the last decision maker decides and records one of these: go on with a new time, open only what is already explained, or ask for help from outside. If the four hours are already over at the discovery, the first decision is due as soon as the two people have decided about the move. The decision is taken again every four hours, and at night at least by 08:00.
3. After 24 hours the management names a new last decision maker if there is none, see **One place acts**. It also decides what customers are told about money that they need at once. A bank that has no copy that works any more says so at once. [[Failed-Banks]] then applies at the others, once an authority or a court has declared the failure.
4. A payment whose last window passed meanwhile is not sent later. SCT-04 and **When an order can no longer be sent** in [[Ordinary-Transfers]] decide, and the bank looks at what it owes for the delay.

## Who works from where

1. A person keeps the rights and limits that they have. A place gives no right and takes none away. **Two people** stays two people, also when few are there.
2. People can work from the second place, from a branch or from home, if they sign in through the identity provider of the bank and nobody else can see the screen. Findings on alerts under [[Stopped-Payments]], requests of an authority and other secret items are worked on only at a place of the bank, or by a person whom compliance has named for it beforehand.
3. Papers that were at the main place count as lost until somebody has them again. The bank lists what stood there and asks for a new copy where a rule needs the paper.
4. The first tasks to be filled are, in this order: a person for reports of stolen logins, two administrators with the reserve approvers who confirm their rights, two operators for findings, and somebody for compliance. Without two administrators the bank cannot open, and **Missing administrators** in [[Bank-Administrators]] applies. If one is missing, **Start of the day** in [[Operating-Day]] says how a deputy is named.
5. A person who was hurt, or cannot be reached, is replaced as if they were absent. Their login is not used by anybody else.

## Loss of the second place

1. The outside record can no longer be written there. Step 2 of **One place acts** applies at once, and after a release that the main place goes on only the class that the setting names stays stopped. A bank that stops everything is closed.
2. The bank sets up the outside record at another safe place within four hours. It takes over all events, the ID of the installation and the number of the last start. It counts only after two people have compared these with the store, and after the release in step 1 of **One place acts**. A place that was prepared beforehand makes this a matter of minutes. After four hours **If it takes too long** applies.
3. Two people set up a new second place within ten business days, with a full copy, an outside record that is proven complete and new reserve keys that are made known under KEY-02. Until then only the outside record stands elsewhere. An alert stays open, and the management knows.
4. If papers or copies stood there, DLK-01 asks whether a stranger could get them. The reserve keys of the lost place are withdrawn on every link at once, by the second path, and never start.
5. After a move the main place is gone, and the store and the outside record stand together. Points 2 and 3 therefore apply from the opening at the second place, unless the main place can be used again before that.

## Moving back

1. A move back is planned. Two people propose and approve it under SYS-02, for a time without a window or a close, and never within 24 hours of the opening at the second place.
2. The steps **Cut**, **One generation acts** and **After** of **Upgrade** in [[Bank-Installation]] apply, with the same release at both places. The new place starts from the store of the second one, never from what was left at the main place. Its old keys have ended for good. The place to which the bank moves creates new keys beforehand. These keys and its address are confirmed as point 3 of **What stands where** says, and the change of both goes as in step 5 of **One place acts**.
3. Before the bank opens, the outside record, a fresh copy and reserve keys stand at the other place again. If the bank stays where it is, the second place becomes the main one and another second place is chosen under SIT-01.
4. The old store of the main place is kept as evidence under OPS-05 and cannot be started.

## Testing

1. Before the first opening, at least once a year, and after a change of a place, of the way copies are made or of the people on the list, the bank tests the move. Like the rehearsal of KEY-07 the test has its own installation, accounts, money, keys and invented customers. It starts at the main place, moves and works at the second one for one business day, with a payment in each direction, a report of a stolen login and a close. The real bank does not move, so there are never two places that act for it. Inside this test and inside a rehearsal, no bank needs a passed test of SIT-09 to open.
2. The test measures the time from the declared loss to the opening, the age of the copy, the events that were missing and the people who could not be reached.
3. A second test, also once a year, uses only the paper list, at a time that was not announced to the people on it.
4. The result goes to the management. If the four hours were missed, or something could not be explained, that is an open case with an owner, and the test is repeated within three months.
5. A test never touches real reports or deadlines. If one of them suffers, the test ends at once.

## Not settled yet

- The 30 minutes, 45 minutes, two hours, four hours, 24 hours, three months and ten business days are proposals. The law asks each bank to set its own. For the most important functions of a systemically important bank the Belgian supervisor names two hours as an aim (S778).
- Whether the second store follows the first one all the time or starts from a copy is question 138 in [[Owner-Choices]]. The rules above hold for both. A store that follows makes the copy newer and the move faster, and it can also copy a mistake within seconds.
- How long a bank may be out is question 137.
- If the ordinary service loses its store, it stays closed, as SVC-03 in [[Service-Setup]] drafts. [[Service-Recovery]] drafts how a service of a later run goes on from another place or from the records of the banks, and what the instant service does.
- If neither the last decision maker nor a proof for the deputy is there, the bank stays closed for up to 24 hours. A third person with the same power would shorten that and make two releases possible again.
- What the bank owes a customer who had a loss because the bank was out was not researched.
