# Signing keys

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Banks and simulated services exchange messages that move money. The receiver has to know who sent a message before it acts. These rules say who creates the key that proves this, how the other side learns of it, and how a message is signed and checked. Sources and limits are in [[Bank-Keys-Evidence]]. Public cases are in [[Bank-Setup-Cases]]. Everything is simulated. No real certificate, key or network is used, and no technique is selected.

**What this set leaves to others.** These points are drafts in [[Bank-Keys]] and not part of an approval of this set: how long a key lasts and its change before the end, a stolen key and the messages that it signed, what shows that a new link works (KEY-07), keys after a restore, and instant and international orders without a current key. If such a point occurs and its draft is not approved, nothing is sent with the key concerned, a message that it signed is isolated, and the case goes to REVIEW. Every time limit goes on running. A link is new when its first key is made. As long as KEY-07 or a part of it for this payment is not approved, this set alone therefore lets no payment leave.

**Words used here.**

- A *signing key* belongs to one bank or one simulated service, its *owner*. It has a *secret part*, with which the owner signs, and a *public part*, with which others check the signature. It has nothing to do with the *order key* that a customer's order carries under MSG-02, and nothing with a login.
- A *link* is the way between two sides that exchange messages directly. For the first transfer these are BE with the ordinary service and FR with the ordinary service. An account at FR gives BE and MA a link with FR.
- The *second path* is a contact that both sides recorded when they joined, with names. It uses neither the link nor the key in question. Contact data that arrives together with a new key or a report never counts. A change of the contact is confirmed over the old one, or in person if the old one is lost.
- The *fingerprint* is a short value computed from the public part. Equal fingerprints show that both sides hold the same public part.
- *Two people* has the meaning of [[Bank-Administrators]]. At a bank they are two administrators, or an administrator and the reserve approver who may take the place of the other. A service names two people of its own for its keys. They work for no bank. Each has a substitute. Whoever runs the lab names them, and a new one if somebody is missing, and records why.
- The *current key* of a sender is the newest key that both sides have confirmed, whose period runs and with which the link has passed the check that [[Bank-Keys]] asks for. Until then the earlier key stays the current one, as long as its period runs.

| Rule | Condition | Proposed decision |
|---|---|---|
| KEY-01 | A bank or a service needs a signing key | The owner creates it itself, for one link and one purpose. The secret part never leaves the owner. Follow **Creating a key**. |
| KEY-02 | The other side receives a new public part | It counts only after two people on each side have confirmed the same facts by the second path. Follow **Making a key known**. |
| KEY-03 | A message is about to leave or arrives | Sign with the one current key. Check the signature once, at the recorded receipt time, before anything else. Follow **Signing and checking**. |

## Creating a key

1. One person proposes the new key, and another approves it, as SYS-02 asks for a change by administrators. The owner's own installation then creates it. Neither the vendor, a service nor another bank creates a key for somebody else.
2. Each link has its own keys, one for each side. A rehearsal has other keys than real use. A theft on one link then says nothing about the others.
3. The secret part stays where it was created. No person can read it. It is in no message, record, case, order to the vendor or readable backup. If it is lost, nobody restores it. The owner creates a new key.
4. No person signs a message by hand. The service of the owner signs only what the rules of the product let out, and only for the newest generation of the installation. An administrator therefore cannot send a payment with a key, and an operator cannot create one.
5. The owner keeps a list of all its keys and of those of the other sides. For each it shows owner, link, fingerprint, who proposed, approved and confirmed it, its start and end, and a report if there was one. The outside record holds this list, but never a secret part.

## Making a key known

