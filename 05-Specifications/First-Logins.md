# First logins

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

The made-up customers of the first release get a login under CUS-03 to CUS-05 in [[First-Customers]]. This note adds other people, other ways of handing over and parts that go wrong. FLG-04 and FLG-05 have a short form for them in **Handing over** and **Activation** there.

This note says how a person gets a login for the first time and links a first device. The person can be a new holder, a joint holder, an agent or a signer of a company. [[Lost-Logins]] starts later, when a login has worked and is lost or misused. Sources and limits are in [[First-Login-Evidence]]. Public cases are in [[First-Login-Cases]].

**Words.** *Login*, *owner* and *safe way* mean what [[Lost-Logins]] says. A *part* is anything that helps to start a login: an identifier, a code, a device or an application. *Activation* is the one step that makes a login work. Before it a login can do nothing.

**Which rule comes first.** A login gives no right to an account. The account, the power and the signing rule come from [[Account-Opening]], [[Account-Mandates]] and [[Business-Account-Opening]], and a restriction from [[Account-Lifecycle]]. If a login has worked once and somebody then loses or misuses it, [[Lost-Logins]] applies, with the additions in **Somebody else activated it**.

| Rule | Condition | Proposed decision |
|---|---|---|
| FLG-01 | A person who has no login at this bank wants one | Give it only on request, to a person whom the bank has checked and who has a role in force. Follow **Who and when**. |
| FLG-02 | The bank hands over the parts | Use one of the three ways in **Handing over**. Never use a way that one other person can open alone. |
| FLG-03 | The person activates the login | Check again, then record the activation in one step. Follow **Activation**. |
| FLG-04 | A part does not arrive, expires or reaches somebody else before the activation | End every part at once and start again free of charge. Follow **Parts that go wrong**. |
| FLG-05 | A person has a role and no login that works | The account works without it. No period runs because of a text that waits in a mailbox that was never opened. Follow **Without a login**. |
| FLG-06 | The owner of a login gets another role at the same bank, or loses one | Add or remove that role only. Follow **Several roles**. |
| FLG-07 | Somebody other than the owner activated the login, or the account was opened with a false identity | Follow **Somebody else activated it**. |

## Who and when

1. *On request.* The person asks for a login in the agreement or later. The bank sends none that nobody asked for. A person can live without one.
2. *Checked first.* A holder is checked under OPN-02 or the rules for businesses, an agent under MND-01, and a signer of a company under [[Business-Account-Opening]]. The account must be open, and the power must be recorded and must have started.
3. *Only for that person.* Each person has a login of their own. Joint holders do not share one, and a holder does not receive the parts of an agent.
4. *Doubt.* While a doubt about the holder under OPN-11 is open, the bank hands over nothing and activates nothing. This concerns only the person in doubt, also on a joint account. The block of the account in OPN-11 still stops debits by the others. An attachment, a freeze or a stop of debits is no such doubt. The login can start and shows what the holder may see, and orders follow the restriction.
5. *MA, opened at a distance.* No login before the visit that **First state** in [[Account-Opening]] asks for, because the model agreement allows no payment instrument until then. The visit can hand it over. The holder cannot order at the branch before that either. If compliance lets another way take the place of the visit, **What stays open** says what is missing for a login.
6. *First contact data.* At the opening the bank sends a code to the telephone number and the e-mail address that the person gives, and the person repeats each code in the same session. An agent or signer does the same when the bank checks them. First data that were not confirmed in this way are no safe way until the person confirms them. The person can do so later at a branch or as LGN-07 says for a change. A postal address needs no code. A postal address that is changed later waits seven days before way 3 uses it. The seven days in **A new login** of [[Lost-Logins]] do not concern data confirmed at the opening or when the bank checks the person. A first number or e-mail address that comes later counts as a change, so the seven days apply and the notice goes by letter.
7. *Limit.* At the opening the bank asks the holder for a limit for instant payments, or for the clear statement that none is wanted. Without an answer there is no limit on record, and an instant order goes to REVIEW as **Direct instant entry** in [[Payment-Rules]] says for a missing setting. The holder can give the answer at any time as LGN-07 says for a change, with strong authentication and a notice.

## Handing over

