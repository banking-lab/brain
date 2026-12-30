# Ledger coordination

Draft for owner review · 2026-12-28 · Research scope approved in [[Decision-Log]]. These local choices are unapproved. Apply [[Business-Specifications]], [[Payment-Rules]] and [[Bank-Adapter-Contract]]. See [[Bank-Infrastructure-Reuse]] for rationale and [[Ledger-Trials]] and [[Ledger-Cases]] for public checks.

## Select one mode before authorization

| Rule | Condition | Result |
|---|---|---|
| DLT-01 | Ordinary configuration, no experiment | Run the selected R1–R5 service with no blockchain dependency. R6 remains unsupported. |
| DLT-02 | Passive observation | Copy committed records locally. A stalled mirror flags a discrepancy but never delays, releases or initiates a payment. |
| DLT-03 | Shared coordination | R4 only in this comparison. One permissioned workflow records BE, FR and MA agreement. No local token balances are required. |
| DLT-04 | Independent coordination | R4 only. Each bank records its own preparation on its private network. Adapters submit evidence of finalized local decisions to a common coordinator. A node on the same network as another bank does not constitute an independent network. |
| DLT-05 | Ineligible product, absent membership, unsupported currency or multiple active modes | Refuse explicit incompatibility. Unknown configuration yields REVIEW. No substitution of another rail or weakening of instant deadlines. |

The comparison is limited to BE ↔ MA through FR in EUR, with the MA customer amount in MAD. Existing consent, authorized rate, account eligibility, purpose, document, sanctions and available-balance checks still apply. No fiat-to-token conversion in these four modes. [[Tokenised-Deposits]] is a separate experiment.

## Agreement and deadlines

Proposed run defaults are a 30,000 ms preparation period and no advance credit. The amount must be positive with at most two decimal places. Use the existing account, FX, purpose and funding limits. No SEPA field ceiling, blockchain-specific spending cap or public-network fee is implied for R4. Missing required limits or permissions block activation. The quote must be valid when authorized and remains locked under [[Foreign-Exchange]].

| Rule | Condition | Permitted transition |
|---|---|---|
| DLT-06 | Authorized order at T | Hold the full customer debit once. Record PREPARING, expiry T + 30,000 and a unique terms version. The authorization guard prevents the ordinary sender from dispatching early. |
| DLT-07 | Participant receives terms | Origin verifies hold, recipient checks credit eligibility, MA checks permission and quote, FR checks mandate and indicative liquidity. Each required bank approves its own roles once. FR readiness reserves no liquidity. |
| DLT-08 | All three banks approved the same live terms, valid authority and no unresolved stop | AGREED is preparation only. Origin serializes and revalidates at commit strictly before expiry. Atomically record a single dispatch decision, exact outgoing work and generation against the guarded order. Only the origin can move to DISPATCHED. |
| DLT-09 | Definitive refusal, effective cancellation or expiry wins before commitment | Origin records a terminal cancellation and suppresses all unsent work in the same decision. Record one release duty per eligible reservation. Preserve restrictions and reconcile remote release evidence before claiming release. Late approvals have no effect. |
| DLT-10 | Dispatch already committed or cannot be ruled out | Ignore preparation expiry for monetary recovery. Reconcile the outstanding dispatch by original identity. A missing receipt cannot authorise cancellation, fresh dispatch, release or customer debit. Preserve cover subject to independent rights and restrictions. |
| DLT-11 | FR processes original instruction | Recheck actual liquidity and mandate. COR-02 definitive rejection permits release of this eligible reservation once, subject to restrictions. COR-03 booking makes the EUR leg final for this lab. No other component may commit that leg. |
| DLT-12 | Booked but no matching advice or unavailable recipient | Show funded, credit pending. Use suspense when required by [[Correspondent-Operations]]. No premature payoff or repeated conversion. |
| DLT-13 | Matched advice and booked evidence | Recheck authority and restrictions on each leg. After effective pre-debit MA withdrawal preserve the funded exposure without customer debit or customer FX. Late advice reconciles that movement once. Verify any recipient credit independently. Complete only on proven applicable authority, matching journals, funding and usable recipient credit. Track mirror convergence separately. |
| DLT-14 | No authoritative result 60 seconds after dispatch | Apply REC-03. An open case at 24 hours follows REC-08. Neither timer changes money. |

