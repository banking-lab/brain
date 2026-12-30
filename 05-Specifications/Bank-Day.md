# The bank's books, its day and its money

Research draft · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These rules say in which accounts BE and FR book an ordinary euro payment between them, how the books are compared with the service, how a day starts and is checked, and how a bank knows whether it has enough money at the service. [[Ordinary-Transfers]] and [[Payment-Checks]] decide when money moves. This note decides nothing about a payment. Public cases are in [[Bank-Day-Cases]]. Everything is simulated.

**What this set leaves to others.** These points are drafts in other notes and not part of an approval of this set:

- MA, instant payments and payments through FR, with their accounts and money, in [[Bank-Own-Accounts]], [[Settlement-Money]] and [[Corridor-Basics]]. The accounts for them stay at zero here
- who finally bears an amount that the bank gave back, a payout to a former holder and money for a public fund, in [[Bank-Own-Accounts]]
- a correction that takes money from a customer or a former holder, in [[Account-Lifecycle]]
- asking for more money and what a customer hears about a shortage, in [[Settlement-Money]]
- the handover between shifts, the check of a month or a year and a statement that can never be supplied, in [[Operating-Day]]
- the opening of a bank, a closed bank and a bank that comes back from an older copy, in [[Bank-Installation]].

If such a point occurs and its draft is not approved, the case goes to REVIEW. An assigned person decides and records the reasons, nothing is booked on a guess, and every time limit goes on running.

**Words.**

- The *service* is the ordinary service of [[Clearing-Settlement]]. *Open day*, *position* and *funding event* mean what that note says. *Payable*, *suspense*, *sent* and *held* mean what [[Ordinary-Transfers]] says.
- A *day of the books* is every calendar day in the time of the bank, from midnight up to the next midnight, also a closed day. The first one is the day of the first booking.
- A *cut* is the state of the books at the end of such a day. It holds every booking with a time before midnight and none from midnight on.
- An *item* is one amount that is still open in an account of the bank, with its payment or case, its age and its owner.
- The *close operator* prepares the check of a cut. The *reviewer* accepts it or sends it back. The *last decision maker* is the person whom the bank has named in writing for decisions that nobody else could take.

**People.** Before the bank opens it declares by name who may start a day, who may be close operator and who may be reviewer, with at least two people for each task. One person can stand on several lists, but the close operator and the reviewer of one cut are two different people. The reviewer has also proposed no correction and confirmed no first money that is part of this cut. None of them is an administrator. The last decision maker has neither prepared nor reviewed the cut on which they decide. These people may read balances, items, dated steps and the statements of the service for their task. That gives no right to book, to decide about a payment or to see why an item is restricted. For such an item they see its amount and age and a case number that explains nothing.

## The accounts

Each bank has these accounts, in EUR. Debits and credits stand as [[Customer-Accounts]] says.

| Account | Usual side | What it holds |
|---|---|---|
| Accounts of customers | Credit | What the bank owes its customers |
| Settlement account | Debit | The bank's money at the service. The approved rules call it settlement asset |
| Payable | Credit | Payments that are debited from the payer and not yet booked as settled or rejected |
| Suspense | Credit | Money that arrived and cannot be credited or sent back yet |
| Owed to former holders | Credit | Money that belongs to somebody whose account is closed (ACC-26) |
| Exposure | Debit | Money that the bank gave a customer before it is known who bears it |
| Simulated funding | Either | The other side of money that enters the lab |

**Usual bookings.** The rule that is named decides whether and when. This table only shows the accounts.

| Step | Debit | Credit |
|---|---|---|
| Opening position or later funding event (BOK-03) | Settlement account | Simulated funding |
| First money of a customer (BOK-03) | Simulated funding | Customer |
| Sending (SCT-03) | Customer | Payable |
| Settlement at the payer's bank (SCT-05) | Payable | Settlement account |
| Settlement at the payee's bank (SCT-05, SCT-06, CHK-10) | Settlement account | Customer. If the rule says so, suspense or owed to former holders |
| Money leaves suspense for the payee (CHK-10) | Suspense | Customer or owed to former holders |
| Rejection or cancellation (SCT-04) | Payable | Customer or owed to former holders |
| The payer gets the money back while the result is open, or for a payment that was not authorised (SCT-18, EXC-07) | Exposure | Customer or owed to former holders |
| A rejection is proven after that (SCT-18) | Payable | Exposure |
| A Return settles, at the bank that sent it (SCT-06) | Suspense | Settlement account |
| A Return settles, at the payer's bank (SCT-06) | Settlement account | Exposure for this payment first, then customer or owed to former holders. What no rule can apply goes to suspense |
| A rejection was false and the item settled (SCT-18) | Exposure | Settlement account |

