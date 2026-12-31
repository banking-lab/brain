# The bank's books, its day and its money

Research draft · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These rules say in which accounts BE and FR book an ordinary euro payment between them, how the books are compared with the service, how a day starts and is checked, and how a bank knows whether it has enough money at the service. [[Ordinary-Transfers]] and [[Payment-Checks]] decide when money moves. This note decides nothing about a payment. Public cases are in [[Bank-Day-Cases]]. Everything is simulated.

**What this set leaves to others.** These points are drafts in other notes and not part of an approval of this set:

- MA, instant payments and payments through FR, with their accounts and money, in [[Bank-Own-Accounts]], [[Settlement-Money]] and [[Corridor-Basics]]. The accounts for them stay at zero here
- who finally bears an amount that the bank gave back, a payout to a former holder and money for a public fund, in [[Bank-Own-Accounts]]
- a correction that takes money from a customer or a former holder, in [[Account-Lifecycle]]
- asking for more money, in [[Settlement-Money]]
- the handover between shifts, the check of a month or a year and a statement that can never be supplied, in [[Operating-Day]]
- the opening of a bank, a closed bank and a bank that comes back from an older copy, in [[Bank-Installation]].

If such a point occurs and its draft is not approved, the case goes to REVIEW. An assigned person decides and records the reasons, nothing is booked on a guess, and every time limit goes on running.

**Words.**

- The *service* is the ordinary service of [[Clearing-Settlement]]. *Open day*, *position* and *funding event* mean what that note says. *Payable*, *suspense*, *sent* and *held* mean what [[Ordinary-Transfers]] says.
- A *day of the books* is every calendar day in the time of the bank, from midnight up to the next midnight, also a closed day. The first one is the day of the first booking.
- A *cut* is the state of the books at the end of such a day. It holds every booking with a time before midnight and none from midnight on.
- An *item* is one amount that is still open in an account of the bank, with its payment or case, its age and its owner.
- The *close operator* prepares the check of a cut. The *reviewer* accepts it or sends it back. The *last decision maker* is the person whom the bank has named in writing, with a deputy, for decisions that nobody else could take. At most one of the two takes part in the check of a cut.

**People.** Before the bank opens it declares by name who may start a day, who may be close operator and who may be reviewer, with at least two people for each task. One person can stand on several lists, but the close operator and the reviewer of one cut are two different people. The reviewer has also proposed no correction and confirmed no first money that is part of this cut. None of them is an administrator. The last decision maker has neither prepared nor reviewed the cut on which they decide. Otherwise the deputy decides. These people may read balances, items, dated steps and the statements of the service for their task. That gives no right to book, to decide about a payment or to see why an item is restricted. For such an item they see its amount and age and a case number that explains nothing.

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
| Money leaves suspense because its rule can now be applied (CHK-10, SCT-06, EXC-01) | Suspense | Customer or owed to former holders. A Return first ends an exposure for this payment |
| Rejection or cancellation (SCT-04) | Payable | Customer or owed to former holders |
| The payer gets the money back while the result is open, or for a payment that was not authorised (SCT-18, EXC-07) | Exposure | Customer or owed to former holders |
| A rejection is proven after that, or that the instruction never left and can no longer leave (SCT-18) | Payable | Exposure |
| A Return settles, at the bank that sent it (SCT-06) | Suspense | Settlement account |
| A Return settles, at the payer's bank (SCT-06) | Settlement account | Exposure for this payment first, then customer or owed to former holders. What no rule can apply goes to suspense |
| A rejection was false and the item settled (SCT-18) | Exposure | Settlement account |
| A credit is due and its item is stopped (**A doubtful item**) | Exposure | Customer or owed to former holders |
| That case is settled (**A doubtful item**) | Payable or suspense | Exposure |

A hold books nothing. It only lowers what the customer can use (ACC-02).

## Rules

