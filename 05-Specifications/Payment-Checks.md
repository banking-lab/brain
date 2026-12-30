# Checks on an ordinary payment

Research draft · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These rules say which checks for crime money and for frozen names an ordinary euro payment between BE and FR passes, and what happens to the order and the money if a check does not clear it. They fill the place that [[Ordinary-Transfers]] leaves open. Public cases are in [[Payment-Check-Cases]], sources and their limits in [[Stopped-Payment-Evidence]]. All names and lists are invented. The lab screens nobody and sends no report.

**Words.** An *alert* is a first sign that a name could be on a freeze list or that money could come from a crime. It is no finding. A *suspicion* is the recorded finding of compliance that SUS-03 describes. The *unit* is the financial intelligence unit of the country of the bank. An *opposition* is its order not to execute a payment or not to release money. *Compliance* means the people whom the bank has assigned to these decisions. The *last window*, *held*, *sent* and *suspense* mean what [[Ordinary-Transfers]] says. The *list version* is the state of all freeze lists that the bank uses at one moment. The *payer* and the *payee* of a joint account mean every holder of it. An alert on one holder therefore stops the whole joint account, but no other account of the other holder.

**What this set leaves to others.** These points are drafts in other notes and not part of an approval of this set:

- instant payments, payments with MA, payments inside one bank and payments that FR passes on, in [[Stopped-Payments]]
- how a freeze list reaches the bank and who is compared with it, beyond SUS-01
- what a recorded freeze or a decision of a court or prosecutor does to the money, in [[Account-Lifecycle]], and a freeze that rests on a wrong match, in [[Stopped-Payments]]
- a warning to a payer who may be deceived, and a doubt about who gave the order, in [[Stopped-Payments]]
- a payment that the payer denies, a Recall and a complaint, in [[Payment-Exceptions]] and [[Customer-Complaints]]
- what the law of MA keeps secret, in the table of the same name in [[Stopped-Payments]]
- the end of a relation with a customer, in [[Ending-Accounts]].

If such a fact occurs and its draft is not approved, the case goes to REVIEW. An assigned person decides and records the reasons, and every time limit goes on running.

## External constraints

| Rule | Condition | Decision |
|---|---|---|
| SUS-01 | A bank in BE or FR offers instant transfers | It checks its own customers against the asset freeze measures of the EU immediately after a new or changed measure takes effect, and at least once every calendar day. The check includes settling the alerts, also on a closed day. While executing an instant transfer inside the Union it does not check payer or payee against those lists again. |
| SUS-03 | The bank knows, suspects or has reasonable grounds to suspect that the money of a payment comes from a crime that the law names, or finances terrorism | It reports to the financial intelligence unit of its country before it executes the payment and names the time limit. At MA doubt about the identity of the person who ordered or receives the payment is enough for a report. An attempt and a refused order are reported too. If the payment cannot be delayed by its nature, or, at BE and FR, if a delay would hinder the investigation, it may execute first and must report at once afterwards. A suspicion found after execution is reported at once too. At BE a report made afterwards under these exceptions says why it could not come before. At FR the bank sends the unit without delay whatever confirms, changes or refutes a report. |
| SUS-08 | The bank refuses an order, or has reported or may report a suspicion | At BE and FR it gives notice of a refusal at the earliest opportunity and within the execution time, with the reason and the way to correct a mistake if possible, unless other law forbids it. It never tells the customer or others outside the exceptions in the law what the law of its country keeps secret. The table **What stays secret** names it. |

**What stays secret**

| Bank | What nobody outside the exceptions in the law may learn |
|---|---|
| BE | That information was, is or will be sent to the unit, or that an analysis for crime money is under way or possible |
| FR | That a report was made, what it says, what followed it, and an opposition |

## At the payer's bank

