# Stopped payments

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note says what a bank does with a payment when a name could be on a freeze list, when it suspects crime money, or when it fears that the payer is being deceived. Sources and limits are in [[Stopped-Payment-Evidence]]. Public cases are in [[Stopped-Payment-Cases]]. The lab uses invented names and lists. It screens nobody and sends no report.

**Which rule comes first.** A confirmed freeze, an attachment and a closed account follow [[Account-Lifecycle]]. SUS-11 alone decides whether a freeze rests on a wrong match. Its finding ends the freeze, although **Proof of an ending** and **How the fallback ends** there ask for an act of the authority. A dead holder or one who lost control follows [[Account-Holder-Events]]. Missing sender or payee data follow MAD-16 and MAD-14. Money that matches no payment follows EXC-01 to EXC-03. A payment that the payer denies follows EXC-07 to EXC-12. If one of these rules also stops the payment, it stays stopped until every ground has ended.

**Name the ground.** An unusual payment is only an alert. It starts a check and is no ground by itself. The check ends as cleared or with one of these grounds, recorded with its time and author.

| Ground | Meaning | Rules |
|---|---|---|
| Possible listed name | A customer, or the other party of a payment, resembles an entry on a freeze list and the comparison is not finished | SUS-01, SUS-02, SUS-12 |
| Suspicion | The bank knows, suspects or has reasonable grounds to suspect that the money comes from a crime or finances terrorism | SUS-03 to SUS-05 |
| Fear that the payer is deceived | The payer gave the order, but it looks as if somebody tricked the payer | SUS-06, SUS-07 |
| Doubt about who ordered | Somebody else may have used the payer's login | SUS-07 |

Each ground stops a payment or money separately. When one ends, the stop stays until every other ground has ended too.

**Time limit** below means the last moment at which the bank can still send the payment in time. For an ordinary transfer that is the last sending window before the end of D+1. For an international payment it is the last moment that still lets the payee's bank have the money by the agreed time in UNF-01. For a payment between two accounts of the same bank LOC-02 in [[Same-Bank-Payments]] gives ten seconds at BE and FR. At MA it is the end of the business day of receipt, a proposed value, and for an order of a closed day the end of the next one. For an instant transfer the clock in [[Instant-Transfers]] applies and nothing in this note stretches it.

## Rules

SUS-01, SUS-03 and SUS-08 only state the law. They stand in [[Payment-Checks]] and hold for everything here.

| Rule | Condition | Decision |
|---|---|---|
| SUS-02 | The check of a customer has raised an alert that is not settled | Stop the payments of this customer as the table **While a name is checked** says. Settle the alert on the same calendar day. A confirmed match is an asset freeze under ACC-08. A disproved one ends this ground at once. |
| SUS-04 | An alert or a suspicion concerns a payment that has not been sent | Follow **Before sending**. The stop covers this one order. |
| SUS-05 | An alert or a suspicion concerns money that arrives for a customer | Follow **Money that arrives**. |
| SUS-06 | A bank in BE or FR fears that a payer is being deceived, and the order meets every condition of the contract | This fear alone does not allow the bank to refuse the order. It may block a payment instrument only if the contract allows it, for an objective reason about the security of this instrument or a suspicion that it is used without authority or by fraud. The bank then tells the payer before the block or at once after it, unless security or law forbids that, and ends the block when the reason has gone. A third ground of the law, a payer who may not repay a credit line, does not occur in the lab. |
| SUS-07 | A bank fears that a payer is being deceived, or doubts who gave the order | Follow **Warning the payer**. |
| SUS-09 | SUS-08 or the table **What stays secret** keeps the true reason back | Follow **What people are told**. |
| SUS-10 | The unit opposes a payment, or a stop under this note has lasted to its next review | Follow **How a stop ends**. |
| SUS-11 | A freeze has been recorded, and somebody says or the bank sees that the holder is not the person on the list | Follow **A freeze on the wrong person**. The money stays frozen until that part ends the freeze. *Holder* here also means a former holder, an heir, an agent, a director, a representative or an owner of the holder whose own name was matched. |
| SUS-12 | The other party of a payment is no customer of the bank and resembles an entry on a freeze list | Follow **A listed name on the other side**. |

