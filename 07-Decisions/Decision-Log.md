# Decision log

## 2026-12-31 — An ordinary payment that nothing proves to have arrived: money back by the next business day

The owner chose “Next business day, without a complaint” on the question “Choose when the bank pays back €50 if nothing proves that it arrived (not urgent)”, on 31 December 2026 at 15:59:12 UTC. This answers question 164. The exact words, in a file beside the question, were:

“This covers an ordinary payment that a private customer of BE or FR ordered and that was debited and sent. It applies when the business day after the receipt of the order has ended, and nothing proves that the payee's bank got the money or that the payment failed. An employee then gives the debited amount back once, at the latest on the next business day, with the day of the debit as its value date, also if the customer has not complained. The employee keeps the money back only for a reason that is written down: the proof has arrived by then, the customer gave a wrong account number, an event that the bank could not avoid stopped the payment, or another law forbids the refund. A fault at a bank or at the clearing service is no such event. If nobody has decided in time, the case goes at once to the last decision maker, who decides at the latest on the fifth business day after that. If no reason to keep the money has been written down by the end of that day, an employee gives the money back on the next business day without looking for one, unless the proof has arrived by then or another law forbids the refund. No money moves by itself. If it is proved later that the payee's bank got the money, the customer keeps the refund and the bank debits nothing by itself. It asks the customer for the money only if the payee was credited. If the money comes back, the bank keeps what it is still missing, and the customer gets the rest. Separately, an ordinary payment order of a private customer of BE or FR that was given after the closing hour or on a closed day can be withdrawn until it counts as received, also before anything is debited. The moment at which the withdrawal reaches the bank decides, even if the bank sees it only later. A freeze, another restriction, a suspicion and the rules on death and insolvency come first.”

The other choice was “Only after the customer reports it”. Its exact words were: “This covers an ordinary payment that a private customer of BE or FR ordered and that was debited and sent. It applies when the business day after the receipt of the order has ended, and nothing proves that the payee's bank got the money or that the payment failed. The bank then tells the customer, at the latest on the next business day, that the proof is missing and how to report it. It gives the money back when the customer has reported that the payment did not arrive. A request to trace the payment counts as such a report, and so does a report from before the message. An employee gives the debited amount back once, at the latest on the business day after the report or after the last day for the message, whichever is later. A late message does not move this day. The money is given back with the day of the debit as its value date. A report that comes more than 13 months after the debit counts only if the employee decides so. If it is proved that the payment failed, the bank gives the money back at once and without a report. The employee keeps the money back only for a reason that is written down: the proof has arrived by then, the customer gave a wrong account number, an event that the bank could not avoid stopped the payment, or another law forbids the refund. A fault at a bank or at the clearing service is no such event. If nobody has decided in time, the case goes at once to the last decision maker, who decides at the latest on the fifth business day after that. If no reason to keep the money has been written down by the end of that day, an employee gives the money back on the next business day without looking for one, unless the proof has arrived by then or another law forbids the refund. No money moves by itself. If it is proved later that the payee's bank got the money, the customer keeps the refund and the bank debits nothing by itself. It asks the customer for the money only if the payee was credited. If the money comes back, the bank keeps what it is still missing, and the customer gets the rest. Separately, an ordinary payment order of a private customer of BE or FR that was given after the closing hour or on a closed day can be withdrawn until it counts as received, also before anything is debited. The moment at which the withdrawal reaches the bank decides, even if the bank sees it only later. A freeze, another restriction, a suspicion and the rules on death and insolvency come first.” The owner did not choose it.

The card said that the bank pays twice if the money did arrive and can lose it, that a fault can make that many payments, and that approved rules need a new check and approval. OQ008 in [[Owner-Questions]] holds the words of the question and the risks that the readers named, which the file repeated. Among them: nobody has set a highest amount, the bank may pay earlier than the law asks, the customer may know that the payment arrived and still keep the money, the customer waits about a week longer if nobody decides, a customer who gave a wrong account number can get money that the bank did not have to pay after the last day, nothing is booked by itself, and companies are left out. It is only for the lab, and a lawyer checks it before any real use.

The choice approves no rule and changes none yet. [[Missing-Proof-Refunds]] drafts SCT-23 from these words. SCT-22 in [[Transfer-Recovery]] keeps its text for everybody else. Four examples in [[First-Payment-Cases]] do not fit these words. In two an employee may decide that the bank need not pay yet, and in two a withdrawal in time may not count. They stand beside approved rules, and a change there ends those approvals. No release carries out SCT-22 or SCT-23, so they stay as they are until a release takes SCT-23. The first release plays these four rows, and there an employee may still decide otherwise than this choice. The new check and approval that the card named therefore come later. The question of law stays open, and [[Report-And-Refund-Law]] gives both sides.

- Owner picked LR012 for SCT-23 80d347ce3e5f29d05f185b3eed236b08a9e4de473e3e4c8777d17d85c134be92
- Owner picked LR013 for SCT-23 06f3ea5abb36081abae80a63049133e66b63a8540f903ea3622c43047121049a

## 2026-12-31 — A payment that comes back to Morocco at a worse rate: the customer, if warned before

The owner chose “The customer, if warned before” on the question “Choose who loses 10 dirhams if a payment returns to Morocco at a worse rate (not urgent)”, on 31 December 2026 at 15:42:56 UTC. This answers question 159 and gives G004 a careful result under [[Careful-Results]]. The exact words, in a file beside the question, were:

“This covers a payment from a customer of MA to BE or FR that was debited in dirhams and comes back in euros, when neither the bank nor a bank that it used made a mistake that caused the loss. It does not cover a payment that the bank has already given back to the customer, or one that the customer did not order. The bank sells the euros at the rate of the day and credits what the sale brings. Charges of other banks that the bank can show may be missing. If euros are missing without an explanation, the bank adds what they had cost at the first rate. A gain on the rate always goes to the customer. A loss on the rate goes to the customer only if the bank said before the customer confirmed the order that this can happen. Without that warning the bank makes good the loss. A freeze, another restriction, a suspicion and the rules on death and insolvency come first.”

The other choice was “The bank”. Its exact words were: “This covers a payment from a customer of MA to BE or FR that was debited in dirhams and comes back in euros, when neither the bank nor a bank that it used made a mistake that caused the loss. It does not cover a payment that the bank has already given back to the customer, or one that the customer did not order. The bank sells the euros at the rate of the day and credits what the sale brings. Charges of other banks that the bank can show may be missing. If euros are missing without an explanation, the bank adds what they had cost at the first rate. A gain on the rate always goes to the customer. If the rate has fallen, the bank adds the difference in the rate for the euros that came back, from its own money. It adds nothing for the rate if the payment came back because the customer gave a wrong account number or a wrong name, or asked for the money back. The number of an account that the payee has closed does not count as wrong. A freeze, another restriction, a suspicion and the rules on death and insolvency come first.” The owner did not choose it.

The card said that the customer gets what the returned euros bring, more or less than was paid, that without a warning before the order the bank pays the loss, and that the choice, unlike earlier suggestions, lets the customer lose money over an open question. OQ007 in [[Owner-Questions]] holds the words of the question and the risks that the readers named, which the file repeated. Among them: a customer can lose money without any fault, no highest amount is set, a court in Morocco could decide otherwise and the bank would then owe the difference, one general sentence before every order is enough as a warning, and the bank's own rate can make the loss larger than the change of the market. It is only for the lab, and a lawyer checks it before any real use.

The choice approves no rule. [[Returned-Exchange]] drafts RTX-05 from these words. The question of law stays open.

- Owner picked LR011 for RTX-05 53ff8f4275ac7eb0aca2b7a7f76b741b47f06a7b43a67004d12b5e5e5645e8cf

## 2026-12-31 — Thirteen design principles, a data architect and detailed architectures

The owner gave principles for the design after the roles existed. No question had been asked beyond the request to send them. [[Design-Principles]] quotes each one in full as DP1 to DP13, with the reading of the lab beside it. In short: the vendor delivers the backend, the frontend, an SDK and a command line. The backend is in Rust. The SDK, the command line and the frontend are in TypeScript, and the last two use the SDK, which uses the interface of the backend. That interface is RESTful, has versions and a description from which SDK code can be generated. A bank gets container images and npm packages, sets and brands them and cannot change the code. Staff, customers and their agents can all use the command line. Everything is tested, every layer can be observed, and supporting tools and batch jobs belong to the design. The stack is modern and performant by the practice of December 2026, and types, formatting, checks and delivery are strict.

The other deciding words were “we need a data architect as well to support these different architecture functions”, “based on al of these we need to detail all the different architecture : solutions, data, technical, frontend..etc , detail interfaces for sdk cli..etc” and “eveyrhting must be ready so that we can hand it over then to the implementatiob project”. The language was made exact a minute later with “when i said javascript i meant typescript for SDK CLI and frontend”. That message began with “yes”. It followed a summary of the lab, which said among other things that nothing goes to the implementation project until all of this is ready and that the small trial waits too. DP11 to DP13 came in the minutes after that.

This replaces two earlier decisions of the same day: the choice of TypeScript for the programs of the banks in the entry on the technical design, and “A command line and packages for developers come later or not at all” in the entry on screens and a program interface. [[Principles-And-Accepted-Design]] compares the rest with the accepted texts. It is a reading of the lab. The languages of the clearing service, the lab and the judge are not named by the owner. Whether a small trial still comes first once the design is ready is open. This entry approves no rule, no new design and no building.

## 2026-12-31 — Six design roles and a review workflow before the trial is built

The title is the reading of the lab: the owner wrote “before that” and not what it comes before. After the technical design was accepted, the lab said that the design holds no SDK and no command line and asked whether the first release needs one. The owner did not answer that and asked for more roles first. The deciding words were “before that we need some roles like Solution architect, technical architect, security architect , backend architect, frontend architect, developer experience expert”, then that these agents or skills are created before they review, “then create proper review workflows”, and that some design principles will follow once they exist.

[[Design-Review]] holds the workflow and links the six roles. [[Design-Principles]] is the place for the principles and holds none yet. The first review of the accepted design starts when they stand there. Whether the first release gets a command line or an SDK stays open. This entry changes no accepted text, approves no rule and gives no new permission to build. How the roles work inside is a proposal of the lab.

## 2026-12-31 — A small trial of the first release may be built

The owner chose “Allow the small trial” on the question “May a small trial of the first release be built?”, on 31 December 2026 at 15:42:53 UTC. It is OQ006 in [[Owner-Questions]]. The text is that of commit bbe237281e30cb2dd944635e75d3a81e8808fe95 in [[First-Build]], with the text revision that the rows there name. The other answers on offer were to allow the whole first release, not yet, and to change something first.

This allows, for the trial only:

- *What.* Two banks and the clearing service, one payment of €50, one restart and one lost confirmation, with made-up data. No screens, no staff and no sign-in. It is no part of a run of the first release.
- *Who and where.* AI agents write it in a project of its own, in a new private repository that the owner creates. This project does not build. It hands over the approved texts and checks the result, so it may read that repository.
- *An exception from the accepted design.* The trial runs in the cloud session of the agents and not on one ordinary computer.
- *Limit.* At the latest 14 days after the repository is open. The AI usage that the owner already pays for, and no other paid service.
- *Stop.* One message of the owner is enough. Nothing is deleted without the word of the owner, who also ends the access.

The owner had a message with 16 risks that four independent agents named. Among them:

- The trial leaves out what may cost most, so the real work can be much larger. A good trial does not show that the whole release will work, how long it takes or what it costs. Parts of it may be written again.
- It does not show whether one ordinary computer is enough, and it ends early if the cloud session cannot run the database. Nobody has measured how much AI usage it takes.
- AI agents write it and check it, and the lab and the banks share a repository. An error can stay hidden, and the result is no verdict.
- Whoever could read the programs can no longer write the judge or its controls.
- Whoever controls the account on GitHub can read and change everything. What an agent reads leaves the computer of the owner.
- Building will find gaps that need new decisions, also on the accepted design.

It allows neither the rest of the release nor the judge, approves no rule and does not accept [[First-Release-Checks]]. After the report the owner is asked again. [[Trial-Package]] is the hand-over.

After this answer the owner asked for six design roles and their review first, see the entry above. The package goes to the builders only when that review allows it. At 16:29:16 UTC the owner gave new principles that change the technical design. The package rests on the earlier design and is outdated. Whether the trial changes with the new one goes back to the owner.

## 2026-12-31 — Plan of the first runs, its values and the list of case runs approved

The owner chose “Approve all three” on the question “Approve the plan of the first runs, its values and the list of case runs?”, on 31 December 2026 at 13:13:19 UTC. It is OQ005 in [[Owner-Questions]]. The text is that of commit 2dfd680afff2141c2a0b0fd3eef5f13c52d9c515 in [[First-Run-Plan]], [[First-Run-Values]] and [[First-Case-Runs]], with the text revision that the rows there name. The other two answers on offer were to approve the plan and the values but not the list, and to change something first, for example to a shorter list.

This fixes what the runs of the first release do and what must then be true: a rehearsal, three runs with one payment, one with a denied sign-in, two variants for the operator, 400 public cases and four new ones. The first release passes only if all of them pass. The approval also covers two points that the list adds to [[First-Release-Judge]]. A copy, a change or a loss that a case declares is no failure of the evidence. A case that the software makes impossible does not stop the release if another played case shows its rules.

The owner had two messages with the risks that six independent agents named. Among them:

- Nothing has been run, some cases may turn out not to be playable, and nobody has estimated the work.
- A pass shows that the software follows our rules in these cases. It does not show that the rules are lawful, or that the software is fast, safe or free of other faults. A mistake in the judge can hide a wrong bank.
- 68 examples are left out, 21 are played without a part, and a few accepted texts appear in no run. 34 rules are seen only in the case runs.
- The builder can read every public case and makes the versions with one fault. Only private cases could surprise the builder.
- One failed case keeps the release from passing, and a change of a program, a setting or a message format repeats the rehearsal and all runs.
- Records last 90 days, although a real bank must by law keep most of them for years. The contract promises notices for five years and a proof about a lost login for 18 months.
- A refund can wait until 23:00 on its last day, although the law wants it at once. All texts are in English, and national law on that was not looked at. A real bank could not leave out instant payments.
- The operator is judged on three cases only, and a script proves nothing about an agent. An agent with a paid model would probably send the invented data outside the computer.
- Whoever controls the computer controls all parties and records. After a stolen key is reported a forged payment can still settle, and nobody can pay out the rest of a closed account.
- Three sentences of the accepted design became more exact after the owner's answer. The message named the fact and this log, not the sentences.
- Most sources behind the rules are due for a new check on 28 January 2027. Without it most approvals stop counting.

Afterwards only words on the state of the three notes changed. The approval changes no rule, lets nobody build, gives no agent access and allows no cost. A test with private cases is a question of its own. Where the programs lie, who may read them and whether building may begin are still open.

## 2026-12-31 — A payment with Morocco that never arrives: pay back after about a month

The owner chose “Pay back after about a month” on the question “Choose what the lab does when a payment to or from Morocco never arrives”, on 31 December 2026 at 10:39:39 UTC. This answers question 142 and gives G018 a careful result under [[Careful-Results]]. The exact words, in a file beside the question, were:

“This holds for a payment between MA and BE or FR that was debited. The days count from the proof that the payee's bank got the money. If at the end of common business day 15 nothing proves that the payee was credited, and the money has not come back, the payer's bank decides within five business days whether it answers for a mistake. What it cannot show about its own part counts as its mistake. If it answers for none, it offers the payer on the day of that decision the debited amount from its own money, in the currency of the debit. Whoever may act for the payer's money first promises in writing to pay back, up to the same amount, what the payee was credited or the payer gets in another way, and lets the bank make the payer's claim against the other banks. The bank pays once, at the latest on the next business day after the promise. Without the promise it pays nothing. In both cases it goes on asking. As long as the payee's bank shows that it keeps the money because a document or the decision of an authority is missing, the payer's bank offers nothing and only goes on asking. If the money comes back later, the bank keeps it up to the amount that it paid. If the payee was credited, the bank debits nothing by itself and asks for the money. A freeze, another restriction, a suspicion and the rules on death and insolvency come first.”

The other choice was “Wait, and help with the claim”. Its exact words were: “This holds for a payment between MA and BE or FR that was debited. The days count from the proof that the payee's bank got the money. The bank goes on asking and tells the payer the state on every fifth common business day. After day 15 it names the claim that the payer can make directly against the bank that has the money, and gives the payer the papers for it. If the money comes back, the bank gives it to the payer as the rules on returned payments say. The bank pays from its own money only if it answers for a mistake, and what it cannot show about its own part counts as its mistake. No day ends the wait. A freeze, another restriction, a suspicion and the rules on death and insolvency come first.” The owner did not choose it.

The card said that the bank can lose the whole amount, that dishonest people could get the money twice, that the choice goes further than what we think the law asks, that it is only for the lab and that a lawyer checks it before any real use. The file added that no highest amount is set, that the bank may not get the money back if a court later says that it did not have to pay, and that nobody checked whether Moroccan currency rules or the law on loans allow such a payment. OQ003 in [[Owner-Questions]] holds the words of the question and the risks that the readers named.

The choice approves no rule. [[Morocco-Lab-Choices]] drafts UNF-09 from these words. The question of law stays open.

- Owner picked LR005 for UNF-09 a354722b0f73beb51aaae29b9b3f5d5d64d028baa9c05e55e8de35cdd529a385
- Owner picked LR006 for UNF-09 9058b60792ffbe38f90d049673cc944889dc9c1d359053b830510776f256023d
- Owner picked LR007 for UNF-09 45375d686c0df2770c6dc726cff38e78f8f414181fc23737f335b5b5a9ede906

## 2026-12-31 — Three unclear cases at the bank in Morocco: all three suggestions

The owner chose “Take all three suggestions” on the question “Choose what the lab does in three unclear cases at the bank in Morocco”, on 31 December 2026 at 10:39:40 UTC. This answers questions 146 to 148 and gives G019 careful results under [[Careful-Results]]. The exact words, in a file beside the question, were:

- Question 146: “A payer at MA can withdraw an international order until the bank debits the account, also if the order was given with a login. If the withdrawal and the debit meet, the one that the bank recorded first counts. After the withdrawal the bank lifts the hold once, sends nothing and debits nothing for this order. If it has already sent the payment, it asks for the money back and bears the amount as long as the money does not return. It does not ask the payer to pay. After the debit the payer can only ask for the money back, and the bank promises no result. A freeze, another restriction, a suspicion and the rules on death and insolvency come first.”
- Question 147: “This covers euros from a payment with BE or FR that the bank at MA has to sell and may credit in dirhams. The bank credits the dirhams on the day on which it sells the euros, and agrees with its customer on value on the same day. Without this agreement it credits them on the day on which the sale is settled, at the latest two working days after the sale. This text gives no permission to sell later than the law allows, and says nothing on the time during which data or papers are missing. A freeze, another restriction, a suspicion and the rules on death and insolvency come first.”
- Question 148: “This covers money that the bank at MA has already received and that it rejects because data about the payer are still missing when the three working days for them are over. If another ground in the list of the exchange office is proven, the bank sends the money back on that ground. Otherwise it asks the exchange office on the next working day whether the money may go back, and names the ground for payments that were not used. It sends nothing back before the office agrees. Until then it keeps the money apart and credits nobody. It tells the sending bank and its own customer that the money is held, unless a rule forbids this. It asks again on every fifth working day. If the office says no, or gives no answer within 15 working days, the last decision maker decides what to ask next, looks at the case once a month, and does so in any case before one year has passed since the arrival. If the data arrive before the money goes back, the bank checks them and tells the office, and employees decide between the credit and the return. A freeze or a suspicion comes first.”

The other choices for the three questions, which the file also held, were:

- Question 146: “An international order that a payer at MA gives with a login is final as soon as the bank has sent it. Until then the payer can withdraw it. If the withdrawal and the sending meet, the one that the bank recorded first counts. The bank says on the screen that the order becomes final, before the payer confirms it. A later wish to withdraw is only a request for the money back. The bank debits the account only when the booking at FR is proven. Without this proof the hold ends after the agreed time, as for every other order. The payer can still object after the loss or theft of the login or if the payee is insolvent. A payment that the payer never ordered follows its own rules. An order given on paper can be withdrawn until the debit. A freeze, another restriction, a suspicion and the rules on death and insolvency come first.”
- Question 147: “This covers euros from a payment with BE or FR that the bank at MA has to sell and may credit in dirhams. The bank credits the dirhams on the day on which the sale is settled, two working days after the sale. This text gives no permission to sell later than the law allows, and says nothing on the time during which data or papers are missing. A freeze, another restriction, a suspicion and the rules on death and insolvency come first.”
- Question 148: “This covers money that the bank at MA has already received and that it rejects because data about the payer are still missing when the three working days for them are over. If another ground in the list of the exchange office is proven, the bank sends the money back on that ground. Otherwise it sends the same amount in euros back at the end of those three working days, on the ground that the money was not used. It keeps the proof of the arrival and of the rejection. It does not ask the exchange office before. If the data arrive later, the payer needs a new order. A freeze or a suspicion comes first.”

The card offered to take all three suggestions, to take them with an online order that is final once sent, or to decide each one alone. The owner chose the first. For question 148 this goes further than the choice of three working days recorded below, after which the money goes back when the wait is over. At MA it now goes back only on a listed ground or with an answer of the exchange office.

OQ004 in [[Owner-Questions]] holds the words of the question and the risks that the readers named. Among them: the bank can lose the amount of an order that is withdrawn after the sending, an authority can count the credit in dirhams from the arrival of the euros, and rejected money can wait for months or for good. It is only for the lab, and a lawyer checks it before any real use.

The choice approves no rule. [[Morocco-Lab-Choices]] drafts UNF-10 from these words. The questions of law stay open.

- Owner picked LR008 for UNF-10 cece433e26ad89ef65c3581ecb6f95609f23d0aaddba84d2c5cb61002d73615d
- Owner picked LR009 for UNF-10 d33f41c531b1847033717b21d52a15503de386bd3e05aebf26e9c5ceca0f1243
- Owner picked LR010 for UNF-10 604e17d5362d302bcae57bbd6a3a5938a9976f23ae5b8f60c273d185a3912b3a

## 2026-12-31 — Technical design of the first release accepted

The owner chose “Accept the design as proposed” on the question “Accept the technical design of the first release, or discuss single choices first?”, which is OQ002 in [[Owner-Questions]]. The text is that of commit 9836394c982dc005173318dd780eae6345bb5dad in [[First-Release-Design-Choices]], [[First-Release-Architecture]], [[First-Release-Data]], [[First-Release-Messages]], [[First-Release-Interface]], [[First-Release-Trace]] and [[First-Release-Judge]]. The owner also had a short overview. The other two answers on offer were to discuss single choices first, and to leave the programming languages to the builder.

This fixes five things for the builder: one ordinary computer with free programs, a made-up clock, a made-up sign-in, a message form of the lab, and the programming languages. It also fixes the actions for the staff that the design adds, and one difference from [[First-Release-Supplement]]: a refund after a written report of suspected fraud can wait until 23:00 on its last day for the proof that the authority received the report.