| Way | For whom | What happens |
|---|---|---|
| 1. In person | Everybody who comes to a branch or is visited under **A person who cannot come** in [[Branch-Orders]] | The bank checks the person as points 1, 2 and 4 of **Who is at the counter** in [[Branch-Orders]] say. The person links their own device or a small device from the bank and chooses the secret alone. No employee sees, types or keeps it. The login works at once |
| 2. Electronic identity | At BE and FR a person with an electronic identity that the bank accepts for OPN-02 and that itself uses two independent elements | The person proves the identity, and the bank compares it with its record of the checked person. In the same session the person links a device and chooses a secret |
| 3. Letter and telephone | At BE and FR a person who can use neither of the others | One code goes by registered letter to the address in the bank's record, to be handed to that person only. The other goes to the confirmed telephone number after the person has the letter in hand and calls or signs in. Both are needed |

- *Two ways that are really one.* Two letters to one address are one way. So are an SMS and an e-mail that open on the same unlocked telephone. The bank looks at who could open both, not at the names of the ways.
- *Not enough.* A telephone call alone, a letter alone, a parcel for several people, a secret that a company shares and a search in a directory by name are never enough.
- *Companies and joint accounts.* The parts go to the person and never through the company, another signer or another holder. In way 3 one telephone number cannot serve two people of the same account.
- *Without a smartphone.* The bank offers a small device that shows codes. It is free in the lab. A person who cannot read the codes gets one that they can use alone, see **When a helper knows the code** in [[Accessible-Service]].
- *At MA* way 1 is the only one. That is a lab choice, because no Moroccan rule on handing over a login was found. A person who never learned to read or write gets no login that can order, see **What stays open**. A person who cannot see does get one.

## Activation

1. *Look again.* In the same step the bank tests that the person still has the role, that the account is not closed, that the parts are still valid, that no doubt under OPN-11 about this person is open and that the person has not died or lost control as far as the bank knows.
2. *One step.* The record of the activation holds the person, the way, the parts used, the device and the time. Only after it is stored does the login work or the screen say so.
3. *Repeat.* If the answer is lost and the same device asks again, it gets the recorded result. If the bank cannot tell whether the activation was stored, the login does not work until it can.
4. *A second device with the same code.* The code is used, so nothing more is linked. Somebody else may know it, and the bank cannot tell which device is the right one. It blocks the login under LGN-02 and asks the owner. The first device is not trusted because it was first. This applies only while the owner has not confirmed the activation by a safe way or in person. After the confirmation an attempt with an old code is refused and recorded, and the owner is told, but the login goes on. A block that was made before ends as LGN-02 says.
5. *Notice.* The bank tells the owner at once to the confirmed contact data. A letter also goes to the address in the record, after every way. This matters most after way 1, where somebody with a similar face or a dishonest employee could act. The notice says when and how the login was activated and how to report that it was somebody else.
6. *Restored copy.* Every code that was handed out before the restored system started is void, because the copy may show a used code as unused. A login counts only as step 9 of **Restored copy** in [[Bank-Installation]] says. An activation in the lost interval that cannot be proven is done again.

## Parts that go wrong

1. *Lifetime.* A code works for 14 days, a proposed value. After five wrong attempts it is void. Neither costs the person anything or counts as a sign of misuse.
2. *New ends old.* As soon as the bank issues a new part, all earlier ones for this login are void, also a letter that arrives later.
3. *It did not arrive.* The person can say so at any hour, by the ways that LGN-01 offers. The bank voids every part at once. It does not wait for proof and does not ask whose fault it was. It tells the owner by a confirmed way, in case somebody else called.
4. *Start again.* The bank offers way 1 or 2 first. It uses way 3 again only after it has confirmed the address or number that failed.
5. *Nobody activates.* At the end of the lifetime the bank asks once by letter whether the person still wants a login. The letter holds no part.
6. *The role ends.* Every part ends in the same step as the power, the role, the account or the holder's life as far as the bank knows it. An activation afterwards is refused. A code never opens an account again. If the person has another role at this bank, the parts stay valid for that role only.
7. *Risk.* Until the owner has activated the login, the bank bears every loss from its parts. The law puts the risk of sending on the bank at BE and FR. That this lasts until the activation, also if a part had arrived and was not guarded well, is a local choice.

## Without a login

1. The account is open and money arrives. The holder can order at a branch as [[Branch-Orders]] says, or through an agent, unless **First state** forbids it.
2. Until the first activation the bank sends every text that a rule requires in full by letter or in another agreed form that the person can open. A text in a mailbox that was never opened does not count as provided, and no period of the person starts with it.
3. No activation is no lack of use. It is no reason to close or restrict an account, to call it dormant or to refuse a service at the branch.
4. A signer who has no login yet does not stop the others, if they meet the signing rule without this person.