**How a stop is recorded.** A stop under SUS-02, SUS-05 or SUS-10 is the kind “Bank's own debit block” in ACC-08 with its legal ground, limited to the orders or the amount that this note names. ACC-02 therefore leaves the amount out of the money available for new orders. A new order that needs it is refused under ACC-03 with the text in **What people are told**. No new hold is made for it. It is not an attachment or a freeze, and nobody but the customer gains a claim to the money.

## While a name is checked

For an ordinary payment between BE and FR, CHK-01 to CHK-12 in [[Payment-Checks]] come first. This part serves every other payment, and what those rules leave open.

| Payment of the customer | Until the alert is settled |
|---|---|
| New order of this customer, of any kind | Refuse at once under SUS-08. No new hold. For ordinary and international orders this is a local choice with the legal risk in **Before sending**, point 4 |
| Instant, received before the alert and not sent yet | Refuse at once under SUS-08. Lift its hold once |
| Instant, arriving, no positive answer given yet | Answer that the payment cannot be executed, within the time in INS-04 |
| Ordinary or international, received before the alert and not sent yet | Do not send. Keep the hold until the alert is settled, at the latest until the time limit. Then refuse and lift the hold once. The money stays unusable |
| Between two accounts of the same bank at BE or FR, not booked yet, also if only the payee has the alert | Refuse at once under SUS-08. Lift its hold once, if there is one |
| Between two accounts of MA, not booked yet, also if only the payee has the alert | Do not book. Keep the payer's hold until the alert is settled, at the latest until the time limit. A new order of a payer without an alert gets such a hold too. At the time limit refuse the order and lift the hold once. After a refusal the money is free again, unless the payer has the alert too |
| At MA, not accepted because a permission or document is missing | Nothing waits. MSG-02 in [[Message-Contracts]] has closed the order as not executed, and a new one falls under the first row |
| Already sent | Do nothing to it. Its result is recorded as usual. If the match is confirmed, ACC-25 applies |
| Settled for this customer | BE and FR credit it once and keep it unusable. MA records it in restricted suspense |
| Money already on the account | No new debit |
| Attachment or European order against this customer | Record it with its time, and block and declare what the law asks. Pay the creditor nothing while the alert is open. This is a local choice with a legal risk, because an alert is no freeze. The assigned operator is told on the same day which day is the last to pay. If the alert is still open on the business day before it, compliance decides with legal advice and records the ground. If the match is confirmed, the freeze decides, see [[Account-Lifecycle]]. The creditor learns only that a payment is not possible yet, and compliance approves the text |

An instant payment that already received its positive answer counts as settled for this customer. The bank then completes it under INS-12 and INS-13 before the amount becomes unusable.

If the match is disproved and no other ground is open, credited money is free at once and an unsent order goes on if its time limit has not passed. MA then credits the money in suspense once, if MAD-16 allows it. If the alert is not settled on the same day, the stop stays, an incident is opened and the head of compliance is told that day. Time alone never ends this stop, because paying a listed person is forbidden. At MA an identity that stays plausible after the analysis counts as confirmed (S252). The reports in [[Moroccan-Vigilance]] keep their own clocks.

**Joint account.** An alert on one holder stops the whole joint account, also for orders of the other holder, because every payment from it could use money of the person on the list. This is a cautious local choice. The other holder's own account is not touched.

**A payment made before the alert was raised.** A measure can take effect before the bank raises the alert. Record both times. If the match is confirmed, the bank does not undo what was sent, credited or spent in between. A payment that was sent and is not final follows ACC-25, which is a local choice here. What is left of the money is frozen. The bank records the payment as a breach of the freeze, with both times, and tells the authority.

## A listed name on the other side

For an ordinary payment between BE and FR, CHK-01 to CHK-12 in [[Payment-Checks]] come first. This part serves every other payment, and what those rules leave open.

[[Freeze-Lists]] says which lists each bank uses and from when a new name counts. SUS-02 is about a bank's own customer. This part is about the payee of an order or the payer of money that arrives, if another bank holds that person's account.

