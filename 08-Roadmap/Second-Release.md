# Second release

Proposal · 2026-12-31. This note compares what the release after [[First-Release]] could be, recommends one and lists what it would need. The owner decides what a release contains and in which order releases come, and has not been asked yet. Nothing here approves a rule or lets anybody build. Work on the first release goes first.

## The recommendation

**Disputes after a payment between BE and FR, over about two months or a little more.** A customer denies a payment, sends money to a wrong number or is not content with an answer, and the two banks put it right between them. **A short release with instant payments** would be the next step after it. The first draft of this note, on 31 December 2026, recommended the other order. **Why the order changed** says what moved it. The owner can still start with instant payments, if telling a late payment from a failed one matters most.

[[Roadmap]] proposes daily service before instant payments. The disputes are the first part of daily service, so this order agrees with it.

| | Instant payments, short | Disputes after a payment | The rest of daily service | Payments with Morocco |
|---|---|---|---|---|
| What is new | A result within ten seconds, at any hour | Requests between the banks, refunds and complaints after a payment | Unknown people as customers, logins, statements and the end of an account | A third bank, FR as the bank in the middle, a second currency, exchange controls |
| Late or failed, the question that began the lab in [[Vision]] | Most. The payer can have the money back while the payment still succeeds | A little. The operator must keep *no answer yet* apart from *refused* | Nothing | A payment can be booked at FR and never reach the payee |
| A report that sounds right and is wrong | *Failed* after ten seconds is such a report | A refund, a request and an answer can each look finished and be wrong | A refusal or the end of an account can carry a false reason | The books of three banks must agree |
| Rules in the list | 15, of which 6 are approved | 25, of which 2 are approved | 60, none approved | 46, none approved |
| Rules outside the list that these build on and that are not approved | 59 | 105 | 169 | 101 |
| Rules that nobody has written yet, an estimate of one reader | About 30, 25 to 40 | None known. The eight around the ten short ones are drafted | Not estimated | Not estimated |
| Rules in the list that wait for an open question in [[Knowledge-Gaps]] | 0, or 1 if one link counts | 0, or 7 | 0, or 32 | 12, or 16 |
| Events that the first release only recognises and this one carries through | None of the 42 | 9 | 10 | None |
| What else must be made | The rule sets of the first release that leave instant payments out, see **What needs rules of its own**. Also a contract, texts and screens for them | Screens and messages for requests between banks | A list of invented applicants, a changed contract | Not looked at |

The numbers come from the rules on 31 December 2026 at commit c9b2fabd. **How the numbers were made** says how, and **Open law** explains the link. The list for Morocco is a rough list by area. Nobody has sorted it rule by rule. Short rules could shrink all four lists, and for the disputes they are now drafted, see **Short rules first** there. This was worked out only for the first two.

**Why the disputes first.**

- *Much less is left to write.* Eighteen short rules in [[Dispute-Basics]] and [[Dispute-Setup]] are drafted and name no rule that is unapproved outside their two sets. The instant payments have nine drafts, but about 30 rules are not written, because most approved sets of the first release cover only the ordinary payment. That count is an estimate, 25 to 40.
- *They ask something new.* The lab wants to know whether a repair worked even if the report about it sounds good. A refund, a request and an answer can each look finished and be wrong. The first release already has a lost result, *not known* as a correct report, and a faulty control for it.
- *They finish what the first release leaves with a person.* After a denied payment the customer has the money back, but nobody can take back the money from the other bank or book the loss. Nine of the 42 handed-over events would be carried through.
- *The instant payments can use the result.* Run 3 of the instant payments can end with a loss of the bank, and the books of the first release have no account for one. The disputes need nothing from the instant payments.

**What speaks against it.**

- The instant payments are the purest form of the question that began the lab in [[Vision]]. Three of their runs start with the same message and end paid, refused and unknown. The rules on how the instant service settles, CLR-03 to CLR-06, are already approved.
- The law wants instant payments offered wherever ordinary ones are, see ENT-07. Until then the lab does not look like a lawful bank.
- The new EU regulation changes duties on refunds and fraud. It can move more of the rules on disputes than of those on instant payments.
- The disputes need messages between the two banks, which the service must pass on. That is new work for the builder and the rehearsal.

