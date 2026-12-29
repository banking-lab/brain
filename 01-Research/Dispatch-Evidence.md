# Dispatch evidence

G007 technical research, checked 29 December 2026. All S references resolve in [[Source-Registry]]. Apply [[History-Review]] and [[Operational-Evidence]]. The question is whether a particular build enforces exclusive dispatch or cancellation across an adapter failure. This is separate from whether a customer request is effective.

## What an acknowledgement leaves open

A worker copies a prepared instruction, loses its lease, then submits the old copy after the customer has been told it was suppressed. A unique ledger entry, an empty queue, a signed workflow event and an idempotent receiver could all coexist with that first erroneous submission. A second vulnerable interval occurs if intent commits but outgoing work rolls back. Contrast an atomic decision with durable work, checked again at the exclusive egress, against independent check then send. Compare both with the conventional bank path and a passive mirror. The extra coordination mode has no demonstrated safety advantage.

S308 separates local dual writes from duplicate delivery. S307 explains the limits of contract evidence. S303–304 separate clock order, precedence and missing replies. A later retry cannot move an already completed cancellation into the future. A negative lookup on a lagging replica cannot prove absence. Check all send paths including operator repair, old deployments, disaster recovery and autonomous tools. The strongest counterexample to a purely local guard is an already accepted message outside that guard. In that case keep the outstanding effect and follow recovery.

## Earlier integration comparisons rechecked

S001 Helvetia II pp24–26 describes core booking and reconciliation. S003 ECB Annex II §3.22 pp70–71 describes separate permissioned networks and test coordination. S005 Bundesbank v2 pp12–16 separates cancellation, interim settlement and return procedures. S007 Swift on 30 March 2026 describes MVP development. S020 Harmonia commit c0daddab exposes settlement instruction retrieval, update and deletion. The scope of verification is these specific functions or reported designs. Even a DELETE operation and a visible cancelled status do not demonstrate the exclusion of an old sender. No production conclusion follows from these records.

## Candidate screen

Read-only comparison of versioned sources and published interfaces. No build was installed, account opened, API called against a bank or candidate fault run. No candidate has been designated for lab execution.

| Evidence | Relevant behavior | Why it cannot close G007 |
|---|---|---|
| S311 Fineract 1.16.1 delete, lines 140–147 | Standing instruction deletion changes stored status | A schedule edit supplies no proof against a previously copied outgoing order. Require a specific payment extension and execution path. |
| S309 TigerBeetle 0.18.2 lines 1819–22 and S314 | Cases distinguish already posted, already voided and expired pending transfers | Ledger resolution can be exclusive while a stale first send escapes. A pending timeout that releases value after dispatch is unsafe for this witness. Require continued cover independent of preparation expiry. |
| S310 Mojaloop central-ledger v21.0.8 integration handlers lines 437 onward | Payee abort and notification expectations in a reserved transfer test | Switch-side abort cannot prove origin suppression. Inspect actual receiver and egress together. |
| S312 Oracle ACH 14.8.2 G53888-02 April 2026 PDF p108 | Network preference constrains the per-request choice to process cancellation after dispatch | The independently reported guide suffix differed. Direct download gave -02. A permitted request says nothing about the winner or return. |
| S163 Oracle SCT 14.7.5 §2.6.12.1, comparator for another rail | The cancellation result depends on the dispatch acknowledgement. ACK gives an exception and NACK a cancellation with reversal | A useful ordering rule, but one acknowledgement does not stop another copy of the first send. |
| S313 Mambu Payments API overview | Scheduled execution and forwarding via a gateway require configured access | The public scope inspected exposes no reproducible crash cut, worker pause or independent egress history. No conclusion on private sandbox capability. |

## Banking constraints held outside the technical comparison

For the BE ↔ MA serial route, read [[Moroccan-Vigilance]], [[European-Corridor]], [[Ordinary-Liability]] and [[Exception-Comparison]]. The technical race assumes an independently classified stop, never a new customer cutoff. S250 Articles 519–523 and S276 p144 make the MA payer debit material. The contrary hypothesis that FR booking necessarily ends withdrawal fails in the existing hold model. Preserve actual intake before any classification. Compare S077 Articles 2, 78 and 80 and S194 pp26–27 and 68–69 with S197 p25. A deferred domestic order, foreign terms and a processor's dispatch preference do not establish identical withdrawal rights. Verify scope, local law, mandate and receipt separately. Reuse the existing G003 and G004 reservations. No new interpretation or bank discretion is inferred.

S160 ordinary Reject and Return, S179 serial INDA and INGA guidance and S180 Stop and Recall illustrate different stages. Use the original identity with distinct message, case and attempt IDs. Distinguish local suppression, negative status, a stop request, return of funds, bank exposure and an authorised customer adjustment. A message match or trace identifier under S202 proves none of those outcomes alone. No SCT clock, reason code or network setting is imported into R4.

## Stopping point

The public tests address different units of work. More user manuals cannot establish the same-build failure history. G007 remains open for a versioned, authorised isolated observation with crash control and independent accounting and egress evidence, or an explicit scope decision to exclude active coordination. A passive-only capability result for one candidate does not prove impossibility elsewhere. See [[Ledger-Trials]] for the reproducible observation contract and [[Experiment-Plans]] for the unexecuted comparison.