1. *Which payments.* Every bank compares both names of an ordinary payment to or from another country and of every international payment, before it sends, credits or passes on the money. For an instant transfer inside the Union neither name is compared with the EU lists meanwhile, as SUS-01 says. FR still compares a cross-border one with the French list within `INSTANT_CHECK_MS`. If the names resemble each other, or the comparison is not finished then, FR refuses the order or answers that the payment cannot be executed.
2. *An order that is not sent.* Send nothing and keep the hold while the names are compared. The bank can ask its customer or the other bank for a date of birth, an address or another detail, in the words that **What people are told** allows. If the match is disproved, the order goes on. If the alert is still open at the time limit, refuse the order under SUS-08 and lift the hold once.
3. *Money that arrived.* It stays in suspense and is not credited while the names are compared. If the match is disproved, credit it once on the same day, with the value date on which the bank received it. An open alert is no reason to send the money back, also if the time in SCT-12 or UNF-05 runs out. The days of UNF-05 start again on the day after the alert ends. The days of SCT-12 do not. If they have passed, step 3 of **How a stop ends** decides for a closed account. Other money that cannot be credited stays in suspense, and REVIEW decides by the end of the next business day on a new transfer that names the original. This credit and the one in point 6 need that no other ground, restriction or closed account stands in the way and, at MA, that MAD-16 and the rule for the purpose allow it. Otherwise the rule for that obstacle applies.
4. *How long.* Compliance settles the alert on the day on which it is raised. If that fails, it opens an incident and asks the authority for freezes on the next business day. Time alone never ends the alert. If the authority cannot exclude the match either, the French guidance leaves the decision to the bank. The head of compliance and a second person then decide and tell the authority. At MA an identity that stays plausible after the analysis counts as confirmed.
5. *Confirmed payee.* The order ends and is never sent. The bank tells the authority on the same day. The money was never made available to the listed person and belongs to the payer. Two authorised people therefore check by the end of the next business day whether a recorded fact shows that the payer acts for the listed person, holds the money for that person, is owned, held or controlled by that person or has that person as beneficial owner. If none does, the hold is lifted once. If the payer only acts for the listed person or holds this money for that person, the hold stays and the authority is asked. If the listed person owns, holds or controls the payer or is its beneficial owner, the payer is covered too. SUS-02 then applies to all accounts of the payer at this bank from the moment at which the fact is found, and a confirmed finding is an asset freeze under ACC-08. The money of the ended order stays unusable in both cases.
6. *Confirmed payer.* The money in suspense is frozen under ACC-08 with the listed payer as the person concerned. The bank tells the authority on the same day. It neither credits the payee nor sends the money back without a permission of the authority. When the freeze ends, the bank credits the payee once, unless the decision says something else.
7. *Already sent or credited.* The bank undoes nothing. If the match is confirmed, it tells the authority, and the other bank as far as secrecy allows. What is left of a credit of a listed payer is kept from use until the authority has answered.
8. *FR in the middle.* FR compares both names before it books a payment between BE and MA. **A payment that FR passes on** says what happens to the hold of the sending bank.
9. *Until the authority answers.* The case has a named owner. The bank repeats its question every fifth business day, and the last decision maker looks at the case every ten business days. A payer whose order ended gets the notice of a refusal under SUS-08. If money for a payee is not credited by the end of the day on which it arrived, the bank tells the payee that an amount has arrived and cannot be credited yet. After a confirmed match it says that a freeze decision stands in the way and that the payee can ask the authority for a permission, but not whose name was matched. SUS-09 and a ban by the authority come first.

That BE and MA compare both names in this way, and points 2 to 9, are local choices built on S340 and S584. Both ask the bank to suspend the payment during the check, and to freeze and report after a confirmed match. S584 speaks of freezing “the corresponding funds” and does not say whether that includes the account of a payer who is not listed. Point 5 reads that it does not.

## Before sending

For an ordinary payment between BE and FR, CHK-01 to CHK-12 in [[Payment-Checks]] come first. This part serves every other payment, and what those rules leave open.

