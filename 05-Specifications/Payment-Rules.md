# Payment rules

Readiness review and proposed business rules • 2026-12-28

[[Decision-Log]] approves the topology. The cited external constraints are research findings. The evaluation order, local outcomes, calendars, amounts in examples and operating policies are drafts for owner review. These examples are public. No software has executed them.

[[Payment-Entry]] holds the rules for the first part of a euro payment between BE and FR. They are its routes R1 and R2, the refusal R6, the gates ENT-01, ENT-02 and ENT-06 to ENT-09, and the payee check VOP-01 to VOP-04. This note keeps the other routes, the limits and what follows the gates.

See [[Business-Specifications]] for the eleven-domain review, common evidence requirements and open choices. Use [[Bank-Configuration]] for current service permissions, [[Customer-Accounts]] for holds and [[Moroccan-Exchange-Controls]] for R3 and R4.

## Which route is eligible?

First proposed slice covers immediate, single, fee-free customer orders. BE and FR accounts are in EUR. MA accounts are in MAD. All interbank instructions use EUR. For interbank orders the customer specifies the EUR principal. MA quotes the MAD equivalent on R3 and R4. Local orders use the account currency without conversion. Other currencies, MA foreign-currency accounts, bulk files and scheduled orders are outside this slice. [[Moving-Abroad]] drafts one transfer of the whole free balance on a named day. It has its own conditions there for the amount, the payee check and the authorisation. The routes and limits of this note apply to it. Country means the account-serving bank's location.

| ID | Source and destination | Requested service | Required condition | Candidate result |
|---|---|---|---|---|
| R3 | FR ↔ MA | International | FR services MA's EUR account and the direction is authorized | Direct correspondent payment |
| R4 | BE ↔ MA | International | Both EUR accounts at FR are active and FR is authorized for both legs | Serial via FR in either direction |
| R5 | Same institution | Local | Both accounts use the same currency and any MA exchange review is clear | Internal transfer with no network dispatch |

The part **What closes a route** in [[Payment-Entry]] gives the results for a route that is not offered, not open or not known. For R3 and R4 missing mandate data also yields REVIEW before dispatch. No fallback without a new customer choice. ISO 20022 defines message data. Swift carries the international messages. Neither selects the product.

## Which amount rules apply?

ENT-02 and ENT-08 in [[Payment-Entry]] set the range of the amounts for euro payments between BE and FR, and [[Payment-Amount-Evidence]] has the sources. S051, Article 5a(6), gives the user a choice of daily or per-transaction instant limit. No source read here sets a universal Moroccan transfer allowance.

Proposed checks use exact minor units. Never round excess input precision or split an order to pass a limit. Apply these checks in sequence and report the first blocking reason. All codes below are internal. For R1 and R2 the eight gates of [[Payment-Entry]] take the place of steps 1, 2 and 4, and steps 5 to 7 follow them.

1. Authenticate and check authority over the source account. Deny an unauthorized request without exposing account or order details. For an authorized retry follow [[Payment-Messages]] before recalculating balances or limits. Same key with changed terms yields CONFLICT.
2. Validate the product and currency pair against the table of routes. Reject zero, negative or more than two decimal places as INVALID_AMOUNT. The field ceiling of the euro services does not apply to R3 to R5.
3. For MA local transfers first exclude restricted exchange activity under [[Moroccan-Exchange-Controls]]. For R3 and R4 require explicit simulated permission for direction, purpose, parties and accounts, plus required documents. Refuse prohibited cases. Hold incomplete or undecided cases for REVIEW without reserving money. No blanket threshold substitutes for purpose-specific evidence.
4. For local EUR orders complete the payee check of [[Payment-Entry]] before authorization. For R3 and R4 show the quote and require authorization strictly before expiry. At expiry return REQUOTE. Lock an accepted quote. Changed terms require new authorization.
5. At authorization check the current policy version. For R2 bind the final version at bank receipt under ENT-05. For R2 with a transaction limit, allow amount ≤ limit. With a daily limit, allow counted usage + requested ≤ limit under the selected profile. If exceeded, decline with LIMIT_EXCEEDED and explain how to change the limit. An explicitly unset user limit skips this check. Missing policy data blocks dispatch. Any separate bank ceiling must have its own value, scope, effective date and refusal reason.
6. Check available customer funds after existing holds against the full debit in the source currency. Equality passes. Otherwise return INSUFFICIENT_FUNDS. Reserve funds and daily capacity together, once, before sending. Serialize competing reservations sharing an account or daily bucket, including orders on separate accounts of the same customer when pooled. A refusal consumes neither.
7. The settlement service or FR checks funding independently at booking. For R4 debit the sending bank's deposit at FR. For MA → FR debit MA's deposit. For FR → MA credit MA's deposit against the French customer's debit. Never test the recipient's deposit as a funding source. With no overdraft, insufficient EUR funding at FR produces a definitive rejection before booking. Release an outstanding hold on confirmed rejection. For an ordinary booked debit use [[Ordinary-Transfers]]. For SCT use the proposed queue and for instant reject immediately on insufficient settlement liquidity.

| Rule | Condition | Proposed counter effect |
|---|---|---|
| LIM-01 | R2 daily limit, still unresolved at restoration | In an isolated experiment use the frozen payer profile under CFG-01. RETAIN counts the original amount once as pending. RELEASE excludes it from counted usage. Both restore funds immediately under INS-07. Record the profile and both counter values. No continuing or renewed funds hold. |

