# Lost or misused logins

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

For the made-up customers of the first release CUS-05 and CUS-06 in [[First-Customers]] take the place of LGN-01, LGN-02 and LGN-04 to LGN-06. This note adds what follows for orders already given and for a change of contact data.

This note says what a bank does when a customer's login is lost, stolen, known to somebody else or used by somebody else: the report, the block, the orders that were already given, a new login and the change of a limit or of contact data. Sources and limits are in [[Lost-Login-Evidence]]. Public cases are in [[Lost-Login-Cases]]. How a person gets a login for the first time is in [[First-Logins]]. Cards, payment initiation services and crimes against the bank's own systems are outside the lab.

**Words.** A *login* is everything that one person uses to reach the bank and to give an order: name, password, code, device, application or fingerprint. Its *owner* is that person, who can be a holder, an agent or a director. The law calls it a payment instrument. A *safe way* to reach the owner is one that the bank already knew before the trouble started and that does not use the login concerned. Periods are counted as in [[Counting-Periods]] unless a rule here says otherwise.

**Which rule comes first.** These rules decide about access and about orders that have not been sent. EXC-07 to EXC-12 decide whether a payment was ordered, about its refund and about who bears the loss. **Doubt about who ordered** in [[Stopped-Payments]] decides about one order that looks wrong. ACC-15, ACC-29, ACC-30 and ACC-33 decide if the owner has died or lost control. A report by somebody who cannot deny the order also counts here. For the login and for orders not yet sent, these rules replace point 4 of **Whose order it was**. If a suspicion is about the owner's own conduct, SUS-04 applies, and a login is not blocked in a way that would reveal it.

A login block never blocks the account. Money still arrives, and orders of other people with their own login go on.

## Rules

| Rule | Condition | Decision |
|---|---|---|
| LGN-01 | Somebody reports that a login is lost, stolen, known to somebody else or misused | Take the report and block at once. Follow **The report** and **The block**. If a helper knew the code because of a need, also follow **When a helper knows the code** in [[Accessible-Service]]. |
| LGN-02 | The bank itself sees that a login may be misused or is no longer safe | Follow **Block by the bank**. |
| LGN-03 | A login is blocked and orders were given with it | Follow **Orders already given**. |
| LGN-04 | Somebody uses a blocked login | Refuse every access, order and change. Record the attempt. |
| LGN-05 | A login attempt fails | Follow **Failed attempts**. |
| LGN-06 | The owner of a blocked login wants access again | Follow **A new login**. |
| LGN-07 | A payment limit, a device, a telephone number or an address is changed | Follow **Changes that a thief would make**. |
| LGN-08 | A login is blocked, or somebody who could deny an order given with it denies a statement that was made with it, and the statement was neither an order nor a change under LGN-07 | Follow **Other requests and agreements**. |

## The report

1. *Always open.* The owner can report at any hour of any day, free of charge, by at least one way that does not need the login. The law asks for this at BE and FR. It is a local choice at MA, where two banks offer less in their terms.
2. *Who.* The owner, a holder for whom an agent or director acts, a joint holder, or anybody who found the login or saw it misused.
3. *Block first, check later.* Do not wait for proof of identity, a form or a letter. Block, then check who reported. If the report did not come from the owner, contact the owner at once by a safe way. As a local choice a plausible report by anybody is enough for the block, because a wrong block does less harm than a wrong payment.
4. *What to ask.* When the owner last had the login safely, which orders and changes since then are theirs, and how to reach them. The block does not wait for the answers.
5. *What the owner gets.* A number, the time of the report, what is blocked, how to pay meanwhile and how to get a new login. For 18 months the bank gives proof of the report on request.
6. *Time.* The report counts from the moment when the bank received it. If its reporting line did not work, that is recorded, and **Who bears the loss** in [[Payment-Exception-Basics]] applies.

A forgotten password that nobody else knows is no such report. The owner only needs **A new login**.

## The block