1. *Check.* The bank checks every order for signs of crime money before it sends it. How much it checks depends on the risk, and [[Customer-Risk]] says how that is judged and which signs show only in several payments together. For an instant order, and for a payment between two accounts of the same bank at BE or FR, the check ends at most `INSTANT_CHECK_MS` after receipt. The proposed value is 1,000 ms. A check that has not finished then counts as not cleared.
2. *Cleared.* The order goes on. If the check used up time, the original receipt time still counts.
3. *Instant, not cleared.* This point also holds for a payment between two accounts of the same bank at BE or FR. If the bank needs more time to decide whether there is a suspicion, or has one, it refuses this order at once and lifts the hold once. It never turns the order into an ordinary one and never queues it. A suspicion is reported at once under SUS-03. As a rule the law asks for the report before the payment is sent. It allows a report afterwards if the payment cannot be delayed, and the Belgian unit names instant payments as an example. S493 expects the bank to reject the order if it already has a suspicion. Refusing is therefore a local choice at all three banks, for a suspicion and for a mere alert. It carries the legal risk in point 4. [[Stopped-Payment-Evidence]] explains how the texts fit together.
4. *Other payments, not cleared.* Keep the hold and send nothing. Settle the alert before the time limit. If that is not possible, refuse the order before the time limit under SUS-08 and lift the hold once. Refusing for an alert that is not settled is a local choice with a legal risk, because at BE and FR S077 Article 79(2) forbids the refusal of a valid order unless other law prohibits the payment.
5. *Suspicion about a payment that is not instant.* Report under SUS-03. Until the report is made, nothing is sent. After it, two authorised people decide before the time limit whether to send or to refuse, and record why. They follow an instruction of the unit. Without one the suggestion at BE and MA is to refuse, unless the refusal itself could warn the customer. This is a local choice. At BE it carries the legal risk in point 4. No Moroccan text on it was read. At FR the suggestion is to send, because S495 reads the law so that the bank must execute the reported payment in time if nobody opposes it. A refusal at FR needs another legal ground, recorded by both people. At FR and MA the payment can be sent only if the unit has not opposed it, or if the opposition has ended and no decision of the judge has reached the bank.
6. *Opposition.* An opposition covers every payment and account that it names. At FR it can also name later payments that are linked to the reported one. If the unit opposes the payment before it is sent, send nothing and keep the hold until **How a stop ends** applies. This holds also if the time limit passes. An order that was already refused stays refused. If the payment was already sent, tell the unit at once. If the payer withdraws an opposed order as far as the rule of its product still allows that, or denies it, or closes the account, or if the order turns out to lack valid consent under [[Account-Holder-Events]], the order ends at once and is never sent. As a local choice its hold stays until the opposition has ended or a court or prosecutor has decided, and is then lifted once or follows that decision. This comes before the lifting of the hold in SCT-02, in [[Unfinished-Payments]], in [[Payment-Exceptions]] and in [[Account-Holder-Events]].

Each order is judged alone. An earlier alert or report about the customer is a reason to look more closely. It is never by itself a reason to refuse, and it never shuts a customer out of instant transfers. After a refusal the money is free again. If the customer orders the same payment again, the bank checks the new order and may refuse it on the same facts.

A crash between the decision and the sending changes nothing. The bank reads the recorded decision before it sends. The refusal, the lifting of the hold and the notice each happen once.

At FR these steps also apply to a payment that FR only passes on between BE and MA, before FR books it. The bank that sent it receives the refusal without a reason that would reveal a suspicion.

**A payment that FR passes on.** FR holds no money of the customer, so a check or an opposition at FR stops only FR's own booking. It does not reach the hold at BE or MA, because the notice of the unit goes to FR. While the stop lasts, FR books nothing and the sending bank learns only that the payment has not been executed yet. If the stop ends before the limit in step 1 of **No proof of the booking** in [[Unfinished-Payments]], FR books or refuses. After a confirmed match FR refuses at once. At the limit it refuses in any case, because it can no longer book in time. The sending bank then lifts its hold once under REC-04, or under UNF-03 if no answer has come. If the opposition or a freeze names the sending bank's deposit at FR, FR blocks that amount there. That is an asset of the sending bank, and the customer's hold still ends as above. The sending bank keeps its own duties. If FR may tell it nothing, it decides on what it knows itself. That a refusal at the limit fits an opposition is a reading of this lab, because the opposition only forbids the execution.

## Money that arrives

For an ordinary payment between BE and FR, CHK-01 to CHK-12 in [[Payment-Checks]] come first. This part serves every other payment, and what those rules leave open.

1. *Instant, before the positive answer.* If a suspicion is recorded, or the check cannot be finished in time, answer that the payment cannot be executed, within the time in INS-04. The money never arrives and nothing is credited. A suspicion is then reported.
2. *Instant, after the positive answer.* The payment is completed under INS-12 and INS-13. An alert alone leaves the money usable while the bank checks. Point 4 applies from the moment a suspicion is recorded.
3. *Ordinary or international.* The money has settled, so it is credited once under the rule of its product. An alert alone leaves it usable while the bank checks. MA uses restricted suspense while MAD-16 has not cleared it. If a suspicion is already recorded, point 4 applies from the moment of the credit.
   Between two accounts of the same bank **Before sending** applies until the booking, and point 4 after it.
