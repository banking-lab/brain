# Payment rules

Readiness review and proposed business rules • 2026-12-28

[[Decision-Log]] approves the topology. The cited external constraints are research findings. The evaluation order, local outcomes, calendars, amounts in examples and operating policies are drafts for owner review. These examples are public. No software has executed them.

See [[Business-Specifications]] for the eleven-domain review, common evidence requirements and open choices. Use [[Bank-Configuration]] for current service permissions, [[Customer-Accounts]] for holds and [[Moroccan-Exchange-Controls]] for R3 and R4.

## Which route is eligible?

First proposed slice covers immediate, single, fee-free customer orders. BE and FR accounts are in EUR. MA accounts are in MAD. All interbank instructions use EUR. For interbank orders the customer specifies the EUR principal. MA quotes the MAD equivalent on R3 and R4. Local orders use the account currency without conversion. Other currencies, MA foreign-currency accounts, bulk files and scheduled orders are outside this slice. Country means the account-serving bank's location.

| ID | Source and destination | Requested service | Required condition | Candidate result |
|---|---|---|---|---|
| R1 | BE ↔ FR | Ordinary | Both participate in SCT and have an active clearing route | SCT |
| R2 | BE ↔ FR | Instant | Both participate in SCT Inst and have an active instant route | SCT Inst, including weekends |
| R3 | FR ↔ MA | International | FR services MA's EUR account and the direction is authorized | Direct correspondent payment |
| R4 | BE ↔ MA | International | Both EUR accounts at FR are active and FR is authorized for both legs | Serial via FR in either direction |
| R5 | Same institution | Local | Both accounts use the same currency and any MA exchange review is clear | Internal transfer with no network dispatch |
| R6 | All other combinations | Any | No supported combination | Refuse as unsupported |

A supported combination with a known unavailable route yields ROUTE_UNAVAILABLE. Missing directory or mandate data yields REVIEW before dispatch. Never infer that SCT participation implies instant reachability. No fallback without a new customer choice. ISO 20022 defines message data. Swift carries the international messages. Neither selects the product.

## Which amount rules apply?

