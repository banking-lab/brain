# The bank's own accounts

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

A bank keeps accounts for itself as well as for its customers. This note lists them, so that every booking in the other rules has a place and nothing is booked anywhere else. The rules that it names decide when money moves. If one of them and this list differ, that rule decides about the money, and the difference is reported and corrected. All choices here are proposals, such as the separate accounts for losses and unexplained amounts. Public cases are in [[Bank-Own-Account-Cases]].

For an ordinary payment between BE and FR in the first release, [[Bank-Day]] comes first. This note serves every other case and what those rules leave open.

**Which side.** A customer's money is a debt of the bank and stands on the credit side. Money that the bank has at a service or at FR stands on the debit side. [[Customer-Accounts]] holds this convention. Every booking has equal debits and credits in one currency.

## The list

A bank opens its accounts from this table before it serves customers, as **Opening the bank** in [[Bank-Installation]] asks. A settlement account, the account at FR and the deposit of BE or MA open only when both sides confirm them under SYS-09. That can be later, and until then the products that need them stay off. OWN-03 says which accounts may start above zero.

| Account | Bank and currency | Usual side | More through | Less through |
|---|---|---|---|---|
| Ordinary settlement account | BE and FR, EUR | Debit | A funding event, a payment or Return that arrives by ordinary transfer (SCT-05, SCT-06) | A payment or Return of the bank that settles |
| Instant settlement account | BE and FR, EUR | Debit | A funding event, an instant payment or an agreed return that arrives (INS-12, EXC-06) | An instant payment or an agreed return of the bank that settles (INS-17, INS-19, EXC-06) |
| Account at FR | BE and MA, EUR | Debit | A booking at FR in favour of the bank (COR-07), money from the source (LIQ-05) | A booking at FR against it |
| Deposit of BE, deposit of MA | FR, EUR, one for each | Credit | A payment to that bank through FR (COR-07), money from the source (LIQ-05) | A payment of that bank through FR |
| Outgoing payable | BE and FR, EUR | Credit | An ordinary payment that is debited before it settles (SCT-03), or money that a payee agreed to give back (EXC-06) | Its settlement (SCT-05), its rejection or cancellation (SCT-04, CLR-05), a proof that it was never sent, or, after a remedy, a late rejection (SCT-18). The remedy itself leaves it as it is |
| Suspense | All three, EUR. MA also MAD | Credit | Money that arrived and cannot be credited yet (SCT-06, **Unmatched money** in [[Message-Contracts]]) | Its credit to the payee, its return (EXC-03), a move to restricted suspense, or the approved booking of money that covers a loss |
| Restricted suspense | MA, EUR and MAD. BE, EUR | Credit | At MA money that arrives under a freeze or before MAD-16 has cleared it, and money in either currency that waits for a decision after a death, a loss of control or a closing (ACC-27, ACC-30). At BE only money under a restriction that cannot be credited to an account (**After commitment** in [[Moroccan-Exchange-Controls]]) | The credit, return or other step that the recorded decision allows |
| Owed to former holders | BE and FR in EUR, MA in MAD | Credit | The balance and later money of a closed account (ACC-32, ACC-26), also as money for the fund (DRM-04) | A proven payout (FHM-04), the receipt of the fund (DRM-04) or a payment for which the money was held and that succeeded (ACC-32) |
| Exposure | BE and FR in EUR, MA in MAD | Debit | Money that the bank gave or lost for a payment before it is known who bears it (SCT-18, INS-19, EXC-07, EXC-11 at MA, WAP-02, WAP-05) | Money that comes back, a permitted debit of the customer, a late rejection (SCT-18) or a decision to bear the loss |
| Unresolved outflow | MA, EUR | Debit | Money that left the account at FR without a debit of the customer (**Independent checks** in [[Moroccan-Exchange-Controls]], ACC-10, UNF-03) | The debit that becomes due, or money that comes back |
| Unexplained amounts | All three, EUR. MA also MAD | Debit | After a restore, the part of a proven debit that is larger than the known balance, as long as a credit may be missing (SYS-08). If it is proven that money was spent twice, the shortfall is an exposure at once | The missing credit once it is proven, or a move to exposure when the interval is explained and an amount is left. The days of EXC-13 start with that move. Until then the case of the restore has the owner |
| Losses | All three, EUR. MA also MAD | Debit | A decision that the bank bears an amount (OWN-05) | Money or an agreed debit for that amount later |
| EUR position and MAD position | MA, one in each currency | Either | Each exchange books both (COR-08) | The same |
| Simulated funding | All three, in each of their currencies | Either | The other side of money that enters the lab or leaves it (SYS-09, funding events in [[Clearing-Settlement]], OWN-03) | The same |