4. *Suspicion about credited money.* Report at once. From then on the money is not available for new orders. An order that was already held and needs this money follows SUS-04. The amount concerned is the credit that raised the suspicion, at most what is left of it. Other money on the account counts as spent first. The rest of the account stays usable. If an attachment, a freeze or another restriction also holds money there, the two amounts are added, up to the balance, because no text read lets the stopped money count toward the other amount. This is a cautious local choice.
5. *No return.* Today a suspicion gives no right to send the money back. This follows S495 for FR and is a local choice at BE and MA. A return needs the payee's agreement, a Recall that EXC-04 to EXC-06 allow, or an order of a court or authority. If the payee agrees while the stop runs, nothing is debited until it has ended. If the payer's bank asks for the money, the suspicion is no reason to agree, and the answer does not reveal it.

Rejecting an instant payment keeps suspicious money out of the bank. The other way is to accept it, confirm it and block it until the check is complete. S493 allows both and asks for a legal basis for the block. The rejection is the suggestion here, because no text of law with such a basis for a mere check was found at BE or FR. S495 calls a short block of a suspect account legitimate even so. The owner can choose the other way.

## Warning the payer

1. *Before the order.* If the entered payment looks like a known kind of deception, show a warning before the payer authorises it. It names the kind of deception and what to check. The payer chooses to stop or to continue. The result of the payee check under VOP-01 to VOP-04 is shown as well and does not replace this warning.
2. *The payer continues.* Record the warning, its text and the choice. The order is then received and follows its own rules without a further delay. The bank does not refuse it for this fear alone.
3. *The payer stops.* No order exists. There is no hold and no charge.
4. *A sign found only after receipt.* In this point and the next one a payment between two accounts of the same bank at BE or FR counts as an instant order. For an instant order the bank sends or, under SUS-04, refuses. It has no time to ask. For another order it can contact the payer through a channel that it already knew. Without an answer the order goes on at its time limit. A payer who wants to withdraw follows SCT-01, SCT-02 or the rule of the route.
5. *Doubt about who ordered.* If facts recorded before sending point to somebody else, the consent is not proved. Block the login or the instrument at once. At BE and FR the law allows this block only if the contract provides for it. The lab assumes that every contract does. Then contact the holder through a channel that the bank already knew. An instant order is refused at once. If the holder then confirms it, a new order is needed. Any other order follows CFG-06. It keeps its hold and waits until the holder or the reviewer has answered, and is refused at the time limit if nobody has. An unusual amount or device alone is not such a fact. If the payment was already sent, EXC-07 to EXC-12 apply.
6. *From fear to suspicion.* If the facts also show a suspicion under SUS-03, SUS-04 applies. Compliance decides that. The bank does not use SUS-04 only to get round SUS-06.

MA follows the same steps as a local choice. No Moroccan text on this fear was found.

A contract can promise the bank wider rights. This note does not rely on such a clause, because its fairness was not examined. The new EU regulation will turn SUS-06 around, but it does not apply yet. See [[Stopped-Payment-Evidence]].

## What people are told

For an ordinary payment between BE and FR, CHK-01 to CHK-12 in [[Payment-Checks]] come first. This part serves every other payment, and what those rules leave open.

**What stays secret**

| Ground | What the bank may not or does not say | Why |
|---|---|---|
| Suspicion, report or opposition | At BE and FR, what the table **What stays secret** in [[Payment-Checks]] says. At MA, the report and the decisions about it | Law of each country |
| Question of the unit or in a criminal inquiry | That it was asked, answered or refused | [[Authority-Questions]] gives the law and the text |
| Alert about crime money that is not settled | That the bank is checking for crime money | Law at BE. Local choice at FR and MA, because the refusal could reveal a later report |
| Possible listed name | That the name is being compared | Local choice. No law on this was read |
| Fear that the payer is deceived, doubt about who ordered, or missing money | Nothing. The bank gives the real reason, unless the missing money is an amount stopped for one of the grounds above. Only the notice of a block may be left out for security | S077 Articles 79(1) and 68(3) |

