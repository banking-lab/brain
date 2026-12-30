# Cases handed to a person

Research draft · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

A first release does not handle every event that can happen. These rules say what a bank then does: it notices the event, stops only what the event can touch, keeps every date and gives the case to a person. Public cases are in [[Handed-Over-Examples]]. They are meant for the right-hand column in [[First-Release]]. Everything here is a proposal of this lab for made-up banks.

**Words.** The *full rule* is the draft that handles the event to the end, named in the table below. A *handed-over event* is an event in that table whose full rule the running release does not contain. A bank that uses the full rule follows it instead of these rules. The *last window*, *D* and *B* mean what [[Ordinary-Transfers]] says. The *decision maker* is a named role of the bank with a deputy.

**What comes first.** An approved rule that already answers the event is carried out in full, and these rules add nothing to it. This holds above all for

- a payment that the payer denies, under EXC-07 and EXC-08. The refund does not wait for a decision here
- an attachment, a freeze or another legal restriction, and money that comes back or arrives, under ACC-25 to ACC-27 with **Limit** in [[Account-Change-Basics]]
- a restriction, a bank block or a lost right that the bank records before the sending. ENT-10 and SCT-03 then hold nothing or send nothing, and this case goes to a person under them
- money that cannot be matched, under EXC-01
- a missing result, under SCT-07, SCT-14, SCT-18 and SCT-21
- a refusal, under SCT-13. An order that meets all agreed conditions may be refused only if the law forbids it, so an event stops new orders only where the table below says so.

A listed name or a sign of crime money is no handed-over event. For an ordinary payment the approved rules in [[Payment-Checks]] decide, and [[Stopped-Payments]] holds the full drafts. The reason stays secret. Two events near them are in the table: a payer who may be deceived, and a freeze that may have hit the wrong person.

## Rules

| Rule | Condition | Action and result |
|---|---|---|
| HND-01 | The bank learns of a handed-over event, from anybody and also without proof | In one recorded step, or in steps whose gap is found after a crash, store the event with its source and the time at which the bank learned of it, stop what **What stops** says, and open one case with a decision maker. A second report of the same event joins this case. It opens no new one and moves no date. |
| HND-02 | A case under HND-01 is open | Follow **What goes on**. No clock pauses because a person has not decided. |
| HND-03 | The decision maker decides, or the event turns out not to have happened | Follow **How a case ends**. Time alone never ends a case and never decides it. |

## What stops

Two or more events stop separately. What is stopped goes on only when none of them stops it any more. A stop here is no stop in the sense of [[Stopped-Payments]], so an order that waits ends at its last window like any other.