| Rule | Condition | Action and result |
|---|---|---|
| BOK-01 | A step books money | Every line names one account from **The accounts** at this bank and the payment, event or case to which it belongs. Debits equal credits. If any of this is not so, the whole step does not happen, so nothing is booked, sent or shown as done. Open a case and alert operations at once. A duty behind the step keeps its time limit. |
| BOK-02 | A line touches the payable, suspense, money owed to a former holder or an exposure | Name the one item that it opens, raises or lowers. No item falls below zero. Two items never cancel each other, also not with equal amounts, unless an approved rule or **A doubtful item** names both. SCT-18 does so for the payable and the exposure of one payment. Follow **Items and corrections**. |
| BOK-03 | Money enters the lab | Only an opening position, a funding event or the first money of a customer brings money in. Follow **First money**. |
| BOK-04 | A cut is compared | Make every comparison in **What must agree**. Never book a line only to make two numbers equal. |
| BOK-05 | An open day begins | One of the declared people goes through **Start of the day** and records each answer by 10:00. Nothing waits for it. |
| BOK-06 | A day of the books ends | Freeze the cut without a person and follow **Check of a cut**. |
| BOK-07 | The check of a cut finds a difference, lacks a statement or is late | Follow **If a check does not succeed**. |
| BOK-08 | An approved rule gives a step of the bank a last time | Enter the step in the list of dated steps when the rule starts to run. Follow **Dated steps**. |
| BOK-09 | A booking changes the settlement account, the payable or suspense, a hold for an ordinary order begins or ends, or an order with a hold can no longer be sent | Work out the *free money* anew in the same step. It is the settlement account, less all open payables, less all of suspense, less the holds of accepted orders that can still be sent. Money that is only expected never counts. The result can be below zero. It follows the books, so a wrong entry makes it wrong until the correction is booked. |
| BOK-10 | The free money is below the low mark, or a bank has no low mark | Alert operations. Follow **Enough money**. No order is refused, held back or stopped for this reason, and no product is closed. |

## Items and corrections

- The balance of each account in BOK-02 is the sum of its open items. The bank can list them at any time.
- *More than the item.* The rule of the payment says who gets the rest. Only what no rule gives to anybody goes to suspense, as an item of its own with an owner (EXC-01).
- *An exposure stays.* After a settlement it stays open. Time, the end of a day or a restart ends no item.
- *A mistake.* A booked entry is never changed or deleted. A wrong booking is a discrepancy under REC-07. A correction is a new entry that names the wrong one. One assigned person proposes it, another confirms it from the evidence, and the service of the bank books it once. The reviewer can confirm it. Whoever explained the difference as close operator cannot. If the correction is in favour of a customer, the time limits of the rule for that customer go on running.
- *Against a customer.* A correction that would take money from a customer or a former holder is not made under this set. The case goes to REVIEW, and until a decision the difference stays an item with an owner.
- *A booking that is only late.* If the bank missed a booking that a rule demands, it makes that booking once under that rule. This is no correction.

## First money

1. All accounts of a new bank start at zero. So there is no opening balance that somebody could get wrong, and the first check starts from zero.
2. *At the service.* The run declares the opening position and each funding event. The service sends the bank a notice with the ID, the amount and the time as soon as it has added one, and repeats it until the delivery is proven. The books follow this notice, or the statement if it comes first, once for each ID. No person books it. An event that is declared and not proven is no money. This notice adds to [[Clearing-Settlement]] and changes no position.
3. *At a customer.* An open account can get first money once, before or after the opening of the bank. The run declares the ID, the account, the amount and the time. Two people whom the bank has assigned to this confirm it, one after the other. Neither is an administrator. The service of the bank then books it. A second amount for the same account, or the same ID with other content, is refused and recorded.
4. *Independent look.* These two confirmations, and for the settlement account the proof of the service, count in this lab as the independent approval of the first balances. The reviewer of the first cut compares them with what the run declared.

## What must agree

| Compared | Must equal | If not |
|---|---|---|
| All debits | All credits | BOK-01 was broken. An incident is opened at once |
| Settlement account | The position that the service states for the same cut, once the lines that the bank has not booked yet are taken into account | Name each such line. What is left is a difference |
| Each entry of the settlement account since the last proven cut | Exactly one line of the service with the same direction, amount and settlement or event ID, and the other way round | One without a partner is a difference, even if the totals agree |
| Payable, suspense, owed to former holders and exposure | Each the sum of its items | Alert operations at once and open a case. **A doubtful item** applies |
| Each item of the payable | One payment that was sent and whose result is not booked | A difference |
| Each hold | One order that is accepted and not sent, or one that has ended and whose money an approved rule still holds. The usable money of the account follows from the holds and from the amounts that ACC-02 treats as set apart | A difference |

A line or an entry that an earlier cut has named as open stays in the comparison until it has its partner. A wrong entry and the correction that names it are partners of each other.

**A doubtful item.** If it is known which item may be wrong, nothing is booked on it until the case is settled. All other items go on. If it is not known, nothing is stopped, because each booking still names its own item and none can fall below zero. A credit that a rule demands for a customer or a former holder never waits. If its item in the payable or in suspense is stopped, debit exposure in place of the item and make the credit on time. If the stopped item is an exposure and a Return settles, the money goes to suspense until the case is settled. When the case is settled, the item ends once against that exposure.

## Start of the day