The strictest rule of the three countries applies at every bank as a local choice. Where the table says local choice, no law that forbids the reason was found. At BE and FR holding it back is then a legal risk, because S077 Article 79(1) asks for the reason unless other law prohibits it. MA gives the same notice of a refusal, in the same time, as a local choice. No Moroccan text on it was read.

- *Customer.* For a refusal whose reason stays secret the text is always the same: the bank has not executed the order, the balance shows what can be used now, and here is how to contact the bank. It never invents a reason such as a technical fault. The text has a known weakness. Every other refusal names its reason, so somebody who knows the texts can see that one is kept back. A reason for everybody would break the secrecy, and no reason for anybody would break the duty to give one. The same text therefore covers a name, an alert and a suspicion, so that it does not show which of them applies. Where two people decide on a refusal, they also weigh whether this text alone could warn the customer.
- *An ended order whose money stays held.* The text is that the order has ended and will not be sent, and that the balance shows what can be used now. If the payer asks why the amount is not free, the bank says only that it cannot be used yet.
- *While an order waits.* If the customer asks, the answer is that the order has not been executed yet. The status in every channel says the same. If an order waits beyond its time limit because of an opposition, the bank says nothing more than that.
- *Money that arrived.* If credited money is not usable, the balance shows it as not available. If the customer asks, the bank says only that the amount cannot be used yet.
- *Questions to the customer.* The bank may ask about the purpose or the origin of money, in the words that it uses for any check. The question does not mention a suspicion, a report or an authority.
- *Complaint.* A customer who disputes a refusal or a stop starts the periods of **Time** and **More time** in [[Customer-Complaints]] at every bank. The answer gives no reason that stays secret.
- *Other bank.* Use a permitted reason that is true and reveals nothing. If there is none, the assigned operator settles the wording with the other bank over the agreed channel.
- *Staff and records.* Only the people who decide see the ground, the report and the opposition. The internal auditor during a check and an inspector of the supervisor may read them too, under STF-06 and STF-08 in [[Bank-People]]. Support staff, operating agents, public traces and ordinary logs show only that the order waits, was sent or was refused, and a case number that explains nothing. OPS-01 to OPS-09 apply to the restricted record.

A freeze has its own notice rules in **Timing** in [[Account-Lifecycle]] and in **A freeze on the wrong person** below. The bank charges nothing for a refusal under this note.

## How a stop ends

For an ordinary payment between BE and FR, CHK-01 to CHK-12 in [[Payment-Checks]] come first. This part serves every other payment, and what those rules leave open.

Count working days of the country of the unit. The day after the event that starts the period is day 1. The stop ends when the last day has ended. At BE Saturdays, Sundays and legal holidays do not count. At FR and MA no text read says whether Saturday counts. As a local choice it does not count there, so the bank waits longer. If Saturday does count, the bank waits too long, which is a legal risk. Record both possible end dates.

| Country | Period of an opposition | What can follow |
|---|---|---|
| BE | At most five working days from the notice to the bank | The prosecutor decides on more. Without a decision the bank decides itself |
| FR | Ten working days from the day on which the notice was issued | The president of the Paris court can extend it or place the money under sequestration. Without a decision the payment may be executed |
| MA | At most four working days after the unit received the report | A judge can extend it once by up to 15 days. Without a decision the payment may be executed |

