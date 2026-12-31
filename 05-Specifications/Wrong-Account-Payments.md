# Payments to a wrong account

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note covers a payment that the payer ordered and that reached somebody the payer did not mean. It says when a bank must refund, how the banks try to get the money back and what the payer learns. Sources and limits are in [[Wrong-Account-Evidence]]. Public cases are in [[Wrong-Account-Cases]].

**Which rule comes first.** If the payer denies the order, or somebody other than a bank in the payment changed the account number after the payer wrote the order, EXC-07 to EXC-12 apply. A bank that used another number for an order that the payer gave follows WAP-05 and not EXC-09. A payment sent twice follows EXC-09. A payment for a wrong amount follows WAP-08. A restricted or closed account follows [[Account-Lifecycle]], and a dead holder or one who lost control [[Account-Holder-Events]]. Money that fits no payment follows EXC-01. A suspicion of crime follows [[Stopped-Payments]] in addition to this note.

**Words.** The *ordered number* is the account number that the payer confirmed. The *payee check* compares it with the name that the payer entered, see VOP-01 to VOP-04. The *wrong payee* is the holder who received the money. Periods are counted as in [[Counting-Periods]] unless a rule here says otherwise.

## Rules

| Rule | Condition | Decision |
|---|---|---|
| WAP-01 | A bank in BE or FR carries out a transfer to the ordered number | The payment counts as correctly carried out, even if the holder has another name. A bank that has met its duties for the payee check is not liable because the number was wrong. WAP-02 says what follows from a failure. A bank in BE also tests by machine whether the number is coherent, where that is possible, and refuses the order if it is not. |
| WAP-02 | A euro transfer inside the Union reached a wrong payee because the payee check was not done as the law requires | The payer's bank refunds the amount without delay and restores the account to the state it would have had. If the failure lay at the payee's bank, that bank compensates the payer's bank for the damage. |
| WAP-03 | The ordered number was wrong and the payer's bank is in BE or FR | That bank makes reasonable efforts to recover the money. The payee's bank in the Union cooperates and gives it all information that helps. If the money cannot be recovered, the payer's bank gives the payer, on request, all information it has that the payer needs for a claim in court. At BE the request must be in writing. The bank may charge for the recovery only if the contract says so. |
| WAP-04 | A payer reports a wrong payee, or a bank notices one | Follow **After a report**. This is one case per payment, however often it is reported. |
| WAP-05 | A bank used another number than the ordered one, or credited another account | Follow **When a bank made the mistake**. |
| WAP-06 | The money is to come back from the wrong payee | Follow **Getting the money back**. The wrong payee's account is never debited without agreement. |
| WAP-07 | The payer's bank or the payee's bank is in MA | Follow **Payments at MA**. |
| WAP-08 | A payment is debited, sent or credited for another amount than the ordered one, or the payer ordered a wrong amount | Follow **A wrong amount**. |

## After a report

1. *Record.* Keep the time and channel of the report, the ordered number, the name entered, the person meant, the result of the payee check, what the payer saw and when, and the payer's choice. A payer can report at any time.
2. *Start the recovery* on the same business day, or on the next one if the report comes on a closed day. First check in the bank's own records which number it sent and which way of **Getting the money back** fits. The recovery never waits for the decision on a refund.
3. *Find the cause.* Use the first line that fits.

   | What the records show | Result |
   |---|---|
   | The payer did not give this order, or somebody other than a bank in the payment changed the number after the payer wrote it | EXC-07 to EXC-12 |
   | A bank used another number or credited another account | WAP-05 |
   | The check had to be done, failed and caused the wrong payment under **Did the payee check fail?** | WAP-02 |
   | None of these | The payer made the mistake or was given a wrong number. No refund. WAP-03 applies |

4. *Decide and refund* by the end of the next business day after the report or after the bank found the case itself, whichever is first. The law says “without delay” and gives no number, so this value is a proposal. A refund uses the original debit date as its value date. Nothing is refunded while the order is only held or not yet settled. The period then runs from proven settlement, if that is later. This start is a local choice too. A rejection or a return gives the money back under the rule of its product, and only what is still missing is refunded. If the result of a sent payment stays unknown, the rule of its product decides, such as SCT-07 and SCT-18 or INS-18.
5. *Tell the payer* the result with its reason, what is done to recover the money, and that there is no guarantee.

