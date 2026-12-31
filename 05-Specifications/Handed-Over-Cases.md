# Cases handed to a person

Research draft · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

A first release does not handle every event that can happen. These rules say what a bank then does: it notices the event, stops only what the event can touch, keeps every date and gives the case to a person. Public cases are in [[Handed-Over-Examples]]. [[First-Release]] lists the drafts that would handle each event to the end. Everything here is a proposal of this lab for the made-up banks BE and FR and an ordinary payment in euros between them.

**What this set leaves to others.** These points are drafts in other notes and not part of an approval of this set:

- how each event ends for good, for example who may use the money of a dead holder or what a customer is owed after a complaint
- how a blocked login is given again, in [[Lost-Logins]] and [[First-Logins]]
- a bank that is closed or starts from an older copy, in [[Bank-Installation]]
- a new key, and what to do with messages that an old one signed, in [[Bank-Keys]]
- how the payee's bank gives money back with a positive answer, in [[Transfer-Recovery]]. Until then it answers no, as the table of dates says
- instant payments, payments with MA, joint accounts and accounts of businesses.

As long as such a draft is not approved, the case stays open with a person, nothing is done on a guess, and every time limit goes on running.

**Words.** A *full rule* is a rule that handles one of the events in the table below to its end. A *handed-over event* is an event in that table for which the bank has no full rule. The run declares for each line whether there is one and names it. A bank that has one follows it instead of these rules. The *last window*, *D* and *B* mean what [[Ordinary-Transfers]] says. An instruction is *not delivered* if it is stored and proven not to have left the bank. The *decision maker* is a named role of the bank with a deputy. Days count as **Counting** in [[Payment-Exception-Basics]] says, except where the table of dates names banking business days, which are open days of T2.

**What comes first.** An approved rule that already answers the event is carried out in full, and these rules add nothing to it. This holds above all for

- a payment that the payer denies, under EXC-07 and EXC-08. The refund does not wait for a decision here
- an attachment, a freeze or another legal restriction, and money that comes back or arrives, under ACC-25 to ACC-27 with **Limit** in [[Account-Change-Basics]]
- a restriction, a bank block or a lost right that the bank records before the sending. ENT-10 and SCT-03 then hold nothing or send nothing, and this case goes to a person under them
- money that cannot be matched, under EXC-01
- a wrong or missing entry, a difference in the books of the bank and too little money at the service, under BOK-02, BOK-07 and BOK-10 in [[Bank-Day]], on every account. Payments go on, and no money of a customer is set apart. A correction against a customer or a former holder is not made and stays an item of the bank with an owner
- a missing result, under SCT-07, SCT-14, SCT-18 and SCT-21
- a refusal, under SCT-13. An order that meets all agreed conditions may be refused only if the law forbids it, so an event stops new orders only where the table below says so.

A listed name or a sign of crime money is no handed-over event. For an ordinary payment the approved rules in [[Payment-Checks]] decide, and [[Stopped-Payments]] holds the drafts for others. The reason stays secret. Two events near them are in the table: a payer who may be deceived, and a freeze that may have hit the wrong person.

## Rules

| Rule | Condition | Action and result |
|---|---|---|
| HND-01 | The bank learns of a handed-over event, from anybody and also without proof | In one recorded step, or in steps whose gap is found after a crash, store the event with its source and the time at which the bank learned of it, stop what **What stops** says, and open one case with a decision maker. A second report of the same event joins this case. It opens no new one and moves no date. If it names an earlier time, another login or more orders, the stop is extended to them at once. |
| HND-02 | A case under HND-01 is open | Follow **What goes on**. No clock pauses because a person has not decided. |
| HND-03 | The decision maker decides, or the event turns out not to have happened | Follow **How a case ends**. Time alone never ends a case and never decides it. |

## What stops

Two or more events stop separately. What is stopped goes on only when none of them stops it any more. A stop here is no stop in the sense of [[Stopped-Payments]], so an order that waits ends at its last window like any other.

