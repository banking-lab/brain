# First customers and their login

Research draft · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These rules give a bank of the first release its customers. They say how a made-up person becomes a customer at BE or FR, how the account opens, and how this person gets a login, signs in and loses it. Public cases are in [[Customer-Side-Cases]], sources in [[Account-Opening-Evidence]], [[First-Login-Evidence]] and [[Lost-Login-Evidence]].

**These rules are not enough for a real person.** The law gives many people a right to an account and asks a bank to check who they are. Here the run declares the result of these checks for invented adults, and nobody else can ask for an account. [[Account-Opening]] has the draft for real requests.

**Words.** A *declared person* is an invented adult whom the run names for one bank, with the facts of **What the run declares**. A *login* is everything that this person uses to reach the bank. Its *two elements* are a device that only this person has and a secret that only this person knows. *Activation* is the one step that makes a login work. An *admitting operator* is an operator to whom the bank gave the right to admit customers. *Two people* has the meaning of [[Bank-Administrators]].

**What this set leaves to others.** These points are drafts in other notes and not part of an approval of this set:

- a real request, the right to an account, a refusal, time limits, tax residence, the report to a national register and a later doubt about the holder, in [[Account-Opening]] and [[Customer-Data]]
- the text on personal data, in [[Personal-Data]]
- a login for an agent, a joint holder or a signer, and one that is sent or activated at a distance, in [[First-Logins]]
- what follows for orders that were given with a lost login, and a change of telephone number or address, in [[Lost-Logins]]
- a change of the identity provider and a restored copy, in [[Bank-Installation]]
- how the first money reaches an account, in [[Bank-Own-Accounts]] and [[Corridor-Basics]]
- a provider that looks at the account or starts a payment for the customer. The law gives the customer a right to use one, so a real bank cannot leave this out. No rule of this release covers it
- the end of an account, in [[Ending-Accounts]] and [[Account-Lifecycle]].

If such a point occurs and its draft is not approved, the case goes to REVIEW, and every time limit goes on running.

| Rule | Condition | Decision |
|---|---|---|
| CUS-01 | An account is asked for at an open bank | Admit only a declared person of this bank. Two people take part. Follow **Admission**. |
| CUS-02 | A declared person was admitted and has accepted the contract of INF-01 | Open one account in one recorded step. Follow **The account**. |
| CUS-03 | A holder without a login asks for one | Hand it over in person at the bank. Follow **Handing over**. |
| CUS-04 | The holder has linked a device and chosen a secret | Check again, then record the activation in one step. Follow **Activation**. |
| CUS-05 | Somebody signs in | Open a session only with both elements of one active login of this bank. Follow **Signing in**. |
| CUS-06 | A login is reported as lost, stolen or known to somebody else, or the bank sees signs of this | Block it at once. Follow **Block and new login**. |

## What the run declares

For each person: the bank, a name, a date and place of birth, a postal and an e-mail address, the purpose of the account, that the identity was verified with a valid document in person, that the tax residence is known, that the person holds no prominent public office and is no relative or close associate of somebody who does, and that the person is an adult who acts for themselves. The person asks for one account and for a login. No fact belongs to a real person.

A declared fact stands in place of the check that the law asks for. A judge can therefore not conclude from a run that a bank checks real people correctly.

## Admission

1. One admitting operator enters the person with the declared facts. A second one compares them with the declaration of the run and confirms. An operator cannot confirm an own entry and cannot admit themselves.
2. The bank compares the person with the freeze lists that it uses, as SUS-01 asks for its customers, and records the list version.
3. If a fact is missing or differs, or the comparison finds a possible match or could not be made, nobody is admitted and no account opens. The case goes to REVIEW. The person hears only that the bank cannot open the account now. A real bank would have to give its reason in writing, unless a law forbids it, and say where the person can turn.
4. Somebody whom the run does not declare for this bank is not admitted. A customer of the other bank counts as nobody here.

## The account