The comparison in [[Bank-Configuration]] is experimental. G002 remains open. For either variant use exact cents and one bucket per run, payer bank, scope owner and original local receipt date. ACCOUNT uses the payer account. CUSTOMER pools the same verified customer's eligible accounts at that bank. Channels share capacity. Never pool across banks. Freeze the bank zone and use local midnight inclusive to next midnight exclusive, even on clock-change days. Changing the user maximum does not create a new bucket.

Count successful amounts, active reservations and any retained unresolved amounts once each. At restoration end the active reservation atomically with recording the pending disposition and the case. Preserve unresolved exposure in the case under both variants. On definitive rejection remove only the original pending contribution if counted. On late success replace it with a successful amount or add the released amount once to the original day. Replay has no further effect. Record any excess and flag it for review without undoing another payment, collecting from the restored account or charging a later day. Continued silence keeps the case open under [[Payment-Recovery]]. A user transaction limit or explicitly unset limit bypasses the daily comparison.

## Ordinary entry in both directions

Use [[Ordinary-Evidence]] and [[Ordinary-Cases]]. This rule follows the eight gates of [[Payment-Entry]]. An inquiry cannot authorize payment.

| Rule | Condition | Decision |
|---|---|---|
| ENT-10 | An ordinary order has passed the eight gates | Check the policy in force, then any agreed bank ceiling, then available funds. Reserve once. Recheck at dispatch. Definitive loss cancels unsent hold, changed terms need a separate new consent. |

For R1 the product ceiling is explicitly absent or a positive EUR per-order value with a bank, version and effective interval. Equality passes. Above it use BANK_LIMIT before INSUFFICIENT_FUNDS. Missing or ambiguous setting yields REVIEW. No instant daily counter. Use the policy at placement and verify continuing eligibility before send. A change cannot silently rewrite an accepted instruction. Route unresolved contractual effects to immediate review while retaining the deadline. Apply the refusal notice duty in [[Ordinary-Transfers]] to actual PSP refusals, respecting confidentiality and agreed conditions.

## Direct instant entry

These rules apply to R2 in both directions, after the eight gates of [[Payment-Entry]]. The service uses the same enabled payer channels as ordinary euro transfers. This slice excludes payment initiation providers, bundles, scheduling, foreign exchange and fees.

| Rule | Trigger | Decision |
|---|---|---|
| ENT-03 | User requests an instant limit or change before placing an order | Offer daily or per-transaction at the user’s choice. A request exceeding the maximum must not execute. Inform the user and explain modification. |
| ENT-04 | Verification or terms change before dispatch | Record the shown result, warning and stop or continue choice. Recheck changed payee details and require fresh consent on changed payment terms. Lost route cancels unsent holds and capacity. After dispatch investigate the original only. |
| ENT-05 | Concurrent limit change or new order | Apply durable bank sequence across channels. Use the version effective at bank receipt T, then reserve against the same version atomically with funds. Reject excess before insufficient funds. |

Apply the shared [[Bank-Configuration]] authority matrix and [[Message-Contracts]] identity checks. For direct instant orders the payer can stop before bank receipt. At or after receipt, refuse unilateral withdrawal even if the instruction has not left the bank. No agreed revocation exception is simulated. A failed final route check can still cause a bank refusal. A change after receipt cannot amend the order. A separate instruction needs fresh consent and a new identity without automatically cancelling the original.

After the gates evaluate explicit consent, current policy, funds and final route recheck. In this direct model placement is bank receipt. Apply a limit edit ordered before placement even at the same millisecond. Later edits affect future orders only. A new lower limit leaves existing usage intact. Missing limit configuration yields REVIEW. A user explicitly opting out of a limit bypasses only that test. Changed terms invalidate earlier consent even if the amount decreases.

## Public boundary examples

Assume all unmentioned checks pass. Each row starts independently. Passing a single check never establishes completed payment.

| Example | Expected result | Forbidden effect |
|---|---|---|
| BE → FR instant, payer limit €500 per order, €500 / €500.01 | Pass limit / LIMIT_EXCEEDED | No automatic SCT fallback |
| FR → BE instant, daily limit €1,000, €950 consumed, two simultaneous €50 orders | One reservation wins, the other exceeds the limit | Never reserve €100 |
| BE → FR ordinary, illustrative 16:00 Brussels cut-off on Friday, no holidays | 15:59:59 receipt Friday, due Monday. Exactly 16:00 receipt Monday, due Tuesday | No calendar-day deadline |
| MA → BE international, €100, required invoice missing | REVIEW regardless of funds | No debit or outgoing instruction |
| MA → BE international, €100 at 10.80, customer has MAD 1,080 and MA holds €99.99 at FR | Customer check passes, FR rejects funding, release MAD hold on confirmed rejection | No FR overdraft or BE credit |
| BE → MA international, €100, BE has €100 at FR | Funding check passes, BE deposit reaches zero if booked | No second booking on redelivery |
| FR → MA international, quote expires 12:00:00 UTC, authorization exactly then | REQUOTE | No execution at stale rate |

## Evidence and completion

For each rule capture the order identity, rule and policy versions, inputs needed to explain the decision, timestamp, result and any affected reservation or journal references. For rejected orders verify absence of prohibited effects through independent histories. For accepted orders follow the settlement and availability checks in [[Payment-Mesh]]. After an uncertain dispatch investigate the existing order. Never treat missing evidence as a rejection or permission to send again.

A demonstrated violation fails. If a required observation is missing, the affected evaluation is inconclusive. This verdict is separate from a bank's operational REVIEW state.

Before approving any slice for builders, resolve the open items for that slice, assign each transition an actor and authoritative clock, and provide examples for equality, one unit either side, missing input, retries and conflicting events. Record approvals in [[Decision-Log]].
