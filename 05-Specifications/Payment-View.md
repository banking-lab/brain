# What the account shows of an ordinary payment

Research draft · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These rules say what a holder at BE or FR sees who opens the own account online: the figures, the entries and each ordinary euro payment with its state. They cover an account with one holder, who is a private person. Public cases are in [[Customer-Side-Cases]], sources in **The view between two statements** of [[Customer-Information-Evidence]].

**What the view is not.** It moves no money, decides nothing and proves nothing against the customer. It replaces no notice of [[Payment-Notices]]. The words *held*, *sent*, *suspense* and *B* mean what [[Ordinary-Transfers]] says.

**What this set leaves to others.** Every other product, a joint account, an agent, a former holder, a restricted account, heirs and a customer without a login are drafts in [[Account-View]]. A restored copy of the store is a draft in [[Bank-Installation]]. A provider that looks at the account for the customer is covered by no rule of this release. The law gives the customer a right to use one, so a real bank cannot leave this out. If such a point occurs and its draft is not approved, the view shows no more than these rules allow, and the case goes to REVIEW.

| Rule | Condition | Decision |
|---|---|---|
| SEE-01 | A person or a program asks to see an account or a payment | Check the right first, as **Who sees what** says. Without a right show nothing, not even whether the account exists. |
| SEE-02 | The holder opens the account | Show the figures of **The figures**, all of one moment, and name that moment. |
| SEE-03 | The holder opens the lists | Show the entries and the payments under **The lists**. |
| SEE-04 | A payment is shown | Use the words of **Words for a payment** for what the record proves. |
| SEE-05 | A part of the money cannot be used, or an order waits | Show the amount as not available. Give no reason beyond **Money that cannot be used**. |
| SEE-06 | The books cannot be read, or the figures are too old | Follow **Old or missing figures**. Never show a guess, or a zero in place of a figure that is not known. |

## Who sees what

| Person | What this person sees |
|---|---|
| Holder with a session of this bank | Everything under this note for the own account |
| Operator with an assigned case | The payment of the case, its state, its times and the case number. Of the balance only what the case needs. No ground of a check, as **What the customer is told** in [[Payment-Checks]] says |
| Compliance or a second authorised person with an assigned check | The payment and the parties of the check, its state and times, what of the account the check needs, and the restricted record as [[Payment-Checks]] allows |
| Anybody else, also an administrator, an employee without a case, the other bank and a session from it | Nothing. The answer is the same for an account that exists and for one that does not |

Every view and every refusal is recorded with person, account, right and time, and without amounts or names. A program sees what its person sees, with the same values and words. A code or an empty field reveals no more than the screen. The view is free.

## The figures

| Figure | Meaning |
|---|---|
| Booked balance | All booked entries of the account up to the moment that is named |
| Not available | Active holds, money of an ended order that a check still keeps, and amounts that are set apart. Each amount counts once. If no order may leave the account, this is the whole balance |
| Available | Booked balance less what is not available, never below zero. A new order is tested again when it is given |

The three come from one state of the books and add up. If more is set apart than is booked, the whole balance is not available, and available is zero. The sum that is shown is then the balance, and the line of **Money that cannot be used** says no more. Each hold of an open order is listed with its order. Money in suspense is no part of any figure, because it is not credited. An older figure on a screen gives no right to it.

## The lists

1. *Entries.* Each booked entry with its reference, the other party, amount, credit or debit, booking date, value date and charge, the newest first. An entry is never changed or removed. A correction is an entry of its own and names the one that it corrects. An entry leads to its payment.
2. *Payments.* Each order that the bank has recorded for the account, also one that was refused. It shows the reference, the payee as entered, account number, amount, charges, the time at which it was placed, D, the latest day, its state with the time of that state, and what happened to the money. D and the latest day do not change while an order waits.
3. *Two equal payments* stay two lines with two references.
4. *A lost answer.* If the answer to an order was lost, the payer finds the order here once, if the bank has recorded it. If the bank can read its records and has no such order, the view says that none has reached the bank so far, and how to ask. An order can still be on its way, so it never tells the payer to order again.
5. *How far back.* Five years, or less if the account is younger.

