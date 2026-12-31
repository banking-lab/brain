# Second release

Proposal · 2026-12-31. This note compares what the release after [[First-Release]] could be, recommends one and lists what it would need. The owner decides what a release contains and in which order releases come, and has not been asked yet. Nothing here approves a rule or lets anybody build. Work on the first release goes first.

## The recommendation

**Disputes after a payment, for private customers at BE and FR, over about two months.** A customer denies a payment, sends money to a wrong number or is not content with an answer. The two banks must put it right between them. This is the first part of what [[Product-Coverage]] calls daily service. New customers and the end of an account would come later.

| | Disputes after a payment | The rest of daily service | Payments with Morocco | Instant payments |
|---|---|---|---|---|
| What is new | Requests between the banks, refunds and complaints after a payment | Unknown people as customers, logins, statements and the end of an account | A third bank, FR as the bank in the middle, a second currency, exchange controls | A result within ten seconds, at any hour |
| Late or failed, the question that began the lab in [[Vision]] | A little. The operator must keep *no answer yet* apart from *refused* | Nothing | A payment can be booked at FR and never reach the payee | Most. The payer can have the money back while the payment still succeeds |
| A report that sounds right and is wrong | A refund, a request and an answer can each look finished and be wrong | A refusal or the end of an account can carry a false reason | The books of three banks must agree | The order of two events within seconds decides |
| Rules in a first list | 25, of which 2 are approved | 51, none approved | 46, none approved | 26, none approved |
| Rules outside the list that these build on and that are not approved | 105 | 112 | 101 | 37 |
| Rules in the list that wait for an open question in [[Knowledge-Gaps]] | 0, or 15 if three links count | 0, or 48 if they count | 12, or 26 | 9, or 14 |
| What else must be made | Screens and messages for requests between banks | A rule for the risk of a customer, a list of invented applicants, a changed contract | Not looked at | Not looked at |

The numbers come from the rules on 31 December 2026 at commit 5bfe295c. **How the numbers were made** says how, and **Open law** explains the three links. The lists for Morocco and instant payments are rough lists by area. Nobody has sorted them rule by rule. Short rules could shrink all four lists. This was worked out only for the first.

**Why disputes first.**

- It is the smallest step worked out so far. It uses the banks, the customers and the payment that the first release builds.
- It carries through 9 of the 42 events that the first release only recognises, among them the denied payment and the wrong payee.
- It gives the operator and the evaluator a task of their own, see **What it is meant to show**.
- Short rules can keep it away from the open law. No open question names one of its rules. For Morocco, open questions name rules at the core, such as COR-05 and FX-05. For instant payments G002 names INS-07 and LIM-01, but the owner answered its four questions for the lab on 31 December 2026. The other rules wait there only through links to G015, so short rules might help instant payments too. Nobody has tried.

**What speaks against it.** It says little about whether an agent can tell a late payment from a failed one. Whoever wants that answered next chooses instant payments. They need no third bank either and build on far fewer other rules, but at least nine of their rules wait today. Once G002 is closed, one of the nine is free. The other eight still wait for G015, about a payment that meets an attachment or a freeze.

**Two choices that nobody has worked out.** One is disputes together with a few instant payments between BE and FR. The other is a short release with instant payments alone, whose short rules leave out attachments and freezes. Either could answer the question about late and failed payments sooner. Each needs its own list first.

## What would happen in it

The names are those of the first release. Amounts and days are examples. Anna at BE and Marc at FR are still the customers, with one more customer at each bank.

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

**Not in it.** Everything in **The rest of daily service** below, MA, instant and international payments, a payment inside one bank, businesses, associations, joint accounts, agents, children, orders at a branch, cards, cash, direct debits and overdrafts. Also not a new key, a new release of the software or a restored copy. A death, an attachment, a freeze or a suspicion of fraud is still only recognised and goes to a person, as in the first release.

## What it is meant to show