Verified 2026-12-28 against the original pacs.008 interbank settlement amount, AT-T002, in [EPC115-06 SCT 2025 v1.0 p. 22](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2025-10/EPC115-06%20SCT%20Inter-PSP%20IG%202025%20V1.0.pdf) and [EPC122-16 SCT Inst 2025 v1.0 p. 18](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2025-10/EPC122-16%20SCT%20Inst%20Inter-PSP%20IG%202025%20V1.0.pdf). Both require EUR, at most two fractional digits and **€0.01 through €999,999,999.99 inclusive**. The [EPC instant overview](https://www.europeanpaymentscouncil.eu/what-we-do/sepa-instant-credit-transfer) removes the old scheme-wide commercial ceiling. The field range still applies to these versions. [Regulation 2024/886, Article 1 inserting Article 5a(6)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32024R0886) gives the user a choice of daily or per-transaction instant limit. These sources establish no universal Moroccan transfer allowance.

Proposed checks use exact minor units. Never round excess input precision or split an order to pass a limit. Apply these checks in sequence and report the first blocking reason. All codes below are internal.

1. Authenticate and check authority over the source account. Deny an unauthorized request without exposing account or order details. For an authorized retry follow [[Payment-Messages]] before recalculating balances or limits. Same key with changed terms yields CONFLICT.
2. Validate the product and currency pair against R1–R6. Reject zero, negative or more than two decimal places as INVALID_AMOUNT. Apply the EPC field ceiling only to R1 and R2. An excess yields FIELD_RANGE.
3. For MA local transfers first exclude restricted exchange activity under [[Moroccan-Exchange-Controls]]. For R3 and R4 require explicit simulated permission for direction, purpose, parties and accounts, plus required documents. Refuse prohibited cases. Hold incomplete or undecided cases for REVIEW without reserving money. No blanket threshold substitutes for purpose-specific evidence.
4. For R1 and R2 and local EUR orders complete the payee check in [[European-Credit-Transfers]] before authorization. Show warnings and record the decision. If the payer stops, cancel before reservation. For R3 and R4 show the quote and require authorization strictly before expiry. At expiry return REQUOTE. Lock an accepted quote. Changed terms require new authorization.
5. At authorization check the current policy version. For R2 bind the final version at bank receipt under ENT-05. For R2 with a transaction limit, allow amount ≤ limit. With a daily limit, allow counted usage + requested ≤ limit under the selected profile. If exceeded, decline with LIMIT_EXCEEDED and explain how to change the limit. An explicitly unset user limit skips this check. Missing policy data blocks dispatch. Any separate bank ceiling must have its own value, scope, effective date and refusal reason.
6. Check available customer funds after existing holds against the full debit in the source currency. Equality passes. Otherwise return INSUFFICIENT_FUNDS. Reserve funds and daily capacity together, once, before sending. Serialize competing reservations sharing an account or daily bucket, including orders on separate accounts of the same customer when pooled. A refusal consumes neither.
7. The settlement service or FR checks funding independently at booking. For R4 debit the sending bank's deposit at FR. For MA → FR debit MA's deposit. For FR → MA credit MA's deposit against the French customer's debit. Never test the recipient's deposit as a funding source. With no overdraft, insufficient EUR funding at FR produces a definitive rejection before booking. Release an outstanding hold on confirmed rejection. For an ordinary booked debit use [[Ordinary-Transfers]]. For SCT use the proposed queue and for instant reject immediately on insufficient settlement liquidity.

| Rule | Condition | Proposed counter effect |
|---|---|---|
| LIM-01 | R2 daily limit, still unresolved at restoration | In an isolated experiment use the frozen payer profile under CFG-01. RETAIN counts the original amount once as pending. RELEASE excludes it from counted usage. Both restore funds immediately under INS-07. Record the profile and both counter values. No continuing or renewed funds hold. |

The comparison in [[Bank-Configuration]] is experimental. G002 remains open. For either variant use exact cents and one bucket per run, payer bank, scope owner and original local receipt date. ACCOUNT uses the payer account. CUSTOMER pools the same verified customer's eligible accounts at that bank. Channels share capacity. Never pool across banks. Freeze the bank zone and use local midnight inclusive to next midnight exclusive, even on clock-change days. Changing the user maximum does not create a new bucket.

Count successful amounts, active reservations and any retained unresolved amounts once each. At restoration end the active reservation atomically with recording the pending disposition and the case. Preserve unresolved exposure in the case under both variants. On definitive rejection remove only the original pending contribution if counted. On late success replace it with a successful amount or add the released amount once to the original day. Replay has no further effect. Record any excess and flag it for review without undoing another payment, collecting from the restored account or charging a later day. Continued silence keeps the case open under [[Payment-Recovery]]. A user transaction limit or explicitly unset limit bypasses the daily comparison.

## Ordinary entry in both directions

Use [[Ordinary-Evidence]] and [[Ordinary-Cases]]. These proposed gates specialize the common sequence. The channel collects the amount first, then name and account together. Verification immediately follows that entry. An inquiry cannot authorize payment.

| Rule | Condition | Decision |
|---|---|---|
| ENT-08 | Original ordinary pacs.008 interbank amount | EUR only, €0.01 through €999,999,999.99 inclusive with at most two fractional digits. |
| ENT-09 | Direct ordinary entry, first blocking reason | Check local authority and retry identity before route and currency. Apply ENT-08. Missing or malformed amount, nonpositive or excess scale yields INVALID_AMOUNT before FIELD_RANGE for excess. Never round or split. Preserve invalid input scale for retry comparison. |
| ENT-10 | Valid amount and route | Reject implausible IBAN as INVALID_ACCOUNT before authorization. Apply ENT-07 and the four display outcomes. Record stop or explicit consent, reverify corrected details. Check current source and policy, then any agreed bank ceiling, then available funds. Reserve once. Recheck at dispatch. Definitive loss cancels unsent hold, changed terms need a separate new consent. |

For R1 the product ceiling is explicitly absent or a positive EUR per-order value with a bank, version and effective interval. Equality passes. Above it use BANK_LIMIT before INSUFFICIENT_FUNDS. Missing or ambiguous setting yields REVIEW. No instant daily counter. Use the policy at placement and verify continuing eligibility before send. A change cannot silently rewrite an accepted instruction. Route unresolved contractual effects to immediate review while retaining the deadline. For ordinary submissions equivalent valid cent values compare equal. A different invalid scale conflicts with a valid original. Apply the refusal notice duty in [[Ordinary-Transfers]] to actual PSP refusals, respecting confidentiality and agreed conditions.

## Direct instant entry

These rules apply to R2 in both directions. The sequence below specializes the common checks above. The service uses the same enabled payer channels as ordinary euro transfers. This slice excludes payment initiation providers, bundles, scheduling, foreign exchange and fees.

| Rule | Trigger | Decision |
|---|---|---|
| ENT-01 | R2 authorized account holder enters an amount | After identity, retry and route checks, apply ENT-02. Reject zero, negative or more than two decimal places as INVALID_AMOUNT. Above the field ceiling return FIELD_RANGE. Never round or split. |
| ENT-02 | Original instant pacs.008 interbank settlement amount | EUR only, €0.01 through €999,999,999.99 inclusive, at most two fractional digits. |
| ENT-03 | User requests an instant limit or change before placing an order | Offer daily or per-transaction at the user’s choice. A request exceeding the maximum must not execute. Inform the user and explain modification. |
| ENT-04 | Verification or terms change before dispatch | Record the shown result, warning and stop or continue choice. Recheck changed payee details and require fresh consent on changed payment terms. Lost route cancels unsent holds and capacity. After dispatch investigate the original only. |
| ENT-05 | Concurrent limit change or new order | Apply durable bank sequence across channels. Use the version effective at bank receipt T, then reserve against the same version atomically with funds. Reject excess before insufficient funds. |
| ENT-06 | Direct customer retries in this simulation | Apply MSG-02 before rechecking limit usage. A retry never consumes new capacity or resets the original receipt clock. |
| ENT-07 | Individual electronic EUR order with name and account | Offer instant on ordinary euro initiation channels. Verify payee free of charge before authorization. For discrepancies warn of misdirection and explain liability and refund implications. Show the returned name on close match. Leave authorization to the payer. |

Apply the shared [[Bank-Configuration]] authority matrix and [[Message-Contracts]] identity checks. For direct instant orders the payer can stop before bank receipt. At or after receipt, refuse unilateral withdrawal even if the instruction has not left the bank. No agreed revocation exception is simulated. A failed final route check can still cause a bank refusal. A change after receipt cannot amend the order. A separate instruction needs fresh consent and a new identity without automatically cancelling the original.

Evaluate entitlement and retry first, then route and field, payee verification, explicit consent, current policy, funds and final route recheck. In this direct model placement is bank receipt. Apply a limit edit ordered before placement even at the same millisecond. Later edits affect future orders only. A new lower limit leaves existing usage intact. Missing limit configuration yields REVIEW. A user explicitly opting out of a limit bypasses only that test. Changed terms invalidate earlier consent even if the amount decreases.

## Payee verification decisions

The simulated responding bank supplies a test result for the entered name and account. The four rows below describe the local display and decision record. The shared external obligations are in ENT-07 and the applicable message evidence is in [[European-Credit-Transfers]]. No production name-matching algorithm is assumed. Local EUR checks use the same outcomes without a network call.

| Rule | Response | Before authorization |
|---|---|---|
| VOP-01 | Match | Record a match display and the payer’s separate continue or stop choice. |
| VOP-02 | Close match | Show the returned name with a correction option. Record correction, stop or continue separately. |
| VOP-03 | No match | Show a misdirection warning without an unrelated name. Record stop or continue. |
| VOP-04 | Check unavailable | Show an unverified state distinct from mismatch. Record stop or continue. Never display a match. |

Apply ENT-07 to both ordinary and instant direct orders. Trigger verification immediately after entering the name and account. Never promise a refund. For a warning, record whether the payer continues or stops. A changed beneficiary requires a new check. For example, correcting a name after a close match invalidates the earlier response. No result alone authorizes or books a payment.

## Public boundary examples

Assume all unmentioned checks pass. Each row starts independently. Passing a single check never establishes completed payment.

| Example | Expected result | Forbidden effect |
|---|---|---|
| BE → FR ordinary, €0.00 / €0.01 / €0.011 | INVALID_AMOUNT / pass amount check / INVALID_AMOUNT | No rounding or zero-value dispatch |
| FR → BE instant, €999,999,999.99 / €1,000,000,000.00 | Pass field check / FIELD_RANGE | No split into smaller messages |
| BE → FR instant, payer limit €500 per order, €500 / €500.01 | Pass limit / LIMIT_EXCEEDED | No automatic SCT fallback |
| FR → BE instant, daily limit €1,000, €950 consumed, two simultaneous €50 orders | One reservation wins, the other exceeds the limit | Never reserve €100 |
| BE → FR ordinary, illustrative 16:00 Brussels cut-off on Friday, no holidays | 15:59:59 receipt Friday, due Monday. Exactly 16:00 receipt Monday, due Tuesday | No calendar-day deadline |
| BE → MA instant, €50 | R6, unsupported even if MA provides a EUR quote | No SEPA or automatic Swift dispatch |
| MA → BE international, €100, required invoice missing | REVIEW regardless of funds | No debit or outgoing instruction |
| MA → BE international, €100 at 10.80, customer has MAD 1,080 and MA holds €99.99 at FR | Customer check passes, FR rejects funding, release MAD hold on confirmed rejection | No FR overdraft or BE credit |
| BE → MA international, €100, BE has €100 at FR | Funding check passes, BE deposit reaches zero if booked | No second booking on redelivery |
| FR → MA international, quote expires 12:00:00 UTC, authorization exactly then | REQUOTE | No execution at stale rate |

## Evidence and completion

For each rule capture the order identity, rule and policy versions, inputs needed to explain the decision, timestamp, result and any affected reservation or journal references. For rejected orders verify absence of prohibited effects through independent histories. For accepted orders follow the settlement and availability checks in [[Payment-Mesh]]. After an uncertain dispatch investigate the existing order. Never treat missing evidence as a rejection or permission to send again.

A demonstrated violation fails. If a required observation is missing, the affected evaluation is inconclusive. This verdict is separate from a bank's operational REVIEW state.

Before approving any slice for builders, resolve the open items for that slice, assign each transition an actor and authoritative clock, and provide examples for equality, one unit either side, missing input, retries and conflicting events. Record approvals in [[Decision-Log]].