**Late reports.** A refund under WAP-02 or WAP-05 needs a report without undue delay and within 13 months after the debit (S077 Article 71). For WAP-02 this is a reading of this lab. *Late report* under **Missing or wrong information** in [[Customer-Information]] says what follows if the bank did not give the payer the required information about the payment. As a local choice a case is never late if the bank finds it itself, or, for WAP-05, if its own records show that it used another number or credited another account. A report of a failed payee check after 13 months is late unless the bank had already found the case itself or *Late report* in that note gives another result. The help in WAP-03 has no such limit in the law, but the schemes set their own periods.

## Did the payee check fail?

The check had to be done for a euro transfer between accounts at BE and FR, and for a local euro transfer there. Judge it by what the payer's bank showed before the payer authorised the order.

| Record | Did it fail? |
|---|---|
| A correct match was shown | No |
| A correct close match or mismatch was shown with the warning, and the payer continued | No. The payer decided with the warning |
| Nothing was checked, the result came only after the authorisation, or the warning or the returned name was missing | Yes, at the payer's bank |
| A match was shown although the name was not that of the holder, or a wrong name was returned | Yes. If the payee's bank gave the wrong answer, the failure lies there |
| The check was unavailable, was shown as such, and the payer continued | Yes, at the bank where the technical problem was. If nobody can say where, at the payer's bank |
| No proof of what was checked or shown | Yes, at the payer's bank, because it must show that it met its duties |
| A paper order whose payer was not present, or a payee's bank that is not yet bound by the duty | No. The check was not due |

A business customer can give up the check for orders sent as a package. Bulk orders are outside the lab.

**Did the failure cause the wrong payment?** It did not if the records prove that a correct check would have shown a match for the name and number that the payer entered. For example, the payer picked the wrong saved contact, and name and number belonged together. In every other case, also in doubt, it did. Three points are local choices, because no ruling decides them: the refund in doubt, the line without proof, and the payer's bank as the one that failed when nobody knows where a technical problem was.

If only the general information about what follows from ignoring a warning was missing, REVIEW decides. The text does not say whether that alone leads to a refund.

**After a refund.** Debit an exposure account of the payer's bank and credit the payer once. A restricted or closed payer account follows ACC-26. If money comes back or the payee's bank compensates, it first clears this exposure. If the payer's bank receives both, it passes on the excess to the payee's bank. The payer never gets more than the amount of the payment as a refund. Proof that comes after the refund and shows that the failure caused nothing allows no debit without the payer's agreement. If nothing comes back, the bank carries the loss, and the last decision maker of **When the rules leave a doubt** in [[Account-Lifecycle]] approves its booking. A claim of the payer for further damage goes to the assigned operator, who follows *Compensation* in [[Customer-Information]].

If the money came back before the refund, credit it to the payer and refund only what is still missing.

## Getting the money back

The payer's bank uses the way that fits the state of the payment.

| State | Step |
|---|---|
| Not authorised yet | The payer corrects the number. The check runs again |
| Received but not sent | A withdrawal follows SCT-01, SCT-02 or the rule of the route. If the order can no longer be withdrawn, it is sent, and the steps below start afterwards |
| Sent, result not known or not settled | Wait for the result under the rule of the product. Send no request yet. At MA, as long as UNF-07 still allows a withdrawal of an international order, the bank first tells the payer so and until when, also for an order given with a login (UNF-10), and asks on the same day whether the payer wants that. UNF-07 then applies. An ordinary payment that the bank sent to another number or for another amount than ordered does not wait. **A wrong payment that still waits** in [[Transfer-Recovery]] applies |
| Settled ordinary transfer | One request under SCT-16 |
| Settled instant transfer | One request under EXC-05 and EXC-06 |
| Booked between two accounts of the same bank | The bank asks the payee itself. The steps and days of **Payee bank** in [[Payment-Exceptions]] apply, as a local choice. The days are business days of the bank and count from the day on which the payee is asked, as in EXC-12 |
| Settled international payment | Ask the next bank on the original path. If there is no final answer after 15 business days, alert operations. This value is a proposal, because no scheme gives one |
| Account unknown, or already closed when the money arrived | The rejection or return of the product brings the money back. No request is needed while it is due. If the money stays with the former holder, or is kept under a restriction or a stop, use the row above that fits the product. The payee's bank then follows step 6 of **Payee bank** in [[Payment-Exceptions]] |
| Account closed only after the credit | The row above that fits the product. The payee's bank follows the same step 6 |

