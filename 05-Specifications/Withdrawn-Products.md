# Withdrawn products

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note says what happens to customers, orders and money when a bank takes a kind of payment away, closes a branch or must lower a limit soon. Nothing here is approved. Sources and limits are in [[Withdrawn-Product-Evidence]], and public cases in [[Withdrawn-Product-Cases]].

**The main idea.** A bank has one switch for a product, but its contracts change one customer at a time. So the product ends in two steps. On the *day* it ends for the customers who agreed. The switch in CFG-02 goes off only later, when nobody needs the route any more. In between, open payments finish, money can go back, and the bank can pay out what it owes.

**Which rule comes first.** INF-02 and **Changes** in [[Customer-Information]] own the notice and the consent. [[Ending-Accounts]] owns the end of an account. [[Stopped-Payments]] stops one payment and [[Lost-Logins]] one login. A bank that closes as a whole follows **While a bank is closed** in [[Bank-Installation]]. A bank that ends its link to a service or its account at FR is question 75 in [[Owner-Choices]].

**Words.** A *product* is one of the kinds of payment that question 76 names, and sending and receiving count as two. The *day* is the day from whose first moment the product no longer belongs to the contract of a customer. To *keep* the product means that the old terms go on for this account, as INF-02 says. *Months* and closed days are counted as in [[Counting-Periods]]. The *last decision maker* is the one of **When the rules leave a doubt** in [[Account-Lifecycle]].

| Rule | Condition | Proposed decision |
|---|---|---|
| PRD-01 | A bank wants to withdraw a product | Test it with **What can be withdrawn** and decide under **The decision**. |
| PRD-02 | The withdrawal is decided | Tell customers and other banks under **Telling everybody**. |
| PRD-03 | A customer rejects the change, stays silent without an agreed clause, or was not reached | This account keeps the product. Follow **Accounts that keep the product**. |
| PRD-04 | The day comes | Refuse new orders of the accounts that lost the product. Follow **On the day**. |
| PRD-05 | The day has passed | Finish what is open before the switch goes off. Follow **Until the switch goes off**. |
| PRD-06 | A product, or a high amount, is a danger now | Follow **An emergency**. It never becomes a withdrawal by itself. |
| PRD-07 | The bank wants a lower limit of its own | Follow **A lower limit**. |
| PRD-08 | A branch is to close, or cannot open | Follow **A branch**. |
| PRD-09 | A product comes, or comes back | Follow **A new product**. |

## What can be withdrawn

| Product | BE and FR | MA |
|---|---|---|
| Local payments | No. They belong to the basic account | Yes, with notice. No law against it was found in the texts read |
| Ordinary euro payments between BE and FR | No. A basic account must be able to make transfers, and a bank that can be reached for transfers at home must be reachable from the whole Union | Not offered |
| Instant euro payments | No, as long as the bank offers ordinary ones. That covers sending, receiving and each way to order | Not offered |
| International payments | Yes, with notice | Yes, with notice |

1. The table speaks of the bank as a whole. No holder loses a product that the law gives to the kind of account that they have.
2. FR's work as the bank between BE and MA is no product for its customers. A withdrawal at FR leaves it untouched, and the proposal says so. If the software has only one switch for both, the withdrawal waits.
3. *The last way out.* For some holders the product is the only way to move money to another bank. They keep the right to one last payment of the whole balance, see **Until the switch goes off**. The lab has no cash.

## The decision

1. The last decision maker of the bank decides. The proposal names the product and direction, the day, the reason, the number of accounts that use it, the accounts with no other use, and what replaces it. A person who prepared it does not decide.
2. *The day* follows a business day of the bank and is one itself. So nobody has to answer on a closed day.
3. *One owner.* One named person follows the withdrawal until the switch is off, and every open item on the list has a date in [[Operating-Day]].
4. *Before the day* the bank lists each account with one of three states: agreed, keeps the product, or not reached. An account without a state counts as one that keeps it. An administrator who proposes the new version under SYS-02 attaches this list, and the one who approves it checks it. Without the list there is no approval.
5. *No new contracts.* From the decision the bank offers the product to no new customer. At MA it opens no account at a distance whose first money must come from abroad if receiving is to end.

## Telling everybody

