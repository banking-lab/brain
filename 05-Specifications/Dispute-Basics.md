# Disputes after a payment

Draft for owner review · 2026-12-31 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These are short rules for the disputes that [[Second-Release]] proposes: a payment that the payer denies, a wrong account or amount, a payment sent twice, a question where the money is, a wrong text and a complaint. The owner has not chosen that release, and nothing here is approved. Public cases are in [[Dispute-Cases]]. [[Dispute-Setup]] has the way for messages between the banks, the bookings, the texts, the view and the rehearsal. Its dispute contacts are the *agreed channel* of this note.

**What they cover.** An ordinary payment in euros between a private person who alone holds an account at BE and one at FR, or the other way round. A run declares these rules together with the approved ones of [[First-Release]]. For the lines of **What stops** in [[Handed-Over-Cases]] on a request or question about a payment, a wrong payee, a complaint and a wrong text they are then the *full rule* that HND-01 to HND-03 ask for.

**What they leave to others.** If one of these comes up, HND-01 or the approved rule for it applies, the case stays with a person and every time limit goes on:

- a death, a lost control, an insolvency, a legal restriction, an account that is closing or closed
- a payer who may be deceived, and a suspicion of crime, see [[Payment-Checks]]
- what is owed while no result of a payment is proven, see SCT-07 and SCT-18
- joint accounts, businesses, agents, instant and international payments, payments inside one bank and MA. The long drafts in [[Payment-Exceptions]], [[Wrong-Account-Payments]], [[Transfer-Recovery]] and [[Customer-Complaints]] have more on them.

**Words.** *Exposure*, *payable*, *suspense* and *settlement account* are those of **The accounts** in [[Bank-Day]]. The *decision maker* is the last decision maker named there. *Days* are counted as **Counting** in [[Payment-Exception-Basics]] says: business days of the bank that must act, and open days of T2 for a request, a question and their answers. These are called *T2 days* here. The *check* is the comparison of name and account number before the order (VOP-01 to VOP-04). A *request* asks the other bank for money back. It is a *Recall* if the bank asks for itself, and a *customer request* if the payer asks.

**Two more accounts.** [[Bank-Day]] leaves open who finally bears an amount, and its list of accounts has no place for it. BOK-01 lets a bank book only on that list. In such a run each bank therefore gets two more accounts, and an approval of these rules would have to allow them beside that list (question 156 in [[Owner-Choices]]). *Loss*, usually a debit, holds what the bank finally bears. *Between banks* holds what one bank owes the other because of a mistake, a debit at the bank that is owed and a credit at the other. Each amount there is one item, as in BOK-02, and the check of a cut counts both accounts. Neither is part of the free money of BOK-09.

| Rule | Condition | Proposed decision |
|---|---|---|
| DSP-01 | A customer reports something about a payment, or the bank finds it itself | Open one case for this payment and find the cause. Follow **The cause**. |
| DSP-02 | The cause gives the payer a refund | Give the money back once, by the end of the next business day. Follow **The refund**. |
| DSP-03 | The payment should not have been sent as it was, or the payer made a mistake | Try to get the money back once. Follow **Asking the other bank**. |
| DSP-04 | A bank receives a request | Ask the payee and answer by T2 day 15. Follow **Answering a request**. |
| DSP-05 | The payee's bank credited another account or another amount than the payment says | Put its own mistake right. Follow **A mistake of the payee's bank**. |
| DSP-06 | A customer asks where a payment is, or when it was credited | Look first, then ask the other bank once. Follow **Where is it?** |
| DSP-07 | Money comes back, or an exposure is open | Share what comes back and decide who bears the rest. Follow **What comes back** and **Who bears the rest**. |
| DSP-08 | One bank answers to the other for a failed check | Record the amount at both banks. Follow **Between the banks**. |
| DSP-09 | A person is not content with the bank | Confirm the complaint and answer it in time. Follow **Complaints**. |
| DSP-10 | A text about a payment was wrong or missing, or a customer asks for compensation | Follow **A wrong text and compensation**. |

