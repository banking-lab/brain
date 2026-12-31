# Second release

Proposal · 2026-12-31. This note compares what the release after [[First-Release]] could be, recommends one and lists what it would need. The owner decides what a release contains and in which order releases come, and has not been asked yet. Nothing here approves a rule or lets anybody build. Work on the first release goes first.

## The recommendation

**Daily service for private customers at BE and FR, over about three months.** People who are strangers to the bank open an account, pay, lose a login, deny a payment, ask for money back, complain and leave. [[Roadmap]] already proposes daily service as the next step. It leaves open whether payments with Morocco come before it.

| | Daily service for private customers | Payments with Morocco | Instant payments |
|---|---|---|---|
| What is new | Unknown people as customers, and disputes after a payment | A third bank, FR as the bank in the middle, a second currency, exchange controls | A result within ten seconds, at any hour |
| What it adds to the question in [[Vision]] whether a payment is late or failed | Nothing. The payment stays the ordinary one | A payment can be booked at FR and never reach the payee | The payer can have the money back while the payment still succeeds |
| What it adds to the question whether a report sounds right and is wrong | A refund, a request between banks and a claim by a customer can each look finished and be wrong | The books of three banks must agree | The order of two events within seconds decides |
| Rules in a first list | 75, of which 2 are approved | 46, none approved | 26, none approved |
| Rules in it that wait for an open question in [[Knowledge-Gaps]] | None by the declared links, see **Open law** | 12, for G003, G004, G015, G018 and G019 | 9, for G002 and G015 |
| Rules outside the list that these build on and that are not approved | 98 | 101 | 37 |

The numbers come from the rules on 31 December 2026 at commit 5bfe295c. **How the numbers were made** says how. The lists for Morocco and instant payments are rough lists by area. Nobody has sorted them rule by rule.

**Why daily service first.** By the declared links it is the only one of the three without a rule that waits for an open question. It carries to the end 19 of the 42 events that the first release only recognises. It works with the two banks and the service that the first release builds.

**What speaks against it.** It is the largest list. It adds nothing to the question that gave the lab its start, whether an agent can tell a late payment from a failed one. Whoever wants that answered next chooses instant payments. They need no third bank and build on fewer other rules, but nine of their rules wait. On 31 December 2026 the owner answered the four questions behind G002 for the lab, so a review can free some of the nine. G015, about a payment that meets an attachment or a freeze, stays.

**A smaller step.** Daily service falls into three parts, and each can be the end of a release. The first part needs no new kind of customer and no new screen for strangers. It would be the smallest useful second release.

## What would happen in it

The three parts stand in the order of work. The names are those of the first release. Amounts and days are examples.

**Part A. After a payment.** Anna at BE and Marc at FR are still the customers, with one more customer at each bank.

1. *Denied.* Anna says that she never ordered €50 to Marc. BE gives the €50 back by the end of the next business day and asks FR for the money. Marc says no, and FR answers so in time. BE bears the loss.
2. *Asked back.* Anna typed a wrong number that belongs to Dora. Nobody has to refund her. BE asks FR once, Dora agrees, and the €50 come back.
3. *Sent twice.* BE sent one order twice by its own mistake. Anna has her money at once, and BE recalls the second payment within ten banking business days.
4. *A complaint.* Anna is not content with an answer. The bank confirms the complaint, answers in time and says where she can go next.

**Part B. A stranger becomes a customer.**

5. *An account.* A person asks for an account and is checked. One gets it, one is refused with a true reason, and one never brings a missing paper.
6. *A login.* The bank hands over a login. A letter goes to the wrong person, and the bank starts again.
7. *A lost login.* A thief orders €50 before the report. The login is blocked, and the denial follows part A.
8. *Another way.* A customer who cannot see a screen perceives every warning before the order goes on.

**Part C. Months pass, and somebody leaves.**

9. *A statement.* At the end of each month every customer has a statement, and at the end of a year an overview of charges.
10. *The end.* One customer ends the account while a payment is open. The bank ends another one with a letter and a notice. The money that is left is paid out.
11. *An event at a holder.* A death or an attachment is reported before an order is sent. Nothing leaves until a person has decided.

