# Product coverage

Read the vendor decision in [[Decision-Log]] first. This is an initial review map for the three installations. Milestones and tests are proposals. The inventory remains open to challenge.

## Current assessment · 2026-12-30

| Question | Finding and next check |
|---|---|
| What changed? | The deployment decision now has checks for a clean install, independent operation and an upgrade at one bank. None has been executed. |
| What is documented? | [[Business-Specifications]] has a public scenario for each of the six directed bank pairs. The denominator is three senders times two other banks. This measures route examples only. |
| What blocks the first transfer? | For the ordinary BE to FR example, the combined dependencies of R1, SCT-01, CLR-04 and SCT-05 reached G014 and G015 at revision eca9ab7. Since the settled part of ACC-10, ACC-11, ACC-12 and ACC-14 stands in [[Account-Change-Basics]], R1, SCT-01 and CLR-04 reach no open gap. Since SCT-22 in [[Ordinary-Transfers]] holds the open questions of G014, SCT-05 reaches none either. [[First-Payment]] tests every blocked rule that the steps reach. With active, unrestricted accounts, no alert and a result known before the end of the next business day, no open answer changes a step. The dependencies stay, because they matter as soon as one of these facts changes. The rules still need an independent review and the owner's approval. |
| What can proceed? | [[Bank-Installation]] is drafted, and a fresh reader has tested it against the other rules. [[Account-View]] drafts what a customer sees between two statements. [[First-Payment]] names what is still missing. Follow the [queue](../09-Research-Governance/Work-Queue.json) for current work. |
| What needs a decision? | Which interfaces ship first, which release combinations must interoperate and whether saved payees are in scope. These are questions 61, 62 and 59 under **What exists in the lab** in [[Owner-Choices]]. That part lists more scope questions that are open, such as children's accounts, overdrafts, direct debits, cards, cash and the deposit guarantee. The same note holds the bank policy questions. |
| Are we ready? | The prototype has no end-to-end handoff. Apply [[Roadmap]] and [[Definition-Of-Ready]] to the selected scope. |

## Capability inventory

Each row names evidence to inspect and a remaining question. A draft covers only the behavior it describes. A missing example here is a lead for investigation.

| Proposed milestone | Capability | Starting evidence | Test or unresolved choice |
|---|---|---|---|
| Prototype | Distribution, configuration, installation and branding | [[System-Boundaries]], [[Bank-Configuration]], [[Bank-Installation]] | Can a bank initialize an empty database, bind its own identity provider and appoint its first administrator with only the release and documented inputs? SYS-01 to SYS-05 and SYS-09 draft an answer. |
| Prototype | Sign-in, authorization and account selection | [[Product-Scope]], [[Bank-Configuration]], [[Account-Mandates]] | Can the user identify the bank, account, currency and authority before acting? Try a session from a different bank. |
| Prototype | Balance, holds, ordinary SEPA transfer and settlement | [[Customer-Accounts]], [[Ordinary-Transfers]], [[Clearing-Settlement]] | Show available and booked amounts across a retry. Identify one settlement and the two postings. |
| Prototype | History, investigation and audit | [[Account-View]], [[Delayed-Confirmation]], [[Operational-Evidence]] | Reconstruct a missing confirmation from each permitted view. SCT-21 proposes when the bank asks for it, and VEW-01 what each person can see. Compare the views of payer, payee, agent and operator for one payment. |
| Daily service | Individual and business onboarding, mandates, closure and dormant funds | [[Account-Opening]], [[Business-Account-Opening]], [[Ending-Accounts]], [[Dormant-Accounts]] | Check a company representative whose mandate has changed. Test a holder without a working login. |
| Daily service | Beneficiaries, limits and local transfers | [[Payment-Mesh]], [[Payment-Rules]], [[Payment-Exception-Basics]] | Is a saved payee supported? Determine who can change it and what happens to a pending order. |
| Daily service | Statements, notices, complaints and recovery | [[Customer-Information]], [[Customer-Complaints]], [[Lost-Logins]] | Trace delivery failure and access after credentials change. |
| Daily service | Fraud, restrictions, screening and disputes | [[Stopped-Payments]], [[Payment-Exceptions]], [[Wrong-Account-Payments]] | Identify missing compliance controls. Pull any prerequisite for the prototype into its review before release. |
| Extended | Instant transfers, recalls, reconciliation and returns | [[Instant-Transfers]], [[Payment-Exception-Basics]], [[Payment-Recovery]], [[Book-Cases]] | Separate delayed success from failure and test double recovery. |
| Extended | SWIFT messaging, correspondent accounts, FX and exchange controls | [[Message-Contracts]], [[Correspondent-Operations]], [[Foreign-Exchange]], [[Moroccan-Exchange-Controls]] | Trace each direction through FR with lost advice, mismatched references and insufficient funding. |
| Operations | Releases, configuration validation, migration, extensions and recovery | [[Bank-Configuration]] covers configuration versions and [[Message-Contracts]] covers message versions and unknown messages. [[Bank-Installation]] drafts upgrades, going back, restored copies and vendor access. [[Bank-Adapter-Contract]] covers only the optional ledger adapter | Which version pairs are supported? A bank cannot yet ask for a list of its items in an interval, so many restored copies stay inconclusive. |
| Optional | Tokenised deposits and blockchain adapters | [[Ledger-Integration]], [[Tokenised-Deposits]] | Check conventional behavior with the adapter absent or unavailable. |
| Excluded from the first slice | Fees, scheduled orders and bulk files | [[Payment-Rules]], [[Payment-Mesh]] | Show a zero fee on the proposed single immediate order. Do not calculate or post a fee. |
| Outside the simulation | Live network participation and real customer data | [[Payment-Mesh]], [shared rules](../AGENTS.md) | Keep test identities, messages and balances fictional. |