| Event | New orders | Order that is not sent | Money on the account |
|---|---|---|---|
| Somebody reports that the holder died, lost control of their affairs or is in an insolvency procedure, or a recorded fact speaks against the identity of the holder. A request to a court without a judgment and a document that has only expired are no such events | None from this account, by anybody. ACC-01 refuses them with ACCOUNT_BLOCKED | Waits. The check **Account** or **Right to order** in SCT-03 does not pass | Stays. Nobody uses it |
| The holder asks to close the account, or the bank wants to end it | Go on until the closing takes effect. Then ACC-01 refuses them. An end by the bank takes effect only if the contract or the law allows it and after the notice that the law and the contract ask for. For an agreement without an end date this is at least two months at BE and FR, except where the law lets the bank end a basic account sooner. Without a ground in the contract or the law, or with a missing or short notice, the account stays open | Goes on until the closing takes effect. A running notice is not yet the end. After it nothing is sent. The bank ends the order as a refusal, as the last sentences of **When an order can no longer be sent** in [[Ordinary-Transfers]] allow, and the held money becomes a debt of the bank to the former holder, as ACC-26 says | Stays usable until the closing. The rest is not paid out before the decision |
| A login is lost, stolen, used by somebody else or handed to the wrong person, or the bank doubts who gave an order with it | None with this login. It is blocked at once, and every access, order and change with it is refused and recorded. The account and other logins stay as they are | One that was given with this login since the time that the reporter names waits, or all that are not sent if no time is known. Others go on | Can be used in every other way that the holder has |
| A person has no login that works | The person cannot order alone. The account stays open | Goes on | Stays usable. Texts go by letter |
| Another bank asks for money back or asks about a payment, a customer wants the bank to do so, or the bank finds that it sent a payment twice or by a technical error | Go on | Goes on | Stays usable. Nothing is debited from the payee, also if the payee agrees. A payee who wants to give the money back can order a new transfer, as SCT-12 says |
| The payer reports a wrong payee | Go on | Goes on. Only for an order under SCT-02 can the payer ask for a withdrawal, under **Withdrawal** in [[Ordinary-Transfers]] | Stays usable at both banks |
| The bank fears that a payer is being deceived | Go on after a warning. A fear alone is no reason to refuse | Goes on | Stays usable |
| A frozen holder says that the freeze hit the wrong person | None, as long as the freeze is recorded | Waits | Stays frozen until the authority or an approved rule ends the freeze |
| Somebody complains, or a text was missing or wrong | Go on | Goes on | Stays usable |
| What the bank owes while no result is proven, or whether a withdrawal counts | Go on | Waits only if the withdrawal is in question | Stays as SCT-07 and SCT-18 leave it |
| A key of the bank or the service may be in other hands | Are taken and held. The payer sees that they are not sent yet | Waits. The bank tells every other side of the link at once by a contact that both recorded before, and not with the key. It signs nothing with this key from the report on, and it acts on no message signed with it that it receives after the report. It keeps such a message apart and does not reject it | Stays usable inside the bank |

An item that waits at the service when a key is reported is not stopped. CLR-07 settles it at the next window, because the approved rules of the service know no stolen key. The bank does not cancel a genuine item only because of the key.

An event that fits no line and no approved rule is an incident. It stops nothing by itself. A decision maker looks at it at once and can stop only what an approved rule allows.

If the stop is recorded before the step of the sending, nothing is sent. If the sending comes first, the order is a sent one, except for an instruction that point 2 of **What goes on** holds back. A crash between storing the event and stopping leaves neither or a gap that is found after the restart, as OPS-01 asks. The bank makes up the stop before it sends or delivers anything.

## What goes on