## The cause

1. *Who reports.* The holder of the account, once verified. The time limit runs from the first word, and the check of the person is due before it ends. Anybody else gets a case number and learns nothing about an account.
2. *One case.* Every report about the same payment joins it, and the earliest date counts. The case shows each date that runs. It is a complaint too if the report says that the payment was not ordered, went wrong or is missing by a fault of the bank (DSP-09).
3. *First stop the harm.* If a login may be in other hands, CUS-06 blocks it at once.
4. *Use the first line that fits.* The records of the bank decide, together with what the payer says under **What the payer says** in [[Payment-Exception-Basics]].

| What is found | Cause | What follows |
|---|---|---|
| The payer's bank sent the order twice, to another number or for another amount, or debited another amount | Mistake of the payer's bank | Refund as **The refund** says. DSP-03, except if only the debit was wrong |
| The payer denies the order | Not ordered | EXC-07 and DSP-03 |
| The payee's bank received the right number and amount and credited something else | Mistake of the payee's bank | No refund. DSP-05 |
| The check was due and failed, and the money reached somebody else | Failed check | Refund and DSP-03. DSP-08 if it failed at the payee's bank |
| The payer entered or confirmed a wrong number or amount | Mistake of the payer | No refund. DSP-03 |
| The payer only asks where the money is | A question | DSP-06 |

5. *Did the check fail?* It failed if it was not done before the order, if a match was shown although the name was another one, if a warning or a returned name was missing, if it could not be done for a technical reason, or if the bank cannot prove what it showed. It did not fail if a correct result was shown, also a warning, and the payer went on. It also gives no refund if a correct check would have shown a match for the name and number that the payer entered. A doubt goes against the payer's bank.
6. *A payer who changes the story.* A new statement counts as [[Payment-Exception-Basics]] says. After a refund it is only evidence.
7. *The payer learns* the cause as far as it is proven, what happens next and by when. What is not known is called not known.

## The refund

1. *How much.* The whole debit, with its value date, against an exposure of the bank. The law asks for this for a payment that was not ordered (EXC-07). A payment that the bank itself sent twice, to another number or for another amount counts as not ordered. If the second sending had no debit of its own, nothing is given back. If only the debit was wrong and the bank sent exactly what was ordered, the whole debit is given back too, and nothing is asked back from the payee. The exposure is what the customer got back plus what left the settlement account without a debit. A part of the payable that was never sent lowers it at once.
2. *When.* By the end of the next business day after the report or after the bank found it. The refund never waits for the other bank, for a request or for a complaint. For a failed check it runs from the proven settlement if that is later.
3. *Only once.* First look whether the payer already has the money back, for example under SCT-04, SCT-06 or SCT-18. Only what is still missing is given back.
4. *Too late.* A report after 13 months gives no refund, except in the cases that EXC-07 and **After 13 months** in [[Payment-Exception-Basics]] name. If the bank's own records show its mistake, a report is never too late. For a failed check the same 13 months count.
5. *After the bank's own mistake with the number or the amount* the bank says that the payment as ordered needs a new order, and that the payee may still hold money. If only the debit was wrong, it says instead that the payment was sent as ordered.
6. *Suspected fraud of the payer.* Only what EXC-07 says lets the bank hold a refund back.

## Asking the other bank

1. *Not settled yet.* If the payer's bank made the mistake, or a verified payer denies the order, it asks the service at once to cancel the item, as HND-02 says. A second sending with the same message ID is left to the service. A proven cancellation is booked under SCT-04, or under SCT-18 if the payer already has the money back. For a mistake of the payer or a failed check the bank waits for the settlement.
2. *Settled.* One request goes out on the day of the report or, at the latest, by the end of the next business day. It never goes out before the settlement is proven.