## Words for a payment

The view shows two things apart: what is proven about the payment, and what happened to the money of the customer. The first comes from the messages and the settlement, the second only from the books. Neither is guessed from the other. The words may be translated, but not made stronger.

| What the record proves about the payment | The payer reads |
|---|---|
| Received, and it is not decided yet whether it is accepted | “We are still deciding on this order. It may still be paid” |
| Accepted and not sent | “Not executed yet”. The same words for every reason |
| Refused, or ended before the sending | “Not executed”, with the words of the notice |
| Sent, no proven result, also after the money was given back | “Sent. The result is not known yet” |
| Settled | “The bank of the payee has the money”, with the time of the settlement |
| Cancelled at the service before the settlement | “Sent and then cancelled. The payment did not take place”, with the time |
| Rejected by the service | “Did not take place”, with the words of the notice |
| Debited, and proven that it never left the bank and can no longer leave | “Did not take place”, with the words of the notice |
| Settled and then returned | “Came back on” the day, with the amount and the words of the notice |
| Two proofs contradict each other | “We are checking this payment”, until REC-07 is settled |

| What the books show about the money | The payer reads |
|---|---|
| A hold for an open order | “Held for this payment”, with the amount |
| A hold that has ended without a debit | “Nothing was taken from the account” |
| An order that has ended, and a check still keeps its money | “The amount cannot be used yet” |
| A debit | “Debited on” the day |
| A credit by the bank, and it is then proven that the payment settled | “Credited on” the day, with the amount, and “This credit stays. We take nothing back by ourselves” |
| A credit by the bank or a return that was credited | “Credited on” the day, with the amount and whether it came from the bank or came back |
| A return that was not credited, because the customer already had the money | “Came back and settles what we had already given you” |

- *When a payment is finished.* After the settlement it is no longer listed as open. The bank's own record keeps “funded, recipient pending” of REC-05 for its operators. If a later rule opens the question again, for example because the payer says that the money is missing, the state stays and the view adds “We are looking for this payment”.
- *Payee.* A payee sees only credits. Money that is on its way is not shown. Money in suspense is not shown either, until the notice of NTC-04 has gone out. Then the view shows its words, without an amount or a name, until the money is credited or has gone back.

## Money that cannot be used

1. An amount that is held for an open order names the order.
2. Every other amount that cannot be used stands in one line with one sum and the words “not available”, and nothing more. Only if the customer asks, the answer is that the amount cannot be used yet.
3. An order that waits because of a check looks the same as one that waits for a harmless reason, with the same words, days, fields, codes and buttons. If money is missing for a new order because a check stops a part of it, the order shows the first text of **What the customer is told** in [[Payment-Checks]], as NTC-03 says, and not “not enough money”. A customer who knows all texts can still guess that a reason is kept back. That weakness is accepted.

## Old or missing figures

- *Limit.* The figures are at most 60 seconds old. They are never older than an order that this person has given or a notice that this person got.
- *Older.* Show the last proven figures with their moment, and say that newer entries may be missing. New orders use the books and never the view.
- *Not readable.* Say that the figures cannot be shown now, and give a way to reach the bank. Alert operations. A payment whose state cannot be read shows “We cannot show the state now”. That is no result.
- *After a restored copy.* Until its draft is approved, the view shows no figure and no state. It says that they cannot be shown now, and never that an order does not exist.
- *Notices go on.* A failure of the view delays no notice, time limit or duty of the bank.

## Sources and choices

No text that was read orders an online view or says how far back it goes. S077 Articles 57 and 58 ask for the information after a debit and a credit, and [[Payment-Notices]] provides it. These points are choices of this lab: the three figures, all words, the same words for every waiting order, five years, 60 seconds, and that a settled payment is shown and not announced. The law does not ask the payer's bank to say that the payee was credited. That is a reading of S077 Article 57.
