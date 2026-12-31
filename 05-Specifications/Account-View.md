# What an account shows

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

For an ordinary euro payment between BE and FR and an account with one private holder, SEE-01 to SEE-06 in [[Payment-View]] take the place of these rules. This note adds what they leave to it.

This note says what a person sees who opens an account online between two statements: the figures, the entries, the open payments and a result that is not known. [[Customer-Information]] owns the notices and the monthly statement. The first login, a lost login, the look of the screen and access through another provider that collects account data are outside this note. Sources and limits are in the part **The view between two statements** of [[Customer-Information-Evidence]]. Public cases are in [[Account-View-Cases]].

**What the view is not.** It moves no money, decides nothing and proves nothing against the customer. It is information that the bank makes available. It does not replace a notice, a statement or the duty to send either.

## Rules

| Rule | Condition | Decision |
|---|---|---|
| VEW-01 | A person or a program asks to see an account or a payment | Check the right first, as **Who sees what** says. Without a right show nothing, not even whether the account exists. |
| VEW-02 | The right is proven | Show the figures of **The figures**, all of one moment, and name that moment. |
| VEW-03 | The right is proven | Show the entries and the payments under **The lists**. |
| VEW-04 | A payment is shown | Use the words of **Words for a payment** for the state that the record proves. |
| VEW-05 | A restriction, a stop or a contested amount keeps money from use | Show the amount as not available. Give a reason only as far as the rule that keeps the money allows it. Follow **Money that cannot be used**. |
| VEW-06 | The books cannot be read, the figures are older than the proposed limit, or the bank restored a copy and the account is not explained yet | Follow **Old or missing figures**. Never show a guess or a zero in place of a figure that is not known. |

## Who sees what

| Person | What this person sees |
|---|---|
| Holder | Everything under this note for the own account, as far back as **The lists** says |
| Holder of a joint account | The same for the whole account, with the name of the person who gave each order |
| Remaining holder of a joint account after an event of [[Joint-Account-Events]] | The same as before, also while nobody may order. This is a local choice, because that note decides only who may order and who is paid. The view says that orders are stopped. It names the event only as far as the bank has told this holder. At MA a verified death can close the account, see **Open part** in [[Holder-Change-Basics]]. Once a full draft or a decision has closed it, the view ends as for every closed account, and this holder gets the last statement and the notices on what is still open. If REVIEW decides under **Moroccan joint accounts** there that the account continues, the view returns |
| A holder who lost control of the account | Nothing while CFG-06 or ACC-15 stops the access. The verified representative sees what the document of appointment covers |
| Heirs | No online view. **Other people** in [[Personal-Data]] says what they can ask, and [[Account-Holder-Events]] who is paid |
| Agent or person with a power | Only if the recorded power says that the person may see the account. What the power names, from its first day. Older entries only if the power names them. If the person may order but not see, only the own orders and their state, with the words of the notice |
| A person whose power or authority ends | Nothing from the moment at which MND-03, MND-05 or CFG-06 ends or stops the right, also in an open session. For an agent that is the receipt of the notice, before any check. For a director **Directors** in [[Account-Mandates]] says when |
| Operator with an assigned case | The payment of the case, its state, its times and the case number. Of the balance only what the case needs. No secret ground, as **What people are told** in [[Stopped-Payments]] says |
| Support staff without a case | Nothing. A question of a customer first opens a case, after the bank has made sure who asks |
| Another bank, or a session from it | Nothing. FR as the bank between BE and MA sees its own books and no customer's view |

- Every view is recorded with person, account, power and time. The record holds no amounts. [[Personal-Data]] says how long it is kept and what the customer can learn from it.
- A program sees what its person or role sees, with the same values and words. A code or an empty field reveals no more than the screen.
- Every sign-in to the view asks for strong authentication. EU law would allow less for the balance and the last 90 days. The lab uses no such exception. A session ends after five minutes without activity, as the law asks at BE and FR. One minute before, the bank says so, see **More time** in [[Accessible-Service]].
- A holder without a login gets the same view on paper at a branch, after the checks of **Who is at the counter** in [[Branch-Orders]], or in a way of **A person who cannot come** there.
- The view is free.

