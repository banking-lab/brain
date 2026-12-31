# Business specifications

Draft baseline · 2026-12-28 · The owner initiated the business specification phase. [[Decision-Log]] records the approved topology. All new operating choices below remain proposals. These notes are for review before builder access. No application, judge or live financial service was exercised.

## Review the rules in order

| Domain | Rule group | What the owner needs to review |
|---|---|---|
| [[Bank-Configuration]] | CFG | Membership, account currencies, service permissions and configuration changes |
| [[Customer-Accounts]] | ACC | Account states, holds, ordering and posting rights |
| [[Account-Opening]] | OPN | Checks before opening, the right to an account, refusal, time limits and the first state, with [[Account-Opening-Cases]] |
| [[Customer-Data]] | DAT | When a bank looks again at the data of a private person, an expired document, a new name, a move, tax residence and questions without an answer, with [[Customer-Data-Cases]] |
| [[Customer-Risk]] | RSK | How a bank judges the risk of a customer, what a higher level changes, signs that show only in several payments and what follows from an alert, with [[Customer-Risk-Cases]] |
| [[Data-Leaks]] | DLK | What a bank does when data about a person reach a stranger, are changed or are lost: the first hour, the danger, whom it tells by when, and secret data, with [[Data-Leak-Cases]] |
| [[Outside-Requests]] | ASK | What a bank does with a tip about stolen money, a warning of another bank, a payee who asks where the money is or wants to give it back, an old statement, a confirmation and an auditor, with [[Outside-Request-Cases]] |
| [[Freeze-Lists]] | LST | A list of frozen names from its publication to the last settled alert: watching, taking in, who is compared, what holds if something is missing, a name that leaves, and the report of MA, with [[Freeze-List-Cases]] |
| [[Site-Loss]] | SIT | What a bank does when its main place burns, floods or cannot be entered: where copies stand, who decides to move, how only one place acts, what goes on meanwhile, who works from where, moving back and tests, with [[Site-Loss-Cases]] |
| [[Service-Recovery]] | SVR | How a payment service of a later run gets its records back after a loss, what proves that nothing is missing, what becomes of payments without a result and how it opens again, with [[Service-Recovery-Cases]] |
| [[Personal-Data]] | PDA | What a person can ask about their own data, what the bank does not show, corrections, how long data are kept and when they are erased, with [[Personal-Data-Cases]] |
| [[Business-Account-Opening]] | BUS | How a company opens an account, who owns it and who signs, refusal, later changes, its end and an unused account, with [[Business-Account-Cases]] |
| [[Sole-Trader-Accounts]] | TRD | How a person who trades in their own name opens a business account, how it is kept apart from a private one, creditors, death, insolvency and the end of the trade, with [[Sole-Trader-Cases]] |
| [[Association-Accounts]] | ASC | How an association opens an account, who counts as its owner and who signs, a new board, two boards, its end and money of a group without legal existence, with [[Association-Cases]] |
| [[Business-Tax-Residence]] | TAX | Where a company or an association and its owners are resident for tax, at the opening and after a change, and what a sole trader adds, with [[Business-Tax-Cases]] |
| [[Dormant-Accounts]] | DRM | Unused accounts, the search for the holder and the transfer to a public fund, with [[Dormant-Account-Cases]] |
| [[Former-Holder-Money]] | FHM | Money that a bank still owes after an account has closed, the search for the person and the end of the debt, with [[Former-Holder-Cases]] |
| [[Account-Change-Basics]] | ACC | What holds when an account is restricted or closed during a payment, whatever the answer to the open legal question, with [[Account-Change-Cases]] |
| [[Holder-Change-Basics]] | ACC | What holds after a death, a loss of control, an objection or the end of an account, whatever the answer to the open legal questions, with [[Holder-Change-Cases]] |
| [[Dead-Holder-Logins]] | DLG | What BE or FR does with a payment that somebody ordered with a dead holder's login, with [[Dead-Holder-Login-Cases]] |
| [[Instant-Payment-Basics]] | INS | How an instant payment is sent, answered and credited until there is a result, with [[Instant-Payment-Cases]] |
| [[Instant-Result-Basics]] | INS | What the payer's bank does with the result of an instant payment, whatever its use of a limit means, with [[Instant-Result-Cases]] |
| [[Open-Payment-Limit]] | LIM | What an instant payment without a result does to the customer's daily limit, as the owner chose for the lab, with [[Open-Payment-Limit-Cases]] |
| [[Corridor-Basics]] | MAD COR BKS | What holds for payments with Morocco and for the comparison of books, whatever the answer to the open questions, with [[Corridor-Basic-Cases]] |
| [[Account-Lifecycle]] | ACC, CFG | Restriction, closure and lost authority while a payment is outstanding, with the parts that wait for that answer and [[Lifecycle-Cases]] |
| [[Account-Holder-Events]] | ACC | Death, incapacity, insolvency or closure by the bank while a payment is outstanding, with [[Holder-Event-Cases]] |
| [[Joint-Account-Events]] | ACC | One holder of a joint account dies, loses capacity or becomes insolvent, with [[Joint-Account-Cases]] |
| [[Joint-Account-Claims]] | ACC | The bank's own claims against a joint account or one of its holders |
| [[Payment-Entry]] | R1, R2, R6, ENT-01, ENT-02, ENT-06 to ENT-09, VOP, ACC-01 | Route, gates, check of the payee and right to the account for euro payments between BE and FR |
| [[Payment-Rules]] | R3 to R5, ENT-03 to ENT-05, LIM | Other routes, limits and what follows the gates |
| [[Operational-Evidence]] | OPS | Logging, monitoring, tracing, audit, privacy and independent proof |
| [[Ordinary-Transfers]] | ENT-10, SCT-01 to SCT-14, SCT-18, SCT-21 | Hold, sending, credit, rejection, Return and missing result, with [[Ordinary-Payment-Cases]] and [[Ordinary-Cases]]. [[First-Payment]] follows one payment through all rules, with [[First-Payment-Cases]] |
| [[Transfer-Recovery]] | SCT-15 to SCT-17, SCT-19, SCT-20, SCT-22 | Recall, inquiry, reconciliation and the questions that the law leaves open |
| [[Missing-Proof-Refunds]] | SCT | When a private customer gets the money back if nothing proves that an ordinary payment arrived, as the owner chose for the lab, with [[Missing-Proof-Cases]] |
| [[Instant-Transfers]] | INS | Boundary ordering, restoration, unresolved daily capacity and late-success exposure |
| [[Correspondent-Operations]] | COR | Funding, direct and serial messages and missing advice |
| [[Foreign-Exchange]] | FX | Rate source, duration, rounding and two-currency journals |
| [[Moroccan-Exchange-Controls]] | MAD | Service imports, exports, restrictions and recovery in [[Corridor-Cases]] |
| [[Clearing-Settlement]] | CLR | Windows, queue order, cover, finality, lost notices and money going back, with [[Clearing-Cases]] |
| [[Payment-Recovery]] | REC | Inquiry triggers, escalation and recovery authority |
| [[Unfinished-Payments]] | UNF | International payments without a result, that cannot be credited or that lack data about the payer, withdrawal before sending and payments that succeed after the money was given back, with [[Unfinished-Payment-Cases]] |
| [[Returned-Exchange]] | RTX | What the bank in Morocco does when exchanged money comes back or goes back at another rate, with [[Returned-Exchange-Cases]] |
| [[Morocco-Lab-Choices]] | UNF | A payment with Morocco that never arrives, and three open cases at the bank in Morocco, as the owner chose for the lab, with [[Morocco-Choice-Cases]] |
| [[Ending-Accounts]] | END | Who may end an account, for which reason, with how much notice and in which form, with [[Ending-Account-Cases]] |
| [[Moving-Abroad]] | MOV | Help for a private person who wants an account in another country: the list, the day, the balance and what can stand in the way, with [[Moving-Cases]] |
| [[Bank-People]] | STF | The roles of the staff of a bank, joining, absence, leaving and conflicts, and what an auditor or an inspector may see, with [[Bank-People-Cases]] |
| [[Reporting-A-Wrong]] | WRG | What a bank does when somebody who works for it reports a wrong inside the bank: the ways, who takes it, the answer, the name, no punishment, the person named and the record, with [[Reporting-A-Wrong-Cases]] |
| [[Accessible-Service]] | ACS | A customer who cannot see, hear, read, write or decide quickly, a missing language, a helper who knows the code, with [[Accessible-Service-Cases]] |
| [[Branch-Orders]] | BRO | Orders that a holder gives at a branch, with [[Branch-Order-Cases]] |
| [[Payment-Exception-Basics]] | EXC | Owner and inquiry for unmatched money, scheme limits of a recall and the refund law at BE and FR, with [[Exception-Basics-Cases]] |
| [[Payment-Exceptions]] | EXC | Return of unmatched money, answer to a recall and payments the customer did not order, with [[Exception-Cases]] |
| [[Payment-Checks]] | CHK, SUS-01, SUS-03, SUS-08 | Checks for frozen names and crime money on an ordinary payment between BE and FR, with [[Payment-Check-Cases]] |
| [[Bank-Day]] | BOK | The bank's books, day and money for an ordinary payment between BE and FR, with [[Bank-Day-Cases]] |
| [[Bank-Start]] | LAU | Opening a bank, joining the ordinary service, the rehearsal, the check of a link, a closed bank and a new start, with [[Bank-Start-Cases]] |
| [[Stopped-Payments]] | SUS | Payments stopped for a possible listed name, a suspicion or fear of fraud, with [[Stopped-Payment-Cases]] |
| [[Authority-Questions]] | AUQ | Who may ask a bank for data about a customer, what it gives, by when and what the customer learns, with [[Authority-Question-Cases]] |
| [[Wrong-Account-Payments]] | WAP | Payments that the payer ordered to a wrong account and payments of a wrong amount, with [[Wrong-Account-Cases]] |
| [[Account-Contract]] | INF | What the contract of an account tells the customer, with [[Bank-Setup-Cases]] |
| [[Customer-Information]] | INF | What a customer is told in the contract, before and after an order, on a refusal and in statements, with [[Customer-Information-Cases]] |
| [[Payment-Notices]] | NTC | What a customer is told before, during and after an ordinary payment between BE and FR, with [[Customer-Side-Cases]] |
| [[Payment-View]] | SEE | What a holder sees of the account and of such a payment, with [[Customer-Side-Cases]] |
| [[First-Customers]] | CUS | How a made-up person becomes a customer in the first release, gets a login, signs in and loses it, with [[Customer-Side-Cases]] |
| [[Account-View]] | VEW | What a person sees of an account and its payments between two statements, with [[Account-View-Cases]] |
| [[Dispute-Basics]] | DSP | Short rules for a denied, wrong, doubled or missing ordinary payment between BE and FR, the requests between the banks, complaints and wrong texts, with [[Dispute-Cases]] |
| [[Dispute-Setup]] | DSP | The way for messages between the banks, books, texts, view, rehearsal and checks for such disputes, with [[Dispute-Setup-Cases]] |
| [[Customer-Complaints]] | CPL | What counts as a complaint, when it is answered, what the answer says and where the customer can go next, with [[Customer-Complaint-Cases]] |
| [[Account-Mandates]] | MND | How the power of an agent or a director is recorded, changed and ended, and how somebody joins or leaves a joint account, with [[Account-Mandate-Cases]] |
| [[First-Logins]] | FLG | How a holder, an agent or a signer gets a login for the first time and links a device, with [[First-Login-Cases]] |
| [[Lost-Logins]] | LGN | A lost, stolen or misused login: report, block, orders already given, new login and change of a limit, with [[Lost-Login-Cases]] |
| [[Counting-Periods]] | PER | How days and months are counted, a closed last day and what happens during a period, with [[Counting-Period-Cases]] |
| [[Bank-Administrators]] | SYS, CFG | First administrator, changes by two people, a missing administrator and open work after the loss of a right, with [[Bank-Setup-Cases]] |
| [[Bank-Installation]] | SYS | Opening a bank, identity provider, upgrade, going back, restored copies, joining the other banks and access of the vendor, with [[Installation-Cases]] |
| [[Failed-Banks]] | FBK | What the other banks and the services do when one bank stops for good without notice, with [[Failed-Bank-Cases]] |
| [[Stopped-For-A-Time]] | PAU | What happens when an authority or a service stops a living bank for a time: who is told, what waits, settles or goes back, how long it lasts and how the bank starts again, with [[Stopped-For-A-Time-Cases]] |
| [[Account-At-FR-Ends]] | COE | What happens to payments, returns and the balance when the account of BE or MA at FR ends while all banks go on, with [[Account-At-FR-Ends-Cases]] |
| [[Money-Blocked-At-FR]] | COR | Who can block a part of the money of BE or MA at FR, what happens to payments meanwhile and how the block ends, with [[Money-Blocked-At-FR-Cases]] |
| [[Withdrawn-Products]] | PRD | What happens to customers, orders and money when a bank withdraws a product, lowers a limit or closes a branch, with [[Withdrawn-Product-Cases]] |
| [[Name-Check-Link]] | NCK | How the bank of the payer asks the other bank whether name and account number belong together, with [[Name-Check-Cases]] |
| [[Service-Setup]] | SVC | How the clearing service starts, who takes part, its store, people and statements, and how banks rehearse, with [[Service-Setup-Cases]] |
| [[Stolen-Key-Stop]] | STK | What the clearing service does when a signing key is reported as stolen, and what becomes of messages from before the report, with [[Stolen-Key-Cases]] |
| [[Signing-Keys]] | KEY | How a signing key is created, made known, used and checked, with [[Bank-Setup-Cases]] |
| [[Bank-Keys]] | KEY | Signing keys of banks and services: change, theft and restore, and what shows that a new link works, with [[Bank-Keys-Cases]] |
| [[Bank-Own-Accounts]] | OWN | The accounts that a bank keeps for itself, their items, their start, the comparison at a cut and losses, with [[Bank-Own-Account-Cases]] |
| [[Settlement-Money]] | LIQ | How a bank keeps enough money at the services and at FR, and what customers hear when it has too little, with [[Settlement-Money-Cases]] |
| [[Operating-Day]] | DAY | Start and close of a day, handover between shifts, dated steps, month and year, with [[Operating-Day-Cases]] |
| [[Outside-Changes]] | CHG | New scheme rules, hours of a service, terms of FR or a law with a fixed day: judging, preparing, which version counts and a moved day, with [[Outside-Change-Cases]] |
| [[System-Faults]] | FIX | A fault or a security hole in the running software: the report, the stop, finding and correcting wrong bookings, opening again and telling others, with [[System-Fault-Cases]] |
| [[Message-Contracts]] | MSG, PRF | Semantic fields, duplicate detection and wire-format scope |