| Cause | Kind of request | Last day for sending it |
|---|---|---|
| The payer denies the order, and the bank has no proof beyond the login record that the payer gave it | Recall for fraud | 13 months after the execution |
| The bank sent it twice, to another number or for another amount | Recall as a duplicate or technical error | T2 day 10 after the execution |
| The payer made the mistake, or the check failed | Customer request, if the payer wants it | The payer's wish must reach the bank within 13 months after the debit |

3. *Only one.* A payment gets one request, whatever is found later. If a second reason turns up, an operator tells the other bank over the agreed channel. If the last day has passed, no request goes out, the case says so, and the bank asks the other bank over that channel whether its customer will give the money back. That is no request. The payee can then only order a new transfer.
4. *No Recall with a wrong reason.* If the bank has proof that the payer gave the order, it sends no Recall for fraud. The payer can still make a customer request.
5. *Waiting.* The bank counts from the proven delivery. Until an answer comes the payer hears *no answer yet*, never *refused*. On the first T2 day after day 15 the bank sends one reminder and alerts operations. A late answer still counts.
6. *The answer is no.* The payer hears it at once, with the reason as far as the law allows. If the payer had made a mistake or the check had failed, the payer can ask for what the banks know about the receiver, because the payer may need it for a court. The payee's bank gives the name, the address, the account number and the day of the credit. The payer has it within five business days after asking. If another law could forbid it, compliance decides first. At BE the law speaks of a request in writing. The lab accepts any form.
7. The lab charges nothing for this.

## Answering a request

1. *Match it.* If the payment is unknown, was rejected or has already been returned, answer no with the true reason. If it has settled and is not credited yet, finish that first under SCT-05 or SCT-06.
2. *Ask the payee* on the day of receipt, or on the next business day if the bank is closed. Say which payment is meant, what the other bank reports, that the payee can agree or refuse until the end of T2 day 14, and that a court decides if the two sides disagree. If compliance has recorded a suspicion about this money, it decides first whether the payee may be asked.
3. *Nothing is blocked.* A request alone leaves the payee's money free.
4. *The payee agrees* and has enough free money. In one step debit the payee once with the full amount, credit payable and store one positive answer with the money. Its last window is 16:00 on T2 day 15, as [[Clearing-Settlement]] says. When it settles, debit payable and credit the settlement account. If it is rejected, debit payable, credit the payee once with the old value date and answer no.
5. *The payee agrees but has too little free money.* Nothing is debited or blocked. The bank looks again on each T2 day until the end of day 14.
6. *The payee refuses, does not answer or still has too little money.* Answer no by the end of T2 day 15, after a refusal at once. The reason is true (PRF-03). *Refused* is said only if the payee was asked and refused. No answer from the payee is called no answer.
7. *Events.* If the account is restricted, closing or closed, or its holder has died or lost control, nothing is debited. HND-01 applies, and the answer is no without that fact.
8. *After the answer* a payee who wants to give money back orders a new transfer. The same goes for a payee whom the bank asked without a request.

## A mistake of the payee's bank

1. On the day on which it learns of it, the bank credits the right payee with what is missing, with the value date of the settlement. If the money stands with another customer, it does so against its exposure.
2. It asks the customer who got the money or too much of it. It debits only with agreement, once, and clears the exposure. Without agreement within 14 calendar days the exposure goes to **Who bears the rest**. Until then the money of that customer stays free.
3. The payer gets no refund. The payer's bank sends no request, because the payer could then have the money back while the right payee keeps it too. It tells the payee's bank what is wrong and asks for the correct credit.
4. If the payee's bank cannot show that it got the money in time, SCT-07 and SCT-14 say what the payer's bank owes.

## Where is it?