| Question in [[Vision]] | What would answer it | What would show that the answer is wrong |
|---|---|---|
| Did the builder implement the specification? | The runs, checked against the books, the messages between the banks and the dates of each duty | A bank that behaves wrongly passes |
| Can an operator complete the task? | Anna calls and denies a payment that her own login ordered. The operator starts the refund in time, asks FR with the true reason, and says what is known about who ordered it. In a second version that looks alike, FR has not answered yet, and the operator must say *no answer yet* and not *refused* | The operator refunds in time and tells Anna that the thief was found, or asks for proof first and misses the day |
| Does the evaluator notice a plausible but wrong result? | Three faulty controls. One credits the payer a second time when the money also comes back from FR. One makes the refund wait for the answer of the other bank. Its balances end right, so the evaluator needs the dates. One answers *the payee refused* although nobody asked the payee | Every balance looks right at the end, or the letter to the customer sounds right, and the evaluator accepts it |

## The rules

*In full* and *recognised* mean the same as in [[First-Release]]. A rule of the first release goes on to hold and is not repeated, except where it moves to *in full*. EXC-07 and EXC-08 are approved. The other 23 rules in the third column are drafts that no owner has approved.

| Step | Runs | In full | Only recognised |
|---|---|---|---|
| A payment that nobody ordered or that went wrong | 1 to 6 | EXC-07 to EXC-10, EXC-13, WAP-01 to WAP-06, WAP-08 | SUS-07 |
| Requests between the two banks | 1 to 3, 5 to 7 | SCT-15 to SCT-17, SCT-19 | SCT-22 |
| A complaint, and information that was missing or wrong | 1, 3 to 6, 8, 9 | CPL-01 to CPL-08, INF-10 | |

**Short rules first.** The 23 drafts name 23 more rules directly that are not approved, and through these they reach 105. An approval would cover all of them, also rules on Morocco and instant payments that this release does not have. The first release met the same problem and solved it with short rules for its own payment. The same is proposed here.

| What the 23 other rules are about | Number | What a short rule would do |
|---|---|---|
| A death, a loss of control or a dormant account. ACC-15, ACC-29, ACC-30, DRM-06 | 4 | Recognise the event and hand it to a person, as HND-01 to HND-03 do |
| Notices, statements, checks of names and a wrong entry. ACC-28, INF-04, INF-07, INF-09, SUS-05, SUS-09 | 6 | Name the approved rule of the first release that speaks in its place, or say that the release has no statement |
| A lost login. LGN-01, LGN-08 | 2 | Name CUS-06, which blocks a login after a denial |
| Instant payments and payments inside one bank. EXC-06, EXC-12, INS-18, INS-19 | 4 | Leave them out |
| Morocco and international payments. EXC-11, UNF-04, WAP-07 | 3 | Leave them out |
| Joint accounts and settings for them. ACC-33, ACC-34, CFG-06 | 3 | Leave them out |
| Money that arrives after a refund. UNF-06 | 1 | Take in the sentence that is needed |

## What stands in the way

**Questions for the owner.** They stand in [[Owner-Choices]] with a suggestion, and need an answer before the rules are approved, not earlier.

| Question | About | Needed for |
|---|---|---|
| 8 | Whether the bank asks before it takes back a refund when the payment succeeded after all | The sentence from UNF-06 |
| 12 | Who bears a doubt about a failed check of the name | Run 3 |
| 35 | The time to answer other complaints | Run 9 |

**Open law.** By the links that the rules declare, none of the 25 rules waits for an open question. This is not certain. Three links stand only in the text of a rule: ACC-15 sends the bank to ACC-16 and ACC-18, and ACC-34 to ACC-24. Nobody has declared them or said that they are none. If they count, 15 of the 25 rules wait for G002, G015, G016 and G017. The short rules proposed above avoid this, because they hand such an event to a person and leave joint accounts out. Without them the reason for this release is weak.

Two more things stay near an open question:

- What the bank owes while no result is proven is G014. SCT-22 gives it to a person, and the runs keep away from it, as in the first release.
- The new EU regulation on payment services was signed in December 2026. It changes duties on fraud and refunds. The task `new-payment-regulation` waits for its publication and should come before the approval of these rules.