A hold books nothing. It only lowers what the customer can use (ACC-02).

## Rules

| Rule | Condition | Action and result |
|---|---|---|
| BOK-01 | A step books money | Every line names one account from **The accounts** at this bank and the payment, event or case to which it belongs. Debits equal credits. If one of this is not so, the whole step does not happen, so nothing is booked, sent or shown as done. Open a case and alert operations at once. A duty behind the step keeps its time limit. |
| BOK-02 | A line touches the payable, suspense, money owed to a former holder or an exposure | Name the one item that it opens, raises or lowers. No item falls below zero. Two items never cancel each other, also not with equal amounts, unless an approved rule names both. SCT-18 does so for the payable and the exposure of one payment. Follow **Items and corrections**. |
| BOK-03 | Money enters the lab | Only an opening position, a funding event or the first money of a customer brings money in. Follow **First money**. |
| BOK-04 | A cut is compared | Make every comparison in **What must agree**. Never book a line only to make two numbers equal. |
| BOK-05 | An open day begins | One of the declared people goes through **Start of the day** and records each answer by 10:00. Nothing waits for it. |
| BOK-06 | A day of the books ends | Freeze the cut without a person and follow **Check of a cut**. |
| BOK-07 | The check of a cut finds a difference, lacks a statement or is late | Follow **If a check does not succeed**. |
| BOK-08 | An approved rule gives a step of the bank a last time | Enter the step in the list of dated steps when the rule starts to run. Follow **Dated steps**. |
| BOK-09 | A booking changes the settlement account, the payable or suspense, or a hold for an ordinary order begins or ends | Work out the *free money* anew in the same step. It is the settlement account, less all open payables, less all of suspense, less the holds of accepted orders that can still be sent. Money that is only expected never counts. The result can be below zero. |
| BOK-10 | The free money falls below the low mark, or a bank has no low mark | Alert operations. Follow **Enough money**. No order is refused, held back or stopped for this reason, and no product is closed. |

## Items and corrections

- The balance of each account in BOK-02 is the sum of its open items. The bank can list them at any time.
- *More than the item.* The rule of the payment says who gets the rest. Only what no rule gives to anybody goes to suspense, as an item of its own with an owner (EXC-01).
- *An exposure stays.* After a settlement it stays open. Time, the end of a day or a restart ends no item.
- *A mistake.* A booked entry is never changed or deleted. A wrong booking is a discrepancy under REC-07. A correction is a new entry that names the wrong one. One assigned person proposes it, another confirms it from the evidence, and the service of the bank books it once. The person who confirms can be the reviewer, but not of a cut whose difference this person has explained as close operator.
- *Against a customer.* A correction that would take money from a customer or a former holder is not made under this set. The case goes to REVIEW, and until a decision the difference stays an item with an owner.
- *A booking that is only late.* If the bank missed a booking that a rule demands, it makes that booking once under that rule. This is no correction.

## First money

1. All accounts of a new bank start at zero. So there is no opening balance that somebody could get wrong, and the first check starts from zero.
2. *At the service.* The run declares the opening position and each funding event. The books follow when the service has proven the event, once for each ID. No person books it. The proof is the statement or the notice of the service. An event that is declared and not proven is no money.
3. *At a customer.* An open account can get first money once, before or after the opening of the bank. The run declares the ID, the account, the amount and the time. Two people whom the bank has assigned to this confirm it, one after the other. Neither is an administrator. The service of the bank then books it. A second amount for the same account, or the same ID with other content, is refused and recorded.
4. *Independent look.* These two confirmations, and for the settlement account the proof of the service, are the independent approval of the first balances. The reviewer of the first cut compares them with what the run declared.