1. *Calendar and clock.* Is today an open day of the service, does the calendar reach far enough for all open payments, and is the clock healthy?
2. *Version.* Is exactly one version of the configuration in force, and does a new one start today?
3. *Links.* Do the service and the identity provider of the bank answer?
4. *Cuts.* Which cuts have no accepted result yet, and which are not proven?
5. *Items.* Which dated steps are overdue, which end today, and which item has no owner?
6. *Names.* Was every customer compared with the freeze lists as SUS-01 asks, and is every alert still within its time? Compliance answers yes or no and names nobody.
7. *People.* Can a second operator, a close operator, a reviewer, the last decision maker or the deputy, and somebody from compliance be reached until the next start, and does each alert have a recipient?
8. *Money.* Is the free money at or above the low mark?

A bad answer, or a question that nobody can answer, becomes an item with an owner. If nobody has recorded all answers by 10:00, the missing start is an overdue item under OPS-03 and ends when the answers are recorded. The start is a check and no gate. Payments, credits, refunds, notices and time limits go on before it, and it approves nothing.

## Check of a cut

1. *Freeze.* A booking belongs to the day on which it was booked. A message that arrived before midnight and was booked later is named in the earlier cut as on its way. If the system was down at midnight, the program freezes the cut after the restart from the times of the bookings.
2. *Statement.* At every midnight, also of a closed day, the service makes a statement for each bank and sends it by 00:15 until the delivery is proven. The statements of a bank are numbered without a gap, and each starts where the one before ended. It holds the first and the last position and each settlement and funding event in between with its direction, ID, amount and time, and for a payment or Return also the references of the item and of the original. It holds no name, no account number and nothing about the other bank's position. If it, or an earlier number, is not there at 00:30, the program asks for it and alerts operations. The question follows the **Outgoing inquiry sequence** in [[Message-Contracts]]. The program repeats it with the same ID every 30 minutes until its delivery is proven, and after that the assigned operator decides on the next one. The service can send more statements during the day. This statement adds to [[Clearing-Settlement]] and changes no position.
3. *Compare.* The program makes the comparisons of BOK-04 as soon as the statement is there, starting from the last proven cut. What it finds goes on under BOK-07 at once and does not wait for a person.
4. *Result.* The close operator looks at the comparisons and all open items and proposes a result. The reviewer looks at the evidence and accepts it or sends it back.

| Result | Meaning | Is the cut proven? |
|---|---|---|
| Agreed | Every comparison was made, and named lines or messages on their way explain every difference. A line that contradicts a booked result never counts as on its way | Yes |
| With differences | Every comparison was made. What nobody can explain yet is an open case | Yes |
| Not proven | The statement for a day since the last proven cut, or another record that a comparison needs, is missing or cannot be read | No |

5. *By when.* The result is accepted by the end of the next open day. The cuts of closed days are due on that day too, each for itself and in their order.
6. *Later.* A cut and its accepted result are never changed. What is learned afterwards, also a second result for a cut that was not proven, is a linked addition, and the first result stays visible. A cut that is not proven stays an item with an owner until such a second result says *agreed* or *with differences*.

## If a check does not succeed

- *A line for a payment or Return that the bank sent.* The line alone books nothing. A question is due at once, in addition to the times of SCT-21, or for a Return of SCT-06. If an earlier question is proven to have arrived, the assigned operator gets the task at once.
- *A line for a payment that arrived.* The line proves that the bank has the money. If the payment is not booked one minute after the statement, for whatever reason, book the line once in suspense under its settlement ID with an owner. If the item has not come, ask the service to repeat its notice under CLR-06. If it had come and is isolated, nobody asks for it again, and its finding under MSG-09 goes on. When the item can be used, move the money from suspense as its own rule says, SCT-05 or SCT-06, after the check of CHK-10 and with the value date of that rule. The settlement account is not debited again. If the service says that it cannot deliver the item, or the item has not come by the end of the next open day after the arrival of the statement, EXC-01 applies from then on. In the second case the inquiry is due on the following open day. So money that the bank never heard of is found at the latest after the first midnight, and it always stands in an account.
- *A line for a Return that arrived.* The line names the original. If the full amount and the references match a payment of this bank whose settlement is booked, SCT-06 applies at once from the line, first to an exposure and then to the payer or former holder, with the value date of the original debit. The bank still asks for the notice, and when it comes it books nothing more. If something does not match, the Return goes to suspense like a payment, and SCT-06 says what follows if the original is not proven yet.
- *An entry without a line of the service.* It is a discrepancy under REC-07 with an owner on the same day. Ask the service. Nothing is reversed automatically.
- *Any other difference.* It becomes a case with an owner on the same day. No amount is too small.
- *No statement.* Make the comparisons that do not need it. On its due day the cut gets the result *not proven*. The bank assigns it again on each open day until it ends.
- *Late.* A cut without an accepted result on its due day is an overdue item under OPS-03.
- *Three open days later.* If a cut is still not proven, or still has no accepted result, at the end of the third open day after its due day, the last decision maker gets the case. By the end of the next open day this person records the cause, what is done about it and by whom, and looks at it again on each open day until the cut has ended. One decision covers all cuts with the same cause.