## The figures

| Figure | Meaning |
|---|---|
| Booked balance | All booked entries of the account up to the moment that is named |
| Not available | Active holds, amounts that are contested or restricted under ACC-08, and money that a rule keeps apart or unusable after an event, such as ACC-30 or ACC-33. A wrong credit that is kept apart until it is corrected, as in ACC-28, belongs here too. Each amount counts once. If the whole balance is unusable, or no order may leave the account, this is the whole balance |
| Available | Booked balance less what is not available, never below zero. If more is unavailable than is booked, the view says so. An order for more is refused. An order for less can still be refused for another reason |

The three figures come from one state of the books and add up. Each hold is listed with its order and amount, except the hold of an ended order. Money in suspense is no part of any figure, because it is not credited. Tokens of [[Tokenised-Deposits]] have their own line with the number of units and are not added to the booked balance. A new order is tested again when it is given. An older figure on a screen gives no right to it.

## The lists

1. *Entries.* Each booked entry with everything that **Statement** in [[Customer-Information]] lists for an entry, the newest first. A wrong entry stays and the correction names it. An entry that belongs to a payment leads to that payment. Entries keep the order in which they were booked. If one is added while a person turns the pages, no other entry is repeated or left out.
2. *Payments.* Each order and payment of the account, also one that was refused or withdrawn or came back. It shows reference, the payee as entered, account number, amount, charges, the time of receipt, its state, the time of that state and what happened to the money. At a conversion it shows both amounts and the rate. An order that is not sent shows only the days that were named at the receipt. They do not change while it waits, whatever the reason. For a sent one without a result the view gives the last text that the bank sent about it.
3. *Two equal payments* stay two lines with two references. If the answer to an order was lost, the payer finds the order here once, if the bank has it. If not, the view says that the bank has no such order yet and how to ask. It does not tell the payer to order again. After a restore **Old or missing figures** applies instead.
4. *How far back.* Five years, or less if the account is younger. This is a proposed value, the same as for the mailbox. For older data the customer asks the bank under PDA-02 in [[Personal-Data]].
5. *After the end.* The view ends with the login. Before that the customer gets the last statement and can take a copy of the texts, as [[Customer-Information]] says. What is still open afterwards reaches the former holder by notice.

## Words for a payment

The view shows two things apart: what is proven about the payment, and what happened to the money of the customer. The first comes from the messages and the settlement, the second only from the books. Neither is guessed from the other. The words may be translated or shortened, but not made stronger.

| What the record proves about the payment | The payer reads |
|---|---|
| A signature is missing | “Waiting for another signature”, with the last day for it. Nothing is held |
| Accepted and not sent | “Not executed yet”. The same words for every reason. If the order came after the cut-off, the receipt named the day from which it counts as received |
| Refused, withdrawn or ended before sending | “Not executed”, with the words of the notice |
| Sent, no result, also after a hold has ended or the money was given back | “Sent. The result is not known yet” |
| Withdrawn at MA after the sending, no result | “Withdrawn. We do not know yet whether the payment was stopped” |
| Settled as an ordinary payment, or booked for the payee's bank as an international one | “The bank of the payee has the money”, with the time. For an international one also “We do not know yet whether the payee was credited” |
| Booked inside MA, but the money of the payee stands in restricted suspense | “The payment has been debited. We cannot confirm that the payee has the money”, without a reason |
| The credit of the payee is proven, or the payment was booked inside one bank to the payee's account | “The payee has been credited”, with the time |
| Cancelled at the service after the sending and before the settlement | “Sent and then cancelled. The payment did not take place”, with the time |
| Rejected after sending | “Did not arrive”, with the words of the notice |
| Came back, wholly or in part | “Came back on” the day, with the amount |
| Two proofs contradict each other | “We are checking this payment”, until REC-07 is settled. INF-10 corrects a wrong notice |