## What must agree

| Compared | Must equal | If not |
|---|---|---|
| All debits | All credits | BOK-01 was broken. An incident is opened at once |
| Settlement account | The position that the service states for the same cut, after the lines that the bank has not booked yet | Name each such line. What is left is a difference |
| Each entry of the settlement account since the last proven cut | Exactly one line of the service with the same settlement or event ID and amount, and the other way round | One without a partner is a difference, even if the totals agree |
| Payable, suspense, owed to former holders and exposure | Each the sum of its items | Stop further bookings on the item concerned, alert operations at once and open a case. If nobody can tell which item it is, this holds for the whole account |
| Each item of the payable | One payment that was sent and whose result is not booked | A difference |
| Each hold | One order that is accepted and not sent, or one that has ended and whose money an approved rule still holds. The usable money of the account follows from this (ACC-02) | A difference |

A stop on an item delays the booking and no duty. If a rule demands a credit for a customer on that day, the last decision maker decides at once how the customer gets it.

## Start of the day

1. *Calendar and clock.* Is today an open day of the service, does the calendar reach far enough for all open payments, and is the clock healthy?
2. *Version.* Is exactly one version of the configuration in force, and does a new one start today?
3. *Links.* Do the service and the identity provider of the bank answer?
4. *Cuts.* Which cuts have no accepted result yet, and which are not proven?
5. *Items.* Which dated steps are overdue, which end today, and which item has no owner?
6. *Names.* Was every customer compared with the freeze lists as SUS-01 asks, and is each alert settled or in the hands of compliance?
7. *People.* Can a second operator, a close operator, a reviewer and somebody from compliance be reached until the next start, and does each alert have a recipient?
8. *Money.* Is the free money at or above the low mark?

A bad answer, or a question that nobody can answer, becomes an item with an owner. If nobody has recorded all answers by 10:00, the missing start is an overdue item under OPS-03 and ends when the answers are recorded. The start is a check and no gate. Payments, credits, refunds, notices and time limits go on before it, and it approves nothing.

## Check of a cut

1. *Freeze.* A booking belongs to the day on which it was booked. A message that arrived before midnight and was booked later is named in the earlier cut as on its way. If the system was down at midnight, it freezes the cut after the restart from the times of the bookings.
2. *Statement.* Directly after each midnight, also after a closed day, the service sends each bank a statement without being asked. It holds the position at the start and at the end of the day, and in between each settlement and funding event with its ID, amount and time. It never shows the position or an item of the other bank. If it has not arrived at 01:00, the bank asks for it once and alerts operations, and asks again at the start of each open day until it is there. This statement adds to [[Clearing-Settlement]] and changes no position.
3. *Compare.* The program makes the comparisons of BOK-04 as soon as the statement is there, starting from the last proven cut. What it finds goes on under BOK-07 at once and does not wait for a person.
4. *Result.* The close operator looks at the comparisons and all open items and proposes a result. The reviewer looks at the evidence and accepts it or sends it back.

| Result | Meaning | Is the cut proven? |
|---|---|---|
| Agreed | Every comparison was made, and named items on their way explain every difference | Yes |
| With differences | Every comparison was made. What nobody can explain yet is an open case | Yes |
| Not proven | A statement since the last proven cut, or another record that a comparison needs, is missing or cannot be read | No |

5. *By when.* The result is accepted by the end of the next open day. The cuts of closed days are due on that day too, each for itself and in their order.
6. *Later.* A cut and its accepted result are never changed. What is learned afterwards is a linked addition. A cut that is not proven stays an item. It ends when the cut gets another result, or when a later cut is proven, because that one covers every entry since the last proven cut.

## If a check does not succeed