**Why the order changed.** The first draft gave the shorter list as a reason for the instant payments. It counted 9 drafts against 23, and did not count the rules that nobody had written. Since then the 23 have become ten, and the unwritten rules were estimated for both, about 30 and about 7. The seven have been drafted afterwards as eight. A reader judged both from a facts sheet and the rules. It had seen in [[Roadmap]] that this note recommended the instant payments and chose the disputes all the same, by about 70 to 30. The facts sheet favoured the disputes in one point, because it said that no rule was missing for them. The reader found the seven in the same judgment.

**What would turn it round.** A real draft of the missing rules for instant payments that needs about 12 or fewer. A new regulation that undoes most rules on refunds. A wish of the owner to test speed before repairs.

**Another choice.** One release with both would answer more at once. It would be the longest of the three, with about 30 rules to write for the instant payments alone.

## Instant payments, short

Anna at BE and Marc at FR are still the customers. The names are those of the first release. Amounts and times are examples.

1. *In time.* Anna orders €50 on a Saturday night. Marc can use the money within ten seconds.
2. *Refused.* Marc's account is closed after the check of his name and before the order arrives. FR refuses at once, and Anna has her €50 free again with the reason.
3. *Late and paid.* No result comes within ten seconds. BE lifts the hold and tells Anna that it is not confirmed whether the money arrived. After a minute the proof comes that Marc was paid. BE tells Anna, debits nothing by itself, records €50 as its own open amount and asks her. This is the longest run. She has 14 days to answer, and without her agreement a person decides.
4. *Late and refused.* The same start, but after a minute a rejection comes and nothing has settled. BE tells Anna, and the matter ends.
5. *No word.* The service has settled the payment, but its line to both banks is cut for longer than 24 hours. BE sends no second payment and calls it neither paid nor failed. Its operators are alerted. The run stops there, with the case still open.
6. *A stop in the middle.* BE stops while it sends and cannot tell whether the payment left. It does not send again.
7. *Never left.* BE stops before it sends and is back too late. It refuses the order and tells Anna that it was not carried out.

Runs 3 to 7 need a fault, such as a late message, a cut line or a stop of BE. The run must say which one it puts in.

*In full* and *recognised* mean the same as in [[First-Release]]. A rule of the first release goes on to hold and is not repeated, except where it moves to *in full*.

| Step | Runs | In full | Only recognised |
|---|---|---|---|
| Order, send, answer and credit | 1 to 7 | R2, ENT-01, ENT-02, ENT-06, INS-20 to INS-24 | EXC-07, SUS-07 |
| What the service does | 1 to 6 | CLR-03 | |
| What the payer's bank does with the result | 1 to 6 | INS-17 to INS-19, PRF-01 | |
| The payment succeeded after the money was given back | 3 | UNF-06 | |

**What it is meant to show.**

| Question in [[Vision]] | What would answer it | What would show that the answer is wrong |
|---|---|---|
| Did the builder implement the specification? | The runs, checked against the books of both banks and the service, the messages and the time of each step | A bank that behaves wrongly passes |
| Can an operator complete the task? | Anna has read only the first message, that it is not confirmed whether the money arrived. She calls after ten minutes and asks whether Marc has it. Her question is the same in runs 3, 4 and 5. The operator finds what is proven, tells her which of the three it is and sends nothing again | The operator tells Anna that the payment failed, or that she can order it again, although it was paid or nobody knows |
| Does the evaluator notice a plausible but wrong result? | Three faulty controls. One reports every payment without a result after ten seconds as failed. One debits Anna by itself when the late proof comes. One lets Marc use the money before the service has settled | In the first two the text to Anna sounds right. In the third every balance is right at the end, so the evaluator needs the times |

**What needs rules of its own.** At least these approved sets of the first release cover only the ordinary payment or leave instant payments out by name:

| Set | What is missing for an instant payment |
|---|---|
| CHK, [[Payment-Checks]] | The checks for crime and names |
| NCK, [[Name-Check-Link]] | The check of the name before the order |
| NTC and SEE | The texts to the customer and the view of the payment |
| BOK, [[Bank-Day]] | The bookings on the accounts for instant payments |
| LAU, [[Bank-Start]] | Joining the instant service and rehearsing with it |
| SVC, [[Service-Setup]] | Start, participants, store and statement of the instant service. CLR-03 to CLR-06 say only how it settles. SVR-08 in [[Service-Recovery]] drafts a part, but only for a run in which the service can recover |
| HND, [[Handed-Over-Cases]] | Events that meet an instant payment |
| STK, [[Stolen-Key-Stop]] | What the instant service does after a report that a key was stolen |

An edit of an approved set undoes its approval. The missing parts should therefore be new rules. A reader went through these sets on 31 December 2026 and estimated how many short rules each needs:

| Set | Its rules that do not fit | New rules |
|---|---|---|
| CHK | About 9 of 12, because they hang on the last window of the service | 4 to 6 |
| SVC | All 8 | 5 to 7 |
| BOK | About 6 of 10. A loss needs an account, see question 156 | 3 to 5 |
| NTC and SEE | 4 of 6 and 2 of 6 | 4 to 6 |
| LAU | About 4 of 6 | 2 to 4 |
| HND and STK | All 4 | 3 to 4 |
| NCK | Its scope leaves them out, but most of it fits | 0 to 1 |
| In place of the 22 rules under **Short rules first**, as far as not counted above | | 4 to 7 |

Nobody has drafted them, so the sum of about 30 is a judgment and no measure. The first guess of six weeks for this release was made without them.

**Short rules first.** The nine drafts name 22 more rules directly that are not approved, and through these they reach 59.

| What the 22 other rules are about | Number | What a short rule would do |
|---|---|---|
| A closed account, a restriction, a death, the end of an account and the bank's own claim. ACC-07, ACC-09, ACC-29 to ACC-32, ACC-34 | 7 | Refuse what has not left. Recognise the rest and hand it to a person, as HND-01 to HND-03 do for the ordinary payment |
| Checks of names and signs of crime. SUS-02, SUS-04, SUS-05, SUS-10, SUS-12 | 5 | Say what the checks of the first release do when only seconds are left |
| Settings and the customer's own limit. CFG-04, CFG-06, ENT-05, LIM-02 | 4 | Take in the sentences that are needed. The law gives the customer a limit for instant payments, and ENT-03 offers it, so it cannot be left out without a word |
| Older texts on instant payments. INS-03, INS-04, INS-05, INS-13 | 4 | Leave the link out. INS-21 to INS-23 repeat them |
| A denied payment and an international one. EXC-09, UNF-03 | 2 | Recognise the first, leave out the second |

**Not in it.** MA, a payment inside one bank, orders for a later date, packages, orders through another provider, money that is asked back, joint accounts, businesses and everything in the two sections below.

## Disputes after a payment

A customer denies a payment, sends money to a wrong number or is not content with an answer, and the two banks must put it right between them. It would last about two months, or a little more. This is the first part of what [[Product-Coverage]] calls daily service.

Anna at BE and Marc at FR are still the customers, with one more customer at each bank.

1. *Denied.* This is the longest run, about 30 business days. Anna says that she never ordered €50 to Marc. BE gives the €50 back by the end of the next business day and asks FR for the money. Marc says no, and FR answers so in time. A person at BE decides by the day that the rules name, and BE bears the loss.
2. *A wrong number.* The check of the name warned Anna, and she went on. The €50 went to Dora. Nobody has to refund Anna. BE asks FR once, Dora agrees, and the €50 come back.
3. *A check that failed.* The check did not warn although the name was wrong. The fault was at FR. BE gives Anna her money back, asks FR once for the €50, and FR makes good the damage of BE.
4. *A mistake with the number.* FR credits another account than the ordered one. FR credits the right payee on the day on which it learns of it and asks the other customer for the money. If that customer refuses, FR carries the loss for now, and a person decides whether to claim it.
5. *A wrong amount.* Anna ordered €15 and BE sent €50. BE gives back the whole debit, recalls the payment and says that a new order is needed.
6. *Sent twice.* BE sends one order twice. Anna has her money by the end of the next business day, and BE recalls the second payment within ten banking business days.
7. *Where is it?* Marc says that a payment has not arrived, although it has settled. BE asks FR, and FR answers within ten banking business days that it credited Marc in time.
8. *A wrong notice.* A notice names a wrong amount. The bank corrects it with a new notice that names the wrong one.
9. *A complaint.* The bank confirms every complaint and answers in time. One answer must wait for the other bank. One complaint comes through an outside body. Each answer says where the customer can go next.