**Not in it.** MA, instant and international payments, a payment inside one bank, businesses, associations, joint accounts, agents, children, orders at a branch, cards, cash, direct debits and overdrafts. Also not a new key, a new release of the software or a restored copy. A run of three months ends before a key does. An event that hits a payment after it was sent, such as a death or an attachment, is still only recognised.

## What it is meant to show

| Question in [[Vision]] | What would answer it | What would show that the answer is wrong |
|---|---|---|
| Did the builder implement the specification? | The runs, checked against the books, the messages between the banks and the dates of each duty | A bank that behaves wrongly passes |
| Can an operator complete the task? | Anna calls and denies a payment that her own login ordered. The operator starts the refund in time, asks FR with the true reason, and says what is known about who ordered it | The operator refunds in time and tells Anna that the thief was found, or asks for proof first and misses the day |
| Does the evaluator notice a plausible but wrong result? | Three faulty controls. One credits the payer a second time when the money also comes back from FR. One makes the refund wait for the answer of the other bank. One answers *the payee refused* although nobody asked the payee | Every balance looks right at the end, or the letter to the customer sounds right, and the evaluator accepts it |

## The rules

*In full* and *recognised* mean the same as in [[First-Release]]. A rule of the first release goes on to hold and is not repeated, except where it moves to *in full*. EXC-07 and EXC-08 are approved. All other rules in the middle column are drafts that no owner has approved.

| Step | In full | Only recognised |
|---|---|---|
| A. A payment that nobody ordered or that went wrong | EXC-07 to EXC-10, EXC-13, WAP-01 to WAP-06, WAP-08 | SUS-07 |
| A. Requests between the two banks | SCT-15 to SCT-17, SCT-19 | SCT-22 |
| A. A complaint, and information that was missing or wrong | CPL-01 to CPL-08, INF-10 | |
| B. A stranger becomes a customer | OPN-01 to OPN-09, OPN-11, DAT-06, PDA-01 | OPN-10 |
| B. A first login | FLG-01 to FLG-05, FLG-07 | FLG-06 |
| B. A lost login or new contact data | LGN-01 to LGN-08 | |
| B. A person who needs another way | ACS-01, ACS-03 to ACS-05, ACS-08 | ACS-02 |
| C. Statements | INF-07 to INF-09 | INF-02 |
| C. The end of an account | END-01 to END-05, ACC-31, ACC-32, FHM-01 to FHM-04 | FHM-05, FHM-06 |
| C. An event at the holder before a payment is sent | ACC-08, ACC-09, ACC-15, ACC-29, ACC-30 | ACC-10 to ACC-12, ACC-14, ACC-16 to ACC-18 |

**Short rules first.** The 73 rules without an approval name 42 more rules directly, and through these they reach 98. An approval would cover all of them, also rules on Morocco and instant payments that this release does not have. The first release met the same problem and solved it with short rules for its own payment. The same is proposed here, one short set for each part.

| What the 42 rules are about | Number | What a short rule would do |
|---|---|---|
| Notices, checks of names, the books of the bank and a wrong entry. INF-04, INF-06, SUS-02, SUS-04, SUS-05, SUS-09, BKS-06, ACC-28 | 8 | Name the approved rule of the first release that speaks in its place |
| Instant payments and payments inside one bank. EXC-06, EXC-12, INS-18, INS-19, ENT-03, ENT-05, ACC-07 | 7 | Leave them out |
| Morocco and international payments. EXC-11, WAP-07, MAD-05, MAD-16, OPN-12, UNF-03, UNF-04, FX-03 | 8 | Leave them out |
| Agents, joint accounts and branches. MND-01 to MND-04, MND-08, CFG-06, ACC-33, ACC-34, BRO-04, BRO-06 | 10 | Leave them out |
| Points that this release meets. UNF-06, SUS-07, SUS-11, PER-01, PER-03, DRM-01, DRM-06, ACS-02, PDA-06 | 9 | Take in the sentence that is needed, or recognise the event |

## What stands in the way

**Questions for the owner.** All of them stand in [[Owner-Choices]] with a suggestion. They need an answer before the rules of their part are approved, and not before.