The rules named are examples. The two optional experiments add accounts of their own, such as the token liability in [[Tokenised-Deposits]]. They exist only while the experiment is on, and OWN-01 then counts them as part of this list.

**Other names in the rules.** They mean the accounts above. No rule set was changed for this.

| Name in a rule | Account here |
|---|---|
| Settlement asset | The settlement account of the service that carried the payment. For a payment through FR it is the account at FR, and in FR's own books the deposit of the other bank |
| Nostro, deposit asset at FR | Account at FR |
| Discrepancy account in [[Instant-Transfers]] and [[Delayed-Confirmation]], exposure account | Exposure |
| Exposure of MA for a payment to another bank that was never debited from the customer, also called exposure in EUR | Unresolved outflow. If the order was held in MAD, the hold stays in MAD and the outflow is in EUR. If the customer was debited and got MAD back, it is an exposure in MAD |
| Bank discrepancy in ACC-14 and ACC-28 | Exposure, see **Items** |
| Suspense in EUR in **Money that cannot be credited** in [[Unfinished-Payments]] | At MA restricted suspense until MAD-16 has cleared the money, as [[Stopped-Payments]] says. After that, and at BE and FR, suspense |
| Incoming suspense | Suspense |
| Restricted EUR suspense | Restricted suspense in EUR |
| Frozen money in suspense at BE or FR | Suspense with the mark restricted. It does not move |
| Named obligation, named open item of a closed account, money for the fund | Owed to former holders. At MA the obligation that ACC-30 keeps for a decision, and any amount that is still in EUR, stand in restricted suspense with the name of the person instead |
| EUR FX position, MAD FX position | EUR position, MAD position |

**What is no account.** A hold, the bank's position in the books of a service, a pending exposure without a settlement, and the marks contested, restricted and quarantined change no balance. They stand beside the account and limit what can be used.

**What the lab does not have.** There are no accounts for fees, interest, cash, salaries, taxes or the bank's capital. A rule that needs one must first add it here.

## Rules

| Rule | Condition | Proposed decision |
|---|---|---|
| OWN-01 | A step books money | Every line names an account of a customer or of this list, at this bank and in its currency, and debits equal credits in each currency. If not, book nothing of the step, open a case and alert operations at once. A duty behind the step, such as a refund, keeps its deadline. |
| OWN-02 | A line touches a payable, a suspense account, money owed to former holders, an exposure, an unresolved outflow, an unexplained amount or a loss | Name the one item that it opens, raises or lowers, with its payment, closed account or case. An item never falls below zero. The rule of the payment says who gets what is left over. Only what no rule gives to anybody goes to suspense, as an item of its own. Follow **Items**. |
| OWN-03 | An account is used for the first time, or money enters or leaves the lab | Follow **Start and end of money in the lab**. |
| OWN-04 | A cut of the books is taken under BKS-06 | Make the comparisons in **At a cut**. Never book a line only to make two numbers equal. |
| OWN-05 | Somebody has decided that the bank bears an amount | Move the amount from the exposure to losses once, as **Losses** says. Time alone never does this. |

The deadline that OWN-01 keeps comes from the rule of the duty. For a payment that was not ordered it is that of EXC-07 at BE and FR (S371 VII.43, S335 L133‑18).

## Items