1. *Each holder* of an account that may use the product gets the notice of INF-02 at least two months before the day. That includes accounts that never used it. The notice adds four things to **Changes**: which orders still run, which payments remain, how to take out the balance for free, and what happens without an answer.
2. *Running foreign contracts.* The notice asks holders who received money from abroad in the last thirteen months whether more is due. A holder at MA who shows a contract that was made before the notice keeps receiving until its last payment, but at most twelve months after the day. MAD-04 and MAD-13 oblige an exporter to bring this money home. Thirteen and twelve months are proposed values.
3. *An agent* learns that the product ends if the mandate covers it. An agent can neither agree nor reject, unless the power names this, because **What a power covers** in [[Account-Mandates]] does not.
4. *A company* answers through those who may bind it.
5. *A holder who died or lost control.* The notice goes to the person whom [[Account-Holder-Events]] or [[Joint-Account-Events]] names. The day for this account is then at least two months after that person got it. Until then the account keeps the product.
6. *The other banks* get the day and the direction by the second path that SYS-09 confirmed, at least one month before. They stop taking orders that would arrive after the end of receipt, and tell a payer so before the order. They change no contract of their own customers for it.

## Accounts that keep the product

1. *Reject.* The product goes on for this account with all its terms. On a joint account one holder's no is enough, as INF-02 says.
2. *Silence.* It counts as a yes only under the conditions of INF-02. Without an agreed clause a silent account keeps the product.
3. *Not reached.* The account keeps it, and **How it reaches the customer** in [[Customer-Information]] says how to go on looking.
4. *What the bank can do then.* It may ask each of these holders again, at most once every six months. The new question names a new day, again at least two months later. It may offer something in exchange, but no pressure. It may instead give the withdrawal up.
5. *Ending the account.* The bank may use reason 5 of END-02 only if the account made no payment with the product in the last twelve months, or if more than twelve months have passed since the day. It first offers to go on with the account without the product. A basic account never ends for this, because END-03 has no such ground. A bill in France would forbid this reason, so FR checks the law before each such letter.
6. As long as one account keeps the product, the switch stays on. This is the price of a no, and question 100 in [[Owner-Choices]] asks whether the owner wants it.

## On the day

1. *New orders* of an account that lost the product are refused before a hold. The payer learns that the product has ended since that day and which payments remain. The bank never sends the order in another way. **Refusal** in [[Customer-Information]] applies.
2. *Accepted orders go on.* An order that the bank received before the day keeps its terms, also if it is sent later. It has not lost its product, so CFG-04 does not cancel it. An order that was placed before the day but counts as received later, such as one after the cut-off, goes on too.
3. *Several signatures.* The order is received with the last one. If that comes on the day or later, the order is refused and everybody who signed is told. The bank says this at the first signature once the day is known.
4. *Incoming money* for an account that lost receiving is still credited while the switch is on.
5. *Settings.* Limits, choices and powers for the product stay in the record and have no effect.
6. *The account goes on.* Little or no use is no reason to end it. The bank writes once a year to a holder who used only this product, and says how to close the account and take out the money. The clocks of [[Dormant-Accounts]] run on, because the holder can still act. Before money of such an account goes to a public fund, compliance checks that these letters went out. If one is missing, DRM-04 waits.

## Until the switch goes off

While the switch is on, the bank itself may still use the product for:

- every order and result that is open, and each question about it
- a return, a positive answer to a recall, and money that came back
- money that it owes: a payout of an account that ends, to a former holder under ACC-26, or to a creditor
- one last payment of the whole balance, ordered by a holder who has no other way to another bank

The last payment can be ordered until the switch goes off. It is an order like any other, with its checks, limits and exchange rules. A limit does not split it: the holder may raise an own limit for it.

The owner of the withdrawal can propose to turn the switch off when no account keeps the product, no order, return or payout is open, and every holder with a right to a last payment has used it, refused it or not answered within six months after a second letter. Two administrators then do it under SYS-02. If a holder did not answer, the letter of point 6 above goes on, and the last decision maker opens the route again for this payment when they come.

*The link* stays on longer than the switch. A recall for fraud can come 13 months after a payment. So the bank must be able to receive, answer and send money back for at least 14 months after its last payment with this product. For the two euro services flags do not stop money that goes back. For an international payment the bank sends such money by the route of COR-01, and turns the switch on for that one item if it must.

## An emergency

An attack, a fault or a wave of fraud can make it necessary to act today. That is no change of the contract. The customers still have a right to the product.