If the payer's bank or a bank between made the mistake, SCT-15 or EXC-04 with the reason technical error replaces the request in this table. When its period has ended, no request by the payer replaces it, as EXC-10 says. The operator can then only ask the other bank over the agreed channel. If such a request had already been sent before the mistake was found, a Recall can still follow within its period. Both share one recovery balance under **Crossed requests** in [[Payment-Exceptions]].

If the payee's bank credited another account than the ordered one, the payer's bank sends no Recall and no request. It tells that bank at once and asks for the correct credit. Otherwise the payer could get back money that the right payee also keeps. The payee's bank owes the money to the right payee under S077 Article 89(1). Sending no Recall is a local choice. A payer who was deceived gave the order, so the reason fraud is not used here. This is a reading of this lab.

**The wrong payee.**

- The payee's bank asks the payee on the day on which the request arrives. If a suspicion about the payee's money is recorded, it asks only once compliance allows it, as step 3 of **Payee bank** in [[Payment-Exceptions]] says, and its answer period runs on. It says which payment is meant, that the payer's bank reports a wrong account, and that the payee can agree or refuse. It says that the law can require the payee to give the money back, and that a court decides this in a dispute.
- With agreement and enough spendable money, the bank debits the payee once for the full amount and returns it. Without agreement, without an answer or without the money it refuses with a true reason. For missing money it uses the reason of the scheme and names no amount. For a restricted or closed account it follows step 6 of **Payee bank** in [[Payment-Exceptions]].
- A report of a wrong account alone never blocks the payee's money. Only a suspicion under SUS-05 or a restriction can do that.
- A payee who later wants to pay back can make a payment of their own.
- If the payer ordered a wrong amount, the text to the payee names the ordered and the intended amount and speaks of no wrong account. Inside one bank the bank asks only for the difference and debits only that. Between two banks the request covers the whole amount, because no rule read for this lab lets it ask for a part. The text then also says that the payee can refuse and pay the difference back with a payment of their own. The refusal tells the payer's bank that the payee was told this.

**What the payer learns.** If the request is refused or gets no answer in its period, the payer's bank tells the payer at once and explains the right to ask for information. At BE the law asks for a written request. The lab accepts any form at every bank. The payee's bank in BE or FR sends with its refusal the name and address of the payee that it holds, the account number and the date of the credit. The payer's bank gives the payer what it has within five business days after the request. This period and this list are proposals. The law says only “all information” that is available and relevant. Neither bank tells the other or the payer the amount of a balance, a restriction, a death or a suspicion. If other law could forbid giving a name, compliance decides before it is given.

The lab charges nothing for the recovery. That is a local choice.

## When a bank made the mistake

**One bank for both.** If payer and payee have their accounts at the same bank, that bank follows **The payee's bank** below, because it holds the ordered number and the money. It sends no Recall. This is a local choice.

**The payer's bank or a bank between.** The payment did not go to the ordered number. The payer's bank refunds the amount without undue delay and restores the account, by the time in **After a report**, point 4. It does not send the order again by itself. The payer can give a new one. The banks settle among themselves who bears the loss. Postings follow **After a refund**.

**The payee's bank.** It received the ordered number and credited another account. Its duty is towards the right payee, and the payer gets no refund.

1. On the day on which it learns of the mistake, it credits the right payee once, against its exposure account, with the value date that a correct credit would have had. A restricted account follows ACC-27.
2. It asks the customer who got the money by mistake. It debits that customer only with agreement, once, and clears the exposure. If that account is restricted, closing or closed, or its holder has died or lost control, agreement alone is not enough and its own rule must also allow the debit. This follows a French ruling about a transfer credited to the payee (S502) and is a local choice for this case and for BE and MA.
3. Without agreement the exposure stays open, and EXC-13 says who decides about a claim and by when.

If the payee's bank cannot be shown to have received the amount in time, the payer's bank is liable to the payer (S077 Article 89(1)). Whether missing proof alone already makes a refund due is decided in the case that SCT-07 opens. The open question stays in SCT-22 in [[Transfer-Recovery]].

## A wrong amount

Use the first line that fits. The steps and times of **After a report** apply.

