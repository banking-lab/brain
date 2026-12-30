# Bank keys

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Banks and simulated services exchange messages that move money. The receiver has to know who sent a message before it acts. These rules say who creates the key that proves this, who may use it, when it changes, what happens after a theft and what shows that a new link works. They start with what an ordinary transfer from BE to FR needs. Joining a service stays with SYS-09 in [[Bank-Installation]]. Sources and limits are in [[Bank-Keys-Evidence]]. Public cases are in [[Bank-Keys-Cases]]. For the first release LAU-03 and LAU-04 in [[Bank-Start]] say how a link is rehearsed and checked. No key is renewed there.

Everything here is simulated. No real certificate, key or network is used, and no technique is selected. All rules are lab proposals at BE, FR and MA. None is approved.

**Words used here.**

- *Signing key*, *owner*, *secret part*, *public part*, *link*, *second path*, *fingerprint* and *two people* mean what [[Signing-Keys]] says.
- A *link check* is a signed question without money and its signed answer, recorded as an envelope under MSG-01. It is no payment message, belongs to no product and names no order.

KEY-01 to KEY-03 stand in [[Signing-Keys]], with the parts **Creating a key**, **Making a key known** and **Signing and checking**.

| Rule | Condition | Proposed decision |
|---|---|---|
| KEY-04 | A key comes near its end | Bring the next key into use before that. No key is extended. Follow **Renewing a key**. |
| KEY-05 | Somebody reports or suspects that a key is in other hands | Pause it at once on the word of one person. End it when its owner confirms. Follow **A stolen key**. |
| KEY-06 | A stolen key signed messages, or may have | Isolate what has moved no money, leave what is booked and compare. Follow **Messages under a stolen key**. |
| KEY-07 | A link is new, or something on it has changed | No customer uses it until a rehearsal and a link check have passed. Follow **Showing that a link works**. |
| KEY-08 | A bank or service starts from an older copy | No key in the copy counts until the other side confirms its state. Follow **Keys after a restore**. |

## Renewing a key

1. A key can be used for at most twelve months. The bank gets an alert 30 days before the end and again seven days before it.
2. The new key is made known under KEY-02. From its start the receiver accepts both keys. This *overlap* lasts seven days or until a later end that both sides agree. It gives the other side time to notice a fault. It does not rescue a message that arrives after the end.
3. The sender does a link check with the new key. Only after a correct answer does it sign other messages with it. An entry in its own list does not prove that the other side is ready.
4. If the link check fails, the sender goes on with the old key until its end. It repeats the check after the fault is found.
5. At the end the receiver accepts the old key no more. The sender destroys the secret part. Both keep the public part and the list, so that old messages can still be checked for as long as they are kept under OPS-05.
6. If no new key is ready at the end, the bank *cannot sign*. This stops only its own sending. For receiving, the link stays on in CFG-02, so messages of the other side with its own valid key still count, and the service rejects nothing that is on its way to this bank. It is no lost route under CFG-04 either. The bank refuses new orders for this link before a hold. An order that it has already accepted waits. If an ordinary one cannot leave before its last window, **When an order can no longer be sent** in [[Ordinary-Transfers]] applies. An international one follows its agreed time under UNF-02 or UNF-03, and an instant one the clock of [[Instant-Transfers]]. No period stops.

A bank never switches a link off to change a key. The service would reject each item that arrives in that time.

## A stolen key