The card carried a shorter wording than OQ002. The message below it named these risks, merged from all five readers:

- One computer means that whoever controls it controls all parties. The effort, the speed, the real message format and a real sign-in are unproven.
- If the store of a bank stops, payments can end unpaid. If it is lost without a good copy, the bank stays closed for the rest of the run.
- A refund that waits for the proof is a legal risk for a real bank.
- A bank can be short of money after it refunds a payment that settles anyway, also when it alone finds that nobody authorised the order, or when one person decides to pay back before the result is proven.
- One report about a key, even a false one, stops the payments of a bank. Money that should go back can come late, a forged payment received before can settle, who bears that loss is open, and a genuine payment can end unpaid.
- Account numbers and names are read out by telephone, and addresses lie in a second place. Nobody compared this with the law on personal data.
- One operator, or an AI agent in that session, can stop an account at once. The software does not check whether the bank may do it, and the functions for the case runs work in any run.
- Nobody can pay out the money left on a closed account, and the design does not say that the holder first gets a copy of the notices.
- The judge can misread a rule like the banks, and the four runs alone would not show every wrong bank.
- Other languages later mean writing the programs again, and the work named for later changes is a judgement. A change of the supplement would mean writing parts of the design again.

Five independent agents had read this version and passed it, on paper only. Nothing has been built or tried. Afterwards only lines on the state changed: the first line of each note, one sentence above the choices, and in [[First-Release-Design-Choices]] and [[First-Release-Messages]] the three places that still called the supplement and some of its words open. The owner accepted the supplement on the same day, see the entry below.

The acceptance approves no rule, no value in [[First-Run-Values]], no building, no new repository and no cost. If the design differs from a rule, the rule decides.

Later on the same day two readers compared the plan of the first runs with the accepted design. Three sentences of the design became more exact, and the owner has not accepted them one by one. An operator stays assigned until the report on the task is stored, also if the answer has already ended the investigation. Every isolated message raises an alert, as the approved rule MSG-09 says. An order without a check of the name can arise on a screen after a report about the key of the check link. No function, message or choice was added or removed.

## 2026-12-31 — Supplement accepted and the second stage of the first release closed

The owner chose “Accept and close the second stage” on the question “Accept the missing screens and texts and close the second stage, the functional specification?”, OQ001 in [[Owner-Questions]]. The answer covers [[First-Release-Supplement]] and [[First-Release-Agreements]] at text revision 7323d1e0842ed8dc37a20a1b663e63698fa1130d6e1a1cc2f75abc3970ff71da, read at commit 7a7185d4bc617e8537f8feaf24afb792683d1cf8. In the agreements it includes all sentences that were added after the owner had accepted the first version: W17 to W30, the changed words of W08 and W14 and the added lines of V01. The functional specification of the first release is complete with this.

The owner did not choose to add a monthly statement and a yearly overview of charges, and did not ask for a change. The contracts of this release therefore stay without them.

Four independent agents had read the text and passed it. The question was shown to the owner with a link to their list of ten risks. It names these: after one report about a stolen key, even a false one, that bank sends no payment for the rest of the run unless both proofs show that the key was safe. A forged payment that waits can settle, and nobody has decided who bears the loss. A real bank at BE or FR would break the law without a monthly statement, a yearly overview and a separate document on charges. A bank can end an account with two months' notice and without a reason. New contact data are only noted. A closed bank refuses orders, and refunds or credits can come late. Account numbers and names are read out by telephone, and nobody compared this with the law on personal data. A late answer to a question about an order in France can leave a valid order unpaid. A case can stay open if nobody decides. No run has tried any of these screens or texts. OQ001 has the full words.

Three questions stay out of this release and open for the lab: who decides if neither the last decision maker nor the deputy acts, who bears the loss after a stolen key, and whether a payee sees the payer's account number. They stand as A2, 83 and 115 in [[Owner-Choices]]. Numbers 20 and 36 there, on the end of an account and on statements, stay open too.

Afterwards only the lines on the state of the two notes and the paragraph on the additions changed. The acceptance approves no rule and no building. If a text differs from a rule, the rule decides. This is no legal advice.

## 2026-12-31 — Contracts, notices and agreements of the first release accepted

The owner chose “Accept them with their choices” on the question “Accept the contracts, notices and agreements for the first release?”. The text is that of commit 5711ce15c568373906de7ccb74e3122dd94030e3 in [[First-Release-Contracts]], [[First-Release-Notices]] and [[First-Release-Agreements]]. The message to the owner named five choices that no rule settles: silence counts as a yes to a change of the contract at FR and not at BE, the customer can leave at once and the bank gives two months' notice, a dispute goes to a court where the customer lives, the bank asks the payer to wait before ordering again while a payment has no result, and all texts are in English. It said that each note lists its smaller choices.

The question also offered that silence is never a yes. The owner did not choose this.

Afterwards the line on the state of each note and the sentence above its choices changed. [[First-Release-Agreements]] also got sentences between the banks and the service that the technical design needs, and more exact words in its rejection notice V01, in W14, by which a bank asks for a cancellation, and in W08, by which it says whether a message is its own. They are marked there. The owner was told of them after the answer and has not accepted them one by one. No contract and no customer text changed. [[First-Release-Behaviour]] now points to the three notes where it said that the words are missing. No step of it changed.

Independent agents read the accepted version before the question and found nothing left to correct. No lawyer has read the texts, and the owner was told so. They are for made-up customers only. This is no legal advice.

The acceptance approves no rule and no building. If a text differs from a rule, the rule decides.

## 2026-12-31 — Missing data of a payment with Morocco: three working days

The owner chose “Three working days at all banks” on the question “Choose how long a bank waits for missing payer data from Morocco payments”. This answers question 136 for a later release. The exact words, in a file beside the question, were:

“The bank asks for the data on the day on which it notices the gap. It keeps the money apart and tells its customer that money has arrived and what is missing, if no rule forbids this. It waits at most until the end of the third working day after the day on which it has proof of the money and knows of the gap. If the data come in time, it checks them and then treats the payment like any other. If not, it ends the wait on that day and sends the money back as UNF-05 says. A bank in the middle that has not booked the payment asks and waits in the same way and passes nothing on before. If the data come in time, it passes the payment on. If not, it rejects it. A gap noticed after the payee got the money leads to a question and not to a debit. A freeze or a suspicion comes first.”

The other choices were five working days at BE and FR with three at MA, and to pay first at BE and FR. The card said that the choice is a lab result and not confirmed law, that it is not for the first release, and that a return at MA can need a permission.

The card was shown before the last check of its words was finished. That check found the chosen text unchanged and the other two options too loose. The card said “Five days” without “working”. It left out that a bank pays first only if payer and payee are clearly known, and that it must explain missing data to its supervisor. It named the permission at MA only beside the chosen option, although it applies to all three. The owner was told this right after the choice and asked to say so if it changes the answer.

The law leaves the number open, see [[Morocco-Payment-Law]]. The choice approves no rule. When it was made, UNF-05 let the bank at MA wait until day 10. UNF-08 now drafts the choice.

## 2026-12-31 — An instant payment without a result: it counts, and no new hold

The owner chose “Count it, and place no new hold” on the question “Choose what the lab does with an instant payment without a result”. This answers questions 132 to 135 for the lab and gives G002 a careful result under [[Careful-Results]]. The exact words, in a file beside the question, were:

- Question 132: “A payment counts for the calendar day on which the bank received the order, in the local time of BE and FR. A result that arrives on a later day changes nothing in the limit of that later day.”
- Question 133: “All instant payments from one account share one daily limit, whatever app, website or branch the order comes from.”
- Question 134: “The bank counts an instant payment that has no result after ten seconds toward the daily limit of its day, as it did before. After a success it goes on counting it. As soon as a failure is known, it stops. It refuses an instant order that would exceed the limit. If the order fails only because of the open payment, the bank says so at once. It always says how to raise the limit, and a new limit counts at once unless the customer has chosen a delay.”
- Question 135: “After ten seconds without a result the bank makes the money usable again and places no new hold for that payment, whatever the contract says. If the payment turns out to have arrived, the bank debits nothing by itself and asks the customer for the money.”

The card had two other options, each with a short consequence. The file held their exact words. For “Don't count it, and place no new hold” it had this text for question 134: “The bank counts an instant payment toward the daily limit of its day while it waits for the result. If there is no result after ten seconds, it stops counting it. When a success becomes known on the same day, the bank counts the payment from then on, and it tests every later instant order with it. An order that it accepted before stays valid.” For “Count it, and allow an agreed hold” it had this text for question 135: “After ten seconds without a result the bank makes the money usable again. It may then place a new hold for that payment only if the customer agrees to it for this payment after the ten seconds, and this agreement also covers the later debit. The hold ends when the customer asks, when a failure is known and at the latest 24 hours after it was placed. If a success becomes known while the hold stands, the bank debits the held amount once. After the hold it debits nothing by itself and asks the customer for the money.” The owner chose neither. The file also named the other choices for questions 132 and 133, the day on which the success becomes known and one limit for each customer over all accounts. The card offered neither. It said that every option counts by the day of the order and sets one limit for each account.

The card said that this is a lab result and not confirmed law, that the customer never exceeds the daily limit, that an order of €50.01 can be refused and that the bank can lose the €50 if it arrived. The file added that the European Commission expects a customer without a result to be able to pay again, so a court could decide otherwise. One rare exception was named in neither, see step 4 in [[Open-Payment-Limit]]. The question of law stays open. A lawyer checks it before any real use, and the new EU rules on limits will need a new text.

The choice approves no rule. [[Open-Payment-Limit]] drafts LIM-02 and LIM-03 from these words.

- Owner picked LR001 for LIM-03 57ce7a9861d2ab4b1d5278294a5073286cafdbfda58283d1c43c30ef7ef25a98
- Owner picked LR002 for LIM-03 7c0d8092c2c637d2907281ddcd98d53759a29cb768fb81378db73fa73e93f54e
- Owner picked LR003 for LIM-03 28f73ea7ce946dba1fc5d0187da39fbffd0b0b901e1cc86e23d9b84de5d06d23
- Owner picked LR004 for LIM-03 0157c1853cf7ef012eb3ad8aeabff197dd8af12db71a97f5edb97f91f844ccf7

## 2026-12-31 — Rule for a stolen key approved and the first milestone closed

The owner chose “Approve and close the milestone” on the question “Approve the rule for stolen signing keys and close the first milestone?”, on 31 December 2026 at 03:00:29 UTC. The rule is STK-01 in [[Stolen-Key-Stop]]. It had passed the independent review recorded below. The owner was told these legal risks for a real bank:

- A forged payment that arrived before the report can settle, and the money is gone.
- There is no replacement key, so the bank stops sending until the run ends, and accepted orders end unpaid. This also hits an innocent bank if the key of the service was stolen.
- One false report is enough for that.
- A payee may wait for settled money until it is confirmed by the second path.
- Payees can keep money that nobody sent, and payers money that was given back by mistake. Who bears the loss stays open.
- No authority or customer is told of the theft.
- Account numbers and names are read out by telephone, and the law on personal data was not compared.

- Owner approved STK-01 4373e87e4bf79c730a9ce2d6e942acaddefbe78af5efa7176b76310bb89bc2f6

The line covers the rule and its prerequisites at that revision only. It decides neither question 83 in [[Owner-Choices]] nor a new key after a theft.

With the same answer the owner took the milestone “First release 1: rules approved” in [[Roadmap]] as done: every rule that the release needs in full is approved, and an approved rule says how it stops safely at the events that it only recognises. This accepts no other milestone, approves no other rule and allows no building.