1. *What.* The login that is reported, with every open session, device and unused code of it. If the person does not know which part is affected, all of it.
2. *When.* The block and its record are one durable step. The bank's durable sequence decides whether an order came before or after it.
3. *Not more.* Other logins stay open, also those of a joint holder or an agent, unless facts show that they are affected too.
4. *Another way.* The owner can give orders at a branch with proof of identity, see [[Branch-Orders]]. The same limits apply.
5. *What the screen shows.* Only that this login does not work and how to reach the bank, the same text as after a failed attempt. The notice of a refused order under INF-06 goes to the people whom INF-09 names, by a safe way.
6. *Other notices.* While the owner cannot open the mailbox, every text that a rule requires goes to the owner by a safe way and as a full text, for example by letter. A notice that points to the closed mailbox does not count as provided. The same holds for a text sent there in the risky time or in the seven days before the block, unless the owner confirms having read it. That it was opened proves nothing, because a thief could have done it. The text is sent again unless the owner has confirmed this. This matters most for a text that starts a period or asks for an answer. Examples are the texts of INF-01 to INF-10 and CPL-03 to CPL-06, a letter that ends the account, the messages of DRM-03 and FHM-03, a question under SUS-11, and a question to a payee or payer under EXC-06, EXC-12, WAP-06 or UNF-06. Their period for the owner starts only when the text has reached the owner in this way. A period that a scheme or a law sets for the bank runs on. An address that was entered in the risky time is not used.
7. *After a restart* the block still holds. If the bank cannot read whether a login is blocked, it accepts no order with it.

After the report the payer bears no loss from the login, except for own fraud. That is the law for consumers at BE and FR. A contract with another customer may say otherwise there, but the lab gives everyone the same protection. At MA it is a local choice.

## Block by the bank

1. *Grounds.* Facts that concern the safety of the login, or that point to a use by somebody else. The contract must allow the block, and the lab's contracts do. A complaint, a lack of money, an unusual amount or a new device alone is no ground.
2. *Notice.* Tell the owner before the block if possible, otherwise at once after it, by a safe way, with the reason and what to do. Leave the notice or the reason out only if it would endanger security or if the law forbids it.
3. *Review.* An operator checks at once, and at the latest by the end of the second business day, whether the ground still holds, and records it. If it does, the check is repeated each business day.
4. *End.* If the ground was wrong and nobody else can know the login, unblock it at once. If somebody else may know it, follow **A new login**.

## Orders already given

Ask the owner at once about every order that was given with the login since they last had it safely. The *risky time* starts then. If the owner does not know, it starts right after the last order that they confirm. Until they have confirmed one, every order given with the login in the last 13 months is in it, waiting or sent. The 13 months are a local choice that follows the period for a denial in EXC-07.

Use the first row that fits. Who may deny or accept an order is in **Who can deny** and *Taken back* in [[Payment-Exceptions]].

| Order given with the login | Not sent yet | Already sent |
|---|---|---|
| Somebody who can deny it says that it is not theirs, or does not recognise it. This wins over a confirmation by anybody else, except for a sent order as **A company and its director** in [[Payment-Exceptions]] says | It is a denial. Once the person is verified, EXC-09 ends the order and lifts its hold. Until then CFG-06 stops it | It is a denial. EXC-09 with EXC-07 or EXC-11 |
| Before the risky time, or confirmed by the owner, or accepted by a holder as *Taken back* allows | Goes on as ordered | Nothing follows from the block |
| In the risky time, and the owner knows when it started but has not answered about this order | CFG-06 stops it. It is refused at its time limit if nobody has confirmed or accepted it and REVIEW has not decided that it stands. An instant order is refused at once | These are signs of misuse, so point 1 of **Whose order it was** applies. The owner can still confirm the order |
| In the risky time, whose start nobody knows, and no answer yet | The same | The bank suspects misuse. Point 4 of **Whose order it was** applies, with its deadline at the end of the next business day |

- An instant order in the risky time that has no result yet was already sent. Trace it, and never send a second one.
- If an order that has not been sent needs several signatures and one was given with this login in the risky time, that signature does not count until the owner has confirmed it, a holder has accepted the order as *Taken back* allows, or REVIEW has decided that it stands. The other signatures stay, and the order waits as in the third row until its time limit. If the last signature came after the block, the order is not received yet. Nothing is held, and the limit for all signatures in MND-02 applies. The order is received when the owner confirms, after a new payee check at BE and FR. If it was received before the block, its hold and its first time limit stay. If the signature is denied, the first row ends the whole order, and a new order needs all signatures.
- A confirmation comes by a safe way or in person, never through the blocked login. A later order needs a new consent.
- At MA a transfer order can be withdrawn until the account is debited (S250 Article 521). If a login is a means of payment under Article 329, Article 330 makes an order given with it irrevocable and allows opposition only after loss or theft, or if the payee is insolvent. Which article prevails is not settled. For an international order the owner chose for the lab that the payer can withdraw it until the debit, see UNF-10 in [[Morocco-Lab-Choices]]. Stopping an order that the owner has neither denied nor withdrawn is therefore a local choice there, with a legal risk if the order was real.
- *Denial taken back, or order confirmed.* A person can take back only their own denial, and a confirmation ends no denial by somebody else, with the same exception for a company and a sent order. When no denial is left open, a block that only a denial or a sign of misuse had caused ends once the owner is verified. The same login is opened only if every recorded sign is explained by the owner's own use and nobody else can have had or known the login. If a loss was reported or a sign stays unexplained, the block stays until **A new login** has been followed. For access this comes before *Taken back* in [[Payment-Exceptions]]. The order and the money follow that note.
- An order that has been refused does not come back when the login is unblocked.