| Rule | Condition | Action and result |
|---|---|---|
| CHK-01 | An accepted order waits for its sending under SCT-03 | It passes only if three checks have cleared it: the payer was compared with the freeze lists and no alert on the payer is open, the name of the payee was compared with the freeze lists, and the order was checked for signs of crime money. Record for each check its result, its time, who or what made it and the list version. **What counts as cleared** says when a result still counts. |
| CHK-02 | A check has no recorded result, or the system for it does not work | The order is not cleared, and nothing is sent. Alert operations at once. When the check works again, make it. The hold and all time limits stay as they are. |
| CHK-03 | An alert on the payer is open | Send nothing from the account. ACC-01 refuses new orders. Compliance settles the alert on the same calendar day. If it cannot, point 3 of **A name on the other side** applies. If the match is disproved, waiting orders go on. If it is confirmed, a freeze is recorded, and the case goes to REVIEW. |
| CHK-04 | The name of the payee resembles an entry on a list | Send nothing and keep the hold. Follow **A name on the other side**. |
| CHK-05 | The order shows a sign of crime money | Send nothing and keep the hold. Compliance decides whether there is a suspicion, at the latest 30 minutes before the last window. A later decision still counts if the order can be sent by the last window, and the delay is recorded. At FR compliance asks the customer about the origin and destination of the money, the purpose and the person who benefits, if the payment is unusually complex or large or shows no economic reason or no lawful purpose. The question mentions no check for crime money. Without a suspicion the order goes on. |
| CHK-06 | A suspicion about an order that is not sent is recorded | Report it to the unit under SUS-03 at once. Until the arrival of the report is proven, nothing is sent. Then follow **After the report**. |
| CHK-07 | The unit opposes the payment | Send nothing and keep the hold, also after the last window. Follow **Opposition**. If the order was already sent, tell the unit at once, and **After the sending** applies. An order that has already ended stays ended, and the unit is told that too. |
| CHK-08 | The last window has passed, and an order was not cleared or not decided | End the order once as refused, directly after the window. Lift the hold, unless an opposition, a freeze or an unsettled finding under **A name on the other side** keeps it. Tell the payer under CHK-09. Review at once what the bank owes the payer. An order that is opposed ends as **Opposition** says. |
| CHK-09 | The bank refuses or ends an order under these rules, or the customer asks about a stop | Follow **What the customer is told**. |

**What counts as cleared.** A result counts only for this order. A comparison of a name counts for the list version with which it was made. If a newer version is in use before the sending, compare the payer and the payee with its new entries first. An alert or a suspicion that is recorded after a check has passed takes the clearance away until it is settled. SCT-03 reads all results in the step of the sending. If that step comes first, the order is sent, and what is found later follows SUS-03 and, for a confirmed name, a notice to the authority on the same day. A crash before a result was recorded means that the check was not made.

**After the sending.** An instruction that the service may already have is never stopped. If a match of the payee is confirmed or an opposition arrives while it is proven that the instruction has not left the bank, this counts as a legal restriction recorded after the sending. **A restriction after the sending** in [[Ordinary-Transfers]] then holds the delivery back, and the case goes to REVIEW. No decision there delivers it to a confirmed person or while the opposition lasts. This concerns only the amount of this payment, unless an opposition names the account. A suspicion recorded while it is proven that the instruction has not left counts in the same way, because the law forbids to execute before the report. It holds the delivery back only until the arrival of the report is proven. A mere alert does not hold back an instruction after the sending. If the money goes back to the account, it stays stopped as long as **A name on the other side** or **Opposition** keeps a hold.

**Which rule keeps the hold.** As long as an opposition, a freeze or an open question whether the payer is linked to a listed person lasts, no rule lifts the hold. This comes before SCT-02, SCT-03 and ACC-05, and before every other sentence of this note that lifts a hold.

**Several grounds.** An alert on a name, a sign of crime money and an opposition stop the order separately. It goes on only when every one of them has ended.

**No general suspicion.** Each order is judged by itself. An earlier alert or report about the customer is a reason to look more closely and never by itself a reason to refuse. A payer whose order was refused can order again, and the new order is checked anew.

### A name on the other side

1. *Compare further.* Compliance settles the alert on the day on which it is raised. The bank can ask its customer or the other bank for a date of birth, an address or another detail, without saying why.
2. *Disproved.* A verified detail shows that the payee is not the person on the list. The order goes on.
3. *Still open.* If the alert is open at the end of the day, compliance opens an incident and asks the authority for freezes on the next business day. It asks again every fifth business day, and every tenth a second authorised person reviews the case, until the alert is settled. Time alone never clears a name. If the last window passes, CHK-08 ends the order. The alert is still settled, because it would stop the next order too.
4. *Confirmed.* The order ends at once and is never sent. The bank tells the authority on the same day. Two authorised people check by the end of the next business day whether the payer acts for the listed person, holds the money for that person, or is owned or controlled by that person. If nothing recorded shows this, lift the hold once. Otherwise, or if they have not decided in time, the hold stays, and the case goes to REVIEW.

### After the report