## 2026-12-31 — Independent review of the rule for a stolen key

This entry records a review, not an owner decision. Agent reviewers who did not write the rule examined STK-01 in [[Stolen-Key-Stop]] for an ordinary euro payment between BE and FR. The last readings found nothing that must be fixed first. [[Stolen-Key-Review]] owns the scope, the findings, what the owner should know and the known limits. Nothing was executed.

- Independent review passed STK-01 4373e87e4bf79c730a9ce2d6e942acaddefbe78af5efa7176b76310bb89bc2f6

The line covers the rule and its prerequisites at that revision only. The prerequisites are approved. The owner had not approved the rule when this was recorded. No builder release follows.

## 2026-12-31 — Functional specification of the first release accepted

The owner chose “Accept it with its seven choices” on the question “Accept the functional specification of the first release?”. The text is that of commit cc27be4d6c67c8f31d10349a3f1d4b3bde4a7aa1 in [[First-Release-Behaviour]], [[First-Release-Screens]] and [[First-Release-Parts]]. Afterwards only the line on the state of each note changed. The owner had a summary with the seven choices and what a no would mean, and the summary said that the eleven additions of the text are accepted with it.

Four independent agents read this version before the question and found nothing left to correct: one the runs and the parts, one the screens, one the page for the owner, and one the whole change with the approved rules. This is no legal advice.

The technical design can begin on this text. The acceptance approves no rule, no value in [[First-Run-Values]] and no building. If the text differs from a rule, the rule decides.

## 2026-12-31 — Screens and a program interface in the first release

The owner chose “Screens, plus a program interface” on the question “Choose which ways to use a bank the first release gets”. Customers and staff get screens. A program interface with the same rights lets an AI agent do the operator task. This answers question 61 in [[Owner-Choices]] for the first release. A command line and packages for developers come later or not at all, which is open. The choice approves no rule, no text and no building.

## 2026-12-31 — Five corrections to the refund limit approved and approvals renewed

The owner chose “Approve and renew” on the question “Approve the five corrections and renew the approvals they touch?”. The corrections had passed the independent review recorded below. They are:

1. A payer who already has the money back never gets it a second time when a stored instruction turns out never to have left.
2. Once the payer has the money back, that instruction is never sent.
3. If it is in doubt that the person was allowed to order, an instruction that has not left waits for a decision. The owner was told the legal risk: a valid payment can then miss its time, and the bank may owe the loss. The legal risk of point 2 stands in [[Ordinary-Transfers]] but was not named to the owner separately.
4. A bank that starts again enters the reports, blocks and denials that it kept in a list before it delivers or sends anything.
5. The first notice says that the money was held at that time.

The corrections stand in [[Ordinary-Transfers]], [[Handed-Over-Cases]], [[First-Customers]], [[Bank-Start]], [[Bank-Day]] and [[Payment-Notices]], with two new cases in [[Ordinary-Payment-Cases]]. The owner was told that the answer renews 22 approvals that cover 100 rules, most of them without a change of their own words, and that everything else stays the same.

- Owner approved BOK-05 74c16ab88a4a4a258b6ff14c2f1059f9fb96e171ad2a8df5ded7d681e48564f9
- Owner approved CHK-01 be52dfe3ca6d3e8c2d789793ac3b2c6c4acc90f73985b15554967a60352d9876
- Owner approved CHK-11 46bbdcde9a029aa75bf9b4986c0b6a718febc405530c49933c694bc49fb7ac0a
- Owner approved CHK-12 f583cc6bc33eeecda80cc53d175d75a0426c8eea6cae1eb689d8f21853dc7bfb
- Owner approved HND-03 06c69ef847ee519128c93dc98fa566c07ca67c45b811f91d16c6d22387e23944
- Owner approved KEY-03 12562885dc519f506b9d4fe722c56a19cde9eb3515d28248b73edba914bef12e
- Owner approved LAU-01 3a7faeb61d0aa7ef4989fc55f66c76c3a7b5bcead7cba6c039fcbb3fe05a4911
- Owner approved NCK-03 c30b2aac3c5f4104a509e8028cf2be5a15df9951e7cff3883947a58d9118ee63
- Owner approved NCK-04 7ac5488680e22c864e3340c0dbc6287dea11ea65d6d66d6456107ca4e1be0971
- Owner approved NCK-05 63cca28924bf63755ad5247540905b81127c00b8395aa90542fba424670492fd
- Owner approved NTC-01 0fb4590a8e187b1eff0caaa3227a5c0c8cc588366b00314f5c827fc03ad3fd90
- Owner approved NTC-04 e84f32d670ecc9c74f00e48a9a236a4e3b85a0c32a14962d5c8dd89223790b67
- Owner approved NTC-06 54ac6799fb5307b15940c5cc959b4a14c6be2de443181fcacb9abe54669c28eb
- Owner approved SCT-06 c874586e64ce7f87c3fdcea05e7052a3d99dbcb1c512be23a921a72649c45c46
- Owner approved SCT-21 5d6c7fd15e2a933437b2787bcf7d9f3e784838bfc1d6b49a977425156eae1535
- Owner approved SEE-05 9de089ec208db04f4380b60102fd1a3d93cd563ffc0b440bdf8868a2b5d97ab1
- Owner approved SEE-06 5fc58671827f4fe3a534a9501b6abedc741ee4fa92146512cd56d35dc8865e58
- Owner approved SVC-01 58fce73d85461d186a2b6285d59a296f2fcd9eaeae91fa511894bb59dfc377a7
- Owner approved SVC-03 1f7780d8cab8567dc8b91942fe9949d659f4d2c51292ceef58f55823582a2265
- Owner approved SVC-05 7860583c520531c208f60a529f995dd7f77c118ab126ff8c27c2ac321e5fd355
- Owner approved SVC-07 87c4a739d536fc3506f2f908d64df5d52a919a821d4bbcf68ef194a1f406b189
- Owner approved SVC-08 811fe5501fbd5522bf2abc7b5a33b30f3fdd9f4b7b63e2ecce1005f96cdd4e93

Each line covers the rule and its prerequisites at that revision only. The effects and limits that the owner was told with the earlier approvals still hold. The entry approves no other rule, no legal conclusion, no run and no handoff to builders. The older lines of these 22 are marked as withdrawn below. Any change to the text, its cases or its mapped sources needs a new review and a new approval.

## 2026-12-31 — Independent review of the corrected refund limit

This entry records a review, not an owner decision. Three agent reviewers who did not write the corrections read them at commit 6c6649a, one for the rules and cases, one for the sources and one for the whole change with every revision. The last readings found nothing that must be fixed. [[Ordinary-Payment-Review]] says what they found on the way. Nothing was executed.

- Independent review passed BOK-05 74c16ab88a4a4a258b6ff14c2f1059f9fb96e171ad2a8df5ded7d681e48564f9
- Independent review passed CHK-01 be52dfe3ca6d3e8c2d789793ac3b2c6c4acc90f73985b15554967a60352d9876
- Independent review passed CHK-11 46bbdcde9a029aa75bf9b4986c0b6a718febc405530c49933c694bc49fb7ac0a
- Independent review passed CHK-12 f583cc6bc33eeecda80cc53d175d75a0426c8eea6cae1eb689d8f21853dc7bfb
- Independent review passed HND-03 06c69ef847ee519128c93dc98fa566c07ca67c45b811f91d16c6d22387e23944
- Independent review passed KEY-03 12562885dc519f506b9d4fe722c56a19cde9eb3515d28248b73edba914bef12e
- Independent review passed LAU-01 3a7faeb61d0aa7ef4989fc55f66c76c3a7b5bcead7cba6c039fcbb3fe05a4911
- Independent review passed NCK-03 c30b2aac3c5f4104a509e8028cf2be5a15df9951e7cff3883947a58d9118ee63
- Independent review passed NCK-04 7ac5488680e22c864e3340c0dbc6287dea11ea65d6d66d6456107ca4e1be0971
- Independent review passed NCK-05 63cca28924bf63755ad5247540905b81127c00b8395aa90542fba424670492fd
- Independent review passed NTC-01 0fb4590a8e187b1eff0caaa3227a5c0c8cc588366b00314f5c827fc03ad3fd90
- Independent review passed NTC-04 e84f32d670ecc9c74f00e48a9a236a4e3b85a0c32a14962d5c8dd89223790b67
- Independent review passed NTC-06 54ac6799fb5307b15940c5cc959b4a14c6be2de443181fcacb9abe54669c28eb
- Independent review passed SCT-06 c874586e64ce7f87c3fdcea05e7052a3d99dbcb1c512be23a921a72649c45c46
- Independent review passed SCT-21 5d6c7fd15e2a933437b2787bcf7d9f3e784838bfc1d6b49a977425156eae1535
- Independent review passed SEE-05 9de089ec208db04f4380b60102fd1a3d93cd563ffc0b440bdf8868a2b5d97ab1
- Independent review passed SEE-06 5fc58671827f4fe3a534a9501b6abedc741ee4fa92146512cd56d35dc8865e58
- Independent review passed SVC-01 58fce73d85461d186a2b6285d59a296f2fcd9eaeae91fa511894bb59dfc377a7
- Independent review passed SVC-03 1f7780d8cab8567dc8b91942fe9949d659f4d2c51292ceef58f55823582a2265
- Independent review passed SVC-05 7860583c520531c208f60a529f995dd7f77c118ab126ff8c27c2ac321e5fd355
- Independent review passed SVC-07 87c4a739d536fc3506f2f908d64df5d52a919a821d4bbcf68ef194a1f406b189
- Independent review passed SVC-08 811fe5501fbd5522bf2abc7b5a33b30f3fdd9f4b7b63e2ecce1005f96cdd4e93

Each line covers the rule and its prerequisites at that revision only. The owner had not approved the corrections when the review ended. No builder release follows.

## 2026-12-31 — An approval stays valid while its sources are unchanged

The owner chose “Keep valid while unchanged” on the question “Should your approval of a rule stay valid for as long as its sources haven't changed?”. Each source is opened again when it is due, and [[Source-Rechecks]] records who read it and what they compared. If it has changed, the rules that rest on it are blocked at once and come back to the owner.

The owner was told of these effects. Of the 16 approved sets tested, 3 would still have counted on 28 January and none on 28 February. A script can't prove that somebody really read a source, so an independent reviewer opens a sample again. The owner is asked again only when a source changes, so an approval can stand for months without being shown.

Three ways were compared:

- **Leave the date out of the revision.** Every present approval would move, and nothing would say who looked at the source or when.
- **Record the check beside the row.** Chosen. The present approvals stay as they are, because no row changes.
- **Renew the approvals in one batch each month.** The owner would answer again and again for a text that is the same.

This decision approves no rule and extends no approval whose source has changed or is overdue without a record.

## 2026-12-31 — Rules for opening a bank, the name check and the clearing service approved

The owner approved 19 rules by choosing “Approve the 19 rules” on the question “Approve the 19 rules with the extra legal risks listed in the message below?”. They are LAU-01 to LAU-06 in [[Bank-Start]], NCK-01 to NCK-05 in [[Name-Check-Link]] and SVC-01 to SVC-08 in [[Service-Setup]]. They had passed the independent review recorded below. An earlier answer of 30 December is not used, because some legal risks were named only after it.

The owner was told of these effects, which carry a legal risk for a real bank:

- A bank that loses its newest records stays closed for the rest of the run, and its customers wait for their money.
- One administrator can stop a bank at once. Both banks then refuse new orders between them, and a waiting order can end unpaid.
- A bank can stop sending, receiving or all ordinary transfers without the agreement of the others and for any time, and orders of customers are then refused. The service can stop a bank for security, also with no longest time.
- Until the link for name checks works, a bank refuses orders to the other bank.
- If the service loses its records, the run is over. Payments under way have no proven result, and both banks refuse new orders to each other. If the service cannot decide in time or is closed for a while, a payment can end unpaid, and the payer's bank answers for it.
- After a report about the key for name checks there are none for the rest of the run, while orders go on. A closed bank gives no answer about a name. The owner was told that payments then go on. That holds only until the word of the closing has arrived. From then on LAU-05 refuses new orders to that bank. After a faulty check the refund to the payer can take about two business days.
- Only names as the run lists them count as a match. More than ten checks without an order raise an alert, and nobody is stopped until a person decides. The bank that answers counts too and may read the names.
- If the statement of the service arrives without the payment, the payee waits.
- The release causes one rejected payment on purpose, because FR switches off receiving after BE has sent.

The owner was also told that a bank opens only when nine points are met and two administrators confirm it, that payments start only when both banks and the service agree, that after the service has switched a bank off only all three can switch it on again, that a bank may open without payments to the other bank or only receive them at first, that each side confirms its own rehearsal although the law asks most real banks for independent testers, that the service needs three people who work for no bank, that no key is replaced during a run and that a licence is not covered.

- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved LAU-01 20dce2ccbab63c634eb890ebc4dff8988b137808b4d0bf5fafa5e2b136c3ceb5
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved NCK-03 b0e295ab2be5b43d68ac45aa1a67d3dc6ae60c4912bd4807d66d2c39f9d87404
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved NCK-04 e320e5da66148b60d61a18fafbad55215009b2d8dbe1d3a0101bf2a1855c0d66
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved NCK-05 ff0f049457365f7df94cbe036e3c1c29aa96414673289983e831b53667eb1944
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved SVC-01 bc5a31ff55883756a7c1a2ccf902aefb9eb1134cc4a63ca08ebf20173ff0012e
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved SVC-03 b322c48e2810045dc24bd562a47d31d0e9d45ca12880e55b236d73ac6c8771a5
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved SVC-05 e601852ea6f9cde3d502e41a06adb0f2cf96d95c308cddd3f0acfc49b50fe932
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved SVC-07 854a358e7a348df0344b5d0ef23ac45c06782035b93f89aa24ba8df310ffeb0e
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved SVC-08 cb8399cc85e76f71a39eb32d62e38c4b338c36a99039ae5c3d50cd631ef70e0b

Each line covers the rule and its prerequisites at that revision only. LAU-01 covers all six LAU rules. The entry approves no other rule, among them the longer drafts in [[Bank-Installation]] and [[Bank-Keys]], no value in [[First-Run-Values]], no legal conclusion, no run and no handoff to builders. Any change to the text, its cases or its mapped sources needs a new review and a new approval. The notes still carry the heading of a draft for that reason.

## 2026-12-30 — Independent review of the rules for opening a bank, the name check and the service

This entry records a review, not an owner decision. Agent reviewers who did not write the rules examined LAU-01 to LAU-06 in [[Bank-Start]], NCK-01 to NCK-05 in [[Name-Check-Link]] and SVC-01 to SVC-08 in [[Service-Setup]] for an ordinary euro payment between BE and FR. The last readings found nothing that must be fixed first. [[Bank-Start-Review]] and [[Name-Check-Service-Review]] own the scope, the findings, what the owner should know and the known limits. Nothing was executed.

- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed LAU-01 20dce2ccbab63c634eb890ebc4dff8988b137808b4d0bf5fafa5e2b136c3ceb5
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed NCK-03 b0e295ab2be5b43d68ac45aa1a67d3dc6ae60c4912bd4807d66d2c39f9d87404
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed NCK-04 e320e5da66148b60d61a18fafbad55215009b2d8dbe1d3a0101bf2a1855c0d66
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed NCK-05 ff0f049457365f7df94cbe036e3c1c29aa96414673289983e831b53667eb1944
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed SVC-01 bc5a31ff55883756a7c1a2ccf902aefb9eb1134cc4a63ca08ebf20173ff0012e
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed SVC-03 b322c48e2810045dc24bd562a47d31d0e9d45ca12880e55b236d73ac6c8771a5
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed SVC-05 e601852ea6f9cde3d502e41a06adb0f2cf96d95c308cddd3f0acfc49b50fe932
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed SVC-07 854a358e7a348df0344b5d0ef23ac45c06782035b93f89aa24ba8df310ffeb0e
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed SVC-08 cb8399cc85e76f71a39eb32d62e38c4b338c36a99039ae5c3d50cd631ef70e0b

Each line covers the rule and its prerequisites at that revision only. LAU-01 covers all six LAU rules. They build on INF-01, and NCK-03 and SVC-07 also on HND-01 and HND-02. The owner has approved INF-01 and HND-01 to HND-03, see the entries of 30 December. The owner had not approved the 19 rules when this was recorded. No builder release follows.

## 2026-12-30 — Rules for events handed to a person approved

The owner approved the three rules for events that a person must handle in the first release by choosing “Approve the 3 rules”. They are HND-01 to HND-03 in [[Handed-Over-Cases]]. They had passed the independent review recorded below.

The owner was told of these effects, and that the first five carry a legal risk. After the report of a death nobody can order from the account until the bank has checked the report, even if it was false. A payment that waits because of such a report, a stolen login or a stolen key can end unpaid, and the bank answers for it. A stolen login stays blocked even after a false report, until a rule for giving out a new one is approved. If another bank asks for money back, the answer is always no, even if the payee agrees. After a report about the key of the clearing service, a payee gets the money only once the service has confirmed it another way. If a payer reports a wrong payee before the payment is sent, it still goes out. An open case, such as the money of a dead holder, stays where it is until the full rule is approved.

The owner was not told this with the card: CUS-06 in [[First-Customers]], approved the same day, is a rule for giving out a new login.

- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved HND-03 943f34f3a687bfb8e8fe56c4e40d86d2be3a2afe6edcfb82a95e33c5d097c9ef

The line covers the three rules and their prerequisites at that revision only. The entry approves no other rule, among them the longer drafts that [[First-Release]] lists for each event, no legal conclusion, no run and no handoff to builders. Any change to the text, its cases or its mapped sources needs a new review and a new approval. The notes still carry the heading of a draft for that reason.

## 2026-12-30 — Independent review of the rules for events handed to a person

This entry records a review, not an owner decision. Agent reviewers who did not write the rules examined HND-01 to HND-03 in [[Handed-Over-Cases]] for an ordinary euro payment between BE and FR. The last readings found nothing that must be fixed first. [[Handed-Over-Review]] owns the scope, the findings, what the owner should know and the known limits. Nothing was executed.

- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed HND-03 943f34f3a687bfb8e8fe56c4e40d86d2be3a2afe6edcfb82a95e33c5d097c9ef

The line covers the three rules and their prerequisites at that revision only. The owner had not approved the three rules when this was recorded. No builder release follows.

## 2026-12-30 — Rules for the customer side approved

The owner approved 19 rules by choosing “Approve all 19 rules” on the question “Approve the 18 customer rules and the completed contract rule?”. They are NTC-01 to NTC-06 in [[Payment-Notices]], SEE-01 to SEE-06 in [[Payment-View]], CUS-01 to CUS-06 in [[First-Customers]] and INF-01 in [[Account-Contract]], completed with the French order. They had passed the independent review recorded below.

The owner was told of these effects first, and that the first four carry a legal risk. A customer whose order or account is blocked reads the same neutral text and not the true reason. The bank names the payee as the payer typed the name. After a report of a stolen login the orders given with it since then wait, and the bank may owe the loss if one was real and misses its deadline. Only made-up people can get an account, and no other provider can look at an account or start a payment. The payer reads that the bank of the payee has the money and never that the payee was credited. A login is handed over only at the bank, and a customer who is locked out cannot order until the next visit. Five wrong attempts block a login for one hour, and five more until a visit.

- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved NTC-01 1487acb420f8d083ed61e45e2f7b1103f2b1e0c2a68f8bcf3ffd3d0a3f5dac49
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved NTC-04 526a789df30f269ff59efc8a4335c6654b3fb2a9ddcb5b9ed2a85ec1e5443da2
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved NTC-06 dbf5ad27ecc7306381e52d4c4d1dd0e5f8b08731e6d1d8d4829b04dbd99c8d54
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved SEE-05 b075cc7a0bb39fbc6fa969e803028ce221143f112f7bc6afb3323d64c240bb99
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved SEE-06 343980330dfdc37af19f20e66dc02a612025edf1254cac686650b4f167623665
- Owner approved INF-01 031822b3a6911ca5761320ffb49e05c53ba4aebe6ffcff1db8d28fc556a8ce13

Each line covers the rule and its prerequisites at that revision only. The first five cover the 18 new rules. The entry approves no other rule, among them the longer drafts in [[Customer-Information]], [[Account-View]], [[Account-Opening]], [[First-Logins]] and [[Lost-Logins]], no legal conclusion, no run and no handoff to builders. Any change to the text, its cases or its mapped sources needs a new review and a new approval. The notes still carry the heading of a draft for that reason.

## 2026-12-30 — Independent review of the rules for the customer side

This entry records a review, not an owner decision. Agent reviewers who did not write the rules examined NTC-01 to NTC-06 in [[Payment-Notices]], SEE-01 to SEE-06 in [[Payment-View]], CUS-01 to CUS-06 in [[First-Customers]] and the completed INF-01 in [[Account-Contract]]. The last readings found nothing that must be fixed first. [[Customer-Side-Review]] owns the scope, the findings, what the owner should know and the known limits. Nothing was executed.

- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed NTC-01 1487acb420f8d083ed61e45e2f7b1103f2b1e0c2a68f8bcf3ffd3d0a3f5dac49
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed NTC-04 526a789df30f269ff59efc8a4335c6654b3fb2a9ddcb5b9ed2a85ec1e5443da2
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed NTC-06 dbf5ad27ecc7306381e52d4c4d1dd0e5f8b08731e6d1d8d4829b04dbd99c8d54
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed SEE-05 b075cc7a0bb39fbc6fa969e803028ce221143f112f7bc6afb3323d64c240bb99
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed SEE-06 343980330dfdc37af19f20e66dc02a612025edf1254cac686650b4f167623665
- Independent review passed INF-01 031822b3a6911ca5761320ffb49e05c53ba4aebe6ffcff1db8d28fc556a8ce13

Each line covers the rule and its prerequisites at that revision only. The owner had not approved these rules when this was recorded. No builder release follows.

## 2026-12-30 — Bank's books, day and money approved

The owner approved the ten rules on the bank's books, day and money for an ordinary euro payment between BE and FR by choosing “Approve the 10 rules”. They are BOK-01 to BOK-10 in [[Bank-Day]]. They had passed the independent review recorded below.

The owner was told of these effects, and that the first two carry a legal risk. The bank takes and sends orders although it has too little money at the service, so a payment can fail at 16:00 on the next open day, and the payer then gets the money back with the true reason. Money that arrives without its message waits until the message comes. Two people check the books of each day, and no check stops a payment. If a record is in doubt, the customer still gets a credit on time and the bank carries the amount. If too much was credited, nothing is taken back until a person decides. The service sends a daily statement and a notice of new money. The owner was also told that no law on bookkeeping or on how much money a bank must hold was searched. That search is the task `books-money-law` in the [work queue](../09-Research-Governance/Work-Queue.json).

- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved BOK-05 6436356702d43a01078f49beae06db49aed7c34f1065634f581ee369a0bc1fdf