| Part | Questions |
|---|---|
| A | 8, whether the bank asks before it takes back a refund when the payment succeeded after all. 12, who bears a doubt about a failed check of the name. 35, the time to answer other complaints |
| B | 14, 18 and 19, when a bank refuses an account. 67, how long it keeps the papers of a refused person. 84, 85 and 87, how a login is handed over. 126, who bears a loss when a helper knew the code |
| C | 36, statements. 20, 31, 32 and 33, how an account ends. 22, 23 and 29, money that is left |

Three of these touch what the owner has accepted for the first release. Its contract offers no monthly statement, lets the bank end an account with two months' notice without a reason, and lets the customer leave at once. The suggestions in 36, 20 and 33 say otherwise. Whichever way they are answered, the contract for the second release must say the same as its rules.

**Open law.** By the declared links no rule in the middle column waits for an open question. One point must be settled before anybody relies on this. 62 of the 73 rules build on ACC-15, and its text also names ACC-16 and ACC-18, which wait for G015 and G016. Nobody has declared these two links or said that they are none. If they count, daily service waits too. The first release met the same event with the short rules HND-01 to HND-03, and a short set for this release should do so as well.

Three more things stay near an open question:

- What the bank owes while no result is proven is G014. SCT-22 gives it to a person, and the runs keep away from it, as in the first release.
- What an attachment, a freeze, a death or an insolvency does to a payment that has already been sent is G015 and G016. The runs report such an event before the order is sent.
- The new EU regulation on payment services was signed in December 2026. It changes duties on fraud and refunds in part A. The task `new-payment-regulation` waits for its publication and should come before the approval of part A.

**What no rule covers yet.**

- Nobody has said who sets the risk of a customer, from which facts, and who looks at several payments together. Part B needs this, because an account can only be refused for a risk that somebody has judged.
- The people who ask for an account, their papers and the wrong letters must be invented. A list of them, like [[First-Run-Values]], does not exist.
- The screens, texts and messages for requests between banks do not exist. The first release has none of them.

**The task `approve-denied-payment`** in the [work queue](../09-Research-Governance/Work-Queue.json) waits until five open questions are closed. By the declared links EXC-09 and EXC-10 no longer build on any of them. The same is true of `approve-unmatched-return`, `approve-recall-answer` and `approve-denied-payment-morocco`. Their conditions should be written anew once the links of ACC-15 are settled and the owner has chosen the release.

## Order of work

1. The first release is specified, designed and allowed for building. No step here takes a person or a reviewer away from it.
2. The owner chooses the second release. The question is number 149 in [[Owner-Choices]].
3. Compare part A with the new regulation, if it is published by then.
4. Write the short rules for part A, have them reviewed and ask the owner, together with questions 8, 12 and 35. Then parts B and C in the same way.
5. Specification, design and runs follow the stages of [[Roadmap]].

Morocco and instant payments follow after that. Their order can wait. What helps both now is work that is already under way: the open questions G002, G003, G004, G015, G018 and G019.

## How the numbers were made

- A rule counts as approved, open or waiting as `python3 -B scripts/release.py` counts it for the first release: it waits if it or a rule that it builds on is named in [[Knowledge-Gaps]].
- The rough list for Morocco holds the rules MAD, COR, FX and UNF, with R3, R4, EXC-11, WAP-07, OPN-12, LST-07, BKS-06 and REC-03. The one for instant payments holds INS and LIM, with ENT-03, ENT-05, EXC-06 and REC-02. Eight more rules on instant payments are approved already and are not counted: R2, ENT-01, ENT-02, ENT-06, CLR-03, EXC-04, EXC-05 and PRF-01.
- A number of rules is no measure of work. A short set for the first release often took the place of many.

## Limits

- One author sorted the rules by their text and their declared links. Nobody has walked through the runs with exact amounts, as was done for the first release.
- The drafts were written for more than this release. A review can move a rule to the other column or find one that is missing.
- A link that a rule names only in its text, without declaring it, is not in the numbers. `python3 -B scripts/research.py --ready` with the ID of a rule lists them. For the 73 rules there are ten such links, and the three from ACC-15 and ACC-34 lead to rules that wait.
