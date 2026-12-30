# Product coverage

Read the vendor decision in [[Decision-Log]] first. This is an initial review map for the three installations. Milestones and tests are proposals. The inventory remains open to challenge.

## Current assessment · 2026-12-30

| Question | Finding and next check |
|---|---|
| What changed? | The deployment decision now has checks for a clean install, independent operation and an upgrade at one bank. None has been executed. |
| What is documented? | [[Business-Specifications]] has a public scenario for each of the six directed bank pairs. The denominator is three senders times two other banks. This measures route examples only. |
| What blocks the first transfer? | For the ordinary BE to FR example, the combined dependencies of R1, SCT-01, CLR-04 and SCT-05 reached G014 and G015 at revision eca9ab7. Since the settled part of ACC-10, ACC-11, ACC-12 and ACC-14 stands in [[Account-Change-Basics]], R1, SCT-01 and CLR-04 reach no open gap, and SCT-05 reaches only G014. [[First-Payment]] tests every blocked rule that the steps reach. With active, unrestricted accounts, no alert and a result known before the end of the next business day, no open answer changes a step. The dependencies stay, because they matter as soon as one of these facts changes. Readiness still blocks the rules as a whole. |
| What can proceed? | [[Bank-Installation]] is drafted and needs a fresh reading. [[Account-View]] drafts what a customer sees between two statements. [[First-Payment]] names what is still missing. Follow the [queue](../09-Research-Governance/Work-Queue.json) for current work. |
| What needs a decision? | Which interfaces ship first, which release combinations must interoperate and whether saved payees are in scope. **What exists in the lab** in [[Owner-Choices]] lists more scope questions that are open, such as children's accounts, overdrafts, direct debits, cards, cash and the deposit guarantee. The same note holds the bank policy questions. |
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

Expand and challenge this inventory using [[Product-Coverage-Review]] before reporting completeness.