1. The person gets the contract before accepting it. The record keeps its version and the time of the acceptance.
2. In one durable step the bank repeats the comparison if a newer list version is in use, and then creates the account with its holder, its number, the version of the contract, EUR as the currency, a balance of zero and the right of the holder to use it under CFG-05. If any part fails, nothing exists.
3. The number is valid, names this bank and was never used before. The person learns it only after the step.
4. If the request is repeated, for example after a lost answer, it gives the same account. One declared person has one account at a bank.
5. From then on money can arrive, and the holder can order up to the available balance. There is no overdraft. The account can receive before a login exists.
6. The name and the number are known to the name check of the bank from this step on.

Opening an account changes no setting of the bank and needs no administrator. An administrator has no part in it.

## Handing over

1. The person comes to the bank. An admitting operator compares the person with the document that the declaration names and with the record of the holder. A doubt ends the visit. Nothing is handed over, and the case goes to REVIEW.
2. The person links an own device, or a small one that the bank gives for free, and chooses the secret alone. Nobody at the bank sees, types or keeps the secret.
3. The bank links the login to the holder by the identity provider, the identifier there and the version of the link, never by a search for a name, an e-mail address or a telephone number. One identifier belongs to one person.
4. The bank sends nothing by post or at a distance that could help to start a login.
5. If the visit ends before the activation, everything that was linked in it is void. The next visit starts anew.

## Activation

1. In the same step the bank tests that the account is open, that this person is its holder, that no login of this person is active and that no doubt about the person is recorded.
2. The record holds the person, the operator, the device, the time and the place. Only after it is stored does the login work or the screen say so. The outside record of [[Bank-Administrators]] must hold it too.
3. If the answer is lost and the same device asks again in the same visit, it gets the recorded result. If the bank cannot tell whether the activation was stored, the login does not work until it can.
4. The bank tells the holder at once by letter to the address in the record when and where the login was activated, and how to report that it was somebody else. A letter is used because it does not depend on the device.
5. Until the activation the bank bears every loss from the parts of a login.

## Signing in

1. *Both elements.* Each session needs the device and the secret. One alone gives nothing. The bank uses no exception, also not for a look at the balance.
2. *This bank only.* A login of BE opens nothing at FR, also with the same name, and the other way. The answer is the same as for a login that does not exist, and it is recorded.
3. *A session is no consent.* Each payment needs an authorisation of its own with both elements, bound to amount and payee, as **Shared authority for direct orders** in [[Bank-Configuration]] says.
4. *End.* A session ends when the person signs out, after five minutes without activity, when the login is blocked or when the right to the account ends. An authorised order that has reached the bank goes on.
5. *Wrong attempts.* After five in a row the login is blocked for one hour. The screen then says that it is blocked and until when, and the holder is told by letter and e-mail that the next five in a row block it until **Block and new login** has been followed. An attempt during the hour is refused and does not count. A successful sign-in sets the count to zero. The end of the hour does not. The screen never says which element was wrong. The count survives a restart.
6. *An unknown login.* An attempt with an identifier that the bank does not know gets the same words and the same behaviour as a wrong attempt with a known one.
7. *The provider fails.* Nobody can start a session, and operations are alerted. A session that is open ends at its normal time. Payments, notices and time limits go on. A report under CUS-06 still blocks at once.
8. *Employees* sign in under the same points 1, 2, 4 and 6. After five wrong attempts in a row their login is blocked for one hour with an alert to operations, and after five more until two people end the block. Which rights they have is a matter of [[Bank-Administrators]] and CFG-05.

## Block and new login