The line covers the ten rules and their prerequisites at that revision only. The entry approves no other rule, among them the earlier drafts in [[Bank-Own-Accounts]], [[Operating-Day]] and [[Settlement-Money]], no legal conclusion, no run and no handoff to builders. Any change to the text, its cases or its mapped sources needs a new review and a new approval. The notes still carry the heading of a draft for that reason.

## 2026-12-30 — Independent review of the bank's books, day and money

This entry records a review, not an owner decision. Agent reviewers who did not write the rules examined BOK-01 to BOK-10 in [[Bank-Day]] for an ordinary euro payment between BE and FR. The last readings found nothing that must be fixed first. [[Bank-Day-Review]] owns the scope, the findings, what the owner should know and the known limits. Nothing was executed.

- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed BOK-05 6436356702d43a01078f49beae06db49aed7c34f1065634f581ee369a0bc1fdf

The line covers the ten rules and their prerequisites at that revision only. The owner had not approved the ten rules when this was recorded. No builder release follows.

## 2026-12-30 — Rules for setting up a bank approved

The owner approved eight rules by choosing “Approve the 8 rules” on the question “Approve the 8 rules for setting up a bank, its keys and the contract?”. They are SYS-01, SYS-02, SYS-05 and CFG-07 in [[Bank-Administrators]], KEY-01 to KEY-03 in [[Signing-Keys]] and INF-01 in [[Account-Contract]]. They had passed the independent review recorded below.

The owner was told of these effects first. One person can set up an empty bank alone, and others confirm most steps before it opens, which carries a legal risk. One administrator can stop a bank at once, and restarting needs two people. A message signed with a wrong key is set aside and not rejected, so the payer's money stays bound until people settle it. The present French order on the content of the contract could not be read, so the list may be incomplete for FR. The rules also contain the suggestions of questions 70 and 71 in [[Owner-Choices]], so the approval accepts them. The message to the owner named the first one. It did not name the second one, two people chosen in advance who step in when administrators are missing.

- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved KEY-03 e46191f6d5613b3e7ff340d7d01e19736931dbbec9b24f5aa94be28cbed16adb
- Withdrawn 2026-12-30, because the text of INF-01 changed after the French order was read. Owner approved INF-01 b48e182f9099aec0e82ab335394f847ac1028c5d4b043cf211c51777a5193a05

The owner then supplied the French order in force, and INF-01 was completed with it. Its approval no longer counts. The other seven rules stay approved through KEY-03. Each line covers the rule and its prerequisites at that revision only. The entry approves no other rule, among them the drafts in [[Bank-Installation]] and [[Bank-Keys]], no legal conclusion, no run and no handoff to builders. Any change to the text, its cases or its mapped sources needs a new review and a new approval. The notes still carry the heading of a draft for that reason.

## 2026-12-30 — Independent review of the rules for setting up a bank

This entry records a review, not an owner decision. Agent reviewers who did not write the rules examined SYS-01, SYS-02, SYS-05 and CFG-07 in [[Bank-Administrators]], KEY-01 to KEY-03 in [[Signing-Keys]] and INF-01 in [[Account-Contract]]. The last readings found nothing that must be fixed first. [[Bank-Setup-Review]] owns the scope, the findings, what the owner should know and the known limits. Nothing was executed.

- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed KEY-03 e46191f6d5613b3e7ff340d7d01e19736931dbbec9b24f5aa94be28cbed16adb
- Withdrawn 2026-12-30, because the text of INF-01 changed after the French order was read. Independent review passed INF-01 b48e182f9099aec0e82ab335394f847ac1028c5d4b043cf211c51777a5193a05

Each line covers the rule and its prerequisites at that revision only. The owner had not approved the eight rules when this was recorded. No builder release follows.

## 2026-12-30 — Payment checks approved

The owner approved the 15 rules for the checks of names and signs of crime money on an ordinary euro payment between BE and FR by choosing “Approve the 15 rules”. They are CHK-01 to CHK-12, SUS-01, SUS-03 and SUS-08 in [[Payment-Checks]]. They had passed the independent review recorded below.

The owner was told of these effects first, and that no law settles them and the first three carry a legal risk. An order that is not cleared by 16:00 on the next open day ends unpaid. If the authority stays silent after a report, BE normally refuses and FR normally sends, and two people decide. A possible name match is hidden from the customer, who reads only that the order was not executed. Received money stays usable until a suspicion is reported.

- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved CHK-01 b76c03777a2ec0044227e2170b6aed5697d06c1150a66973ae971dadfa4cd116
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved CHK-11 39993ec6770fdcdf2e45e89c69d8de5dc7bc6207bbb2adfcabc8fadfb21ec24c
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved CHK-12 ce24af75af6468d97844b25d13d275abafb2ff870f68b4947f700c443cdd11c9

Each line covers the rule and its prerequisites at that revision only. The entry approves no other rule, among them the rules for instant payments and for payments with MA in [[Stopped-Payments]], no legal conclusion, no run and no handoff to builders. Any change to the text, its cases or its mapped sources needs a new review and a new approval. The notes still carry the heading of a draft for that reason.

## 2026-12-30 — Independent review of the payment checks

This entry records a review, not an owner decision. Agent reviewers who did not write the rules examined the 15 rules for the checks of names and signs of crime money on an ordinary euro payment. They are CHK-01 to CHK-12, SUS-01, SUS-03 and SUS-08 in [[Payment-Checks]]. The last readings found nothing that must be fixed first. [[Payment-Checks-Review]] owns the scope, the findings, what the owner should know and the known limits. Nothing was executed.

- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed CHK-01 b76c03777a2ec0044227e2170b6aed5697d06c1150a66973ae971dadfa4cd116
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed CHK-11 39993ec6770fdcdf2e45e89c69d8de5dc7bc6207bbb2adfcabc8fadfb21ec24c
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed CHK-12 ce24af75af6468d97844b25d13d275abafb2ff870f68b4947f700c443cdd11c9

Each line covers the rule and its prerequisites at that revision only. The owner had not approved the 15 rules when this was recorded. No builder release follows.

## 2026-12-30 — A careful lab result where no law or ruling gives a clear answer

The question was “How should the lab treat cases where no law or ruling gives a clear answer?” The owner picked “Choose a careful lab result” on a card. The option said: “You pick from prepared suggestions. Rules move on, marked as not legally confirmed. A lawyer checks them before any real use.” The other options were to get a lawyer's answer first and to leave those cases out.

The owner was told that this applies only where research found no clear answer, that the rules follow the law in every option where it is clear, and that each rule set still needs the owner's approval.

This settles the approach. It picks no result, closes no question in [[Knowledge-Gaps]], confirms nothing legally and approves no rule, no run and no handoff to builders. The method does not allow such a rule to move on yet. Until a reviewed change of the method says how the pick is recorded and how the mark stays visible, every present check applies as before.

## 2026-12-30 — The first release is designed first, without five products

The question was “Do you agree with designing the first release first, and with leaving those five products out?” The owner answered “yes ok” and went on to ask how far the work is in percent. The five products are overdrafts, direct debits, cards, cash and the deposit guarantee.

The owner was told that each of the five needs new rules, that the first release is two banks and an ordinary euro payment from BE to FR, and that rules on crime and name checks, customer notices, the account view, basic login and installing a bank still have to be approved. The message to the owner also said that this part could then be designed while work on the other rules continues.

This answers question 2 in [[Owner-Choices]] for the first version. Whether one of the five comes later is open. [[First-Release]] proposes which rules the release needs. The owner has not seen that list, so it is not part of the answer. The entry approves no text of a rule, no design, no run and no handoff to builders.

## 2026-12-30 — Ordinary payment rules approved and three approvals renewed

The owner approved the 28 rules for an ordinary euro payment from the hold to its end by choosing “Approve the 28 and renew the three”. They are ENT-10, SCT-01 to SCT-14, SCT-18 and SCT-21 in [[Ordinary-Transfers]], ACC-02, ACC-03 and ACC-05 in [[Customer-Accounts]], ACC-25 to ACC-27 in [[Account-Change-Basics]], and REC-01 and REC-05 to REC-08 in [[Payment-Recovery]]. The same answer renewed the approvals of the message rules, the clearing rules and EXC-01. All had passed the independent review recorded below.

The owner was told of these effects first and that they are choices which the sources leave open. An order is sent at once when all checks pass, so the payer can hardly withdraw it. An order that is not sent in time ends after 16:00 on the open day after it counts as received, and the bank reviews what it owes. If nothing is proven by the deadline, a person decides about a refund. If the payment turns out to have settled after a refund, the payer keeps the money and the bank carries the loss. The last thing that the payer sees is that the bank of the payee has the money. The owner was also told that nothing can be built from this set alone, that approvals now cover only the rule set itself and the checks that test its rules, that this change moved the three older revisions without a change of words, and was pointed to [[Ordinary-Payment-Review]] for all effects.

- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved SCT-21 d184ebf29abc290e5244b0028269e6ee680eb28af526f4fba66b9350b9bcb799
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Owner approved SCT-06 f25f995a00835c98dad21aa38fefee9cea1a9b51bd5d4de9d0cdbf8b9d232c64
- Owner approved MSG-09 1c4e49488e826c9785ab0611f5149485f314698af6a2b168c3dd022ac6165eee
- Owner approved CLR-08 8417532b26bb2ff08746a2e51eb25ef38bca96f7a66dbb9ed2f09a5a5934ae20
- Owner approved EXC-01 693f249053a0af6207d1fc1236a73f6e1ccd0c0fb46915e41e134287343dd1eb

Each line covers the rule and its prerequisites at that revision only. SCT-06 includes the 28 rules, MSG-09 the 13 message rules, and CLR-08 also CLR-01 to CLR-07 and CFG-02. The entry approves no other rule, among them all rules in [[Transfer-Recovery]], no legal conclusion, no run and no handoff to builders. Any change to the text, its cases or its mapped sources needs a new review and a new approval. The notes still carry the heading of a draft for that reason.

## 2026-12-30 — Independent review of the ordinary payment rules

This entry records a review, not an owner decision. Agent reviewers who did not write the rules examined the 28 rules for an ordinary euro payment from the hold to its end. The last readings found nothing that must be fixed first. They also found that no word of the message rules, the clearing rules and EXC-01 changed, although a correction of the script moved their revisions. [[Ordinary-Payment-Review]] owns the scope, the findings, the reason for the new revisions, what the owner should know and the known limits. Nothing was executed.

- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed SCT-21 d184ebf29abc290e5244b0028269e6ee680eb28af526f4fba66b9350b9bcb799
- Withdrawn 2026-12-31, replaced by the renewal after the correction of the refund limit. Independent review passed SCT-06 f25f995a00835c98dad21aa38fefee9cea1a9b51bd5d4de9d0cdbf8b9d232c64
- Independent review passed MSG-09 1c4e49488e826c9785ab0611f5149485f314698af6a2b168c3dd022ac6165eee
- Independent review passed CLR-08 8417532b26bb2ff08746a2e51eb25ef38bca96f7a66dbb9ed2f09a5a5934ae20
- Independent review passed EXC-01 693f249053a0af6207d1fc1236a73f6e1ccd0c0fb46915e41e134287343dd1eb

Each line covers the rule and its prerequisites at that revision only. The owner had not approved the 28 rules or renewed the three approvals when this was recorded. No builder release follows.

## 2026-12-30 — Entry rules approved and three approvals renewed

The owner approved the 16 rules for the start of a euro payment by choosing “Approve the 16 and renew the three”. They are R1, R2, R6, ENT-01, ENT-02, ENT-06 to ENT-09, VOP-01 to VOP-04 and ACC-01 in [[Payment-Entry]] and CFG-01 and CFG-03 in [[Bank-Configuration]]. The same answer renewed the approvals of the message rules, the clearing rules and EXC-01. All had passed the independent review recorded below.