| Event | Full rule | New orders | Order that is not sent | Money on the account |
|---|---|---|---|---|
| Somebody reports that the holder died, lost control of their affairs or is in an insolvency procedure, or a recorded fact speaks against the identity of the holder. A request to a court without a judgment and a document that has only expired are no such events | ACC-15, ACC-29, ACC-30, OPN-11 | None from this account, by anybody | Waits. The check **Account** or **Right to order** in SCT-03 does not pass | Stays. Nobody uses it |
| The holder asks to close the account, or the bank wants to end it | ACC-31, ACC-32 | Go on until the closing takes effect. Then ACC-01 refuses them. An end by the bank takes effect only after the notice that ACC-31 asks for. With a missing or short notice the account stays open | Goes on until the closing takes effect. A running notice is not yet the end. After it nothing is sent, and the held money becomes a named open item in REVIEW | Stays usable until the closing. The rest is not paid out before the decision |
| A login is lost, stolen, used by somebody else or handed to the wrong person, or the bank doubts who gave an order with it | LGN-01 to LGN-04, FLG-04, FLG-07, SUS-07 | None with this login. It is blocked at once, and every access, order and change with it is refused and recorded. The account and other logins stay as they are | One that was given with this login since the time that the reporter names waits, or all that are not sent if no time is known. Others go on | Can be used in every other way that the holder has |
| A person has no login that works | FLG-05 | The person cannot order alone. The account stays open | Goes on | Stays usable. Texts go by letter |
| Another bank asks for money back or asks about a payment, or a customer wants the bank to do so | SCT-15 to SCT-17, SCT-19 | Go on | Goes on | Stays usable. Nothing is debited from the payee. A payee who agrees can give the money back with a new transfer, as SCT-12 says |
| The payer reports a wrong payee | WAP-04 | Go on | Goes on. Only for an order under SCT-02 can the payer ask for a withdrawal, under **Withdrawal** in [[Ordinary-Transfers]] | Stays usable at both banks |
| The bank fears that a payer is being deceived | SUS-07 | Go on after a warning. A fear alone is no reason to refuse | Goes on | Stays usable |
| A frozen holder says that the freeze hit the wrong person | SUS-11 | None, as long as the freeze is recorded | Waits | Stays frozen until the authority or an approved rule ends the freeze |
| Somebody complains, or a text was missing or wrong | CPL-01, INF-10 | Go on | Goes on | Stays usable |
| A wrong entry is found on an account that is restricted, closed or closing | ACC-28 | As the restriction or the closing allows | As the restriction or the closing allows | The amount in question is set apart. Nothing is corrected against the holder |
| A difference in the books of the bank stays open at the close of the day | BKS-06 | Go on | Goes on | Stays usable. No money of a customer is set apart for it |
| What the bank owes while no result is proven, or whether a withdrawal counts | SCT-22 | Go on | Waits only if the withdrawal is in question | Stays as SCT-07 and SCT-18 leave it |
| The bank has too little money at the service | LIQ-03, LIQ-06, LIQ-07 | Go on. The bank does not refuse them for this | Is sent. The service keeps it in its queue under CLR-02 | Stays usable. The decision maker asks at once for more money at the service |
| A key of the bank or the service may be in other hands | KEY-05, KEY-06 | Are taken and held. The payer sees that they are not sent yet | Waits. The bank tells every other side of the link at once by a contact that both recorded before, and not with the key. It signs nothing with this key from the report on, and it acts on no message signed with it that it receives after the report. It keeps such a message apart and does not reject it | Stays usable inside the bank |
| The bank starts from a copy that may be older than its last record | SYS-08 | None. The bank stays closed to customers | Waits. To a question about an order that the copy does not know, the bank answers that it does not know it since the time of the copy | Nothing is posted until the lost time is explained. Then each proven effect is booked once with its first value date |

An item that waits at the service when a key is reported is not stopped. CLR-07 settles it at the next window, because the approved rules of the service know no stolen key. KEY-05 proposes to change that. Until then the bank can only ask for the cancellation of its own item, by the same recorded contact.

An event that fits no line and no approved rule is an incident. It stops the order or the account that it names, and a decision maker looks at it at once.

If the stop is recorded before the step of the sending, nothing is sent. If the sending comes first, the order is a sent one, except for an instruction that point 1 of **What goes on** holds back. A crash between storing the event and stopping leaves neither or a gap that is found after the restart, as OPS-01 asks. The bank makes up the stop before it sends anything.

## What goes on

1. *A sent order.* It is followed to its proven end and booked by its own rules. Nobody sends it again, and an event of a customer does not stop it. After a report from the first row of the table there is one exception. An instruction that is stored and proven not to have left the bank waits for the decision, although the customer is already debited. If nobody decides by its last window, it never leaves, and the payable goes back to the deposit once. If its delivery is uncertain, it counts as sent. One thing is allowed: the bank asks the service at once to cancel an item that has not settled yet, under **Cancelling** in [[Clearing-Settlement]], if the payer denied the payment and is verified, or if the bank sent it twice. The check of a payer who denies starts at once. For a second sending the bank names the ID of the second item. If both have the same ID, it asks for nothing, because the service would take the request for the first one, and the service keeps the repeat apart. The refund under EXC-07 does not wait for the answer.
2. *Orders given with a lost login.* The bank asks the owner at once about each order, sent or not, that was given since the owner last had the login safely. It uses a way that the blocked login does not reach, and no address or number that was changed in that time. If the owner denies one that was sent, EXC-07 begins.
3. *Money that arrives.* It is booked once and on time under SCT-05, SCT-06, ACC-26 or ACC-27. After a death, a loss of control or an insolvency it is credited, and nobody uses it before the decision. A bank that starts from an older copy books it when it is open again, with its first value date.
4. *An order that waits.* If the last window passes without a decision, the order ends under **When an order can no longer be sent** in [[Ordinary-Transfers]]. The hold is lifted, and the payer or the person who now represents the payer is told. The money then follows the last column above.
5. *Dates.* The case shows the earliest date by which a rule or the law wants something, and whose task it is. The table below names the usual ones. If the decision maker has not acted one business day before that date, the deputy is called. If the date is the next business day or earlier, both are called at once. If nobody has acted when the date has passed, the bank records that it was missed and still does what was due.
6. *Alerts.* An open case counts as an unresolved item under OPS-03, with one alert after 24 hours under REC-08. It also alerts at once if it has no owner, and at every missed date.