| What the books show about the money | The payer reads |
|---|---|
| A hold for this payment, and the order is still open | “Held for this payment”, with the amount |
| A hold that has ended without a debit | “Nothing was taken from the account” |
| A debit | “Debited on” the day |
| A credit by the bank or a return that was credited | “Credited on” the day, with the amount and whether it came from the bank, came back, or was not carried out because the service rejected or cancelled the payment |
| A return that was not credited, because the customer already had the money | “Came back and settles what we had already given you” |
| A contested or restricted amount | The words of **Money that cannot be used** |
| The success is proven after the hold had ended, and there is no debit | “Nothing was taken from the account. We are checking what this means and will write to you” |
| The success is proven after a debit and a credit by the bank | “Debited on” and “Credited on” with both days. “We are checking what this means and will write to you” |

- *End of an ordinary payment.* No message in this service tells the payer's bank that the payee was credited, and MSG-04 allows no general positive one. The proof of the settlement therefore ends the question where the money is, and the payment is no longer listed as open. The bank's own record keeps “funded, recipient pending” from REC-05 for its operators. It is a record and no open task, because the settlement ends the search under REC-05. A missing report of the credit alone starts no inquiry under REC-05, no trace and no alert under REC-08.
- *What does not end.* If the settlement is proven only after an overdue case of SCT-07 opened, that case goes on: the trace of the credit, the review of the late payment and an exposure under SCT-18 end only by their own rules. A new trace starts at once if the payer or the payee says that the money is missing, if a return arrives or if two records contradict each other. If the credit is proven later, REC-06 completes the record, the view changes and one notice goes out.
- *Payee.* A payee sees only credits. Money that is on its way or in suspense is not shown, unless a rule tells the bank to inform the payee of it.

## Money that cannot be used

1. *A hold for an order that is still open.* Name the order.
2. *A ground that may be told.* An attachment, a freeze or an event is named after its notice went out under the rule that owns it. Each person sees the words of the notice that this person got. The holder whose name was matched sees the full text of **A freeze on the wrong person** in [[Stopped-Payments]]. Every other holder sees the shorter one, without the name. An agent sees it only if the power covers such notices, and otherwise point 3 applies.
3. *A ground that is secret, or not told yet.* The amount counts as not available with the words “cannot be used yet”, and nothing more. All such amounts stand in one line with one sum. That includes the amount of an ended order whose money stays held, and every amount whose ground the bank has not checked yet or this person may not know. For an agent whose power does not cover the reasons, every restricted amount goes into this line.
4. *No trace.* An order that waits for a secret ground looks the same as one that waits for a harmless one, with the same words, days, fields, codes and buttons. If money is missing for an order because an amount is stopped for a secret ground, the order shows the text of **What people are told** and not “not enough money”. A person who knows all texts can still guess that a reason is kept back. [[Stopped-Payments]] accepts that weakness.

## Old or missing figures

- *Limit.* The figures are at most 60 seconds old, a proposed value. The view always names their moment. It is never older than an order or a notice that this person already gave or got. After a notice of a success the next view shows it.
- *Older.* Show the last proven figures with their moment and say that newer entries may be missing. New orders follow their own rules and use the books, never the view.
- *Not readable.* Say that the figures cannot be shown now, and give a way to reach the bank. Alert operations. A payment whose state cannot be read shows “We cannot show the state now”. That is not a result.
- *After a restore.* The books can be read and still lack entries. Until every item that can concern the account is explained under **Restored copy** in [[Bank-Installation]], this point comes before all others. The figures carry the start of the lost interval as their moment, with the words that later entries may be missing. An order or a payment that the interval can touch shows “Not known since” that time, unless its result is proven from outside the copy. So does a question for an order that is not found. The view never says that there is no such order or that a payment was not executed.
- *Notices go on.* A failure of the view delays no notice, clock or duty of the bank.

## Values and choices for the owner

| Value or choice | Proposal |
|---|---|
| How far back the view goes | Five years, as for the mailbox. The law read names no period |
| Oldest figure without a warning | 60 seconds |
| Entries from before a power began | Hidden from the agent unless the power names them |
| Strong authentication at every sign-in to the view | Yes |
| The view of a remaining joint holder after a death or another event | Stays |
| A separate notice when an ordinary payment has settled | No. The view shows it. A notice follows only if the payer was told before that the result is open |