1. **Who can report.** Anybody can, also the other side if it sees a message that cannot be genuine. No proof is asked first.
2. **Pause.** The side that takes the report pauses the key at once. One person is enough. New messages signed with it are isolated and not rejected. So are those that have moved no money yet, such as an item that waits in the queue of a service. The person records who reported, when and how, and calls the owner by the second path within 30 minutes. A call back to a number that the reporter gave does not count.
3. **A window at the same time.** A report that the service recorded up to the time of a window pauses the key for that pass. One that it recorded while the pass runs takes effect after it. What settled in the pass is settled. A pass that starts after the report leaves out each item that is still isolated because of it, also if the service runs the pass late for a window that it missed.
4. **The owner denies it.** Two people end the pause. If only one can act, a key stays paused and the case goes to the last decision maker of that side. The isolated messages are processed once with their original receipt time, and a waiting item gets its place back. If a last window has passed, the rules of the product decide.
5. **The owner confirms it.** The key ended at the time of the report that began this pause. The owner names the time from which it may have been in other hands. If it does not know, that is the time of the key's first use. A key that has ended this way never comes back, also if the report turns out to be wrong later.
6. **The owner cannot be reached.** The pause stays. The case goes to the last decision maker of the side that paused. Nobody lifts it without the owner.
7. **Everybody who accepts the key.** The owner tells them itself by the second path, at once and one by one, and records each confirmation. A service whose key is stolen tells both banks.
8. **No new key by a report.** Whoever reports a theft may offer a new key in the same call. It is only announced. KEY-02 and the link check of KEY-07 come first, so a thief cannot replace a key by reporting it.
9. **Inside the bank.** If the suspicion is against an administrator, the suspension under SYS-02 comes first. Every key whose creation or confirmation that person took part in is reported under this part.

The owner itself stops signing with the key when it learns of the suspicion. If it denies the theft, it signs again as soon as the pause has ended. If it does not, it cannot sign until the next key works, as step 6 of **Renewing a key** says.

## Messages under a stolen key

These steps begin when the owner has confirmed the theft. Until then the pause isolates everything that was signed with the key and has moved no money.

1. **Which messages.** All that were received with the key from the time that the owner named. A message that was received earlier counts, because nobody else had the key then. If the pause isolated it, it gets its place back.
2. **No money moved yet.** Each is isolated until the owner has compared it with what it really sent. The owner hands over a list of the message IDs and contents by the second path. Two operators of the owner confirm it. For a message that is no instruction, a repeat with the same ID and content under a new key that KEY-02 has confirmed is an equal proof. A forged message that passed the check has taken its message ID. Once it is found forged, it gives the ID up. The genuine message with the same ID counts from its own receipt and is no conflict. At a service two of its own operators then record the finding, as **Messages that a service has isolated** in [[Clearing-Settlement]] says.
3. **Order.** Messages whose last window comes first are compared first. A confirmed item keeps its place in the queue. If its last window has passed, the service rejects it and SCT-04 applies. If a Return misses its window, the rule for a late Return in [[Clearing-Settlement]] applies, and the money is still owed to the payer's bank.
4. **Already booked or settled.** It stays. Both sides list these payments and open a discrepancy under REC-07 for each that the owner did not send. A customer who was debited follows EXC-07 or EXC-11. No side reverses an entry alone.
5. **Passed on.** Whoever has already passed such a payment on tells the next bank at once. That bank decides under its own rules whether money that is not credited yet can wait.
6. **Cancellations.** An item that a forged request cancelled stays cancelled, and the payer gets the money back as after any cancellation. The bank tells the payer that the order was not carried out. A genuine request that was isolated is carried out once it is confirmed. If the item has settled in the meantime, the answer says so.
7. **A key of a service, or of FR as the bank between.** The banks isolate results, bookings and items that they received with it from the named time and have not acted on. For each one on which they did act, they compare with the owner's own record by the second path. The position that a stolen key signed proves nothing.
   - *A false rejection.* The payer has the money back under SCT-04, and the item may still wait at the service. The bank asks the service at once to cancel it, as **Cancelling** in [[Clearing-Settlement]] allows. If it is cancelled, nothing more is owed. If it settles, the settlement stands. The bank then debits its exposure and credits its settlement asset, as if it had given the money back under SCT-18. Once the credit of the payee is proven, **Success after the money was given back** in [[Unfinished-Payments]] applies, also after a false rejection. The payer is debited only with a new agreement.
   - *A false result of FR for an international payment.* A proven booking at FR stands. After a false booking the payer's bank has turned the hold into a debit. It reverses its own entry against its deposit at FR, puts the hold back in the same step, and UNF-03 applies with the old agreed time. After a false rejection the hold is gone and is not taken again. If FR books the payment later, step 5 of **No proof of the booking** in [[Unfinished-Payments]] applies.
   - *A false settlement at the payer's bank.* The bank has cleared its payable although the item still waits or has ended. It opens the payable again against its settlement asset. The questions under SCT-21 start again, and the true result then applies.
   - *A false settlement at the payee's bank.* The bank has credited a payee without money. It records the difference to its real position under REC-07. The rules for a wrong credit apply to the payee, and nothing is taken automatically.