1. The owner sends the public part. Until it is confirmed it is *announced*. Nothing signed with it counts.
2. Over the second path both sides compare the owner, the link, the fingerprint, the start and the end. On each side one person compares and another confirms the entry. On the owner's side these can be the two people who proposed and approved the key, but never one of them alone. If no second administrator can act, a reserve approver takes that part.
3. When both people of a side have confirmed, that side tells the other over the second path. The owner signs with the key only after it has heard this from the other side. If one fact differs, or the contact cannot be reached, the key stays announced, and both sides raise an alert. An earlier key goes on until its own end.
4. A start or end is one instant in UTC. Both sides name it also in their local time when they confirm. The start belongs to the period and the end does not.
5. The first two keys of a link are made known in the same way. The written agreement to join names the contacts of the second path.

## Signing and checking

1. **One current key.** A sender signs with one key at a time. Two keys are valid during a change, but only for the receiver. Without a current key nothing leaves the bank on this link, with one exception. The link check and its answer are signed with the newest confirmed key whose period runs, also if it is not the current one yet. They move no money. As long as there is no current key, the link counts as not operational in CFG-02 for a payment to be sent. The step of SCT-03 therefore does not begin, and the payer is not debited. An accepted ordinary order waits as with a closed route and ends when its last window has passed. A new order gets ROUTE_UNAVAILABLE. Messages of the other side still count, and the service rejects nothing for this reason.
2. **Time.** The receiver checks owner, link, signature and period with the time at which it recorded the receipt. A time that the message states does not count, because whoever holds the key can write it. If the receiver's clock is not reliable enough to decide, OPS-06 applies and the message is isolated.
3. **Once.** A message that passed keeps this result. An item that waits in a queue is not checked again when its key ends. Only a theft can change this, and [[Bank-Keys]] says how.
4. **Failure.** A message with an unknown, announced, paused or ended key, or with the key of somebody else, is isolated. It has not passed the first step of validation in [[Message-Contracts]]. Its message ID is therefore not taken, and a forged message cannot block the genuine one with the same ID. Nobody answers it over the link.
5. **An isolated instruction.** The bank never sends an instruction for a payment, a Return or a positive answer to a recall again, see **After a crash** in [[Ordinary-Transfers]]. It learns from its question under SCT-21 that the service has isolated the item. The service asks the bank over the second path whether the message is genuine, and two operators of the bank who are assigned to the case confirm the message ID, the amount, the payee's account and that the content is what the bank stored. Administrators do not take part, because they may not see an order. Two operators of the service first look whether the service already has the same item. If it has, the finding is *A repeat of an item that the service already has*. If not, it is *Valid* or, for a forged message, *Not a new item*. All three stand under **Messages that a service has isolated** in [[Clearing-Settlement]]. Its rules say which place the item gets and that it is rejected if its last window has passed.
6. **Another isolated message.** The sender can send any other stored message again with the signature of its current key. Its ID, content and creation time stay, and a new signature is no other content. It can also confirm the isolated copy by the second path, with two operators on each side who are assigned to the case. Whichever comes first counts once. The other is closed as a repeat. If the fault was the receiver's, for example because it had lost the entry of a confirmed key, the message is processed once with its original receipt time, as [[Message-Contracts]] says.
7. **Relayed messages.** Each side checks the signature of the side from which it gets the message. FR therefore checks the ordinary service and not BE. The service names the bank whose key it checked. Who may give a result remains with MSG-04.

The bank that sent an isolated instruction sees no result. It follows SCT-21 in [[Ordinary-Transfers]] and neither pays again nor gives the money back for that reason alone.

## Choices

The sources ask a bank to protect its keys during their whole life, and to keep a register of certificates and of the devices that store them, at least for what supports critical or important functions (S614 Article 7(4)). The list of all keys goes further and is a choice. Comparing keys over a second way follows the procedure of one central bank. These points are choices of this lab: a separate key for each link, two people on each side, no copy from which the secret part could be restored, the check at the receipt and never again, no second sending of an instruction, and isolating a message with a wrong key instead of rejecting it. A rejection would be a result, and the payer would get the money back. The lab has not decided who plays the people of a simulated service.