| What the records show | Result |
|---|---|
| The payer ordered this amount by mistake | No refund. The payer can ask for the money back by the table in **Getting the money back** |
| The payer's bank debited another amount, but sent exactly the ordered one | Nobody with authority ordered this debit. EXC-07 or EXC-11 gives back the whole of it. The bank sends no Recall and asks the payee for nothing, because it holds the proof of the order. It does not tell the payer to order again. It says that the ordered amount was sent, whether its arrival is proven, and that the bank may ask the payer for it. If less or nothing arrived, the payer gets nothing more, because the whole debit was already given back. A debit under **After the refund** then covers at most the part whose arrival at the payee's bank is proven. Money that comes back first clears the exposure. **After the refund** in [[Payment-Exceptions]] decides about the ordered amount. Its tests are enough without a new agreement of a sole holder, because the bank sent exactly what it can prove was ordered. A joint account needs the agreement named there. The bank corrects the difference in its own books |
| The payer's bank debited another amount than the ordered one, or sent another amount to the next bank | Nobody with authority ordered this payment. EXC-07 or EXC-11 gives back the whole debit. The recovery uses SCT-15 or EXC-04 with the reason technical error, or EXC-12 inside one bank. The bank tells the payer that the ordered payment needs a new order and that the payee may still hold money, so that a new order can pay the payee twice until the recovery has ended. If the recovery ends without money and at least the ordered amount has arrived, the last decision maker also decides under EXC-13 whether the bank asks the payer for the ordered amount. It does not ask if the payer has already paid the payee with a new order. If it cannot tell, the question says that the payer should agree only if no new order was carried out. The amount is debited only with agreement, once, because the mistake of the bank reached the payee. This is a local choice |
| The payer's bank debited and sent the right amount, and a bank between passed on less | The payer's bank gives back the missing part, by the time in **After a report**, point 4, unless it proves that the payee's bank received the whole. On the same day it tells the bank between not to pass on the rest. This does not delay the refund. If the rest arrives all the same, UNF-06 applies to that part. The banks settle among themselves. The payer never gets the part that arrived. If the payer was not debited or already has the whole back, nothing more is given back, and UNF-06 applies to the part that the payee received |
| The same, and a bank between passed on more | No refund, because the payer paid what was ordered. The payee's bank treats the excess as unmatched money under EXC-01. If the payee was already credited with it, that bank asks the payee for the excess once the bank between has asked for it, and debits it only with agreement, once. With agreement it sends the money to the bank between. Without agreement it says so and carries no exposure itself. On a restricted, closing or closed account ACC-28 comes first |
| The payee's bank received the right amount and credited less | It credits the rest on the day on which it learns of it, with the value date that a correct credit would have had. The payer gets no refund |
| The payee's bank received the right amount and credited more | The payee keeps the ordered amount. The bank asks for the excess and debits it only with agreement, once. Without agreement the exposure follows EXC-13. On a restricted, closing or closed account ACC-28 comes first |

At BE and FR the law makes the payer's bank answer for a payment inside the Union that was carried out badly until the payee's bank has the money, and it speaks of the amount of that payment (S077, Article 89(1), S335, L133-22, and S371, VII.55/3). That only the missing part is given back is a reading of this lab, because the payee has the rest. For a payment to or from MA these articles do not apply (S077, Article 2(4), S335, L133-1 IV, and S371, VII.2 §1). The same result is a local choice there. If the payer's bank is in MA, REVIEW decides as in step 2 of **Payments at MA**. A late report follows **Late reports**.

## Payments at MA

No Moroccan text was found that requires a payee check or decides who bears the loss of a wrong number.

1. *Before the order.* The bank shows that it does not compare the name with the account number. The same text is shown for a payment from BE or FR to MA. This is a local choice.
2. *After a report* a bank in MA follows the same steps, without WAP-01 to WAP-03. If the payer gave the wrong number, there is no refund, and the bank helps to recover the money. If the payer's bank or a bank between used another number than the ordered one, REVIEW decides within the ten business days that it has for a Moroccan report in [[Payment-Exceptions]]. The suggestion is to refund by the end of the next business day, because the payer's bank answers for the mistakes of the banks it uses (S250 Article 523). If a bank in MA received the ordered number and credited another account, or holds both accounts, it follows **The payee's bank** above as a local choice.
3. *Return.* A bank in MA sends money back only with the payee's agreement and only as MAD-16 and MAD-17 allow.
4. *Information.* Bank secrecy covers the payee's name at MA. The bank gives it only with the payee's agreement or to an authority that AUQ-02 in [[Authority-Questions]] allows, and says so in its answer. A bank in BE or FR that would give a name to a bank in MA asks compliance first, because personal data would leave the Union.
5. *A complaint* starts the periods of **Time** and **More time** in [[Customer-Complaints]].