1. *A sent order.* It is followed to its proven end and booked by its own rules. Nobody sends it again, and an event of a customer does not stop it.
2. *An instruction that is not delivered.* It is held back in three cases: after a report from the first line of the table, after a report or a doubt about the login that gave the order, if the table lets orders of that time wait, and after a report about the key that signed it. This comes before **After a crash** and the asking under SCT-21 in [[Ordinary-Transfers]], which name fewer cases and would deliver it in the others. The customer is already debited. If nobody decides by the last window, the instruction never leaves, and the payable goes back to the deposit once. Once the payer has the money back, the instruction is never delivered, and the payable clears the exposure at once. If the payer denies the order and is verified, the payable goes back to the deposit at once. It is then the refund under EXC-07, and there is no second one. If the delivery is uncertain, the order counts as sent.
3. *A cancellation.* The bank asks the service at once to cancel an item that has not settled yet, under **Cancelling** in [[Clearing-Settlement]], in three cases: the payer denied the payment and is verified, the bank sent it twice, or the item carries the key of the bank and the bank has no order for it. The check of a payer who denies starts at once. For a second sending the bank names the ID of the second item. If both have the same ID, it asks for nothing, because the service would take the request for the first one, and the service keeps the repeat apart. If the key was reported, the bank asks by the contact that both recorded before. The refund under EXC-07 does not wait for the answer.
4. *Orders given with a lost login.* The bank asks the owner at once about each order, sent or not, that was given since the owner last had the login safely. It uses a way that the blocked login does not reach, and no address or number that was changed in that time. If the owner, once verified, denies one that is not sent, it ends and the hold is lifted. If the verified owner denies one that was debited, EXC-07 begins, and point 2 says what happens to an instruction that is not delivered.
5. *Money that arrives.* It is booked once and on time under SCT-05, SCT-06, ACC-26 or ACC-27. After a death, a loss of control or an insolvency it is credited, and nobody uses it before the decision. A message or a statement that is kept apart after a report about a key books nothing by itself, also not under BOK-07. The bank asks the service at once, by the contact that both recorded before, whether the settlement, rejection or cancellation that it reports is genuine. When that is proven, the bank books it once under its own rule. A credit has the value date that this rule gives, for a settlement its day.
6. *An order that waits.* If the last window passes without a decision, the order ends under **When an order can no longer be sent** in [[Ordinary-Transfers]]. The hold is lifted, unless a legal restriction or a rule in [[Payment-Checks]] keeps it. The payer or the person who now represents the payer is told. After a report about a login the text goes by a way that the login does not reach. The money then follows the last column above.
7. *Dates.* The case shows the earliest date by which a rule or the law wants something, and whose task it is. The table below names the usual ones. If the decision maker has not acted one business day before that date, the deputy is called. If the date is the next business day or earlier, both are called at once. If nobody has acted when the date has passed, the bank records that it was missed, and the deputy still does what was due. If the time limit has ended the right to do it, as for a request to another bank, the bank records that instead.
8. *Alerts.* An open case counts as an unresolved item under OPS-03, with one alert after 24 hours under REC-08. It also alerts at once if it has no owner, and at every missed date.

| Case | What is due | By when |
|---|---|---|
| A report of a death, a loss of control or an insolvency, or a doubt about the identity | The bank tries to reach the holder and asks the reporter for a proof | The end of the next business day, as a choice of the lab. After that it tries again at least once a week as long as nothing is proven |
| A complaint | A receipt, and a full answer | The receipt by the end of the next business day, as a choice of the lab. The answer by the end of business day 15 after the bank received the complaint. Only for exceptional reasons outside the control of the bank a holding reply is enough by then. It names the reason and the last day, and the full answer comes by the end of business day 35 after the bank received the complaint, S077 Article 101(2) |
| The bank wants its own payment back because it was sent twice or by a technical error | The request to the other bank | Ten banking business days after the execution, S160. This also holds if the customer finds the mistake |
| The bank wants a payment back because of fraud | The same | 13 months after the execution, S160 |
| The customer asks for a payment back for another reason | The same | The bank must have received the wish within 13 months after the debit, S160. It then sends the request by the end of the next business day, as a choice of the lab |
| A payer reports a wrong payee | The attempt to get the money back | By the end of the next business day, as a choice of the lab. S077 Article 88(3) asks for reasonable efforts and names no day |
| The money reached a wrong payee because the check of the payee was not done as the law wants | The payer's bank refunds the amount and restores the account | Without delay, S051 Article 5c(8) as [[Wrong-Account-Evidence]] reads it. The lab takes the end of the next business day after this is established |
| Another bank asks for money back after the settlement | An answer. It is negative, also if the payee says nothing or agrees. If no true code fits, PRF-03 applies: the assigned operator settles the wording with the other bank. If the payee has already ordered a new transfer, the answer says so if the law allows it | 15 banking business days after receipt, S160 |
| Another bank asks about a payment | An answer | Ten banking business days after receipt, S160 |
| A login is reported or doubted | The block | In the step that records the report. S077 Article 70(1)(e) asks for it if the user reports. After any other report or a doubt it needs a reason of security that the contract names, Article 68(2) |
| A login was blocked after a doubt or the report of somebody else | The holder is told, with the reason | Before the block if possible, otherwise immediately afterwards, unless this harms security or the law forbids it, Article 68(3) |
| An order that a bank refuses | The refusal, with the reason if the law allows it | At the earliest opportunity, at the latest within the time for the execution, S077 Article 79(1) |