[[Payment-Mesh]] shows the six directions and example balances. [[Delayed-Confirmation]] distinguishes three kinds of lost reply. Research notes linked from each domain identify the external sources and their limits. Fictional examples use zero fees. No bank-wide commercial cap applies in the draft unless the run explicitly defines one. Missing configuration is never equivalent to an explicitly unlimited policy.

## Blockchain research extension

Use [[Bank-Infrastructure-Reuse]] to distinguish operator evidence from lab proposals. The following groups supplement the eleven conventional domains. They do not replace the routing table or add an approved product.

| Domain | Rule group | Review focus |
|---|---|---|
| [[Bank-Adapter-Contract]] | ADP | Existing core capabilities, event delivery, inquiry and restart |
| [[Ledger-Coordination]] | DLT | Optional R4 coordination, authority, expiry and finality |
| [[Tokenised-Deposits]] | DEP | Issuer claims, locks, conversion, redemption and conservation |

Use [[Ledger-Trials]] for the comparison scenarios. These are separate from the worked baseline below.

## Common behavior for every rule

1. Record the run, scenario version, acting institution, authenticated role, order, rule ID, applicable policy version, decision inputs, result and time. Record any message, journal, hold, recovery case and notice references. Use fictional identities only.
2. Use one controllable UTC clock. At the same millisecond process eligible recorded arrivals before deadlines and scheduled windows. Within a class use the receiving actor's durable sequence. Replaying events preserves that sequence.
3. A passed condition permits the next check. Only a named financial transition may change balances. Pre-dispatch refusal or review creates no outgoing payment, new hold, FX trade or journal. Cancel existing unsent reservations once on definitive refusal. A verification inquiry may already have occurred. If a debit already committed before a proven dispatch failure, preserve it and apply the linked remedy in [[Ordinary-Transfers]].
4. After dispatch, uncertainty never authorizes re-execution. Keep last proven state and outstanding question visible. Apply explicit restoration deadlines even if an investigation is open. Never deduce failure solely from elapsed time.
5. For every example, verify the expected event and absence of unauthorized messages, duplicate entries, cross-bank access and unrelated balance changes. A proven violation fails. Missing evidence needed to decide a check makes that check inconclusive. A verified business rejection can be a passing trial. Use [[Independent-Judge]] for evaluation boundaries.