8. **The loss.** Who bears it between the banks is question 83 in [[Owner-Choices]]. Until then the amount is an open case under EXC-13.

[[Clearing-Settlement]] is approved and says that an accepted item goes on when a flag changes later. A stolen key is no flag, and that note does not mention one. The pause, its effect at a window and step 2 therefore add to what is approved. That a forged message gives up its ID also adds to [[Message-Contracts]], where other content under a known ID is a conflict. All this needs a review together with both notes before it counts.

## Showing that a link works

**Rehearsal.** It runs in a separate run with its own identities, accounts, money and keys. **The rehearsal** in [[Service-Setup]] says how banks open in it. Nothing of it enters the books or message histories of the real use. For each product and each direction both sides record these results from their own side:

| Step for ordinary transfers from BE to FR | What both must show |
|---|---|
| A payment settles | One debit at BE, one settlement at the service, one credit at FR |
| The service rejects a payment | The payer has the money back once, and FR has nothing |
| FR sends a Return | The link to the original, and one credit at BE |
| BE sends the same message twice | One effect, and the same recorded state as the answer |
| The result is held back | The question under SCT-21, its answer, and no second payment |
| A message carries a key that nobody announced, and another the key of FR in the name of BE | Both isolated, without an effect |
| A key changes while a payment waits in the queue | The payment settles once. A repeat after the change has no second effect |

A rehearsal of one product, direction or message version says nothing about another. A result that only one side can show is inconclusive, and the link stays closed for that product.

**Link check.** On the real link each side sends one link check with its newest confirmed key and gets the right answer. Each also sends one that is signed with a key made for this purpose and never announced. The other side must isolate it and tell this by the second path. If no answer comes within ten minutes, the check has failed. A link check moves no money and creates no order, so a bank that is still closed can do it.

**Opening the link.** Two people on each side confirm by the second path what passed, for which product, direction and version, and the time of the start. SYS-09 needs this before a bank counts another one as reachable, and the link is operational in CFG-02 only from then on.

**Doing it again.**

| Change | What is needed |
|---|---|
| New key or new address | Link check, before the first other message. The old key or address goes on until then. If it no longer works, the bank cannot sign or send and refuses new orders before a hold |
| Upgrade or restore of either side | Link check in both directions |
| New product, direction or message version | Rehearsal of that part and a link check |
| Key ended after a theft | New key under KEY-02 and a link check. The messages of the time in question are compared, but other messages can go on before all of them are explained |

A real payment of one cent is no test. It is final, needs a real payer and leaves a second payment behind when it is sent back.

## Keys after a restore

SYS-08 decides when a restored bank opens. For keys this comes in addition:

1. A copy can show a stolen key as valid and lack the newest one. The restored side signs nothing, and acts on no message, until its list of keys agrees with the outside record or, if that is lost, with the answers under step 2.
2. It asks each other side by the second path which keys of both are valid, and since when. If the answers differ, the earlier end counts. An end that any side has recorded is never undone. A pause that any side has recorded counts until it was ended under step 4 of **A stolen key**.
3. If the current secret part is not there, the owner creates a new key. The old one ends when the new one passes its link check, or at once if nobody can say where the secret part is.
4. A message that arrives before step 2 is complete is kept with its receipt time and isolated. The check then uses the period of the key at that receipt time.
5. A simulated service that is restored follows the same steps with each bank. What a restored service must do about its items is not covered here.

## What stays open

- **The loss after a theft** between banks, or between a bank and a service. Question 83 in [[Owner-Choices]].
- **The approved clearing rules** do not mention a stolen key, see **Messages under a stolen key**.
- **Values.** Twelve months, seven days of overlap, alerts at 30 and seven days, 30 minutes for the call and ten minutes for the answer are proposals. No law that was read sets them.
- **Real certificates**, their issuers and the technique of the signature stay outside. A bank that runs the software for real needs rules on them that are not here.
- **The people of a simulated service.** The lab has not decided who plays them.