1. *Wait for the unit until one minute before the last window.* An instruction of the unit is followed.
2. *Decide.* If the unit is silent, two authorised people decide at the latest 30 minutes before the last window whether to send or to refuse. They record why. At BE the starting point is to refuse, and at FR to send. They can depart from it for a recorded reason, at BE above all if a refusal could warn the customer, at FR only if other law forbids the payment.
3. *Send.* The decision to send clears the order one minute before the last window and not earlier, so that the unit has the time until then. SCT-03 then sends it at once. A decision after that moment clears it at once and still counts if the order can be sent by the last window. If an opposition arrives before the step of the sending, nothing is sent.
4. *Refuse.* End the order at once, lift the hold once and tell the payer under CHK-09.
5. *No decision.* If the two people have not decided when the last window has passed, CHK-08 applies, and an incident is opened.

### Opposition

An opposition covers the payments and accounts that it names. If it names an account, nothing leaves the account, ACC-01 refuses new orders, and money that arrives is credited and cannot be used. All of it is free on the next working day after an opposition that ends without a decision. At BE it lasts at most five working days from the notice to the bank, at FR ten working days from the day on which the notice was issued. The day after that event is day 1, and the opposition ends when the last day has ended. Saturdays, Sundays and legal holidays do not count. At FR no text that was read says so for Saturday. There it is a choice of this lab, and both possible end dates are recorded.

1. *It ends without a decision.* The last window has then normally passed. On the next working day the bank ends the order once as refused, lifts the hold and tells the payer. If the last window has not passed, **After the report** applies again from point 2.
2. *A court or prosecutor decides.* The bank follows the decision. A seizure or sequestration goes to REVIEW as a legal restriction. If the decision only allows the payment, point 1 applies.
3. *The payer withdraws the order, or it ends for another reason.* The order ends at once and is never sent. The hold stays until the opposition has ended or a court or prosecutor has decided.

## At the payee's bank

| Rule | Condition | Action and result |
|---|---|---|
| CHK-10 | An item has settled, and the name of the payer resembles an entry on a list or could not be compared | Debit the settlement asset and credit suspense instead of the account. Follow points 1 and 3 of **A name on the other side**. If the comparison cannot be made, alert operations at once and make it as soon as it is possible again. If the match is disproved, move the money from suspense to the payee's account once and at once, with the day of the settlement as value date. If it is confirmed, tell the authority on the same day, credit nobody and send nothing back. The case goes to REVIEW. |
| CHK-11 | An alert on the payee is open | Credit the account under SCT-05. No money on the account can be used until the alert is settled. Compliance settles it on the same calendar day. If it cannot, point 3 of **A name on the other side** applies. If the match is disproved, all of it is free at once, unless another ground stops it. If it is confirmed, ACC-27 applies. |
| CHK-12 | Money that was credited or is in suspense shows a sign of crime money | An alert alone changes nothing. Compliance decides by the end of the next business day whether there is a suspicion. If there is one, report it at once and follow **Money under a suspicion**. If nobody has decided in time, open an incident, and a second authorised person decides on the following business day. The money can be used until a suspicion is recorded. |

An open alert on the payer is no reason for a Return, also if the time in SCT-12 runs out. If the bank does not hold the account number, or the account was closed before the settlement, SCT-06 asks for a Return. It is not sent while a name alert, a suspicion or an opposition is open. The money stays in suspense. When every one of these grounds has ended without a freeze or a seizure, the Return is sent at once if its last window has not passed. If it has passed, or if a match is confirmed or the money is seized, the case goes to REVIEW. After a missed window REVIEW decides by the end of the first business day after the last ground has ended. A sign of crime money alone does not hold the Return back. If the account closes while the money waits in suspense, a disproved match leads to the named obligation to the former holder under ACC-26. If the payee has not been credited by the end of the day of the settlement, the bank tells the payee that an amount has arrived and cannot be credited yet.

### Money under a suspicion

1. *What is stopped.* The credit that raised the suspicion, at most what is left of it. Other money on the account counts as spent first. ACC-02 treats the stopped amount as set apart. The rest of the account can be used, and this stop is no block of the account. An order that is already held and needs the stopped money waits as under CHK-06.
2. *How long.* If the unit does not oppose by the end of the first working day after the report, the money is free on the next working day. If it opposes, the periods of **Opposition** count. After an end without a decision the money is free on the next working day. A seizure goes to REVIEW.
3. *No way back.* A suspicion gives no right to send credited money back. That needs the consent of the payee or a decision of a court or authority.
4. *No posting.* Credited money stays in the balance of the payee. No stop moves it to an account of the bank.
5. *Money still in suspense.* It stays there while the alert on the name is open. If the match is disproved, it is credited, and points 1 to 4 apply from then on. The days in point 2 count from the report.

