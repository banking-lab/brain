# Ledger integration

The optional integration boundary is approved in [[Decision-Log]]. The design below remains a proposal as of 2026-12-28. See [[Blockchain-Interoperability]] for published designs and [[System-Boundaries]] for proposed independence checks.

## Review path

- [[Bank-Infrastructure-Reuse]] traces published payment, custody and reconciliation interfaces.
- [[Bank-Adapter-Contract]] specifies the local responsibilities, recovery and evidence.
- [[Ledger-Coordination]] selects a mode and defines agreement, expiry and dispatch.
- [[Tokenised-Deposits]] isolates issuance and redemption from account mirroring.
- [[Ledger-Trials]] supplies public examples for both directions through FR.

## What changes in the backend?

Keep the customer API and the bank's payment service responsible for permission, beneficiary, limits, FX, reservations, journals and statements. Add an adapter beside that service. A bank running a node on a common network shares the ledger with the other participants. A bank operating an independent network has a different history and needs a mechanism for exchanging and validating evidence across networks.

Compare the existing R4 flow in [[Payment-Rules]] with an experimental coordinated R4 flow on separate clean snapshots. The experiment keeps FR as EUR correspondent. It uses the same simulated Swift-style instruction and the same FR booking operation. The coordinator gates that instruction and tracks progress. It has no authority to create a second instruction. This is a local adaptation of the UBS and Deutsche Bank pattern. The experiment they reported used T2.

```mermaid
flowchart TB
    BE[BE payment service and accounts] <--> BA[BE adapter]
    BA <--> B[BE private Besu mirror]
    MA[MA payment service and accounts] <--> MAI[MA adapter]
    MAI <--> M[MA private Besu mirror]
    BA <--> C[Shared coordination contracts]
    MAI <--> C
    C <--> FA[FR adapter]
    FA <--> F[FR private Besu mirror]
    FA <--> FR[FR correspondent service]
    BE -->|One authorized instruction| S[Swift simulator]
    S --> FR
    FR -->|Booked advice via simulator| MA
```

The first local test can simulate the shared coordinator. A later test could host its contracts on a dedicated fourth network. No token bridge or public blockchain is necessary to compare the business outcomes. Giving each bank a private ledger is useful only if independent histories or cross-network failure behavior are part of the research question.

## Proposed adapter contract

| Boundary | Input → result | Authority |
|---|---|---|
| Core → adapter | Persist the order, hold and outgoing event together. Relay the committed event asynchronously. | The core owns the available balance. The adapter cannot move customer funds. |
| Adapter → private ledger | Submit one mirror update for the bank, order, leg and state version. Record network, transaction reference and confirmed event position. | A mirror records a hold or posting once. Its balance cannot be spent again. |
| Adapters ↔ coordinator | Exchange readiness, expiry, bank role and opaque order reference. Validate sender, expected participants, prior state and terms before accepting a transition. | The coordinator may report readiness. It cannot establish cash settlement. |
| Coordinator → payment service | After all required participants agree, permit the original order to dispatch once through its existing route. | Only the originating payment service submits the instruction. |
| FR → adapters | Retrieve authoritative booking status by original order and leg. Match amount, direction, accounts and FR journal ID. | Only FR can attest to the EUR deposit movement on its books. |
| Adapter → core | Record received events once, check the original instruction and request the next allowed local transition. Save the processing position for restart. | The core validates the event and posts under its existing rules. No remote database access. |

Use stable business identities across retries. Network transaction identifiers can change between attempts. A ledger event alone never authorizes a new payment. Keep customer names, documents, credentials and raw payment messages off shared ledgers. Outside the local simulation, privacy, governance, participant authentication, network finality and legal treatment would need separate review.

## Public experiment

Run BE → MA for €100 using the approved topology, the proposed 10.80 MAD rate and the fictional permission in [[Moroccan-Exchange-Controls]]. Start with the [[Payment-Mesh]] balances. First run the conventional route. Reset and repeat with the coordinator.

1. BE reserves €100. Its mirror records the reservation. MA verifies its ability to credit the named local order. FR checks the mandate and funding. These preliminary responses do not book funds.
2. After agreement BE dispatches the original instruction. FR rechecks funds at booking and moves €100 between deposits once. A previous readiness response cannot guarantee future liquidity.
3. Apply [[Correspondent-Operations]] and [[Foreign-Exchange]]. Both FR deposits should end at €400. The BE customer should have €100 and the MA customer MAD 1,100. Reconcile mirror updates separately. A delayed mirror does not make a settled payment unpaid.

| Fault | Required observation | Forbidden effect |
|---|---|---|
| Private ledger unavailable before agreement | Show coordination pending. On cancellation or preparation expiry prove the order was never dispatched and invalidate readiness before releasing its hold. | No automatic fallback or later dispatch of the cancelled order. |
| FR books and the coordinator loses the result | Query FR and recover the existing booking. Keep destination pending until matching evidence arrives. | No second FR entry or premature refund. |
| Adapter crashes after customer credit | Recover the original journal by business identity and resume mirror updates. | No second credit, conversion or notification. |
| Coordinator claims success but FR cannot confirm | Investigate the discrepancy. Retain the evidence from both systems. | No payment completion based on the coordinator alone. |

Compare end balances, journal counts, time to recipient availability, time to reconcile, unresolved exposure and number of manual interventions. Missing required evidence makes that comparison inconclusive. Any demonstrated forbidden movement fails. If coordination adds no useful evidence or recovery capability, retain the simpler route.

A separate Swift-inspired experiment could make customer funds available before FR settles. It needs a named credit provider, maximum exposure, settlement window, failure policy and accounting treatment. Keep it disabled in the proposed comparison.