1. *A report.* The holder can report at any hour, free of charge and without the login, and can ask in the same way to end a block. The bank confirms each report with its time and gives the holder proof of it on request for 18 months. A plausible report by anybody is enough. The bank blocks first and checks afterwards who reported.
2. *The bank's own signs.* Facts that concern the safety of the login, or a suspicion that somebody else uses it, are a ground to block it. The contract must name them, as item 7 in [[Account-Contract]] asks. An unusual amount, a complaint or a lack of money alone is none. The holder is told of the block and its reason, before it if possible and otherwise at once after it, unless this would endanger security or the law forbids it.
3. *What it does.* The block and its record are one durable step. It ends every session and refuses every access, order and authorisation with this login. The screen says only that the login is blocked and how to reach the bank. Money still arrives. Other logins stay open. If the bank cannot read whether a login is blocked, it accepts nothing with it.
4. *Orders.* An order that was sent goes on. If its instruction is proven not to have left the bank and the doubt below concerns this order, **After a crash** in [[Ordinary-Transfers]] says when it waits. An order that was given with the login since the time that the reporter names, or every one if no time is known, and is not sent puts the right to order in doubt. SCT-03 therefore holds it, and the case goes to REVIEW at once. A second report that names an earlier time extends this at once. Other orders go on. The bank asks the holder, by letter or telephone and never through the login or an address or number that was changed since that time, which orders are theirs. A block only because of wrong attempts is no such doubt.
5. *After the report* the holder bears no loss from a later use of the login, except for own fraud. If a payment is denied, EXC-07 and EXC-08 state the law, and the case goes to REVIEW.
6. *A new login.* Only the holder gets one, in person as in **Handing over**. The old one is ended for good in the same step, with every device and secret, and never works again, also if the device is found. After a block only because of wrong attempts the holder can keep the device and choose a new secret in the visit. If the ground of the block was wrong or has ended and nobody else can know the login, two people end the block at once, and the same login works again. If the holder asks for this by telephone, the bank calls back at a number that it had before the block and checks that it speaks to the holder. They also record that no doubt is left about the orders that waited for this ground. SCT-03 then sends each of them if its last window has not passed.
7. *Meanwhile.* The holder has no other way to order in this release, and the bank says so in the contract and at the block. Notices go by letter.

## Sources and choices

*The law* at BE and FR asks for the identity, its verification, the purpose and the tax residence before or at the opening (S520 Articles 26, 27 and 34, S335 R. 561‑5, R. 561‑5‑1 and L. 561‑5‑1, and for the tax residence S624 at BE and S335 L. 564‑1 at FR). Later changes of S624 were not read. It gives many people a right to an account, and a person who is refused learns the reason and where to turn (S371 VII.57 to VII.59/1, S335 L. 312‑1). It allows to link a login to its user on the premises of the bank (S078 Article 24(2)(a)), sets five minutes without activity and at most five wrong attempts in a row (S078 Article 4(3)), asks for a warning before a lasting block (Article 4(4)), and forbids to send a login that nobody asked for, except in place of an old one (S077 Article 70(1)(b)). It asks for a free way to report at any time and to ask for the end of a block, and for proof of the report for 18 months. It lets the bank block for reasons of safety or suspected misuse if the contract allows it, and asks it to end the block when the reasons have ended (S077 Articles 68 and 70(1)). It lays the loss after the report on the bank, except for fraud of the payer (S077 Article 74(3)).

*Choices with a legal risk:*

- An accepted order waits after a report about the login. If it was the holder's own order and misses its last window, the bank has not carried out a valid order. S077 Article 79(2) lets a bank refuse such an order only if other law forbids it, and the bank may owe the loss.
- Only declared persons get an account. A real bank could not do this, because the law gives a right to an account.

*Other choices of this lab* are above all these points:

- no notice on personal data, no report to a register and no check of the tax residence takes place, because the people are invented
- two people admit a customer
- a login is handed over only in person. The questions of the law on a login that is sent do not arise
- the bank bears every loss from the parts of a login until the activation. The law lays only the risk of sending them on the bank
- both elements at every sign-in. The law would allow less for a look at the balance and at the payments of the last 90 days, but not at the first look and not later than 180 days after the last full sign-in (S078 Article 10)
- one hour after five wrong attempts, and a lasting block after five more
- a holder without a login cannot order until the next visit. A real bank would offer a branch or a telephone, for which [[Branch-Orders]] has a draft.