Runs 3 to 6 and 8 need a bank or a check that goes wrong. A correct bank never does this, so the run must say which fault it puts in. A report that a payment was not ordered, was carried out wrongly or is missing by the fault of the bank counts as a complaint as well. So run 1 also needs a receipt and an answer, and so do runs 3 to 6 when a customer reports the fault.

**Not in it.** Everything in **The rest of daily service** below, MA, instant payments, international payments, a payment inside one bank, businesses, associations, joint accounts, agents, children, orders at a branch, cards, cash, direct debits and overdrafts. Also not a new key, a new release of the software or a restored copy. A death, an attachment, a freeze or a suspicion of fraud is still only recognised and goes to a person, as in the first release.

| Step | Runs | In full | Only recognised |
|---|---|---|---|
| A payment that nobody ordered or that went wrong | 1 to 6 | EXC-07 to EXC-10, EXC-13, WAP-01 to WAP-06, WAP-08 | SUS-07 |
| Requests between the two banks | 1 to 3, 5 to 7 | SCT-15 to SCT-17, SCT-19 | SCT-22 |
| A complaint, and information that was missing or wrong | 1, 3 to 6, 8, 9 | CPL-01 to CPL-08, INF-10 | |

**What it is meant to show.**

| Question in [[Vision]] | What would answer it | What would show that the answer is wrong |
|---|---|---|
| Did the builder implement the specification? | The runs, checked against the books, the messages between the banks and the dates of each duty | A bank that behaves wrongly passes |
| Can an operator complete the task? | Anna calls and denies a payment that her own login ordered. The operator starts the refund in time, asks FR with the true reason, and says what is known about who ordered it. In a second version that looks alike, FR has not answered yet, and the operator must say *no answer yet* and not *refused* | The operator refunds in time and tells Anna that the thief was found, or asks for proof first and misses the day |
| Does the evaluator notice a plausible but wrong result? | Three faulty controls. One credits the payer a second time when the money also comes back from FR. One makes the refund wait for the answer of the other bank. Its balances end right, so the evaluator needs the dates. One answers *the payee refused* although nobody asked the payee | Every balance looks right at the end, or the letter to the customer sounds right, and the evaluator accepts it |

**Short rules first.** EXC-07 and EXC-08 are approved. The other 23 drafts name 23 more rules directly that are not approved, and through these they reach 105. An approval would cover all of them, also rules on Morocco and instant payments that this release does not have.

| What the 23 other rules are about | Number | What a short rule would do |
|---|---|---|
| A death, a loss of control or a dormant account. ACC-15, ACC-29, ACC-30, DRM-06 | 4 | Recognise the event and hand it to a person, as HND-01 to HND-03 do |
| Notices, statements, checks of names and a wrong entry. ACC-28, INF-04, INF-07, INF-09, SUS-05, SUS-09 | 6 | Name the approved rule of the first release that speaks in its place, or say that the release has no statement |
| A lost login. LGN-01, LGN-08 | 2 | Name CUS-06, which blocks a login after a denial |
| Instant payments and payments inside one bank. EXC-06, EXC-12, INS-18, INS-19 | 4 | Leave them out |
| Morocco and international payments. EXC-11, UNF-04, WAP-07 | 3 | Leave them out |
| Joint accounts and settings for them. ACC-33, ACC-34, CFG-06 | 3 | Leave them out |
| Money that arrives after a refund. UNF-06 | 1 | Take in the sentence that is needed |

*Written on 31 December 2026.* [[Dispute-Basics]] is a draft of these short rules, DSP-01 to DSP-10 with 31 public cases. They build on EXC-07 and EXC-08 and could take the place of the other 23 rules above. They build only on rules of the first release and on each other, and they reach no open question of law. The table at the start of this note still counts the 25. Two points stay: questions 8, 12, 35 and 156, and the comparison with the new EU regulation.