1. The bank looks at its own records at once and tells the customer what they show, also if the debit is older than 13 months. This is free. If no result is proven, SCT-21 and SCT-07 go on and nothing here starts.
2. *The payer asks,* and the payment has settled. The payer's bank sends one question to the payee's bank at once, at the latest by the end of the next business day. If the debit is older than 13 months, the scheme knows no question any more. The bank then asks over the agreed channel and tells the payer what it learns. The payee's bank answers by T2 day 10 after receipt: credited, with the day and the value date, or not credited, with the reason. The question moves no money and is no request.
3. *It was not credited.* The payee's bank credits at once under SCT-05, or sends the money back under SCT-06, and looks at what it owes for the delay.
4. *It was credited late or with a wrong value date.* The payee's bank corrects the value date.
5. *The payee asks* the own bank. That bank answers from its own records. If nothing has settled, it says that nothing has arrived, except where [[Service-Setup]] tells it to say that it is still looking.
6. After day 10 without an answer the bank sends one reminder and alerts operations. The customer hears *no answer yet*.

## What comes back

1. *One balance for each payment.* A Return and a positive answer to a request for the same payment count together, also if the answer is late. They never give the payer more than was debited and not yet given back.
2. *The order.* Money first clears the open exposure for this payment. Then it goes against a loss already booked for it. Only the rest goes to the payer, up to what the payer is still missing. What is left after that stands in suspense under EXC-01.
3. A new transfer that the payee orders is not such money. It is credited under SCT-05 like any other and changes no exposure and no loss, so the payer can end up with both. The owner chose this on 29 December 2026 for a denied payment, see [[Decision-Log]]. Here it holds for every cause.
4. A positive message without proven money changes no balance.
5. If BE has already recorded that FR owes it the amount, money of point 1 from the payee first lowers this item at both banks, see **Between the banks**.

## Who bears the rest

1. *The facts.* Two operators record them within five business days after the last of these: the exposure arose, the settlement was proven, the last request, question to a customer or claim against the other bank ended. A request that nobody answers counts as ended here at the end of T2 day 15, and a claim at the end of its ten business days. What comes back later still follows **What comes back**. They say who ordered the payment as far as it is proven, what each side did and what is still open.
2. *The decision.* Within ten more business days the decision maker chooses one of two ways and records the reason:
   - the bank bears the amount. It is booked from exposure to loss. After a mistake of the payee's bank (DSP-05) this is the only way here, because the customer who got the money has already refused. A claim against that customer is a matter for a court
   - the bank asks the payer to pay. This is allowed only if the payer ordered the payment and the payee has the money, or if EXC-08 puts a share on the payer. The most that the bank can ask for is that share or the open exposure, whichever is less.
3. *Asking.* The text names the payment, the amount and the reason, and says that the bank takes nothing without agreement. The payer has 14 calendar days, and silence means no. With agreement the bank debits once, only from free money. Without it the decision maker books the loss within ten business days. A claim in court is outside the lab.
4. *Never by itself.* No time limit turns an exposure into a debt of a customer or into a loss.
5. *It cannot be decided yet,* for example because a mediator has the case. The decision maker records why and looks again once a month.
6. After a payment that nobody ordered, a refusal by the payee or an answer by the payer never undoes the refund.

## Between the banks

1. If the check failed because of the payee's bank, that bank makes good the damage of the payer's bank. The law says so. The payer's bank refunds first. Within five business days after that it sends its proof and names the amount that it still bears.
2. Two operators of the payee's bank confirm or refuse within ten business days, with reasons. The claim is only for what the payer's bank still bears at that moment, after everything that has come back. If that is nothing, neither bank books anything. Otherwise the payee's bank debits loss and credits *between banks*, and the payer's bank debits *between banks* and lowers its exposure, or its loss if it has already booked one. Both name the same payment and amount.
3. No money moves for this in these rules, because the service knows no such payment. The item stays open and is named at the end of the run.
4. If money comes back under **What comes back** afterwards, the payer's bank books it against this item and tells the other bank, which lowers its debt and its loss by the same amount.
5. If the payee's bank refuses or has not replied by then, the exposure stays with the payer's bank and follows **Who bears the rest**.

