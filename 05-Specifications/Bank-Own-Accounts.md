# The bank's own accounts

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

A bank keeps accounts for itself as well as for its customers. This note lists them, so that every booking in the other rules has a place and nothing is booked anywhere else. The rules that it names decide when money moves. If one of them and this list differ, that rule decides about the money, and the difference is reported and corrected. Public cases are in [[Bank-Own-Account-Cases]].

**Which side.** A customer's money is a debt of the bank and stands on the credit side. Money that the bank has at a service or at FR stands on the debit side. [[Customer-Accounts]] holds this convention. Every booking has equal debits and credits in one currency.

## The list

| Account | Bank and currency | Usual side | More through | Less through |
|---|---|---|---|---|
| Ordinary settlement account | BE and FR, EUR | Debit | A funding event, a payment or Return that arrives by ordinary transfer (SCT-05, SCT-06) | A payment or Return of the bank that settles |
| Instant settlement account | BE and FR, EUR | Debit | A funding event, an instant payment that arrives (INS-12) | An instant payment of the bank that settles (INS-06, INS-08) |
| Account at FR | BE and MA, EUR | Debit | A booking at FR in favour of the bank (COR-03) | A booking at FR against it |
| Deposit of BE, deposit of MA | FR, EUR, one for each | Credit | A payment to that bank through FR (COR-03) | A payment of that bank through FR |
| Outgoing payable | BE and FR, EUR | Credit | An ordinary payment that is debited before it settles (SCT-03), or money that a payee agreed to give back (EXC-06) | Its settlement, its rejection or a remedy that came first (SCT-04, SCT-05, SCT-18) |
| Suspense | All three, EUR. MA also MAD | Credit | Money that arrived and cannot be credited yet (SCT-06, **Money that cannot be credited** in [[Unfinished-Payments]], **Unmatched money** in [[Message-Contracts]]) | Its credit to the payee or its return (EXC-03) |
| Restricted suspense | All three, EUR. MA also MAD | Credit | Money that arrived and that a freeze or another restriction keeps off a customer's account (ACC-12, ACC-27, MAD-06) | A recorded decision |
| Owed to former holders | All three, in the currency of the closed account | Credit | The balance and later money of a closed account (ACC-13, ACC-26), also as money for the fund (DRM-04) | A proven payout or the receipt of the fund (FHM-04, DRM-04) |
| Exposure | BE and FR in EUR, MA in MAD | Debit | Money that the bank gave or lost for a payment before it is known who bears it (SCT-18, INS-08, EXC-07, WAP-02) | Money that comes back, a permitted debit of the customer or a decision to bear the loss |
| Unresolved outflow | MA, EUR | Debit | Money that left the account at FR without a debit of the customer (MAD-07, ACC-10) | The debit that becomes due, or money that comes back |
| Losses | All three, EUR. MA also MAD | Debit | A decision that the bank bears an amount (OWN-05) | Money that comes for that amount later |
| EUR position and MAD position | MA, one in each currency | Either | Each exchange books both (FX-05) | The same |
| Simulated funding | All three, in each of their currencies | Either | The other side of money that enters the lab or leaves it (SYS-09, OWN-03) | The same |

The rules named are examples. The two optional experiments add accounts of their own, such as the token liability in [[Tokenised-Deposits]]. They exist only while the experiment is on.

**Other names in the rules.** They mean the accounts above. No rule set was changed for this.

| Name in a rule | Account here |
|---|---|
| Settlement asset | The settlement account of the service that carried the payment |
| Nostro, deposit asset at FR | Account at FR |
| Discrepancy account in [[Instant-Transfers]] and [[Delayed-Confirmation]], exposure account | Exposure |
| Incoming suspense | Suspense |
| Restricted EUR suspense | Restricted suspense in EUR |
| Named obligation, named open item of a closed account, money for the fund | Owed to former holders |
| EUR FX position, MAD FX position | EUR position, MAD position |

**What is no account.** A hold, the bank's position in the books of a service, a pending exposure without a settlement, and the marks contested, restricted and quarantined change no balance. They stand beside the account and limit what can be used.

**What the lab does not have.** There are no accounts for fees, interest, cash, salaries, taxes or the bank's capital. A rule that needs one must first add it here.