1. *Stop a product.* One administrator can suspend it at once under SYS-02. The reason is recorded.
2. *Or lower the highest amount.* Two administrators can set an emergency limit at once, if the contract names this step and facts show a danger to the safety of the logins or a wave of payments that nobody ordered. It covers every order by login, ordinary, instant and international alike, so that no bank makes instant payments worse than ordinary ones. An order at a branch with a proven identity stays possible up to the old limit. This limit is a proposal: the law read allows a bank to block a means of payment for such reasons, and a lower limit does less.
3. *Tell.* The bank tells all customers on the same day what stopped, since when and what they can use. It keeps back only what would help the attacker. An order that is refused meanwhile gets the notice of INF-06.
4. *Orders already accepted* are not cancelled. A suspension is no lost route in CFG-04. An ordinary order waits, and is sent if the stop ends before its last window. If not, step 7 of **Asking for a missing result** in [[Ordinary-Transfers]] applies. An instant order follows its own clock, and an international one UNF-02 and UNF-03. An emergency limit never touches an accepted order.
5. *Look again.* Two people confirm the stop or end it by the end of the next business day, then at least every five business days. After 20 business days in total the last decision maker ends it, or decides to start a withdrawal. The withdrawal then needs its full notice. If the danger is not over, the stop goes on meanwhile, is recorded as a breach towards the customers, and *Compensation* in [[Customer-Information]] covers proven harm. For a product that cannot be withdrawn there is only the way back.
6. *The end of a stop* needs two people. Everything is as before: limits, choices, powers and terms.

## A lower limit

1. *Notice.* A limit of the bank for one payment or one day is part of the contract, so INF-02 applies. For instant payments at BE and FR the customer alone chooses the limit (S051 Article 5a(6)). The bank sets none there that is lower than for ordinary payments.
2. *Start.* It starts at midnight of the bank's own time zone and never during a day.
3. *Accepted orders* keep the limit that was in force when they were received.
4. *A higher limit of the customer* stays in the record. The lower of the two counts. The refusal says that this is the limit of the bank, because raising the own limit would not help.
5. *Who rejected it.* The old limit stays for the account, also for a joint one. If one limit counts all accounts of a holder together, each order is tested against the limit of its own account, and all payments of the day count.
6. A higher limit of the bank starts at once. It raises no limit that a customer or a power has set.

## A branch

The contract names the bank and how to reach it. A branch is one of these ways and no promise that this branch stays. So the bank tells the customers, but nobody can keep a branch open by a no, and a no is never a reason to end an account.

1. *Notice.* Two months before the last day, to each customer whose account is kept there or who used it in the last thirteen months, and by a sign at the door. At MA the law asks for the two months and for the name of the branch that takes the accounts over. The customer can then close the account or move the money without a fee, to another branch or another bank. BE and FR do the same as a local choice.
2. *Who depends on it.* The bank lists every customer without a login who works, and those who need the counter for another reason. Each gets an offer before the last day: another branch, a login with help, an agent, or a visit. If the person says that no other branch can be reached, **A person who cannot come** in [[Branch-Orders]] applies from then on, also without an illness.
3. *The last branch.* A bank keeps at least one branch. Without one a new customer at MA could not show who they are, and a person without a login could not order anything. Question 101 asks the owner.
4. *Papers.* Two employees move the signed forms, the open requests and the keys to the new branch, with a list that both sign, before the last day. OPS-05 goes on.
5. *Letters* that arrive at the old address count as received by the bank on the day of their arrival there, for at least thirteen months. Somebody collects them every business day. A power that is ended or an order that is withdrawn by such a letter is judged by that day.
6. *A branch that cannot open today*, for example after a flood. The bank says so at once at the door, on its website and by telephone, and names the ways that remain. It offers visits from the same day on for what is due. It decides within 20 business days whether the branch opens again. If it does not, the bank sends the notice then. At MA the two months of the law cannot be met, and REVIEW asks counsel what the bank owes.

## A new product

1. A product that comes, or comes back, takes nothing away. It starts for each holder who agrees to its terms, on the same day. No two months pass, and nobody has to reject it. On a joint account every holder agrees.
2. At BE and FR the bank must offer instant payments to everybody who has ordinary ones, but no holder must use them.
3. *Old settings.* An earlier limit is shown as a suggestion. It counts only once the holder confirms it. Without an answer about a limit for instant payments the missing setting leads to REVIEW as [[Payment-Rules]] says.
4. *An agent* gets the product only if the holder says so, also if the old power covered every kind of payment.
5. *Other banks* learn the day by the second path, and a changed link needs the check of KEY-07 first.

## If the bank makes a mistake

- *The switch went off without a valid notice, or too early.* Two administrators turn it on again at once. Each order refused in that time was refused wrongly. The bank tells each payer on the same day and asks whether they still want it. It never sends it on its own. *Compensation* covers proven harm.
- *An account lost the product although it should keep it.* The same holds for this account.
- *An order was sent although the account had lost the product.* The payer agreed to it, so it stands.

## What stays open

- **More than one switch.** The notes know one flag for each product and direction. A state for each account is new here, and the approved rules on flags do not change. REVIEW checks before a builder handoff that the two never contradict each other.
- **Basic accounts at MA.** No Moroccan text on a basic service was found, so a lost product there has no special protection.
- **A bank that wants to leave altogether** is question 75.
- **Reports to an authority** about a long stop belong to question 77.
