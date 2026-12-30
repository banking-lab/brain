# Signing keys

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Banks and simulated services exchange messages that move money. The receiver has to know who sent a message before it acts. These rules say who creates the key that proves this, how the other side learns of it, and how a message is signed and checked. Sources and limits are in [[Bank-Keys-Evidence]]. Public cases are in [[Bank-Setup-Cases]]. Everything is simulated. No real certificate, key or network is used, and no technique is selected.

**What this set leaves to others.** These points are drafts in [[Bank-Keys]] and not part of an approval of this set: the change of a key before its end, a stolen key and the messages that it signed, what shows that a new link works, and keys after a restore. If such a point occurs and its draft is not approved, nothing is sent with the key concerned, a message that it signed is isolated, and the case goes to REVIEW. Every time limit goes on running.

**Words used here.**

- A *signing key* belongs to one bank or one simulated service, its *owner*. It has a *secret part*, with which the owner signs, and a *public part*, with which others check the signature. It has nothing to do with the *order key* that a customer's order carries under MSG-02, and nothing with a login.
- A *link* is the way between two sides that exchange messages directly. For the first transfer these are BE with the ordinary service and FR with the ordinary service. An account at FR gives BE and MA a link with FR.
- The *second path* is a contact that both sides recorded when they joined, with names. It uses neither the link nor the key in question. Contact data that arrives together with a new key or a report never counts. A change of the contact is confirmed over the old one, or in person if the old one is lost.
- The *fingerprint* is a short value computed from the public part. Equal fingerprints show that both sides hold the same public part.
- *Two people* has the meaning of [[Bank-Administrators]]. At a bank they are two administrators, or an administrator and the reserve approver who may take the place of the other. A service names two people of its own for its keys. They work for no bank.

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
2. Over the second path both sides compare the owner, the link, the fingerprint, the start and the end. On each side one person compares and another confirms the entry. The person who proposed the key is neither of the two on the owner's side. If no second administrator is left, a reserve approver takes that part.
3. If one fact differs, or the contact cannot be reached, the key stays announced, and both sides raise an alert. An earlier key goes on until its own end.
4. A start or end is one instant in UTC. Both sides name it also in their local time when they confirm. The start belongs to the period and the end does not.
5. The first two keys of a link are made known in the same way. The written agreement to join names the contacts of the second path.

## Signing and checking

1. **One current key.** A sender signs with one key at a time. Two keys are valid during a change, but only for the receiver. Without a current key nothing leaves. An accepted order then waits, and SCT-03 ends it when its last window has passed.
2. **Time.** The receiver checks owner, link, signature and period with the time at which it recorded the receipt. A time that the message states does not count, because whoever holds the key can write it. If the receiver's clock is not reliable enough to decide, OPS-06 applies and the message is isolated.
3. **Once.** A message that passed keeps this result. An item that waits in a queue is not checked again when its key ends. Only a theft can change this, and [[Bank-Keys]] says how.
4. **Failure.** A message with an unknown, announced, paused or ended key, or with the key of somebody else, is isolated. It has not passed the first step of validation in [[Message-Contracts]]. Its message ID is therefore not taken, and a forged message cannot block the genuine one with the same ID. Nobody answers it over the link.
5. **Repeat.** A stored message that is sent after a change of keys carries the signature of the current key. Its ID, content and creation time stay. A new signature is no other content. If an earlier copy was isolated for its key, the repeat is the first one that counts, with its own receipt time. The isolated copy is then closed as a repeat.
6. **Late, but genuine.** The sender can also confirm an isolated message by the second path. Whichever comes first counts, the confirmation or the repeat. The other changes nothing. If the fault was the receiver's, for example because it had lost the entry of a confirmed key, the message is processed once with its original receipt time, as [[Message-Contracts]] says.
7. **Relayed messages.** Each side checks the signature of the side from which it gets the message. FR therefore checks the ordinary service and not BE. The service names the bank whose key it checked. Who may give a result remains with MSG-04.

The bank that sent an isolated message sees no result. It follows SCT-21 in [[Ordinary-Transfers]] and neither pays again nor gives the money back for that reason alone.

## Choices

The sources ask a bank to protect its keys during their whole life and to keep a list of them. Comparing keys over a second way follows the procedure of one central bank. These points are choices of this lab: a separate key for each link, two people on each side, the check at the receipt and never again, and isolating a message with a wrong key instead of rejecting it. A rejection would be a result, and the payer would get the money back. The lab has not decided who plays the people of a simulated service.