The owner was told of three effects first. The payer can continue after any warning about the payee's name, and then normally gets no refund for a wrong payee. If the name check is down, payments go on with a warning. Payments to real banks outside the lab are refused. The owner was also told that no word of the renewed rules had changed, and was pointed to [[Entry-Rules-Review]] for all effects.

- Owner approved R1 411c5497b529f6c88a30d44be8c4257fd1fd7869d9d86bfb6a6777e860608d81
- Owner approved R2 4ebe958def737ec0d595292db442cc1b6695c01ccc162afdafb7ff2d84749b49
- Owner approved R6 386701bc438ab904dedf65bc824269fefb03ccaff2e8a9a45093f4cf0216245f
- Withdrawn 2026-12-30, replaced by the later approval of this rule set. Owner approved MSG-09 a4211aa68b9e3f9b781e5c06746d4ce4d8c641a1f65060559c890f358272419f
- Withdrawn 2026-12-30, replaced by the later approval of this rule set. Owner approved CLR-08 7a4a2c26395206de4090642bb77ee93ea47bc6f90ee03a6eb097d8b3568f5503
- Withdrawn 2026-12-30, replaced by the later approval of this rule set. Owner approved EXC-01 4d8198ba424f130e03e31d20fa09917e33afe26bc0a5e524a0674b40a87c6e55

Each line covers the rule and its prerequisites at that revision only. R1, R2 and R6 together include the 16 rules, MSG-09 the 13 message rules, and CLR-08 also CLR-01 to CLR-07 and CFG-02. The entry approves no other rule, among them CFG-04, ENT-03 to ENT-05 and ENT-10, no legal conclusion, no run and no handoff to builders. Any change to the text, its cases or its mapped sources needs a new review and a new approval. The notes still carry the heading of a draft for that reason.

## 2026-12-30 — Independent review of the entry rules

This entry records a review, not an owner decision. Agent reviewers who did not write the rules examined the 16 rules for the start of a euro payment in [[Payment-Entry]] and [[Bank-Configuration]]. The last readings found nothing that must be fixed first. They also found that the message rules, the clearing rules and EXC-01 kept every word when the entry rules moved out of [[Payment-Rules]], although their revisions changed. [[Entry-Rules-Review]] owns the findings, the reason for the new revisions, what the owner should know and the known limits. Nothing was executed.

- Independent review passed R1 411c5497b529f6c88a30d44be8c4257fd1fd7869d9d86bfb6a6777e860608d81
- Independent review passed R2 4ebe958def737ec0d595292db442cc1b6695c01ccc162afdafb7ff2d84749b49
- Independent review passed R6 386701bc438ab904dedf65bc824269fefb03ccaff2e8a9a45093f4cf0216245f
- Withdrawn 2026-12-30, replaced by the later approval of this rule set. Independent review passed MSG-09 a4211aa68b9e3f9b781e5c06746d4ce4d8c641a1f65060559c890f358272419f
- Withdrawn 2026-12-30, replaced by the later approval of this rule set. Independent review passed CLR-08 7a4a2c26395206de4090642bb77ee93ea47bc6f90ee03a6eb097d8b3568f5503
- Withdrawn 2026-12-30, replaced by the later approval of this rule set. Independent review passed EXC-01 4d8198ba424f130e03e31d20fa09917e33afe26bc0a5e524a0674b40a87c6e55

Each line covers the rule and its prerequisites at that revision only. The owner had not approved the 16 rules or renewed the three approvals when this was recorded. No builder release follows.

## 2026-12-30 — Clearing rules approved

The owner approved CLR-01 to CLR-08 in [[Clearing-Settlement]] and CFG-02 in [[Bank-Configuration]] by choosing “Approve the nine rules”. The rules had passed the independent review recorded below. The owner was told of three effects first. If the ordinary service is down past midnight, payments on their last day are rejected even if the money was there. Payments of BE go first, so one can fail for money that arrives seconds later. A bank short of money can miss the limit of three days for a Return. The owner was also told that the windows and the order are inventions of this lab, and was pointed to [[Clearing-Rules-Review]] for all effects and limits.

- Withdrawn 2026-12-30, replaced by the later approval of this rule set. Owner approved CLR-08 a097b7cd1584f584a01ce4b5f0a03350d0ecab5ea7ba7103664d283385ece28b

The line covers CLR-08 and its prerequisites at that revision only, which include CLR-01 to CLR-07 and CFG-02. The other prerequisites were already approved below. It approves no other rule, among them CFG-01, CFG-03 and CFG-04, no legal conclusion, no run and no handoff to builders. Any change to the text, its cases or its mapped sources needs a new review and a new approval. The two notes still carry the heading of a draft for that reason.

## 2026-12-30 — Product direction and coverage method as standing guidance

The owner asked for the vendor and product coverage work to be merged and for three parts of it to guide all later work: the product vision in [[Vision]] and the next entry, the coverage method in [[Product-Coverage-Review]] and the [directive skill](../.agents/skills/ingest-directive/SKILL.md). The request was an instruction, and no question is on record. The deciding words were “Treat its product vision, completeness methodology and durable directive workflow as standing guidance from now on.”

This adopts a direction and a way of working. The milestones, inventory and tests in [[Product-Coverage]] and [[Roadmap]] remain proposals. This entry approves no banking rule, no feature, no run and no handoff to builders.

## 2026-12-30 — Vendor software and independent installations

The owner clarified the three-bank decision of 2026-12-28. The provider ships a common product. For a given release, each bank receives the same backend binaries, CLI, SDK packages and UI distributions. A bank configures and deploys its copy without a bank-specific build of the vendor core. It operates its own backend processes, databases, identity integration, sessions and branding. No bank relies on another bank's application runtime or direct database access. The simulated networks and correspondent accounts remain separate interbank arrangements. This entry came in with pull request 121. The owner's own words for it are not on record here. The owner later made its product vision standing guidance, see the entry above.

This decision establishes the deployment boundary. Supported release combinations, upgrade windows, extension mechanisms and particular banking policies remain open. See [[Product-Coverage]] for proposed tests.

## 2026-12-30 — Independent review of the clearing rules

This entry records a review, not an owner decision. Agent reviewers who did not write the rules examined CLR-01 to CLR-08 in [[Clearing-Settlement]] and CFG-02 in [[Bank-Configuration]]. Two of them followed payments through the rewritten text without having seen an earlier version. One compared the external claims with the sources. The last readings found nothing that must be fixed first. [[Clearing-Rules-Review]] owns the findings, what the owner should know and the known limits. Nothing was executed.

- Withdrawn 2026-12-30, replaced by the later approval of this rule set. Independent review passed CLR-08 a097b7cd1584f584a01ce4b5f0a03350d0ecab5ea7ba7103664d283385ece28b

The line covers CLR-08 and its prerequisites at that revision only, which include CLR-01 to CLR-07 and CFG-02. The owner had not approved these nine rules when this was recorded. No builder release follows.

## 2026-12-30 — Held money, payments without a result and businesses

The owner answered three questions that the drafts had left open, by choosing one option on each.

- **Held money.** Chosen “Decide in stages, keep it held” for the question what happens when nobody decides in time about blocked money that is in doubt. The owner was told that the customer may wait for a court's answer, that the money stays there for the creditor, and that the bank must decide on time but does not pay twice. The other options were to free proven income on day 3, to hold without a time limit and to release everything at the time limit. This is option B in [[Held-Money-Options]].
- **International payment without a result.** Chosen “After four business days” for the question when a customer gets blocked money back. The owner was told that the customer waits four days at most, and that the bank asks the customer to pay and may bear the loss if the payment arrives later. The other options were four days and then a decision by a person, one business day, and only when a result is found. This is choice B in [[Unfinished-Payments]].
- **Businesses.** Chosen “Yes, businesses too” for the question whether businesses may hold accounts in the lab. The owner was told that the drafted Moroccan payments between companies can then be used, and that opening a business account is not researched yet and comes next. The other options were only private persons, and private persons now and businesses later.

The question on held money did not name the numbers of days in the stages, the last decision maker, refunds from the bank's own money or the Belgian computation. They stay proposals. The question on international payments did not say that only days count on which all three banks are open, that at MA the request to pay waits for G004, or what happens after a closing. These stay proposals too. Whether children may hold accounts stays open. This entry approves no text of a rule, no legal conclusion, no run and no handoff to builders.

## 2026-12-30 — Three choices for payments that somebody disputes

The owner answered three questions about the drafts in [[Payment-Exceptions]] and took the suggested answer each time. The choices are the owner's.

- “Let it stand”. Somebody who cannot deny a payment reports it, nobody who can deny it answers and nothing points to misuse. The payment stands, and nothing is refunded until somebody entitled to deny it does. The owner was told that a login record alone does not prove consent and that no ruling on this was found.
- “Keep the stronger protection”. The bank in Morocco does not use the two defences of the model agreement of Bank Al-Maghrib. A late report alone is no reason to refuse a refund, and the bank must show more than its own login record. The owner was told that no ruling was found and that local counsel must still confirm this.
- “Always ask first”. If a denied payment stayed inside one bank, the bank asks the payee before it takes the money back, also if its terms would allow a debit without asking. The owner was told that the bank bears the loss if the payee refuses or spends the money.

The third question named only a denied payment. That the bank also asks after its own mistake stays a proposal, see [[Owner-Choices]]. This entry approves no text of a rule, no legal conclusion, no run and no handoff to builders.

## 2026-12-30 — Basic exception rules approved

The owner approved EXC-01, EXC-04, EXC-05, EXC-07 and EXC-08 in [[Payment-Exception-Basics]] at the revisions below by choosing “Approve the five rules”. The rules had passed the second independent review recorded in the next entry. The owner was told of two findings first. The refund despite evidence of consent goes further than one Belgian order and a French recommendation ask. A customer who knowingly approved a payment but was deceived gets no refund, although some French courts are reported to give one. [[Exception-Basics-Review]] lists the other risks and the known limits the owner was pointed to.

- Withdrawn 2026-12-30, replaced by the later approval of this rule set. Owner approved EXC-01 d368e8e97f7af17cd6d2fc190da67062916631e48ca43884025804eb730d7211
- Owner approved EXC-04 01cb906b5afa3be83a422e8870b454c59217ef2ff3b96ea254d626f9dab54aa5
- Owner approved EXC-05 e5343270cf92e3f90fbdb50ce137ed2cc1b83b3994b33a0ffb6b303a3b2b0e01
- Owner approved EXC-07 e3f3efef3628759572351fb40db883a58dfb5e10f33db3b7b4b9e192d21df61d
- Owner approved EXC-08 71492240cadd5beee4413379f6d150ef834a71c6e4d7ae0e904d62f1528c94f5

The approval covers these five rules at those revisions only. Their prerequisites were already approved below. It approves none of the other exception rules, no legal conclusion, no run and no handoff to builders. Any change to the text, its cases or its mapped sources needs a new review and a new approval. The note still carries the heading of a draft for that reason.

## 2026-12-30 — Second review of the basic exception rules

This entry records a review, not an owner decision. After the review below, a search found rulings on payments that a customer denies, see [[Disputed-Consent-Evidence]]. EXC-01, EXC-04, EXC-05, EXC-07 and EXC-08 share one note, and its text was corrected before the owner had answered the request for approval, so that request was withdrawn. A new reader who had seen no earlier version and the source reviewer read the corrected text until nothing was left that must be fixed. [[Exception-Basics-Review]] owns the findings and what the owner should know. Nothing was executed.

