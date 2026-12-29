# Bank adapter contract

Draft for owner review · 2026-12-29 · Local simulation. [[Bank-Infrastructure-Reuse]] provides the evidence. The names below describe proposed business operations, with no claim that an external bank exposes these exact APIs. Apply [[Business-Specifications]] evidence and refusal rules.

## Preserve one payment service

The user still authorizes one customer order. Only the payment service may issue the existing financial instruction. The adapter requests coordination and reports observations. The ledger, gateway and relay have no customer posting rights. This separation supports conventional, shared and independent ledgers in [[Ledger-Coordination]].

| Existing component | Keep unchanged | Smallest new responsibility |
|---|---|---|
| UI, CLI and SDK | Existing sign-in and order reference | Show pending coordination, funded, credited and reconciliation status separately. |
| Payment engine | Ownership checks, payee controls, limits, consent, eligibility and FX | Select one configured mode per order and guard the release of the existing dispatch record. |
| Core ledger | Holds, balanced journals, authority over available funds | Record the business transition and a durable outgoing event together. If the core cannot do this, use an ordered committed journal export and restrict the first test to passive observation. |
| Swift-style gateway | Existing pacs.008 profile, UETR, transport and advice | Associate opaque operation references in a private mapping. Never insert chain-specific fields into the financial message. |
| FR correspondent service | Existing mandates, liquidity, single journal and statements | Expose read-only status by original identity, returning each participant's authorized view. |
| Reconciliation | Existing journal and statement comparison | Add mirror differences, missing versions, stale approvals, orphan events and unresolved funding. |

For active coordination require a tested exclusive dispatch gate across every channel, durable reference lookup, replay coverage through the recovery window and independent egress and receiver records. A cache miss, expired key, unsupported query, lost quorum or unfenced alternate exit blocks new active coordination. Preserve in-flight inquiry. Never silently downgrade an active order. See [[Dispatch-Evidence]] and [[Ledger-Trials]].

## Connect progressively

| Rule | Capability | Contract and failure behavior |
|---|---|---|
| ADP-01 | Statement or batch import only | Use account, statement ID, period, opening, booked movements and closing. Stage immutable pages. Require complete sequence, currency and continuity from prior close. Reconcile booked totals and individual entries independently. Replay an identical file safely. Conflicting contents, missing pages or a missing period stop comparison. No live coordination or inferred available balance. |
| ADP-02 | Application API | Persist the stable operation reference and frozen terms before first submission. Bind distinct physical attempts and channel identifiers to that same operation. Poll by that reference after a missing reply. A transport timeout or unknown record yields UNKNOWN. For uncertain delivery first reconcile. Retry only when authorised for this stage with durable deduplication for the full replay horizon and unchanged economics. |
| ADP-03 | Node connection | Subscribe for low latency. Persist network, block number and hash, transaction and log index. After reconnect read historical logs from the last saved block inclusive and discard duplicates. Verify chain, genesis, contract, receipt success and approved finality. Preserve removed events and retract tentative observations. A different finalized hash at the same height halts advancement and requires investigation. |
| ADP-04 | Outbound crash | After restart relay the original committed hold notification only. This cannot authorise payment. A payment worker needs the committed dispatch record and current generation at the sole authorised exit. Reject a stale copy even on its first use. If the bank rolled back, no event may leave. The worker never repeats the hold. |
| ADP-05 | Inbound crash | Save the received ID, local effect or durable work request and next read position together. Where the core is remote, query its posting reference before retry. If the core cannot deduplicate or report an outcome, stop automatic retries and investigate. |
| ADP-06 | Administration | Version participant directory, approved network IDs, contract identities, roles and activation intervals. Separate the proposer and approver. Reject unauthorized changes. Pause new coordination on revocation while retaining inquiry and recovery access. |

### Required messages at the boundary

