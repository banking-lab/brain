# Knowledge gaps

Initial desk audit · 2026-12-28 · No payment tests or independent review took place. Each row blocks the named rules and their declared dependents. Resolve in the owning notes, record the dated finding and evidence below the table, then retire the row. Never reuse a gap ID. Use * for a vault-wide blocker.

| Gap | Affected rules | Open issue and consequence | Evidence needed to close |
|---|---|---|---|
| G002 | INS-07 INS-08 LIM-01 REC-02 | May pending usage constrain a second order after restoration? RETAIN can restrict reuse. RELEASE can allow excess on late success. See [[Simulation-Review]]. | Review any new applicable authority or qualified interpretation. Use [[Experiment-Plans]] for the separate behavior comparison. Keep compliance unresolved until supported. |
| G003 | R3 R4 R5 MAD-02 MAD-04 MAD-06 MAD-07 MAD-08 MAD-09 | Which role may commit, release or recover when classification, payment evidence and restrictions differ? See [[Corridor-Audit]]. | Resolve Q015–Q017 by jurisdiction with effective texts, matched facts and accepted terms. Preserve Q019 conditional reconciliation. |
| G004 | COR-05 COR-06 FX-05 | Who funds a difference after booked FX under Q018? Manual boundary specified in [[Moroccan-Exchange-Controls]]. | Obtain agreed reversal price, fault assessment, fee basis, collection authority and loss journals for both directions. |
| G007 | DLT-08 DLT-10 | [[Dispatch-Evidence]] and [[Ledger-Trials]] define the guard. No examined candidate has demonstrated exclusive dispatch and cancellation through egress after restart. | Reproduce the crash and expiry cases with a candidate or explicitly exclude coordination. |
| G014 | SCT-02 SCT-07 SCT-18 | For BE and FR direct consumer orders with a booked debit, timely receipt unproved at D+1 and no confirmed failure, when is restoration due before or after customer notice? | Use [[Legal-Findings]] to establish applicable national liability trigger, exceptions, value dating and treatment of later proof. Check withdrawal authority during cutoff deferral separately. Keep immediate trace and confirmed remedies independent. See the notice and collection questions in [[Ordinary-Liability]]. |
| G015 | ACC-10 ACC-11 ACC-12 ACC-14 | When an attachment or asset freeze takes effect after a payment was sent, may the bank complete the customer debit or must it seek cancellation, does the restriction reach a later credit, does a frozen instant credit confirm availability, and may a mistaken credit be reversed? See [[Lifecycle-Evidence]]. | For BE the reach over incoming transfers has a ruling in [[Lifecycle-Evidence]], and a European Account Preservation Order has its own rule on pending payments. Otherwise current texts, rulings or qualified interpretation for each country and restriction kind, on the order of restriction, sending, result and posting. Keep [[Account-Lifecycle]] contested treatment until then. |
| G016 | ACC-16 ACC-17 ACC-18 ACC-19 | When a holder dies, loses capacity or becomes insolvent after ordering a payment, may the order still be sent, may the bank complete the debit, who is entitled to later credits, and does an instant credit kept apart for such a payee count as available? What governs items pending when the bank ends an account? Belgian and French rulings differ on liquidation, and the French one is now read in full. See [[Holder-Event-Evidence]]. | Rulings, official texts or qualified interpretation for each country and event, on order receipt, event, sending, settlement and posting. Keep the draft results in [[Account-Holder-Events]] as local choices until then. |

## Review notes

See [[Blocker-Register]] for affected work and stopping criteria. Use [[Decision-Research]] and [[Evidence-Search]] before recommending a policy or escalating a gap. An existing draft proposal does not establish that research is complete.

A missing indexed case is a traceability gap. It does not prove a missing example. Review existing examples before writing more. Review scope also includes unnumbered rules, unresolved contradictions, omissions and exclusions across [[Business-Specifications]]. The current baseline excludes scheduling, bulk orders and fees. Keep future product requests separate from current release blockers.
2026-12-28 · [[Instant-Audit]] split the G002 questions and added counterexamples. No gap was closed by drafting examples.

### 2026-12-28 · Instant draft resolutions

The following omissions were addressed in the specification and public traces, without execution, independent review or policy approval. See [[Instant-Audit]] for the remaining scope. Preserve the original issues in its first review.

- G009 (INS-04, INS-06, INS-07, MSG-04, CLR-04, REC-05 and REC-06). INS-12 through INS-14 in [[Instant-Transfers]] distinguish delivery, settlement and authoritative availability. [[Delayed-Confirmation]] covers lost acknowledgement, absent credit, simultaneous conflicts and midnight value date.
- G010 (INS-02, INS-04, CLR-05 and ACC-07). The refusal sequence in [[Instant-Transfers]] assigns each decision and release. See the early impossibility, first delivery and closure traces in [[Delayed-Confirmation]].
- G011 (INS-10, MSG-05, REC-02 and REC-08). INS-16 and [[Message-Contracts]] separate non-delivery from missing history. The inquiry traces cover cached evidence, forwarding, crash, duplicate answer and continued silence.
- G012 (INS-08 and REC-05 through REC-07). [[Instant-Transfers]] specifies both settlement orders, posting reuse and the manual stop. [[Delayed-Confirmation]] includes pre-existing entries. Any collection or write-off remains outside scope.
- G013 (R2, INS-01, CFG-04 and MSG-02). [[Payment-Rules]] and INS-15 distinguish consent from receipt, limit ordering, channel parity and rechecks. See the entry cases in [[Delayed-Confirmation]].
- G008 remains open for R1 only. ENT-01 through ENT-05 and [[Delayed-Confirmation]] now index R2 thresholds and precedence. G002 remains with research under [[Decision-Research]]. Establish whether any discretion exists before proposing a policy.
### 2026-12-28 · Shared control draft closures

- G005, MSG-01 and MSG-02. [[Message-Contracts]] separates customer keys, transport attempts and posting roles across channels, restart and run boundaries. [[Delayed-Confirmation]] includes queue, quote and conflict cases.
- G006, CFG-05 and ACC-01. [[Bank-Configuration]] defines permission by bank, actor and action. The shared probes exercise refusal, revocation, changed authorization and the intermediary boundary. [[Payment-Rules]] distinguishes customer withdrawal at receipt from bank refusal.
- See [[Shared-Control-Review]] for both assessments and [[Payment-Control-Evidence]] for limits. G002 remains open because the expanded [[Sepa-Instant-Country-Review]] found no direct decision on a second order during uncertainty. No policy approval follows from a draft closure.
### 2026-12-29 · Ordinary draft traceability

G001 and the R1 remainder of G008 are addressed in [[Ordinary-Transfers]], [[Payment-Rules]] and [[Ordinary-Cases]]. See [[Ordinary-Audit]] for the independent framing challenge and [[Ordinary-Archive]] for the bounded research, unsuccessful attempts and limits. No market convention, policy approval or payment result established. G014 supersedes the separate question of what absence of proof means for liability. Keep statutory duties and calendar choices separate.