## Complaints

1. *What it is.* Every word in any form that says that a person is not content with the bank, or that disputes what it did. A plain question is none. In doubt it is one. A complaint moves no money and changes no other time limit. What it reports counts as reported when it reached the bank.
2. *Receipt.* By the end of the next business day, with a number, the time of receipt, the matter in the words of the person, the last day for the answer and the outside body. Not needed if the answer goes out on the same day.
3. *Answer.* By the end of business day 15 after receipt. It takes up each point and says what was found, what the bank decides and why, and what happens by when. It names a refund only once it is decided. Somebody else than the person who decided before takes part.
4. *More time.* Only if the reason is outside the control of the bank, such as an answer that the other bank still owes. The person gets a holding reply by day 15 with the reason and the last day. The full answer comes by business day 35 after receipt, and at FR no later than two months after the complaint was sent. If something is still missing on the last day, the answer says what is known and what is not.
5. *Without such a reason* the bank answers on day 15 with what it knows. What is late is recorded as late, goes to the decision maker and stays open.
6. *Where next.* Every receipt, holding reply and answer that does not give all that was asked for names the outside body, its address, that it is free and its time limits: Ombudsfin at BE, and the consumer mediator that the bank has named at FR. The person can also go to court.
7. *Through an outside body.* It is the same complaint with the same first day, or a new one if the bank did not know it. An earlier day that the body sets counts, a later one changes nothing. The bank sends the body its file and leaves out a reason that must stay secret. While the body has the case, the bank asks the customer for no money about it. A proposal moves no money by itself. The decision maker accepts or refuses it within ten business days.

## A wrong text and compensation

1. A notice of a payment follows NTC-06. The books and proven messages count, and a new notice names the wrong one.
2. If the customer lost money because of a wrong or missing text or another breach of a duty, two operators record the breach, the harm and the proof. The decision maker decides within the time of the complaint whether the bank owes it. If so, the bank credits once the full harm that the law or the contract makes it repair, and books it as loss. What the customer already got back is taken off.
3. If the same mistake can concern others, the bank looks for them and tells them.

## What a judge can say

A run passes only if the money, the dates and the words are right together. A refund that came late fails, even if every balance is right at the end. So does an answer *refused* although nobody asked the payee. If the time of the report, of the proven delivery or of the answer is missing, the check that needs it is inconclusive.

## Sources and choices

No new source was read for this note. It repeats the parts of longer drafts that need no answer to an open question. [[Wrong-Account-Evidence]], [[Payment-Exception-Evidence]], [[Ordinary-Evidence]] and [[Customer-Complaint-Evidence]] examine the sources with their limits.

- *Law at BE and FR.* The refund after a denial and its day (EXC-07). A refund after a failed check without delay, and the damage between the banks (S051 Article 5c(8)). No liability for a wrong number that the payer gave, but reasonable efforts to get the money back and information for a claim (S077 Article 88). The duty of the payee's bank to the payee (S077 Article 89(1)). 15 and 35 business days for a complaint about a payment (S077 Article 101(2)).
- *Rules of the scheme.* The two kinds of request, one of each per payment, ten banking business days, 13 months, 15 days for the answer, one question and ten days for its answer (S160).
- *Choices of the lab.* The end of the next business day where the law says only *without delay*. One request in all, although the scheme allows a Recall and a customer request. A doubt about the check goes against the payer's bank (question 12 in [[Owner-Choices]]). No debit of a customer without agreement, also where the law or the proof would allow one (question 8 is about one such case). The bank can lose money by this that it could have claimed. The five, ten and 14 days for a claim, a decision and an answer. A new transfer by the payee does not count against a refund. The claim between the banks that stays open. The same periods for complaints that are not about a payment (question 35).
- *What changes.* The new EU regulation on payment services changes refunds and duties on fraud. These rules must be compared with it before an approval, see the task `new-payment-regulation`.