## Journeys from an independent list

On 30 December 2026 Banking Lab Evals wrote its own list of 40 journeys for a new bank, by its own account before it opened this map. In [its comparison](https://github.com/banking-lab/evals/blob/af33972bfc4234d16e4f5093bf5c090ac43a3626/results/2026-12-30-brain-pr-121/README.md) 15 of them stood neither in the inventory nor among the exclusions. Each was then checked against the rule notes. That list is evidence and no decision. The states are those of step 4 in [[Product-Coverage-Review]]. A milestone is a proposal, and for *outside the simulation* the reason stands in the row. The rules named are the nearest ones and not a complete list. The older rows of the inventory above have no state yet.

| Proposed milestone | Journey | State | What the notes hold | What is missing or undecided |
|---|---|---|---|---|
| Prototype | Set up the bank's own accounts and its opening money | Drafted | **Opening the bank** in [[Bank-Installation]] asks for the bank's internal accounts, and **First money** there fills them. Opening balances stand in [[Book-Controls]]. [[Bank-Own-Accounts]] lists the accounts with OWN-01 to OWN-05 | Who bears a difference between exchange rates at MA is open under G004 |
| Prototype | Join a payment service and open an account at FR | Drafted | SYS-09 in [[Bank-Installation]], KEY-07 in [[Bank-Keys]], CFG-02 in [[Bank-Configuration]] | KEY-07 asks for a rehearsal and a link check before a customer uses the link. Who plays the people of a service is undecided |
| Prototype | Get a first login and link a first device | Drafted | FLG-01 to FLG-07 in [[First-Logins]] cover handing over, activation, parts that go wrong, several roles and a stolen activation | Whether a letter with a telephone code is enough at BE and FR, a person at MA who cannot read, protected adults and children |
| Prototype | Decide to go live and open in steps | Drafted | **Opening the bank** and **While a bank is closed** in [[Bank-Installation]]. SYS-02 asks for two people to switch a product on, and SYS-09 for the confirmation of the other bank or the service. One product or the whole bank can be stopped at once | No gap was found in the steps themselves. No rule says whether a bank must watch one product for a time before it opens the next |
| Daily service | Keep a customer's data current | Drafted | [[Customer-Data]] for a private person, with an expired document, a new name, a move, the tax residence and silence. LGN-07 for contact data, BUS-09 for companies, TRD-10 for a person who trades | The tax residence of a company and of its owners has no rule yet, although the same laws ask for it. Task `company-tax-residence`. The yearly report to the tax authorities stays outside the simulation |
| Daily service | Give customers a copy of their data, correct it and erase it | Drafted | PDA-01 to PDA-09 in [[Personal-Data]], also for heirs, refused people and payers without an account. OPS-05 covers the evidence of a run | The Belgian law of 30 July 2018 was not read. Questions 67 to 69 in [[Owner-Choices]] |
| Daily service | Stop and report a leak of customer data | Drafted | DLK-01 to DLK-10 in [[Data-Leaks]], also for paper, employees, firms, payees without an account and incidents in systems | At FR it is open whether a customer may be told of a leak from the checks on crime money. Questions 100 to 102 in [[Owner-Choices]] |
| Daily service | Answer somebody who is not a customer | Drafted | ASK-01 to ASK-08 in [[Outside-Requests]] for a tip, another bank, a payee, an old statement, a confirmation and an auditor | No law was read that protects an outsider who gives a tip. Questions 114 and 115 in [[Owner-Choices]] |
| Daily service | Help a consumer who moves from BE to FR or back | Partly | END-01 in [[Ending-Accounts]] ends the account at BE or FR and pays out the balance | S521 Article 11 asks for help on request. It covers a free list of standing orders and debit mandates, what is known of recurring payments in the last 13 months, the transfer of the balance and the closing. The consumer names the day, at least six business days ahead unless both agree otherwise. Open obligations can prevent the closing, and the bank says so at once. The national laws have not been read for this. A move to or from MA is not covered by S521. Task `account-move` |
| Outside the simulation | Move an account to another bank in the same country | Missing | S521 Articles 9 and 10 make this a service between banks of one member state | The lab has one bank in each country, so nobody can take the account. Standing orders and direct debits are not in the lab either. Look again if a second bank joins. Moroccan law was not searched |
| Operations | Open and close the business day, the month and the year | Drafted | DAY-01, DAY-02 and DAY-04 to DAY-06 in [[Operating-Day]], with the cut of [[Book-Controls]], the comparisons in [[Bank-Own-Accounts]] and one list of dated steps | What a service and FR must hand over for a cut, and by when, is only a proposal. A list of all items waits as task `interval-list` |
| Operations | Hand over between shifts and work through open cases | Drafted | DAY-03 in [[Operating-Day]], OPS-03 in [[Operational-Evidence]], CFG-07 in [[Account-Lifecycle]], assignment in [[Bank-Configuration]] | Whether people are on duty at night and on closed days is question 78 in [[Owner-Choices]] |
| Operations | Create, renew and withdraw the keys of a bank and a service | Drafted | KEY-01 to KEY-08 in [[Bank-Keys]] | Question 83 in [[Owner-Choices]] asks who bears the loss after a stolen key. The approved clearing rules do not mention one. Real certificates stay outside |
| Operations | Change a product or withdraw it from customers who use it | Partly | INF-02 in [[Customer-Information]] for the notice, CFG-04 for an unsent order | What happens to an account whose only use was that product? Task `product-end`. Whether a bank can define a product of its own is question 76 in [[Owner-Choices]] |
| Operations | Report to authorities | Partly | For example SUS-03 for a suspicion, OPN-10 for account registers and EXC-07 for a refund that is held back. [[Customer-Complaints]] leaves the reports of the complaints unit outside | Statistics, tax data and incidents of the whole bank have no rule. Question 77 in [[Owner-Choices]] |
| Extended | Answer a question or an order from a court, the tax office or the police | Drafted | AUQ-01 to AUQ-08 in [[Authority-Questions]] for data, [[Account-Lifecycle]] for attachments, [[Stopped-Payments]] for freezes and suspicions | Belgian customs, social security, tax collection and bailiffs without an attachment, Moroccan customs, social security and civil courts, and a direct request between BE and FR |
| Not decided | Close a bank by plan | Missing | [[Bank-Installation]] names the gap | Question 75 in [[Owner-Choices]] asks whether a bank can leave the lab |
| Not decided | Leave a payment service while the bank stays | Partly | When a service is switched off, CFG-04 in [[Bank-Configuration]] cancels an order that was not sent, and in [[Clearing-Settlement]] an item that the service has accepted goes on. **Accepting money going back** there covers returns while the link exists | These rules were written for switching off and not for leaving for good. What happens to the position at the service, and to a return once the link itself has ended, has no rule. Question 75 in [[Owner-Choices]] |
| Not decided | End the account of BE or MA at FR while the bank stays | Partly | MA ends its relationship with a correspondent that cannot comply, in [[Moroccan-Exchange-Controls]] | Nothing says what then happens to open payments, a later return and the balance, or what follows if FR ends the account. Because of that rule at MA the case can arise even if the owner leaves it out of the first version. Question 75 names it, and task `account-at-fr-ends` stays open whatever the answer is |
| Not decided | A bank stops for good without notice | Missing | **While a bank is closed** in [[Bank-Installation]] is about a bank that comes back | What do the other banks and the services do with open payments, returns and the money of that bank at FR? The same is open when a service or an authority stops one bank for a time, for another reason than a stolen key, and it comes back. Task `sudden-stop`. Protected deposits belong to question 2 |

**Found by the walk from outside.** [[Outside-Events-Walk]] followed what others start or change on 30 December 2026. Evals had not listed these two journeys.

| Proposed milestone | Journey | State | What the notes hold | What is missing or undecided |
|---|---|---|---|---|
| Operations | Take over a change that somebody outside dates, such as a new version of the scheme rules, new hours of a service, new terms of FR or a new law | Partly | **Across releases** in [[Message-Contracts]] covers formats and their overlap, SYS-06 a new release, INF-02 the notice to customers, KEY-07 in [[Bank-Keys]] a rehearsal and a new check of the link for a new message version, and [[Operating-Day]] the calendars and a yearly look at limits | Nobody has to receive the announcement, judge it and act before its day. Which version counts for an order or a recall that is open on that day? Task `outside-changes` |
| Operations | React to a fault or a security hole in the running release | Partly | SYS-02 can stop a product and SYS-06 covers a new release, both in [[Bank-Installation]]. INF-10 corrects wrong texts | Who receives the notice of the vendor or of a stranger, how soon is it judged, and how are the bookings since then checked? Task `fault-notice` |

**Excluded in a rule note.** Found by a search for exclusions on 30 December 2026. Other notes may hold more.

- Payment initiation services in [[Payment-Exception-Basics]] and [[Payment-Rules]].
- Cards in [[Payment-Exception-Basics]] and [[Lost-Logins]], cash in [[Branch-Orders]]. Question 2 in [[Owner-Choices]] asks about both, and about overdrafts, direct debits and the deposit guarantee.
- Crimes against the bank's own systems in [[Lost-Logins]].
- Orders by post, telephone, fax or e-mail in [[Branch-Orders]].
- Advertising, credit and insurance, and the meetings and reports of the complaints unit, in [[Customer-Complaints]].
- The account on which founders pay in the capital of a new company, a foundation, a trust, a listed company, a company with a foreign seat or in a Moroccan offshore zone, and one whose own business falls under the law against money laundering, all in [[Business-Account-Opening]]. It leaves out associations too, but task `other-businesses` drafts rules for them.
- A business that several people run together without a company, a person under a protection measure who trades, and a trade under the law against money laundering or in a special Moroccan zone, in [[Sole-Trader-Accounts]].
- Accounts in EUR and convertible accounts for customers of MA in [[Payment-Mesh]].
- A company that merges, splits or moves its seat to another country, in [[Business-Account-Opening]]. REVIEW decides who the holder is.
- Pledges, guarantees, securities, business current accounts and property between spouses, in [[Joint-Account-Claims]]. For a joint account they go to REVIEW. For another account nothing is said.
- Interest. [[Bank-Own-Accounts]] has no account for it, and [[Payment-Exceptions]] and [[Customer-Information]] say that the lab has none.
- Unused savings and securities accounts and safes in [[Dormant-Accounts]].
- Yearly tax documents for a customer in [[Customer-Information]]. Question 77 in [[Owner-Choices]] asks about tax data for authorities, not about these.

The walk from outside also met events that are proposed as too remote for this lab: a lawsuit against the bank, the end of the vendor, the theft of all records at the identity provider, the press, a merger of two banks, a change of currency and claims for interest between banks.

Most of these exclusions are choices of a draft. The words of EXC-07 on cards and payment initiation were approved with that rule. The owner has not answered question 2.

**Named only in part.** The same comparison named nine more topics. On 30 December 2026 each was compared with the rule notes by a search for its words and by reading the nearest sections. Case notes were not searched.

| Proposed milestone | Journey | State | What the notes hold | What is missing or undecided |
|---|---|---|---|---|
| Prototype | Name the people of a bank and keep their roles apart | Partly | Administrators, reserve approvers and the rights of operators in [[Bank-Installation]] and [[Bank-Configuration]]. The close operator and the reviewer in [[Operating-Day]], the desk in [[Authority-Questions]], the clerk in [[Branch-Orders]], the privacy officer in [[Personal-Data]], the last decision maker in [[Account-Lifecycle]] | No list says which roles a bank needs, which of them one person may hold and how few people are enough. What an employee may do with an own account, and what ends when an employee leaves, has no rule. Task `bank-people` |
| Operations | Give an auditor or an inspector access | Partly | An auditor gets alerts and no other right under **Opening the bank** in [[Bank-Installation]]. OPS-04 and OPS-05 govern evidence and its readers. [[Authority-Questions]] says who answers the supervisor | How an auditor or inspector gets to see records, for how long, what stays closed and what is recorded about it. Task `bank-people` |
| Operations | Change one setting for the whole bank | Drafted | SYS-02 in [[Bank-Installation]] for the proposal and the approval, CFG-01 to CFG-04 for the orders that are already given, the start of the day in [[Operating-Day]] | A limit that must fall sooner than the two months of INF-02 is part of task `product-end` |
| Operations | Check all customers against a new list of frozen names | Drafted | LST-01 to LST-08 in [[Freeze-Lists]], with SUS-01, SUS-02 and SUS-12 in [[Stopped-Payments]] | What follows at FR if a name of the Security Council has no new act after ten open days is open. Questions 116 and 117 in [[Owner-Choices]] |
| Operations | Have enough money at the services and at FR | Partly | Opening money and funding events in [[Clearing-Settlement]] and [[Bank-Own-Accounts]]. COR-02 and the services refuse what is not covered | Who watches the position, when an alert comes before it is empty, who asks for more and what customers hear when a payment waits for it. Task `settlement-money` |
| Operations | Go on after the loss of a site | Partly | **Restored copy** and the outside record in [[Bank-Installation]] | No rule says that the store, its backup and the outside record stand in different places, how long a bank may be out, or who works from where. Task `site-loss` |
| Daily service | Serve a customer who cannot use the usual channel or language | Partly | **Who is at the counter** and **A person who cannot come** in [[Branch-Orders]], points 4 and 9 of **How it reaches the customer** in [[Customer-Information]] for language and form, [[First-Logins]] for a person without a telephone | Who may interpret at the counter, so that nobody who gains from the order does. Task `bank-people` |
| Outside the simulation | Move customers from an older system into a new bank | Missing | A bank starts from an empty copy, see [[Bank-Installation]]. SYS-06 covers the move of its own store to a new release | The lab has no older system, so nothing can be moved. Look again if a bank is to take over accounts |
| Not decided | View an account through another provider | Missing | Nothing. [[Payment-Exception-Basics]] and [[Payment-Rules]] leave out only the start of a payment by another provider | At BE and FR the EU law on payment services gives this right to a user with an online account. Question 113 in [[Owner-Choices]] asks whether it stays outside |

## Installations to compare

Use [[Bank-Configuration]] for the proposed products, currencies, limits and service settings. Vary one fact at a time. The provider documents allowed combinations, the bank selects its values and the network supplies independent delivery and settlement observations.

| Installation | Distinguishing test | Forbidden result |
|---|---|---|
| BE | Change its branding, locale and authentication binding. Keep FR and MA running. | A BE session opens a foreign account or a foreign screen inherits BE settings. |
| FR | Observe its retail customer and the two correspondent accounts separately. | BE or MA sees the other's correspondent statement. FR's correspondent role gives access to its retail customers' data, or its retail role to the correspondent accounts. |
| MA | Disable a service locally and request it through every offered channel. | A different channel silently enables the service or routes around a restriction. |

## Actors and proposed channels

| Actor | Task and interface to specify | Boundary to test |
|---|---|---|
| Customer or delegate | Identify the bank, inspect history and authorize in the customer UI | A delegate loses authority mid-task |
| Bank administrator | Configure roles, local terms and branding through the administration UI or CLI | A setting intended for one installation reaches another |
| Operator and support staff | Search by reference and explain the outcome through the operations UI or CLI | Inquiry initiates a second payment |
| Compliance officer and auditor | Inspect restrictions, postings and traces through scoped evidence views | Missing evidence appears as a successful check |
| Integrator and AI operator | Use the SDK, API or CLI under an assigned role | A retry or channel change grants extra rights |
| Vendor release team and bank operations | Deliver a version, install it, monitor it and recover through deployment tools | Routine support needs direct access to customer records |
| First installer and second approver | Start an empty bank and confirm its opening | One person counts as two |
| Operators of the simulated services and keeper of the participant list | Admit a bank, decide on isolated items and list what settled | One bank's own list makes another bank reachable |
| FR correspondent desk | Open and reconcile the accounts of BE and MA | It acts for retail customers of FR |
| External bank or network | Exchange simulated messages and status inquiries | A delivery receipt alone proves settlement |

## Journeys to challenge

- **Install and upgrade.** Start two banks from the same release with separate stores and identities. Compare artifact identifiers and installation records. Stop one backend. The other's local inquiries should work while interbank delivery may wait. Upgrade only one bank with a transfer pending. Verify that configuration, balances and reference history survive recovery. If versions are incompatible, investigate the expected rejection before accepting a new posting. Without version evidence leave compatibility unresolved.
- **Restore an older copy.** Settle a payment, then restore a copy from before it, once at the payer's bank, once at the payee's and once at FR. The bank must know that it is behind, stay closed and enter the payment once. A second debit, a lost credit or a revived right fails the test. Without records from outside the result is inconclusive. See [[Installation-Cases]].
- **Pay and recover.** Use the BE to FR €50 example in [[Business-Specifications]]. Drop the confirmation after settlement. The operator searches using the original reference. Compare the payer history, receiver history and settlement record with the uninterrupted case. A second debit fails the test. Missing settlement proof leaves the outcome inconclusive. Repeat with changed permissions and a foreign session.
- **Pay again.** Start with no saved payees. Compare manual entry with selecting a saved payee as mentioned in [[Payment-Exception-Basics]]. If supported, change or remove the payee after authorization. Check the authorized destination, later lookup and notification. A silent substitution fails. Missing history prevents a conclusion. If excluded, remove assumptions that the feature exists. [[First-Payment]] proposes no list for the first version.
- **First customer of an empty bank.** Open the bank with its own accounts, then open two accounts and give both holders a first login. The first account gets its one amount under **First money** in [[Bank-Installation]], and its holder then pays the second. Every posting names an account on the bank's own list, and the books balance. A posting to an account that nobody declared, or a login that works before its owner activated it, fails the test. Without the record of the opening the result is inconclusive.
- **An operator's day.** The day starts with an unsettled payment, a case near its last day and an alert from the evening before. Follow one operator to the close and the handover to the next. Each open item has an owner or a running escalation at every moment and keeps its original clock. An item with neither after the handover, or a close that hides one, fails the test. Missing assignment records leave the result inconclusive.
- **A service or a bank ends.** Announce that an account at FR or a service ends while one payment is on its way and a return is still possible. Each item still reaches a proven end, and the customers' money can be named. A lost claim or a new payment over the ended link fails the test. As long as no rule covers this, the journey only finds what is missing.
- **A bank stops without notice.** BE stops for good after FR has accepted a payment from it and while a return to it is waiting. FR and MA still know what settled, what they owe BE and which of their own customers are affected. A new payment to BE that is accepted, or money of BE that nobody can name, fails the test. No rule covers this yet, so the journey only finds what is missing.

## Walks made

Step 1 of [[Product-Coverage-Review]] says what a line needs. A walk without a line counts as not made. Most earlier walks left out some of it, and the line says what is missing. The checks of G015 in [[Lifecycle-Audit]] followed single points and are not listed.

| Walk | Date, who and commit | Starting facts and steps | Where it stopped and what it found |
|---|---|---|---|
| An ordinary customer day, an operator's shift, a new installation | Before 30 December 2026 | No record of the steps | Not known, so it cannot be repeated |
| One account from opening to closing and one payment to its refund, at each bank | 30 December 2026, one reader, commit `3ff0c45` and three drafts named there | The second audit in [[Lifecycle-Audit]] lists the steps | The findings and limits stand there |
| Ten made-up lives of accounts, companies and payments | 30 December 2026, three readers who had not written the rules, commit `66c4667` | No record of the lives or steps | 39 points in the third audit of [[Lifecycle-Audit]] |
| The same rules after their correction, with 42 made-up lives | 30 December 2026, two readers who had seen none of the changes, no commit named | No record of the lives or steps | 27 points, in the recheck there |
| Daily service, with 24 made-up lives | 30 December 2026, a reader who had written none of the rules, no commit named | No record of the lives or steps | 16 findings, in the fourth audit there |
| Customers without a login, 18 of them | 30 December 2026, one reader, no commit named | No record of the lives or steps | 15 findings, in **Customers without a login** there |
| Accounts, companies and sole traders, 47 lives | 30 December 2026, two fresh readers, no commit named | No record of the lives or steps | 25 places, in the fifth audit there |
| Seven dated lives in a new installation | 30 December 2026, a reader who had seen none of the earlier work, commit `0291994` | No record of the steps | 17 points, all corrected, see [[Installation-Evidence]] |
| The first payment from BE to FR | 30 December 2026, the writer of the note, commit `66a332a` | Its facts and ten steps stand in [[First-Payment]], then a second payment and a lost confirmation. The note has changed since, so compare that commit first | The payer's bank knows the result. A restricted account and an order after 16:00 were not followed step by step |
| Three operators at BE from a Friday to a Tuesday, and the same Monday at FR and MA | 30 December 2026, a reader who had not written the rules, on the drafts of [[Operating-Day]] before `01509e1` | Start on Friday, a finding, one operator leaves early, a payment for the last window on Monday, a listed name on Saturday, a stolen login on Sunday, three cuts on Monday, the cut of Monday on Tuesday. Then the statement of FR and other holidays at MA | Tuesday evening. The drafts were corrected after each round |
| What is due once a month or a year | 30 December 2026, the same reader as for the three operators, on the drafts of [[Operating-Day]] before `01509e1` | The last cut of October 2027 on a Sunday, its check after a closed Monday, statements, a closed account, a copy restored on 3 November. Then the cut of 31 December 2026, the overviews, open items older than a year and the calendars of the next year | The end of January. The drafts were corrected |
| What others start or change, with or without notice | 30 December 2026, a reader who had not written the rules, commit `01509e1` | The facts, the parties and the events stand in [[Outside-Events-Walk]]. The list that the reader made before opening the rules was not kept | The first arrival of each event and its nearest rule. Two journeys were not on this map, and smaller points went to tasks |
| A bank that leaves a service, closes or fails | Not made | Tasks `sudden-stop` and `account-at-fr-ends` cover parts | |

Expand and challenge this inventory using [[Product-Coverage-Review]] before reporting completeness.