1. *The opposition ends without a decision.* Credited money is free on the next working day, unless there is a new report, another ground or a restriction. For a payment that has not been sent, on the next working day two authorised people decide to send or to refuse, as in **Before sending**. An international order whose time limit has passed is not theirs to send. UNF-02 applies, so on that day the bank refuses it once, lifts its hold and gives the notice of a refusal in the words of **What people are told**. That is a local choice, because the payment would come later than the bank and the payer agreed. The end of the period is not proof that the money is clean. If the last window of an ordinary order has passed, or its terms are no longer valid, refuse it in the same way. That window is 16:00 on D+1, as [[Ordinary-Transfers]] says. An instant order is always refused in the same way, because its seconds have passed. The payer needs a new order. The unit's period is usually longer than this, so an opposed ordinary order normally ends in this way. A payment between two accounts of the same bank at BE or FR is refused like an instant one. At MA it has no window and is still theirs to decide.
2. *A court or prosecutor decides.* Follow the decision. If it only allows the payment, step 1 still refuses an international order whose time limit has passed, an ordinary one whose last window has passed, every instant order and every payment between two accounts of the same bank at BE or FR. If it orders such a payment, REVIEW decides on the same day how to carry it out, because the order itself has lapsed. A seizure or sequestration is a restriction under ACC-08. If its kind is not clear, the strictest rule there applies.
3. *Money for an account that has closed.* If money that arrived is stopped and the time for sending it back under SCT-12 passes, which is the window at 16:00 on the third open day, nothing is sent back any more. The bank keeps it as a named open item of the former holder, as **Closed under a restriction** in [[Account-Lifecycle]] does for a legal restriction. This is a local choice. When the stop ends without a decision or a restriction, it is payable to the former holder under ACC-26. At MA the decision under that paragraph comes first. If the stop ends while a return is still possible, SCT-06 applies as usual.
4. *Credited money.* It is free again if the unit does not oppose by the end of the first working day after the report. This period is a proposed value, because no law that applies today names one. From 10 July 2027 S497 Article 71 lets a bank execute after assessing the risks, if the unit has not answered within three working days of the report. The owner can choose three days now. Later orders are still checked under SUS-04.
5. *Every other stop.* It has a named owner and is reviewed on every working day. If at a review there is neither an unfinished check within its time limit nor a recorded ground, lift it at once. This does not apply to an open alert under SUS-02, or to one under SUS-12 about money that arrived. For an unsent order the time limit in point 2 of **A listed name on the other side** applies.
6. *Whole account.* A stop of the whole account needs an opposition that names the account, an open alert under SUS-02 or a restriction under ACC-08. A bank that wants to end the relation follows ACC-31.

A late execution after an opposition can raise a question of liability. At FR the bank is freed from it for an opposed payment (S335, L561-24). At BE Article 57 in S498 protects a report made in good faith and does not mention a late execution. Escalate a claim at BE and MA.

## A freeze on the wrong person

A name can match an entry on a list and still belong to somebody else. This part starts when the bank has already recorded a freeze under ACC-08. Before that SUS-02 applies.

**What a frozen holder is told.** Never before the freeze is in force. On the same day, once it is, the bank writes to the holder by letter and in the usual channel. The text says that

- the money and the account cannot be used because of a freeze decision, and which list or authority it comes from,
- the bank cannot change the list, and where the holder can contest the decision,
- the bank checks whether the holder is the person meant if the holder says that they are not, and which documents help,
- the holder can ask the authority for permission to pay living costs, and the bank helps with the request.

The text says nothing about a report or a suspicion. If the authority or the law forbids the notice, the bank follows that and records it. The authority sends its own notice to the person on the list. In France the authorities invite the banks to tell their customers what blocks the money. The rest of this text, and all of it at BE and MA, is a local choice. At MA this notice to the holder comes before the general secrecy in [[Moroccan-Exchange-Controls]]. Other banks still learn no reason.

**One holder of a joint account.** The freeze covers the whole account, as during the check. The full text goes only to the holder who was matched, or to a representative. Every other holder learns that a freeze decision blocks the account, and that they can start the check and ask for permission too, but not whose name was matched. The same holds for every later message. When the freeze ends, every holder learns from which day. Only the matched one learns without asking that a mistake was the reason. If another holder complains or asks for damages, the answer says that the freeze should not have reached the account and that REVIEW decides about their harm under *Compensation* in [[Customer-Information]]. It does not name the person who was matched. This is a local choice.

**An heir, an agent or a director.** The notice about the match and the answer go to this person. The holder or the other heirs learn only that a freeze decision stands in the way of a payment or a power. If the freeze ends as a mistake, a share that waited is paid under its own rule, and a power that had stopped returns in the same step, unless it has ended for another reason. This is a local choice.

**Check again.**

1. *Start.* A claim can come from the holder, a representative or an heir, in any form. The bank confirms it at once and gives it an owner. The bank starts by itself if it sees a sign of a mistake. Nothing is unfrozen because a claim was made. A claim is also a complaint under CPL-01. Its period runs separately, and the answer to it does not end the check.
2. *Compare.* By the end of the next business day two people from compliance who did not confirm the match compare every known feature with the entry. These are all names, the date and place of birth, the nationality, the documents and, for a company, its number, seat, directors and owners. They check whether each document is genuine. They ask the holder the same day for what is missing. When it arrives they decide by the end of the next business day. If it has not arrived by the end of the fifth business day after the question, they decide that day with what they have, and normally the last row then applies. These periods are proposed values.
3. *Decide.* The first row that fits decides.