| Operation | Sender → receiver | Minimum input | Durable result |
|---|---|---|---|
| Prepare | Origin → participants | Run, operation, order version, profile, participants, direction, amount and currency, quote reference, expiry | Each bank returns its role, decision, reason and sequence. No financial instruction. |
| Readiness | Adapter → coordinator | Opaque operation, terms version, participant, role, decision, event ID, expiry | Accepted once, refused or held for missing evidence. |
| Release dispatch | Coordinator → origin | Complete agreement reference, matching version, expiry | Origin rechecks eligibility and records one dispatch or definitive pre-send refusal. |
| Book | Origin → FR through existing gateway | [[Message-Contracts]] and [[Correspondent-Operations]] | Existing FR journal ID or definitive reason. The coordinator cannot call Book. |
| Inquire | Authorized participant → FR | Original UETR, leg and permitted account | Unseen, pending, rejected, booked or conflicting, with as-of time and reference. Unseen cannot establish cancellation. |
| Update mirror | Core → local adapter | Account alias, currency, old and new version, posted and held amounts, journal or hold reference | Exactly one version advance or a discrepancy. No second economic effect. |

The full preparation terms travel privately to entitled banks. Only opaque references, version, bank roles, readiness, expiry and state belong on a shared record. Keep routing data, account mapping, customer identity, invoices and raw ISO messages off that record. A confidential term change increments the version and invalidates every older approval. No key material belongs in the vault.

### Recovery across interfaces

| Rule | Boundary | Proposed evidence |
|---|---|---|
| ADP-07 | Batch, API, event or manual handoff | Match the route contract, stable operation and complete source range before advancing an independent checkpoint. Recover by original identity. Prove each economic role once or keep a discrepancy open. |

Use [[Message-Contracts]] and [[Message-Trials]]. Require a versioned capability record per endpoint and operation covering lookup consistency, retention, atomic local effects, delivery semantics, fault control and permitted replay. No implicit fallback to another channel. A file, API response, workflow event and statement can describe the same movement. Preserve all observations without multiplying its effects.

For batch import preserve period, page count or final marker, revisions, statement and line identities. Where the source supports a corrected statement link it explicitly and recompare the full affected range. Do not overwrite history. Reconcile signed totals in minor units per account and currency, with opening plus booked credits minus booked debits equal to closing. Report pending entries separately. A net-zero discrepancy can conceal two missing roles.

For asynchronous delivery keep the source partition, cursor, operation and effect evidence together. Commit only a contiguous completed prefix or durable recoverable work. Reconcile unfinished work separately from ingestion. After a timeout query the authoritative record. A stale negative is insufficient. Quarantine an invalid item with an accountable owner without silently skipping it. Resume via independently confirmed history, verify duplicates at overlap and compare a complete source roster to detect missing tail events.

Use stream notifications as hints. After disconnect or node failover validate network and trusted checkpoint, backfill including the saved block, join buffered notifications, and compare with the authoritative finalized head. A pruned range or unavailable archive stops advancement. Never apply a compensating bank movement from a removed log. For manual and agent actions preserve actor, delegation, approval, request, recovery decision and linked tool result. Redact diagnostics and deny access outside the original permission. Neither replay nor operator repair creates additional monetary authority.

### Public reference trace

Order BE-42, attempt 1, coordination O-42 and the original UETR are linked privately. After a delayed acknowledgment, attempt 2 against O-42 is a lookup or an independently permitted idempotent retry. A second network transaction may exist, but there is still one BE hold, one FR journal F-9, one MA conversion and one MA customer credit. A callback for O-42 carrying a different principal is quarantined. A missing F-9 blocks a claim of verified settlement even if the coordinator says complete.

Record adapter delivery attempts, deduplication decisions, participant acknowledgments and local posting references separately. Verify permissions with the observer in [[Independent-Judge]]. Missing evidence makes the affected comparison inconclusive. A demonstrated duplicate or unauthorized cross-bank disclosure fails.