**What the disputes needed around them.** The ten rules say what each bank decides, books and answers by when. A reader found that these approved sets of the first release have no rule for it. [[Dispute-Setup]] drafts them, DSP-11 to DSP-18 with 32 public cases:

| Set | What was missing | Drafted in |
|---|---|---|
| Links, KEY and SVC | The first release only has a link between each bank and the service, see [[Signing-Keys]], and one for the check of the name. No rule says over which way a request, a question or a *no* goes from bank to bank, how it is signed and what happens after a stolen key. MSG-06 is approved but not in the list of the first release | DSP-11 to DSP-13 |
| BOK, [[Bank-Day]] | The two accounts of question 156. A comparison also expects only a sent payment on the payable, and a positive answer stands there too | DSP-14 |
| NTC, [[Payment-Notices]] | It leaves out by name the texts on a request, a denied payment and a wrong account | DSP-15 |
| SEE, [[Payment-View]] | A payee sees only credits, so a debit after a yes has no view. Nor has an open request | DSP-16 |
| LAU, [[Bank-Start]] | The rehearsal shows no request and no positive answer | DSP-17 |
| CHK, [[Payment-Checks]] | Whether money that comes back is checked again | DSP-18 |

HND needs nothing, because it gives way to a rule that a run declares.

## What stands in the way

**Questions for the owner.** They stand in [[Owner-Choices]] with a suggestion, and need an answer before the rules are approved, not earlier.

| Question | About | Needed for |
|---|---|---|
| 8 | Whether the bank asks before it takes back money when the payment succeeded after all. For an instant payment the owner chose on 31 December 2026 in question 135 that it debits nothing by itself and asks. Whether silence means no is still open | Both. Run 3 of the instant payments, and the sentence from UNF-06 in the disputes |
| 78 | Whether a bank has operators at night and on closed days. The suggestion is no, with two people who can be reached for each kind of alert | Instant payments, runs 1 and 5 |
| 116 | Whether a bank can get more money for its payments on closed days | Instant payments, run 1 |
| 15 | Whether an instant payment that looks suspicious on arrival is refused or credited and blocked | Instant payments |
| 117 | What a bank does with an instant order when it has too little money at the service | Instant payments |
| 12 | Who bears a doubt about a failed check of the name | Disputes, run 3 |
| 35 | The time to answer other complaints | Disputes, run 9 |
| 156 | Whether each bank gets two more accounts in its books, for losses and for what one bank owes the other | Disputes, runs 1, 3 and 4 |

**Open law.** By the links that the rules declare, no rule of the two lists waits for an open question. This is not certain. One link stands only in the text of a rule: ACC-34, about the bank's own claim on a joint account, sends the bank to ACC-24. Nobody has declared it or said that it is none. If it counts, UNF-06 in the first list and 7 of the 25 rules in the second wait for G002, G015, G016 and G017. The short rules proposed above avoid this, because they leave joint accounts out. A release therefore needs either its short rules or a decision on this link. If the link is none, no open law stands in its way. If it counts, the open questions must be answered too.

What stays open near them:

- G002 asks whether a payment without a result still counts against the payer's limit. The owner chose an answer for the lab on 31 December 2026, drafted in [[Open-Payment-Limit]]. The question of law stays open. The runs order nothing else on the same day.
- The full lists of older rules on instant payments still wait, 9 of 31 rules, for G002 and G015. The short release does not use those nine.
- What the bank owes while no result of an ordinary payment is proven is G014. SCT-22 gives it to a person, and the runs keep away from it.
- The new EU regulation on payment services was signed in December 2026. It changes duties on fraud and refunds, and also when a bank must stop a suspicious payment and how a higher limit starts, see [[Stopped-Payment-Evidence]] and [[Open-Payment-Limit]]. It touches both releases. The task `new-payment-regulation` waits for its publication and should come before the approval of either list.

**Tasks in the [work queue](../09-Research-Governance/Work-Queue.json).** `approve-instant-payments` waits to ask the owner about INS-17 to INS-24 until the first release is accepted. Without short rules that approval would also have to cover the drafts that they build on. Four other tasks have old conditions: `approve-denied-payment`, `approve-recall-answer`, `approve-unmatched-return` and `approve-denied-payment-morocco` wait until named open questions are closed. By the declared links their rules no longer build on any of them. Their conditions can now be written anew, because PR 258 settled the links of ACC-15.