## Failed attempts

1. After five wrong attempts in a row the login is blocked for one hour, with a notice to the owner by a safe way. A right login sets the count back to zero. The law at BE and FR allows at most five. The hour is a proposed value.
2. The notice says that the next five wrong attempts block it until the owner gets a new one or it is opened again under **A new login**. That second block has no end of its own.
3. The message on the screen never says which part was wrong. A login that this bank does not know, for example one of another bank, gets the same message. It says that this login does not work and how to reach the bank. The text stays the same while a login is blocked, because otherwise the sixth attempt would show which logins exist. The owner learns of the block through the notice or by asking the bank. An unknown login is counted for no customer, and the bank does not say whether it knows the person.
4. Wrong attempts alone are no sign that an order was given by somebody else. Orders already given go on.

## A new login

1. *Who.* Only the owner, after a check of identity that uses no part of the blocked login. That is in person with proof of identity, or remotely with strong authentication by other means that were not affected, or in a way that **A person who cannot come** in [[Branch-Orders]] offers.
2. *New, not opened again.* If somebody else may have had or known the login, all its parts are replaced, and the old ones never work again. This also holds if a lost device is found. Only a login that nobody else can have had or known can be opened again with the same device, for example after a wrong alert, after wrong attempts or if a missing device was at home all the time.
3. *Delivery.* Two parts of a login never go through the same channel. Each has to be activated by the owner before its first use. Until then the bank bears the risk of sending.
4. *Contact data.* A telephone number, address or device that was changed in the risky time, or less than seven days ago, is not used for the check or for delivery. Seven days is a proposed value.
5. *When.* The owner can ask for a new login, or for the end of a block, at any hour of any day by at least one way that does not need the login. The law asks for this at BE and FR for the end of a block. Access is given as soon as the check has succeeded, and never later because a refund or a complaint is still open.
6. *Login of an agent.* If the holder asked for the block, a new login also needs the holder's agreement and a mandate that is still in force. This concerns only the role for that holder, see **Several roles** in [[First-Logins]]. If a joint holder reported the login of the other, the owner alone decides.
7. *Owner who died or lost control.* No new login. The rules of [[Account-Holder-Events]] decide who gets access.
8. *Price.* The report, the block and the new login cost nothing in the lab. The law at BE and FR would allow the direct cost of a replacement.

## Changes that a thief would make

1. *Strong authentication.* A higher limit, a new device and new contact data need the same strong authentication as an order. At a branch, the proof of identity and the signature that BRO-01 and BRO-03 in [[Branch-Orders]] ask for take its place for a limit, an address, a telephone number and an e-mail address. A holder who cannot come uses **A person who cannot come** there. Until the holder has confirmed new contact data in such a way, the bank sends its texts only by a safe way that it knew before. To the new address it sends one message without account data that says how to confirm it. Point 5 there says how long a period waits. An agent can change the limit or contact data of a holder only if the power names that. What else a new address changes is in DAT-05 of [[Customer-Data]].
2. *Limit.* The payer can change the limit at any time before an order. The new one applies at once and in the bank's durable order, see ENT-03 and ENT-05. A lower limit can also be set by telephone, or at a branch as point 1 says. The bank does not add a waiting time, because the law on instant payments lets the payer change the limit before each order.
3. *Notice.* Tell the owner of each such change at once, by a safe way. That texts go to another number or person in future, for example to be read out, is such a change. At a branch, or if an agent made the change, tell the holder whose limit or contact data changed. After a change of a telephone number or address the notice goes to the old one as well.
4. *After a report.* Every change made with the login in the risky time that the owner does not confirm is undone, in the same step as the block if the start is known. If it is not known, they are undone as soon as the owner has answered, and at the latest before a new login works. The limit goes back to the last one that the owner had set or confirmed. Payments made meanwhile are not undone by this. A change made at a branch or by an agent is undone at once if the holder says that it was not theirs, or that the agent had no such power. The holder must say so by a safe way or after a check of identity. Until then neither address is used for a new login, and a lower limit stays. The bank then checks what else was done at the counter in that name. A text sent to the new address meanwhile does not count as provided and is sent again.
5. *Counted amounts.* Whether a payment that the owner did not order still counts against the daily limit follows the counter rules of [[Payment-Rules]]. For a payment without a result **Limit use** in [[Instant-Result-Basics]] applies. The owner can set another limit for the rest of the day.