## Public review scenarios

Each row starts from a clean snapshot. Unless varied, accounts are active, permissions explicit, verification matches, required evidence is present, funds are sufficient and channels operational. Use [[Payment-Mesh]] starting balances for the named examples. For MA as payer start with MAD 2,000 and a documented unpaid €100 service invoice. MA as recipient has an explicit inward permission for €100. A row specifying different funding overrides the starting balance.

| Scenario | Rules to follow | Expected outcome |
|---|---|---|
| BE → FR €50 ordinary | R1, SCT-01, CLR-04, SCT-05 | €200 and €20 become €150 and €70. One settlement. |
| FR → BE €50 instant with payer result at 10,001 ms | R2, INS-07, INS-08 | Payer restored to €200, recipient €70, bank exposure €50 and case open. |
| FR → MA €100 at 10.80 | R3, MAD-04, COR-03, FX-05 | FR payer down €100, MA deposit at FR up €100, MA customer up MAD 1,080. BE untouched. |
| MA → FR €100 at 10.80 | R3, MAD-02, FX-05 | MA customer down MAD 1,080, MA deposit at FR down €100, FR recipient up €100. BE untouched. |
| BE → MA €100 with advice lost after booking | R4, COR-05, REC-05 | FR deposits €400 each. Matching advice permits one credit on recovery. |
| MA → BE €100 with €99.99 at FR | R4, COR-02, ACC-05 | Confirmed rejection releases MAD 1,080. No BE credit or FR movement. |
| Local €50 between distinct BE accounts | R5, ACC-04 | Debit and credit together. No external instruction. |
| MA → FR instant | R6 | Refuse before dispatch. No correspondent fallback. |

## Readiness for implementation

Review the ordinary BE → FR slice first. Agree on the calendar, queue expiry, evidence and message scope before giving builders an approved subset. Next exercise the same accounts with instant deadlines, then add both correspondent directions. The simulation can use semantic messages once approved. Production XML, real regulatory eligibility, post-settlement FX reversals and collection of late-success exposure require further decisions or evidence. Record approvals once in [[Decision-Log]].