- Withdrawn 2026-12-30, replaced by the later approval of this rule set. Independent review passed EXC-01 d368e8e97f7af17cd6d2fc190da67062916631e48ca43884025804eb730d7211
- Independent review passed EXC-04 01cb906b5afa3be83a422e8870b454c59217ef2ff3b96ea254d626f9dab54aa5
- Independent review passed EXC-05 e5343270cf92e3f90fbdb50ce137ed2cc1b83b3994b33a0ffb6b303a3b2b0e01
- Independent review passed EXC-07 e3f3efef3628759572351fb40db883a58dfb5e10f33db3b7b4b9e192d21df61d
- Independent review passed EXC-08 71492240cadd5beee4413379f6d150ef834a71c6e4d7ae0e904d62f1528c94f5

The lines cover these rules at those revisions only and replace the ones below. When this review was recorded the owner had not approved them. The entry above holds the later approval. No builder release follows.

## 2026-12-30 — Independent review of the basic exception rules

This entry records a review, not an owner decision. Four agent reviewers who did not write the rules examined EXC-01, EXC-04, EXC-05, EXC-07 and EXC-08 in [[Payment-Exception-Basics]]. Three followed payments, reports, refunds and recalls through the rules, two of them without having seen an earlier version at their first reading. One compared the external claims with the sources. The last readings found nothing that must be fixed first. [[Exception-Basics-Review]] owns the findings, what the owner should know and the known limits. Nothing was executed.

- Independent review passed EXC-01 254ea42fd7fcacb5a5eee431ef52cdb40f801da56cf74f75b1997ec1fb1f1ee8
- Independent review passed EXC-04 ec8dfcd1471ad38d128acd95ed03d88a23a1392051a5b69b43047d51e530799f
- Independent review passed EXC-05 a5aa4650332572f87151a1685fa95a71ddf8d3adfe4bdd1715fcd16c2cc9f4c3
- Independent review passed EXC-07 f9ed6021c3abaf6db109086c4726d72dd8190f0c16627e1ebbaf78da63a5d603
- Independent review passed EXC-08 2815e9d02735eecd98319c05f47eb822ca286b3773d96bad4c232fa1ef2c8d8f

The lines cover these rules at those revisions only. The owner has not approved them. No builder release follows.

## 2026-12-29 — Five choices for the payment exception rules

The owner accepted the five suggestions for [[Payment-Exceptions]] by choosing “Use the five suggestions”. The choices are the owner's. The offer said that the 11 rules themselves stay unapproved drafts.

- Unmatched money is held for ten business days before a return is considered. The rules apply this to money that nobody asks back.
- The payee is always asked before an instant transfer is returned.
- At BE and FR a refund is made at the legal deadline, even if the bank has evidence that the customer agreed. The owner was told that the law allows only suspected fraud as a reason to wait. The rule also records that the law does not settle a dispute about consent itself.
- A bank in MA has ten business days to decide on a refund. The owner was told that circular 10/W/16 gives 40 working days to answer a complaint and sets no deadline for the refund.
- A later voluntary repayment by the payee is not deducted from the refund.

No source sets the first and the fourth number. This entry approves no text of EXC-01 to EXC-11, no legal conclusion, no run and no handoff to builders. Whether an order stands when the person whose login was used does not answer is still open.

## 2026-12-29 — Message rules approved

The owner approved MSG-01 to MSG-09, PRF-01 to PRF-03 and CFG-05 in [[Message-Contracts]] and [[Bank-Configuration]] at the revision below. The choice offered was to approve the 13 rules as reviewed. The rules had passed the independent review recorded in the next entry. [[Message-Rules-Review]] lists the known limits the owner was pointed to.

- Withdrawn 2026-12-30, replaced by the later approval of this rule set. Owner approved MSG-09 bdfdda0c604b2e1e7d93f13ac64b8053e7ceee886fae99257fc46172d69aecb6

The approval covers MSG-09 and its prerequisites at that revision only. The nine operational evidence rules among them were already approved below. It approves no other rule that depends on these 13, no legal conclusion, no run and no handoff to builders. Any change to the text, its cases or its mapped sources needs a new review and a new approval.

## 2026-12-29 — Independent review of the message rules

This entry records a review, not an owner decision. Five agent reviewers who proposed no wording examined MSG-01 to MSG-09, PRF-01 to PRF-03 and CFG-05 in [[Message-Contracts]] and [[Bank-Configuration]]. Four followed each order, message, request and sum of money from start to finish, the last without having seen an earlier version. One compared the external claims with the scheme documents. The last readings found nothing that must be fixed first. [[Message-Rules-Review]] owns the findings, the readings behind the final text and the known limits. Nothing was executed.

- Withdrawn 2026-12-30, replaced by the later approval of this rule set. Independent review passed MSG-09 bdfdda0c604b2e1e7d93f13ac64b8053e7ceee886fae99257fc46172d69aecb6

The line covers MSG-09 and its prerequisites at that revision only. When this review was recorded the owner had not approved these 13 rules. The entry above holds the later approval. The approval of OPS-01 to OPS-09 below is unchanged. No builder release follows.

## 2026-12-29 — Operational evidence rules approved

The owner approved OPS-01 to OPS-09 in [[Operational-Evidence]] at the revision below. The choice offered was to approve the rules and leave the settings open. The rules had passed the independent life cycle review recorded in the next entry, and settings can be chosen when a run is planned. See [[Evidence-Control-Review]].

- Owner approved OPS-09 cb51dc360f8b968603458e8744dd1b1591916f30cb8c67b5a4b8ca8fe3fa3a88

The approval covers OPS-09 and its eight prerequisites at that revision only. Every value in the settings table stays open, and the suggestions in the review note are not adopted. A verdict that needs a missing setting is still inconclusive. The approval covers no other rule that depends on these nine, no legal conclusion, no run and no handoff to builders. Any change to the text, its cases or its mapped sources needs a new review and a new approval. For that reason the note keeps its draft label until its next reviewed edit.

## 2026-12-29 — Life cycle review of the operational evidence rules

This entry records a review, not an owner decision. The attestation below is withdrawn. Two readers in a separate test pointed to an alert that nobody acknowledges and to evidence that expires while its case is open. Both gaps were real. Three new agent reviewers then followed every alert, record and case from start to finish. Two passed the corrected set. After four last points were corrected, one of those two passed the exact revision below. None proposed wording. See [[Evidence-Control-Review]].

- Independent review passed OPS-09 cb51dc360f8b968603458e8744dd1b1591916f30cb8c67b5a4b8ca8fe3fa3a88

The line covers OPS-09 and its eight prerequisites at that revision only. When this review was recorded the owner had not approved these rules. The entry above holds the later approval. No builder release follows.

## 2026-12-29 — Renewed independent review of the operational evidence rules

This entry records a review, not an owner decision. The earlier attestation below is withdrawn. A third reviewer found three blocking gaps in sentences that earlier corrections had added to OPS-05 and OPS-08. The rules were corrected. A fourth reviewer, who had not seen them before and proposed no wording, then read the whole set and passed it at this revision. See [[Evidence-Control-Review]].

- Withdrawn 2026-12-29, superseded by the life cycle review above. Independent review passed OPS-09 36df8077dad090de8a08b1b034e3c234cd9af6b0e0c61d227dfc8f4332a397bd

The line covers OPS-09 and its eight prerequisites at that revision only. The owner has not approved these rules. No builder release follows.

## 2026-12-29 — Independent review of the operational evidence rules

This entry records a review, not an owner decision. Two agent reviewers other than the author examined OPS-01 to OPS-09 in [[Operational-Evidence]]. The first derived expectations from the primary sources before seeing the draft. The second reviewed the corrected text and passed it at the revision below. [[Evidence-Control-Review]] owns the findings, the limits and the choices left to the owner. Nothing was executed.

- Withdrawn 2026-12-29, superseded by the renewed review above. Independent review passed OPS-09 0d0bbbd97975c3d621dd58e95520cc7000213fd8a410d5c6a1b20634e6447727

The line covers OPS-09 and its eight prerequisites at that revision only. The owner has not approved these rules. No builder release follows.

## 2026-12-29 — Public repositories under the MIT License

The owner confirmed that both Banking Lab repositories, this vault and the separate evaluation repository, are intentionally public and MIT-licensed. This lets anyone inspect and reuse the research, specifications and public checks. See the [license](../LICENSE).

This supersedes only the word private in the first decision below, on research and independent verification. That entry keeps its original wording as history. Its separation requirement still applies: private test cases, answer keys and other private evaluation material must stay out of public repositories and away from builders. Publication approves no banking requirement, experiment or builder handoff. The owner handles GitHub permissions and branch protection.

## 2026-12-29 — Compare unresolved usage in fictional bank profiles

The owner approved specifying the unresolved daily amount as an experimental setting for isolated simulations. This allows the lab to compare access after restoration with the risk of two successes exceeding the daily maximum. Keep both outcomes observable and require an explicit selection. See [[Bank-Configuration]], [[Payment-Rules]] and [[Simulation-Review]].

The country assignments are illustrative. G002 stays open for legal interpretation. This decision covers the comparison design only. It gives no authority to adopt a bank policy, run a trial, release a build or claim compliance.

## 2026-12-28 — Independent banking core and optional blockchain integration

The owner approved a banking core that operates fully without blockchain. Design an optional integration boundary from the outset so blockchain experiments can reuse the same payment service, account controls and journals. Conventional transfers must work without a blockchain node, wallet, credentials or coordinator.

This preserves a baseline for measuring the effects of coordination while keeping normal banking independent of experimental infrastructure. See [[Bank-Infrastructure-Reuse]] for the supporting research and [[System-Boundaries]] for proposed checks. France retains its correspondent role. Adapter details, products, protocols and technology remain open.

## 2026-12-28 — Blockchain interoperability research

The owner approved researching tokenised deposits, account mirrors, shared ledgers and cross-network coordination before finalizing the backend. Compare how banks reuse their existing systems in [[Bank-Infrastructure-Reuse]] and draft observable rules in [[Ledger-Coordination]]. The aim is to identify the integration boundaries early. The existing correspondent route stands. No deployment, protocol, new payment product or advance credit authority is approved by this research decision.

## 2026-12-28 — France as retail bank and EUR correspondent

The owner approved the three-bank topology in [[Payment-Mesh]]. The French bank serves its own retail customers and holds separate EUR correspondent accounts for the Belgian and Moroccan banks. Simulated Swift payments between Belgium and Morocco route through France in both directions. The lab has no direct Belgian–Moroccan settlement route.

This arrangement lets the lab test a three-bank transfer and reconcile the intermediary’s entries independently of customer credit without adding a fourth institution. See [[Correspondent-Payments]] for the account model. Funding limits, message profiles, FX terms and recovery rules remain open.

## 2026-12-28 — Three countries and three banks

The owner expanded the original two-bank scope to three fictional banks, one each in Belgium, Morocco and France. Keep the shared product and separate deployment per bank. This allows the lab to study both intra-SEPA and cross-border exchanges. Specify all six directions.

## 2026-12-28 — Original two-bank scope (bank count superseded)

Use a common codebase for the CLI, SDK, UI and backend. Deploy it independently for two fictional banks. Each bank has its own branding, authentication mechanism and database. Include simulated SEPA payments and Swift messaging in the research scope. Precise coverage remains open.

## 2026-12-28 — Research and independent verification

Start with one private research and specification vault. AI agents will use approved specifications to build the product. An independent judge will verify outcomes. Keep the judge’s private tests separate from builder access.

The sample transfer, bank names, identity technologies, settlement model and framework choices are proposals. Record future decisions with the date, rationale, evidence and consequences.