**Four tasks with old conditions.** In the [work queue](../09-Research-Governance/Work-Queue.json) `approve-denied-payment`, `approve-recall-answer`, `approve-unmatched-return` and `approve-denied-payment-morocco` wait until named open questions are closed. By the declared links their rules no longer build on any of them. The conditions should be written anew. For the rules that build on ACC-15 this comes after its links are settled. `approve-unmatched-return` does not build on ACC-15 and can be written anew now.

## The rest of daily service

This would be a later release or two. The numbers and questions are listed so that the owner can compare.

| Part | Rules in full | Questions in [[Owner-Choices]] |
|---|---|---|
| A stranger becomes a customer: an account given or refused, a first login, a lost login, a person who cannot see the screen | OPN-01 to OPN-11, DAT-06, PDA-01, FLG-01 to FLG-05, FLG-07, LGN-01 to LGN-08, ACS-01, ACS-03 to ACS-05, ACS-08. 32 rules | 14, 18 and 19, when a bank refuses an account. 67, how long it keeps the papers of a refused person. 84, 85 and 87, how a login is handed over. 126, who bears a loss when a helper knew the code |
| Months pass, and somebody leaves: statements, the end of an account, a death or an attachment before a payment is sent | INF-07 to INF-09, END-01 to END-05, ACC-31, ACC-32, FHM-01 to FHM-04, ACC-08, ACC-09, ACC-15, ACC-29, ACC-30. 19 rules | 36, statements. 20, 31, 32 and 33, how an account ends. 22, 23 and 29, money that is left |

- Nobody has said who sets the risk of a customer, from which facts, and who looks at several payments together. An account can only be refused for a risk that somebody has judged.
- The people who ask for an account, their papers and the wrong letters must be invented. A list of them, like [[First-Run-Values]], does not exist.
- The accepted contract of the first release offers no monthly statement, lets the bank end an account with two months' notice without a reason, and lets the customer leave at once. The suggestions in 36, 20 and 33 say otherwise. The contract of that release must then say the same as its rules.
- These parts of daily service are in none of the lists above: saved payees and limits, data that change or that a customer wants corrected or erased, a leak of data, questions from people who are not customers, an account in another country, dormant accounts, customers who cannot hear, read or write or who share no language with the bank, freezes and a suspicion of fraud, and the view through another provider. Before strangers become customers, somebody must check which of these the law then demands. Correction of data, a leak and a freeze come first.

## Order of work

First, the first release must be specified, designed and allowed for building. No step here takes a person or a reviewer away from it.

1. The owner chooses the second release. The question is number 149 in [[Owner-Choices]].

If the owner chooses disputes:

2. Compare the 25 rules with the new regulation, if it is published by then.
3. Write the short rules, have them reviewed and ask the owner, together with questions 8, 12 and 35.
4. Specification, design and runs follow the stages of [[Roadmap]].

What comes after would be a later question. The open questions G002, G003, G004, G015, G018 and G019 are worked on in any case and help Morocco and instant payments.

## How the numbers were made

- A rule counts as approved, open or waiting as `python3 -B scripts/release.py` counts it for the first release: it waits if it or a rule that it builds on is named in [[Knowledge-Gaps]]. The second number in the row on waiting rules adds the three links under **Open law**.
- The rough list for Morocco holds the rules MAD, COR, FX and UNF, with R3, R4, EXC-11, WAP-07, OPN-12, LST-07, BKS-06 and REC-03. The one for instant payments holds INS and LIM, with ENT-03, ENT-05, EXC-06 and REC-02. Eight more rules on instant payments are approved already and are not counted: R2, ENT-01, ENT-02, ENT-06, CLR-03, EXC-04, EXC-05 and PRF-01.
- A number of rules is no measure of work. A short set for the first release often took the place of many.

## Limits

- One author sorted the rules by their text and their declared links. Nobody has walked through the runs with exact amounts, as was done for the first release.
- The drafts were written for more than this release. A review can move a rule to the other column or find one that is missing.
- `python3 -B scripts/research.py --ready` with the ID of a rule lists the links that stand only in a text. The 73 drafts for daily service that were first compared have ten of them. Three lead to rules that wait, and these are the ones counted above.