**Every stop has an owner.** Compliance reviews each stop on every working day. If a stop has neither a recorded ground nor a check that is still under way in time, it is lifted at once. An open alert on a name is never lifted in this way.

## What the customer is told

| Case | Text |
|---|---|
| An order was refused or ended because of an alert, a suspicion or an opposition, or because a check was not finished | The bank has not executed the order, the balance shows what can be used now, and this is how to contact the bank |
| The customer asks while an order waits | The order has not been executed yet |
| An order has ended, and its money stays held | The order has ended and will not be sent. The amount cannot be used yet |
| An amount has arrived and waits in suspense, also after a confirmed match | An amount has arrived and cannot be credited yet |
| Credited money cannot be used | The balance shows it as not available. If the customer asks, the amount cannot be used yet |

- The first text is sent as soon as the order has ended, at the latest by the end of D+1. An opposed order ends later, and the text then follows at once. Until then the second text answers a question.
- A new order that CHK-03 or an opposition refuses gets the first text too. The code ACCOUNT_BLOCKED is for the program and not for the customer.
- The same text covers a name, an alert, a suspicion and an unfinished check, so that it does not show which of them applies. The bank never invents a reason such as a technical fault. It never says that a report was, is or will be made, or that an analysis is under way.
- If money is missing on the account because a part of it is stopped, a refusal uses the first text too.
- Only the people who decide see the ground, the report and the opposition. Support staff, operating agents, public traces and ordinary logs see that the order waits, was sent or was refused, and a case number that explains nothing. OPS-01 to OPS-09 apply to the restricted record.

## Sources and choices

SUS-01, SUS-03 and SUS-08 state the law. That alerts are settled on closed days too rests on the answers in S069, which do not bind. The periods of an opposition come from S494, S498 and S335. S340 paragraphs 161 to 167 could not be opened again for the review of this note, so their content rests on the first reading in [[Stopped-Payment-Evidence]]. S340 and S584 ask a bank to suspend a payment while a name is compared, and to freeze and report after a confirmed match. S495 reads French law so that a reported payment must be executed in time if nobody opposes it, and that a bank which blocks money by itself does so at its own risk. It is a report and no law. That credited money cannot simply go back rests on it too, and for BE that is a reading of this lab. These points are choices of this lab:

- to compare both names at both banks. S584 paragraphs 19 and 20 ask for a check of all parties before the payee gets the money. No Belgian text that names this duty was read
- to compare again if a newer list version is in use before the sending
- to refuse an order that is not cleared by the last window. This has a legal risk, because S077 Article 79(2) forbids to refuse a valid order unless other law forbids the payment
- to refuse at BE and to send at FR if the unit is silent, and to wait until one minute before the last window. The refusal has the same legal risk
- to refuse, and not to send, an order whose opposition has ended without a decision. The law leaves the bank free to execute it then, so this has the same legal risk
- to stop the whole joint account for an alert on one holder
- the 30 minutes before the last window, and the end of the next business day for a sign on credited money
- to ask the authority again every fifth business day and to review an open alert every tenth
- to give the hold back after a confirmed name if nothing links the payer to the listed person. The risk is that S584 paragraph 48 says to freeze the corresponding funds and names no exception for a payer who is not listed
- to treat a confirmed payee or an opposition as a legal restriction if the instruction is proven not to have left the bank
- not to tell the true reason for a name or an unfinished check, and at FR for a mere alert about crime money. This has a legal risk, because S077 Article 79(1) asks for the reason unless other law forbids it. At BE S498 Article 55 forbids to reveal an analysis for crime money
- to keep the hold of an opposed order until the opposition has ended, also if the payer withdraws the order
- to credit the money and block the account during an alert on the payee's name. S069 only asks to suspend instant transfers for that customer
- to hold back a Return while a name alert or a suspicion is open, also if the time in SCT-12 runs out. For a suspicion without an opposition S495 leaves this at the bank's own risk
- to credit money that arrives on an account named in an opposition, and to block it. Neither law describes this
- not to tell the customer at FR that a question serves a check for crime money
- to let the payee use money while there is only an alert about crime money, and to stop it after a report until one working day has passed without an answer. This stop and the block during an alert on the payee's name have a legal risk, because S077 Article 87(2) makes credited money available at once
- to count other money on the account as spent first
- to count from the day after the notice. Neither law says so in words
- not to count Saturday at FR. Ordinary French usage counts it. The hold can then last a few days longer than the opposition, for example until Monday 15 instead of Friday 12 March.