| What the comparison and the record show | BE and FR | MA |
|---|---|---|
| The authority itself has confirmed that this holder is meant, or a listing names this holder although the holder says that it is wrong | The freeze stays. Only the authority that decided it, or a court, can end it. The bank says so on the same day and says where to turn. It sends the authority every new fact on the day on which it gets it | The same |
| Features from a document that the bank has checked exclude every alternative that the entry gives, and only the bank had matched the two. A different nationality, address or spelling alone proves nothing. If a strong feature such as a document number is the same, the last row applies | The bank ends the freeze in one recorded step and tells the authority on the same day why | The bank asks the national commission on the same day. Only its decision ends the freeze |
| Anything else | The bank sends the authority the comparison and the documents on the same day and asks whether this holder is meant. The freeze stays | The same, to the national commission |

   At BE and FR the second row is a reading of the lab. No text read says that a bank may end a freeze alone once it is recorded. If the finding is wrong, the bank pays a person on the list. The owner can choose to ask the authority in every case, as at MA. The person then waits longer.

4. *The answer.* If the authority says that this holder is not meant, the freeze ends on the day of the answer. If it says that the holder is meant, the first row applies. If it cannot tell, the freeze stays as a cautious local choice, although the French authorities leave that decision to the bank. The last decision maker of **When the rules leave a doubt** in [[Account-Lifecycle]] then looks at the case at once and every ten business days, asks the authority again with any new fact and tells the holder each time. A new fact after any answer starts the comparison again. The finding of a court counts like the answer of the authority.
5. *No answer.* The bank asks again every fifth business day and tells the holder. Time alone never ends a freeze.

**While it lasts.** The freeze has its full effect. The holder can ask the authority for permission to pay for food, rent, medicine, taxes and similar needs, even while the holder says that they are not the person meant. The bank passes on the request on the day on which it gets it and pays only what the permission names. If a person whose match is still open asks for a new account, [[Account-Opening]] opens nothing while the match is open. That note says what follows if another body has named the bank. European guidance recommends to open one for a natural person and to treat its money as frozen. That is open for the owner.

**When it ends as a mistake.**

- The recorded finding or the authority's answer is the proof that **Proof of an ending** in [[Account-Lifecycle]] asks for. It has the effect of a notice that was false from the start, for the entry that it names and no other. The mistaken freeze therefore restarts no period in [[Dormant-Accounts]] and only delays its steps, as a stop does. This comes before **Money that cannot be used** there. One thing differs. If step 1 there had already closed the account, step 2 does not run again after such a freeze, and the money stays at the bank as that step says. Otherwise a mistake of the bank could end a right at BE. If a message of DRM-03 was not sent because of the freeze, it is sent and its waiting time runs again. A report to the authority that this holder's freeze was breached is corrected.
- If the bank was ending the account, the notice pauses as [[Ending-Accounts]] says.
- The money is usable at once, in the same step, unless another restriction, stop or holder event holds it.
- If the customer's debit for a sent payment waits because of the freeze, **When a restriction ends or narrows** in [[Account-Lifecycle]] decides it. An order that was refused or ended does not come back. The holder can give a new one.
- MA credits money that waited in restricted suspense once MAD-16 allows it.
- The bank records which features showed the mistake, so that the same entry does not stop this holder again. The holder is still compared when the entry or the holder's data change.
- The holder gets a letter that says that the freeze has ended and from which day, and that a mistake in the match was the reason. It does not promise that all the money can be used. If another stop still holds a part, the letter says of that part only what SUS-09 allows. If the holder asks for damages, REVIEW decides under *Compensation* in [[Customer-Information]]. European law frees a bank that froze in good faith and without negligence. In France the state answers for damage from a national freeze that a bank carried out in good faith. Whether the comparison was careful is therefore the question.

## Postings

A stop posts nothing. A hold lowers the available balance only. A refusal lifts it once. Money that arrives is booked once and counts in the balance even if the customer cannot use it. No stop moves money to an account of the bank, and the bank earns nothing from it.