- The balance of each account in OWN-02 is the sum of its open items. The bank can list them at any time with payment, amount, age and owner.
- Two items never cancel each other, even with equal amounts and opposite sides. Only a rule that names both payments, or both roles of one payment, can set one against the other. SCT-18 does this when a late rejection clears the payable against the exposure.
- DRM-06 does it too. The holder already got a part from the fund that the bank now owes in full. That part lowers what is owed and the exposure of the same case once.
- Money moves from suspense to restricted suspense, or back, at MA when a restriction begins or ends or when MAD-16 clears the money. This is one booking between two accounts and no new receipt.
- *A wrong posting whose correction is not allowed or not yet decided (ACC-14, ACC-28).* The customer's side stays in quarantine under REC-07. The account on its other side may be wrong too, too high or too low, for example because one payment was booked twice.
  1. The difference stays open under OWN-04 until the mistake is proven and the independent reviewer of BKS-06 has confirmed it. Nothing is corrected automatically.
  2. A linked entry then puts that account of the bank right against an exposure for the same payment. At MA an exchange that was booked twice is first reversed at its own rate. The exposure is then in MAD.
  3. An allowed correction later debits the account that holds the wrong credit, at most what is still there, and lowers the exposure by that amount. If that is money owed to a former holder, ACC-26 and ACC-28 decide whether it may be lowered. OWN-05 applies if the bank bears the amount.
  4. A customer who was debited by mistake gets the money back first, under the rule of the payment. That refund opens the exposure, and point 2 then ends it. If the review is ready earlier, book the refund and point 2 in one step.
- If a court decides that nothing is owed to a former holder, the item moves to suspense until the decision, or a later one, names who gets the money. The bank does not keep it as income.
- A customer's own deposit account can hold money that is marked quarantined or contested. It stays there and is not moved to suspense for that reason alone.

## Start and end of money in the lab

- Payables, both suspense accounts, money owed to former holders, exposure, unresolved outflow, unexplained amounts, losses, simulated funding and both positions start at zero. Nothing has happened yet that could fill them.
- A settlement account starts with the position that the service declares and follows every later funding event. The other side is simulated funding.
- The account at FR and the deposit at FR start with the same amount under SYS-09, each in its own bank's books against simulated funding.
- A customer's first money is a debit of simulated funding and a credit of the customer's account.
- *A public fund or a legal deposit.* It is no customer of a bank and has no position at a service. Money that it has received leaves the lab. Debit what was owed, or the customer's account that the rule names, and credit simulated funding once, when the receipt is proven. What a fund pays back is a debit of simulated funding. The settlement account does not move, because no service moved anything. MA has no settlement account at all.

## At a cut

| Account | Must equal | If it differs |
|---|---|---|
| Each settlement account | The bank's position that this service states for the same cut, after the settled items and funding events that the bank has not booked yet | Name each of them. For what is left open a difference under BKS-06 |
| Account at FR | The deposit that FR shows for this bank at the same cut, after the bookings that the bank has not learned of yet | The same |
| Accounts with items | The sum of their open items | Stop further bookings on the item concerned and alert operations |
| Both positions at MA | The sum of all exchanges booked since the start, each at its own rate | Open a case. No new exchange is booked to make them equal. Reversing an exchange that was proven to be booked twice is allowed |
| All accounts in one currency | Debits equal credits | OWN-01 was broken. The bank opens an incident |

An amount that stands reserved at the instant service is part of the position until it moves. A cut lists it beside the balance.

## Losses

1. *Who.* Only the person whom the rule on that exposure names, in most cases the last decision maker of **When the rules leave a doubt** in [[Account-Lifecycle]]. No operator can do it, as CFG-05 says.
2. *Booking.* Debit losses and credit the exposure for the same payment. If the bank owes money without an earlier exposure, as in point 7 of **Missing or wrong information** in [[Customer-Information]], debit losses and credit the customer's account, or what is owed to the former holder if the account is closed.
3. *Money that comes later.* **After the refund** in [[Payment-Exceptions]] and UNF-06 say how much of it belongs to the bank. For a payment that was not ordered, the part for a booked loss waits in suspense until its booking is approved. Then debit suspense and credit losses. For every other payment, for example under UNF-06, the money lowers the loss at once, and so does a debit to which the payer agreed. The balance of losses falls, and no income arises.
4. *At MA.* A loss in EUR and one in MAD stay apart. While G004 is open no unresolved outflow is moved to losses, so losses in EUR stay at zero until then.

## What stays open

- Who bears a difference between two exchange rates is open in law under G004 if nobody made a mistake. The positions at MA show it, and nobody books it away. RTX-05 gives the lab a result: without a warning before the order it becomes a loss of the bank. [[Returned-Exchange]] says when the difference is the bank's own loss in dirhams.
- Whether a bank must hold money of its own against its losses is a matter of supervision and is not modelled.
- Simulated funding shows that the money in the lab is made up. It says nothing about how a real bank would fund a payment to a public fund.