This set gives no right to refuse, stop or delay an order because of a check. Payments, refunds and messages to customers go on. Whether an administrator closes a product is a matter of [[Bank-Installation]].

## Dated steps

Each entry names the rule, the order or case, the last time and the owner. The program makes it. Its owner sees it at the start of the last open day on which the step can be done, or at once if it arises later or must be done at once. If the last time passes and the step is not done, it is an overdue item under OPS-03, unless its own rule already raises that alert. Doing the step, or the end of the order or case, ends the entry.

The rule that owns the step decides about its time. The list moves no time limit. A missing or wrong entry excuses nothing and is a difference that gets a case. After a restart the program makes the list again from the open orders, items and cases and compares it with the old one.

For this payment these steps are in the list:

| Step | Rule |
|---|---|
| Last window of an order, and the decisions before it | SCT-03, CHK-05 to CHK-08 |
| Questions about a missing result, the case at B and the alert 24 hours later | SCT-21, SCT-07, REC-08 |
| Last window of a Return | SCT-06, SCT-12 |
| Settling a name alert, asking the authority again, the decision about a sign of crime money, and the end of an opposition or of a stop on credited money | CHK-03 to CHK-07, CHK-10 to CHK-12 |
| Message to a payee whose money has arrived and cannot be credited yet | The text after CHK-12 |
| Daily comparison of customers with the freeze lists | SUS-01 |
| Inquiry about money that nobody can match | EXC-01 |
| Refund of a payment that the payer did not authorise | EXC-07 |
| Notice of a refusal | SCT-13, CHK-09 |
| Statement, result of a cut and the decision of the last decision maker | BOK-06, BOK-07 |

Only compliance sees an entry that comes from an alert on a name, a sign of crime money, a suspicion, a report or an opposition. The common list shows for it a case number and its next time, and neither the rule, the customer nor the reason. If somebody else must do a step for the same payment, such as a Return that waits, this person sees that step and the case number.

## Enough money

1. *The low mark.* Before a bank opens, one person whom it has assigned proposes an amount in EUR of zero or more, and another confirms it. It can be replaced later in the same way, from that moment on. A bank without a low mark has an overdue item from its opening on, and a test that needs the mark is inconclusive.
2. *The alert.* One alert is raised as soon as the free money is below the low mark, also because the mark was raised. It counts from the opening of the bank on. It ends when the free money is at the mark or above it, and a later fall raises a new one. It is only information for the bank.
3. *Orders go on.* The bank accepts and sends an order also without enough money. The service lets it wait or rejects it on its last window (CLR-02), and SCT-04 gives the payer the money back once. The bank then assesses at once under SCT-14 what else it owes. The payer is told the reason, that the bank had too little money at the service.
4. *More money.* It comes only through a declared funding event. No person moves money by hand, and no customer's money is used in its place.
5. *A run that does not test a shortage* declares for each bank an opening position that is at least the low mark plus everything that this bank is to send in the run. A run that tests a rejection for lack of money declares less and says so.

## Sources and choices

These rules are a design of this lab. No law on the accounts, the closing of books or the liquidity of a bank was searched for them, and nothing here shows that a real bank could keep its books in this way. The duties towards customers stand in approved rules, above all SCT-10 to SCT-14, CHK-10 to CHK-12 and EXC-07. These points are choices:

- separate accounts for payables, suspense, former holders and exposures
- a check of every calendar day, by two people, by the end of the next open day
- to go on with payments while a check is late or finds a difference, and to stop only an item that is known to be doubtful. A customer's credit is then booked against an exposure and does not wait
- a statement of the service after every midnight and a notice of the opening position and of each funding event. [[Clearing-Settlement]] has neither
- to book a payment that is proven only by a line of the statement in suspense until the item is there. This has a legal risk, because S077 Article 87(2) makes the money available to the payee at once after it has reached the bank. The bank does not know the payee yet
- to use a line of the statement for a Return whose original is known
- to ask about a payment as soon as a line of the statement names it, in addition to the times of SCT-21
- corrections by two people, and none that takes money from a customer
- to tell a payer that the bank had too little money at the service, because that is the true reason
- the times 10:00, 00:15 and 00:30, the 30 minutes, the one minute, and the three open days until the last decision maker looks at it
- first money once for each customer, confirmed by two people
- to accept orders although the bank lacks money at the service. This has a legal risk, because S077 Article 83(1) asks for the money at the payee's bank by the end of the next business day, and Article 89 makes the payer's bank answer for a failure, with charges and interest. To refuse such an order would also have a risk, because Article 79(2) forbids to refuse a valid order unless other law forbids it
- to subtract all of suspense from the free money, although a Return needs it only when it settles.