| Case | What is due | By when |
|---|---|---|
| A complaint | A receipt, then a full answer or a holding reply | The receipt by the end of the next business day, as a choice of the lab. The answer by the end of business day 15, S077 Article 101(2) |
| The bank wants its own payment back because it was sent twice or by a technical error | The request to the other bank | Ten banking business days after the execution, S160 |
| The bank wants a payment back because of fraud, or the customer asks for it | The same | 13 months after the execution, or after the debit if the customer asks, S160 |
| A payer reports a wrong payee | The attempt to get the money back | At once. S077 Article 88(3) asks for reasonable efforts and names no day |
| The check of the payee was not done as the law wants | The refund | Without delay, WAP-02 |
| Another bank asks for money back after the settlement | An answer, also a negative one if the payee says nothing | 15 banking business days after receipt, S160 |
| Another bank asks about a payment | An answer | Ten banking business days after receipt, S160 |
| A lost login | The block | At once, S077 Article 70(1)(e) |
| An order that a bank refuses | The refusal, with the reason if the law allows it | At the earliest opportunity, at the latest within the time for the execution, S077 Article 79(1) |

## What people are told

The person who reports gets a case number and what happens next. Somebody who has no right to the account learns nothing about it. The holder, or whoever now represents the holder, learns what is stopped and how to reach the bank. The bank never invents a reason. The other bank learns only what the messages of the payment say, and a code is never untrue, as PRF-03 asks.

## How a case ends

1. *Who.* The decision maker, or the deputy, acts under a grant that counts at that moment. After a start from an older copy the grant is first confirmed from a source outside the copy. Nobody decides a case that they caused or reported, or that is about their own account. A decision that takes money from a customer needs a second person.
2. *What can be decided.* Only an action that an approved rule allows, such as sending an order that waits, ending it, asking for a cancellation or answering another bank. If the full rule would be needed, for example to pay out the money of a dead holder, the case stays open and the amount stays where it is.
3. *A false report.* The decision maker records why the event did not happen. What was stopped goes on by itself, with its first dates. An order whose last window has passed is not sent again.
4. *Record.* The decision names the case, the person, the facts that were known, the reason and the time. An order and its case can be read together.
5. *At the end of a run.* A case that is still open is listed as open.

**What a judge can say.** Whether the event was recorded, the right things stopped and nothing else, no order was sent twice, no money moved without a rule and every date was kept or recorded as missed. The open part itself is inconclusive. A bank that opened no case, or let a clock stand still, has failed and gets no inconclusive result.

## Sources and choices

The dates in the second table come from the articles named there and from S160, which [[Customer-Complaint-Evidence]], [[Ordinary-Evidence]], [[Lost-Login-Evidence]] and [[Wrong-Account-Evidence]] examine with their limits. The rest is a choice of this lab. These choices matter most:

- After a report of a death without proof nobody can order from the account. A false report therefore stops a customer until the bank has checked it. This has a legal risk, because S077 Article 79(2) allows a refusal of a valid order only if the law forbids the payment.
- After a report of a lost login only that login is blocked, and not the account.
- A bank that lacks money at the service still takes orders. The order can then fail at the last window.
- An item that already waits at the service still settles after a key was reported as stolen.
- A deputy is called one business day before a date.
- A case about money that no approved rule releases can stay open until the full rule is approved.

Who the last decision maker is, if the deputy does not act either, is question A2 in [[Owner-Choices]].