- *A line of the service that the bank has not booked.* The bank asks for the item at once. For a payment or Return that it sent, SCT-21 or SCT-06 applies. For money that arrived, it asks the service to repeat its notice under CLR-06 and then credits it at once under SCT-05 or SCT-06, with the day of the settlement as value date. So money that the bank never heard of is found after the first midnight.
- *An entry without a line of the service.* It is a discrepancy under REC-07 with an owner on the same day. Ask the service. Nothing is reversed automatically.
- *Any other difference.* It becomes a case with an owner on the same day. No amount is too small.
- *No statement.* Make the comparisons that do not need it. On its due day the cut gets the result *not proven*. The bank assigns it again on each open day until it ends.
- *Late.* A cut without an accepted result on its due day is an overdue item under OPS-03.
- *Three open days later.* If a cut is still not proven at the end of the third open day after its due day, the last decision maker decides by the end of the next open day whether the bank goes on accepting orders. The decision and its reasons are recorded. The bank carries out a stop with a new version of its configuration (CFG-01, CFG-02). Payments that were already accepted follow their own rules.

Apart from the stop on an item, nothing waits for a result. Payments, refunds and messages to customers go on.

## Dated steps

Each entry names the rule, the order or case, the last time and the owner. The program makes it. Its owner sees it at the start of the last open day on which the step can be done, or at once if it arises later. If the last time passes and the step is not done, it is an overdue item under OPS-03, unless its own rule already raises that alert. Doing the step, or the end of the order or case, ends the entry.

The rule that owns the step decides about its time. The list moves no time limit. A missing or wrong entry excuses nothing and is a difference that gets a case. After a restart the program makes the list again from the open orders, items and cases and compares it with the old one.

For this payment these steps are in the list:

| Step | Rule |
|---|---|
| Last window of an order, and the decisions before it | SCT-03, CHK-05 to CHK-08 |
| Questions about a missing result, the case at B and the alert 24 hours later | SCT-21, SCT-07, REC-08 |
| Last window of a Return | SCT-06, SCT-12 |
| Settling a name alert, asking the authority again, and the decision about a sign of crime money | CHK-03, CHK-04, CHK-10 to CHK-12 |
| Daily comparison of customers with the freeze lists | SUS-01 |
| Inquiry about money that nobody can match | EXC-01 |
| Refund of a payment that the payer did not authorise | EXC-07 |
| Notice of a refusal | SCT-13, CHK-09 |
| Statement, result of a cut and the look of the last decision maker | BOK-06, BOK-07 |

An entry about a suspicion, a report or an opposition is seen only by compliance. The common list shows a case number and its next time. Even this shows nobody the customer or the reason.

## Enough money

1. *The low mark.* Before a bank opens, one person whom it has assigned proposes an amount in EUR of zero or more, and another confirms it. It can be replaced later in the same way, from that moment on. A bank without a low mark has an overdue item from its opening on, and a test that needs the mark is inconclusive.
2. *The alert.* One alert is raised when the free money falls below the low mark. It ends when the free money is at the mark or above it. A new fall raises a new alert. It is information for the bank. It is no event that stops the release or takes a customer's order away.
3. *Orders go on.* The bank accepts and sends an order also without enough money. The service lets it wait or rejects it on its last window (CLR-02), and SCT-04 gives the payer the money back once.
4. *More money.* It comes only through a declared funding event. No person moves money by hand, and no customer's money is used in its place.
5. *A run that does not test a shortage* declares for each bank an opening position that is at least the low mark plus everything that this bank is to send in the run. A run that tests a rejection for lack of money declares less and says so.

## Sources and choices

These rules are a design of this lab. No law on the accounts, the closing of books or the liquidity of a bank was searched for them, and nothing here shows that a real bank could keep its books in this way. The duties towards customers stand in the approved rules that are named. These points are choices:

- separate accounts for payables, suspense, former holders and exposures
- a check of every calendar day, by two people, by the end of the next open day
- to go on with payments while a check is late or finds a difference, and to stop only the item concerned
- a statement of the service after every midnight. [[Clearing-Settlement]] does not have it
- the times 10:00 and 01:00, and the three open days until the last decision maker looks at it
- first money once for each customer, confirmed by two people
- to accept orders although the bank lacks money at the service. The payer is then told late that the payment failed. This has a legal risk, because S077 Article 89 makes the payer's bank answer for a payment that is not carried out
- to subtract all of suspense from the free money, although a Return needs it only when it settles.