## Several roles

1. One person has one login at a bank, with separate rights for each role. A person can be a holder, an agent for a parent and a signer of a company with it. The rights never mix. What the person sees or does in one role is recorded for that role.
2. A new role appears only when it is recorded under its own rule and the owner of the login has accepted it there. No new activation is needed, because the person is the same.
3. If a role ends, only that role goes. The person keeps the login for the others. A company can end the role of a signer and cannot block the person's own accounts.
4. If the login is lost or misused, it is blocked for every role. The bank tells a company or a holder for whom the person acts only that this person cannot sign at present. If such a company or holder asked for the block, the agreement and the mandate that point 6 of **A new login** in [[Lost-Logins]] asks for concern only the role for them. For their own accounts and other roles the owner alone gets the new login, so nobody can lock a person out of the person's own money.
5. Two people can use one telephone if each has a profile and a secret of their own.
6. BE, FR and MA know nothing of each other's logins. A block or activation at one bank changes nothing at another, and no bank tells the others.

## Somebody else activated it

1. *No proof by the activation.* The record shows that somebody had the parts. It does not show that the owner had them. If the owner denies the activation, the record is not enough by itself, neither for the activation nor for an order.
2. *From when.* The risky time in [[Lost-Logins]] starts when the first part left the bank, or at the activation if nothing was sent, because the owner never had the login safely.
3. *What ends.* The login is blocked at once and never opened again. Every device, contact data, power and statement that came through it is undone as LGN-03, LGN-07 and LGN-08 say. Texts that lay in its mailbox count as not provided, however old they are.
4. *Money.* Orders follow EXC-07 to EXC-12. The bank bears the risk of sending, so the owner bears nothing unless the bank proves own fraud. For parts that had arrived this goes further than the law asks and is a local choice.
5. *New login.* It is handed over in way 1, or in way 2 if nothing suggests that the electronic identity was misused.
6. *False identity.* Somebody may write that the account was opened in their name. This is a doubt under OPN-11 and no proof, because the writer could be the liar. Until it is settled OPN-11 applies as usual, and the writer only learns that the letter arrived. The holder gets its message in the words that **What people are told** in [[Stopped-Payments]] allows, and SUS-03 decides about a report. If the doubt is disproved, the account and the login work again. If the false identity is established, there is no owner whom the login could go back to. The bank then blocks it for good, and nothing goes to the contact data from the opening any more except the letter that ends the account, in the permitted words. If the last day of OPN-11 passes and neither is shown, the login ends with the account. The victim gets no access to the account and its data by proving the name. The bank tells the victim that no claim is made against them and answers their questions as far as the secrecy in [[Stopped-Payments]] allows. The money follows point 5 of **Doubt about the holder** in [[Account-Opening]].
7. *Contact.* An activation that is denied never counts as a contact by the holder in [[Dormant-Accounts]].

## Questions for the owner

[[Owner-Choices]] holds them with a suggestion each, numbers 84 to 87. They concern the letter as a third way, a waiting time after an activation, a login to look only at MA before the visit and a device for people without a smartphone.

## What stays open

- **Ways 2 and 3 and the law.** S078 Article 24(2)(b) asks for strong authentication if a person is linked to a login at a distance. That an electronic identity of another provider meets this is a reading for way 2. Whether a code from a registered letter and one on a confirmed number meet this for somebody who has no login yet was not settled by any source read. Until counsel has answered, a test of way 2 or 3 is inconclusive on the law and can only show what the lab does.
- **A person at MA who cannot read or write.** [[Branch-Orders]] asks for a notary for an order at the counter. No source read says whether the same holds for an order by a login. Until this is settled the bank gives such a person no login that can order.
- **A person at MA who cannot come to a branch or be visited.** A notary can record the identity and the request, as [[Branch-Orders]] says. How the parts then reach the person is open, because a notary who holds them all could open the login alone. Until it is settled the person orders through an agent.
- **Protected adults and children.** A person under protection follows the decision that [[Account-Opening]] sends to REVIEW. It also says who gets a login. The owner has not decided whether children may hold accounts.
- **Later law.** S199 Article 52 is adopted and not yet in force. It adds a delay of four hours and a notice for an application that is activated remotely. Neither applies when the customer relationship itself starts through the application or when the bank activates it at its premises. The rules must be read again before a test is dated after it applies.