## Rules

| Rule | Condition | Proposed decision |
|---|---|---|
| OWN-01 | A step books money | Every line names an account of a customer or of this list, at this bank and in its currency, and debits equal credits in each currency. If not, book nothing of the step, open a case and alert operations at once. A duty behind the step, such as a refund, keeps its deadline. |
| OWN-02 | A line touches a payable, a suspense account, money owed to former holders, an exposure, an unresolved outflow or a loss | Name the one item that it opens, raises or lowers, with its payment or closed account. An item never falls below zero. What is left over goes to suspense as an item of its own. Follow **Items**. |
| OWN-03 | An account is used for the first time, or money enters or leaves the lab | Follow **Start and end of money in the lab**. |
| OWN-04 | A cut of the books is taken under BKS-02 or BKS-04 | Make the comparisons in **At a cut**. Never book a line only to make two numbers equal. |
| OWN-05 | Somebody has decided that the bank bears an amount | Move the amount from the exposure to losses once, as **Losses** says. Time alone never does this. |

## Items

- The balance of each account in OWN-02 is the sum of its open items. The bank can list them at any time with payment, amount, age and owner.
- Two items never cancel each other, even with equal amounts and opposite sides. Only a rule that names both payments, or both roles of one payment, can set one against the other. SCT-18 does this when a late rejection clears the payable against the exposure.
- Money moves from suspense to restricted suspense, or back, when a restriction begins or ends. This is one booking between two accounts and no new receipt.
- A customer's own deposit account can hold money that is marked quarantined or contested. It stays there and is not moved to suspense for that reason alone.

## Start and end of money in the lab

- Payables, both suspense accounts, money owed to former holders, exposure, unresolved outflow, losses and both positions start at zero. Nothing has happened yet that could fill them.
- A settlement account starts with the position that the service declares and follows every later funding event. The other side is simulated funding.
- The account at FR and the deposit at FR start with the same amount under SYS-09, each in its own bank's books against simulated funding.
- A customer's first money is a debit of simulated funding and a credit of the customer's account.
- *A public fund.* It is no customer of a bank and has no position at a service. Money that it has received leaves the lab. Debit what was owed and credit simulated funding once, when the receipt is proven. What a fund pays back is a debit of simulated funding. The settlement account does not move, because no service moved anything. MA has no settlement account at all.

## At a cut

| Account | Must equal | If it differs |
|---|---|---|
| Each settlement account | The bank's position that this service states for the same cut, after the settled items that the bank has not booked yet | Name each such item. For what is left open a difference under BKS-02 |
| Account at FR | The deposit that FR shows for this bank at the same cut, after the bookings that the bank has not learned of yet | The same |
| Accounts with items | The sum of their open items | Stop further bookings on the item concerned and alert operations |
| Both positions at MA | The sum of all exchanges booked since the start, each at its own rate | Open a case. No exchange is booked to correct it |
| All accounts in one currency | Debits equal credits | OWN-01 was broken. The bank opens an incident |

An amount that stands reserved at the instant service is part of the position until it moves. A cut lists it beside the balance.

## Losses

1. *Who.* Only the person whom the rule on that exposure names, in most cases the last decision maker of **When the rules leave a doubt** in [[Account-Lifecycle]]. No operator can do it, as CFG-05 says.
2. *Booking.* Debit losses and credit the exposure for the same payment. If the bank owes money without an earlier exposure, as in point 7 of **Missing or wrong information** in [[Customer-Information]], debit losses and credit the customer's account.
3. *Money that comes later.* **After the refund** in [[Payment-Exceptions]] and UNF-06 say how much of it belongs to the bank. Where they send that part to suspense until its booking is approved, debit suspense and credit losses after the approval. The balance of losses falls, and no income arises.
4. *At MA.* A loss in EUR and one in MAD stay apart. While G004 is open no unresolved outflow is moved to losses.

## What stays open

- Who bears a difference between two exchange rates is open under G004. The positions at MA show it, and nobody books it away.
- Whether a bank must hold money of its own against its losses is a matter of supervision and is not modelled.
- Simulated funding shows that the money in the lab is made up. It says nothing about how a real bank would fund a payment to a public fund.