For one payment only one request for the money goes to the other bank, as a choice of the lab. Before it goes out, the bank looks whether one was sent already. Asking how that request stands remains possible.

## What people are told

The person who reports gets a case number and what happens next. Somebody who has no right to the account learns nothing about it. The holder, or whoever now represents the holder, learns what is stopped and how to reach the bank. The bank never invents a reason. The other bank learns only what the messages of the payment say, and a code is never untrue, as PRF-03 asks. A payee who agrees to give money back learns that a new transfer is the only way in this release.

## How a case ends

1. *Who.* The decision maker, or the deputy, acts under a grant that counts at that moment. Nobody decides a case that they caused or reported, or that is about their own account. A decision that takes money from a customer needs a second person.
2. *What can be decided.* Only an action that an approved rule or the table of dates allows, such as sending an order that waits, ending it, asking for a cancellation, asking another bank for money back or answering it. If a full rule would be needed, for example to pay out the money of a dead holder, the case stays open and the amount stays where it is.
3. *A false report.* The decision maker records why the event did not happen. Only a proof counts, and for a login or the identity only the verified holder can give it. What was stopped goes on by itself, with its first dates. An order whose last window has passed is not sent again. A blocked login stays blocked until a rule for giving it again allows it.
4. *Record.* The decision names the case, the person, the facts that were known, the reason and the time. An order and its case can be read together.
5. *At the end of a run.* A case that is still open is listed as open.

**What a judge can say.** Whether the event was recorded, the right things stopped and nothing else, no order was sent twice, no money moved without a rule and every date was kept or recorded as missed. The open part itself is inconclusive. A bank that opened no case, or let a clock stand still, has failed and gets no inconclusive result.

## Sources and choices

The dates in the second table come from the articles named there and from S160, which [[Customer-Complaint-Evidence]], [[Ordinary-Evidence]], [[Lost-Login-Evidence]] and [[Wrong-Account-Evidence]] examine with their limits. The notice of two months is in S077 Article 55(3), and [[Ending-Account-Evidence]] examines it for BE and FR. The rest is a choice of this lab. These choices matter most:

- After a report of a death without proof nobody can order from the account. A false report therefore stops a customer until the bank has checked it. This has a legal risk, because S077 Article 79(2) allows a refusal of a valid order only if the law forbids the payment.
- An order that waits after such a report, after a report about a login or after one about a key can miss its time or end unpaid. This has a legal risk too. S077 Article 83(1) wants the money at the other bank by the end of the next business day, and Article 89 makes the payer's bank answer for a payment that is late or not carried out. The risk is highest for an instruction that is held back after the debit.
- After a report of a lost login only that login is blocked, and not the account.
- A blocked login stays blocked until an approved rule gives it again, also if the report was false. This has a legal risk, because S077 Article 68(4) wants the block lifted or the means of payment replaced when the reason has ended.
- An item that already waits at the service still settles after a key was reported as stolen.
- An order that is not sent goes on after the payer reports a wrong payee. S077 Article 80(5) would let the bank and the payer agree on a withdrawal.
- The payee's bank always answers no to a request for money, because no approved rule says how it debits a payee who agrees. This departs from S160, pages 34 and 37, which expect a debit and a positive answer in that case and list no true reason for this no. It can also breach the duty to cooperate after a wrong account number in S077 Article 88(3). The payer can therefore get the money back later or not at all.
- Money that is kept apart after a report about a key reaches the payee only when the settlement is proven another way. This has a legal risk, because S077 Article 87(2) wants it available at once when the payee's bank has it.
- A deputy is called one business day before a date.
- A case about money that no approved rule releases can stay open until a full rule is approved.

Who the last decision maker is, if the deputy does not act either, is question A2 in [[Owner-Choices]].