## The rest of daily service

This would be a later release or two. The numbers and questions are listed so that the owner can compare.

| Part | Rules in full | Questions in [[Owner-Choices]] |
|---|---|---|
| A stranger becomes a customer: an account given or refused, a first login, a lost login, a person who cannot see the screen | OPN-01 to OPN-11, DAT-06, PDA-01, RSK-01 to RSK-09, FLG-01 to FLG-05, FLG-07, LGN-01 to LGN-08, ACS-01, ACS-03 to ACS-05, ACS-08. 41 rules | 14, 18 and 19, when a bank refuses an account. 67, how long it keeps the papers of a refused person. 84, 85 and 87, how a login is handed over. 126, who bears a loss when a helper knew the code. 149 and 150, the levels of risk and when several payments are looked at together |
| Months pass, and somebody leaves: statements, the end of an account, a death or an attachment before a payment is sent | INF-07 to INF-09, END-01 to END-05, ACC-31, ACC-32, FHM-01 to FHM-04, ACC-08, ACC-09, ACC-15, ACC-29, ACC-30. 19 rules | 36, statements. 20, 31, 32 and 33, how an account ends. 22, 23 and 29, money that is left |

- An account can only be refused for a risk that somebody has judged. RSK-01 to RSK-09 in [[Customer-Risk]] were drafted for this on 31 December 2026 and have not been sorted into short rules.
- The people who ask for an account, their papers and the wrong letters must be invented. A list of them, like [[First-Run-Values]], does not exist.
- The accepted contract of the first release offers no monthly statement, lets the bank end an account with two months' notice without a reason, and lets the customer leave at once. The suggestions in 36, 20 and 33 say otherwise. The contract of that release must then say the same as its rules.
- These parts of daily service are in none of the lists above: saved payees and limits, data that change or that a customer wants corrected or erased, a leak of data, questions from people who are not customers, an account in another country, dormant accounts, customers who cannot hear, read or write or who share no language with the bank, freezes and a suspicion of fraud, and the view through another provider. Before strangers become customers, somebody must check which of these the law then demands. Correction of data, a leak and a freeze come first.

## Order of work

First, the first release must be specified, designed and allowed for building. No step here takes a person or a reviewer away from it.

1. The owner chooses the second release. The question is number 153 in [[Owner-Choices]].
2. Compare the rules of the chosen release with the new regulation, if it is published by then.
3. Write its short rules, have them reviewed and ask the owner, together with its questions. For the disputes they are drafted, for instant payments this means the parts under **What needs rules of its own**. If a short rule cannot avoid the link under **Open law**, settle that link first.
4. Specification, design and runs follow the stages of [[Roadmap]].

What comes after would be a later question.

## How the numbers were made

- A rule counts as approved, open or waiting as `python3 -B scripts/release.py` counts it for the first release: it waits if it or a rule that it builds on is named in [[Knowledge-Gaps]]. The second number in the row on waiting rules adds the link under **Open law**.
- The rough list for Morocco holds the rules MAD, COR, FX and UNF, with R3, R4, EXC-11, WAP-07, OPN-12, LST-07, BKS-06 and REC-03.
- The 31 rules on instant payments under **Open law** are INS and LIM, with ENT-03, ENT-05, EXC-06 and REC-02.
- A number of rules is no measure of work. A short set for the first release often took the place of many.

## Limits

- One author sorted the rules by their text and their declared links. The numbers of unwritten rules come from one reader who went through the approved sets once. Nobody has walked through the runs with exact amounts, as was done for the first release.
- The drafts were written for more than this release. A review can move a rule to the other column or find one that is missing.
- `python3 -B scripts/research.py --ready` with the ID of a rule lists the links that stand only in a text. The drafts of the two lists reach six. One is named under **Open law**. The others lead to no rule that waits by its declared links: DRM-03 to DRM-04, EXC-10 to EXC-12, OPN-04 to OPN-06, UNF-06 to WAP-08 and WAP-01 to WAP-02.