Use the origin's durable order sequence to serialize dispatch and cancellation. A dispatch decision is valid strictly before expiry. At exactly 30,000 ms readiness has expired even when an incoming approval is processed before the timer. After a crash, absence of a relay acknowledgment cannot override a durable dispatch intent. Prior to dispatch a change of amount, payee, direction or quote requires cancellation and a fresh authorization. After commitment preserve the original outcome and open a linked stop or recovery case. Technical commitment establishes neither external transmission nor a legal cutoff. Record actual intake even during outages. An unresolved stop before commitment suspends dispatch. Do not let a late timer, stale worker or operational override choose the winner. A proven rollback leaves no outgoing work. Re-evaluate against current authority, generation and original expiry. Conflicting evidence or a clock interval spanning expiry blocks new dispatch and requires immediate inquiry.

If withdrawal arrives after commitment but before transmission, freeze unsent work while resolving authority. Only definitive proof of sealed exits and no external effect permits a separate authorised unwind. If already sent seek stop promptly. Apply [[Moroccan-Exchange-Controls]] for effectiveness against actual payer debit and funded exposure even after FR booking. No automatic debit, recall success, FX reversal or repayment. Count the 60-second inquiry alarm from committed dispatch in this comparison. If the anchor itself is missing escalate immediately and reconstruct it without resetting time. Keep preparation, first send, receipt and value times separate.

A committed cancellation invalidates all prior work generations. An origin that cannot exclude an independent sender cannot offer active coordination. Require [[Bank-Adapter-Contract]] evidence. The origin can commit before a reply is lost. An unknown outcome is a knowledge state and cannot become a third terminal decision.

## Which evidence can the bank trust?

| Rule | Evidence | Decision |
|---|---|---|
| DLT-15 | Authorized bank, correct network, service, contract, role, operation, terms version and successful finalized event | Count one participant decision. A signed or submitted transaction alone is insufficient. |
| DLT-16 | Duplicate, stale, out-of-order or conflicting event | Ignore an identical duplicate, preserve stale evidence without regression, query gaps before applying later versions and quarantine conflicts. |
| DLT-17 | Four-validator QBFT simulation per network | Require three validators for a block. Two available means stalled. Three validator signatures cannot replace one missing bank approval. A failed contract call in a finalized block never provides readiness. |
| DLT-18 | Network stalls after FR booking | Recover through FR records and signed-in bank interfaces. Resolve beneficiary processing against those records. Repair mirrors separately. Never wait for a mirror to authorize repayment of already booked value. |

The initial independent model trusts each bank's authenticated adapter to attest to its own records. It does not verify another network's consensus proofs. No CCIP deployment, cross-chain token transport or real HTLC is assumed. The coordination protocol does not promise atomic commits across separate databases.

## Optional conditional settlement study

Keep this distinct from the single FR journal. In a separate simulated trigger service, first debit the sending position into an interim account. Record LOCKED only on a successful debit. Before any credit instruction, expiry with confirmed non-dispatch permits a linked return. Once a credit is sent, unresolved status blocks automatic return. Require separate evidence of destination credit or completed return. A locked €100 must appear exactly once in sender, interim or receiver positions, including during recovery. See [[Bank-Infrastructure-Reuse]] for the different Bundesbank recovery branches. No timeouts from that service apply to ordinary FR bookings.

The observer records each decision, time, configuration, approval, event and journal. An unauthorized dispatch, duplicate movement, silent fallback or early credit fails. Missing authoritative history yields an inconclusive affected check.
See [[Exception-Comparison]] for the limits of reusing other products’ recovery procedures. No new reversal authority follows.