## Other requests and agreements

A login can carry more than orders. With it somebody can ask to close the account, name an account for money that is owed, agree to a debit, agree to give a payment back, or end an objection. A thief could use each of them to take money. Points 1 to 5 cover each such statement that could move money, close the account or widen what somebody may do. They cover it if it was made in the risky time, or if the owner or somebody else whom **Who can deny** in [[Payment-Exceptions]] names for that login denies it. A person who could accept an order as *Taken back* there allows can also confirm the statement. A new power follows point 8 of **Recording a power** in [[Account-Mandates]]. A new consent that ends an objection must come from every holder, as [[Joint-Account-Events]] says. All of this is a local choice.

1. *Not carried out yet.* The statement does not count from the block or the denial on. It counts again only when the owner, or such a person, confirms it by a safe way. While a denial is open, no confirmation by somebody else makes the statement count. Only the person who denied it can take the denial back. A period in which an answer was needed runs on, and no confirmation in time means no. If point 6 of **The block** starts the period again, that new period counts instead.
2. *Request to close.* The account stays open. If it has already closed, it stays closed, because ACC-26 never reopens an account. The bank tells the owner at once and offers an account of the same kind, as point 3 of **If the ending is disputed** in [[Ending-Accounts]] does.
3. *Where money should go.* The bank pays nothing to the account that the statement named. If it has already paid, a payment before the closing is an order, and **Orders already given** applies. A payment after the closing did not reach the person who denies the statement. If the statement is denied, the debt under FHM-02 exists again, and the bank carries the amount as an exposure and tries to recover it as EXC-10 says. If the payment reached another former holder of the same account, what this person received counts as received. The debt then exists again only for the others. REVIEW fixes a provisional amount for them. Anyone concerned can dispute it, and then an agreement of all or a court decides. Until then the bank pays only what nobody disputes, and the one who was paid gets nothing more until the shares are settled. The times of point 4 apply. If nobody has answered, the payment is treated as the last two rows of the table under **Orders already given** treat a sent order.
4. *Agreement to a debit or to give money back.* This is an agreement under EXC-06, EXC-12, WAP-06, UNF-06, ACC-34 or **Both accounts belong to the payer** in [[Payment-Exceptions]]. If the account was already debited and the agreement is denied, no agreement existed. The bank restores the account once with the original value date and carries the amount as an exposure. It first subtracts everything that already came back for the same money, also by a refund of the payment that the agreement was about. If the debit opened a payable and its payment then fails, the payable clears the exposure and nothing is credited again. If it is proven that this payment has not left the bank, or that it was rejected and no new item has left, nothing is sent any more, the payable clears the exposure at once, and the request for the money is refused. At BE and FR the bank restores the account by the end of the next business day after the denial, and holds back only for the reason in EXC-07. At MA REVIEW decides within ten business days, as for an order in EXC-11. At BE and FR a denial more than 13 months after the debit follows **After 13 months** in [[Payment-Exception-Basics]]. At MA a late denial alone is no reason to refuse, as in EXC-11. No such limit applies to point 3, because time does not end a debt to a former holder. Whether the law counts such a debit as a payment that was not authorised was not researched, so the time is taken over by choice. A closed or restricted account, or one whose holder died or lost control, gets the money back as ACC-26 or ACC-30 says. Money that another bank or the payer received by it is not taken back without a right to do so. The case in which the agreement was asked for goes on as if there had been none.
5. *End of an objection.* The account is “all together” again from the block or the denial. An order that another holder gave alone before that, while the record said “each alone”, keeps its normal result.
6. *A statement that protects the holder.* It stays in force through the block until its owner says by a safe way that it was not theirs. Examples are an objection, the end or a narrowing of a power, a report, a denial, and a withdrawn order or request to close. An order that has ended does not come back even then.

A record of the login alone does not prove that the owner made the statement, as with an order. If other proof shows that the owner did, the statement counts from the day on which it was made, but an account that the bank has kept open or money that it has given back under these points is changed only by a new step under its own rule.

## Joint accounts and companies

A block of one holder's login leaves the other holder's untouched. An objection to orders of the other holder is no report of a lost login. **Objection** in [[Joint-Account-Events]] covers it. If a company or a holder reports that a director or agent may no longer act, the bank ends that person's access at once. CFG-06 then decides about the orders already given, and not this note. If the login itself was misused, this note applies as well.
