# Payment message contracts

Draft for owner review · 2026-12-28 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Proposed semantic contract for the simulator. [[Payment-Messages]] owns the versioned EPC examples and profile differences. [[Correspondent-Payments]] covers Swift. The lab exchanges one item per message. These are business data requirements. They do not establish XML conformance, production CBPR+ validation or actual network integration.

### External instant message mapping

| Rule | Exchange | Profile constraint |
|---|---|---|
| PRF-01 | Single immediate SCT Inst under the 2025 EPC profiles | Use pain.001.001.09 for the profiled customer initiation, pacs.008.001.08 for the instruction, pacs.002.001.10 for confirmation (ACCP positive, RJCT negative) and pacs.028.001.03 for status investigation. Distinguish recall follow-up by purpose. |

### External ordinary mapping

| Rule | Exchange | Profile constraint |
|---|---|---|
| PRF-02 | Ordinary SCT instruction and exceptions | Use pacs.008.001.08, pacs.002.001.10 for Reject and pacs.004.001.09 for Return or positive recall response. Distinguish Recall and customer request in camt.056.001.08 and negative resolution in camt.029.001.09. Use camt.027.001.07 for non-receipt, camt.087.001.06 for value correction, camt.029.001.09 for answers and pacs.028.001.03 for status follow-up. |
| PRF-03 | Ordinary exception | Match purpose, actor and settlement phase before interpreting the reason. ED05 for failed originator interbank funding. AM04 for insufficient beneficiary funds in a negative recovery answer. AM05 can accompany Reject or Return. Use AC04 for a closed-account Return only where disclosure allowed. |

Keep local reasons separate from wire codes. Unknown code authority, conflicting phase or privacy uncertainty blocks automatic reliance and requires immediate investigation without pausing applicable duties. See [[Exception-Comparison]].

### Local semantic records

The following fields support audit and replay even for direct channels without XML. A record can join an authenticated envelope, payment history and a status body. The simulator requires these data locally. Only the profile determines what may be serialized. For other profiles see [[Payment-Messages]] and [[Correspondent-Payments]].

| Rule | Exchange | Required business data and conditions |
|---|---|---|
| MSG-01 | Local envelope record | Profile and version, type, sender, receiver, message ID, creation time and authenticated service. Record receipt and delivery attempt outside the business body. |
| MSG-02 | Local order record | Authorized source, payee name and account, requested product, currency, amount, end-to-end reference and retry key. Add purpose and quote for international orders. Apply the shared identity sequence below. Never send the internal retry key to another bank. |
| MSG-03 | Outgoing instruction record | One transaction, message and transaction identifiers, end-to-end reference, debtor and creditor names and account identifiers, agents, interbank amount and currency, product and settlement context. Add original millisecond receipt for instant. Store UETR, instructing and instructed agents and applicable address data on international records only where required by the selected profile. |
| MSG-04 | Response record | Original message ID, type and transaction reference, issuer and status. Require reason for RJCT. Positive instant result requires the correct role and stage. No generic positive ordinary confirmation. |
| MSG-05 | Inquiry record | Query ID, original identifiers and investigation purpose. Return a verified original result where available. Unresolved is local tracking only. Use the sequence below for instant investigations. |
| MSG-06 | camt.056 and camt.029 | Case ID, original identifiers, request or resolution reason, sender and time. Match the resolution to the request. |
| MSG-07 | pacs.004 | New return ID, original identifiers, amount, currency and reason. In this slice only a full, single return is automated. Investigate variations. |
| MSG-08 | Customer report or account advice | Identify order or account, posting role, amount, currency, status and time. A booked entry requires journal ID and value date. Correlate advice to the payment. |

**Validation order.** Reject unauthorized sender or wrong route first. Reject unknown version, wrong cardinality or missing mandatory data before business processing. Check profile fields, amount and reference consistency, then perform duplicate detection before any financial effect. Separate local service metadata from fields actually allowed on the wire. Never add lab-only fields to a scheme payload.

### Shared identity sequence

Apply to all direct simulated customer orders. Use the authority check in [[Bank-Configuration]] before returning any prior state. Record the original run, bank, customer, debit account and retry key across channels. Compare immutable order data including product, payee, currency, exact amount, reference and applicable purpose, rate, quote and document versions. Exclude the channel, transport attempt and current session from equality. A payer reference alone cannot identify a retry.

Serialize first use of a key with its immutable request and recorded outcome or in-progress state. Concurrent identical submissions observe that same identity. Changed terms under a used key return CONFLICT, even after an earlier business refusal. A fresh authorized intent needs a new key. Replay after restart returns the existing status before checking new pricing, calendar, funds or limit versions. If the original dispatch is uncertain, investigate it. Unavailable identity history gives REVIEW, never a fresh execution. Distinguish confirmed first use from missing evidence.

Keep customer and message identities for the entire run, across midnight and restart. No elapsed timer permits reuse. An ended run accepts no further orders or retries. A new run uses a different namespace and cannot import an old request. An unresolved case at run end stays unresolved in the evidence. No live retention duration is inferred. This choice avoids a second debit after expiry and preserves deterministic replay without coupling independent fictional runs. See [[Payment-Control-Evidence]].

**Network duplicate rules.** Within one run scope a message by service, sender and message ID. Identical normalized data replays the recorded response. Ignore transport attempt timestamps for this comparison. A different payload under the same ID yields CONFLICT. A new envelope for the same payment at the same bank and leg cannot produce a second journal. Preserve UETR across serial hops. An unmatched status or return goes to investigation without changing balances. Preserve original message identity, per-attempt receipt times and posting references. The evaluator reports inconclusive when identity or posting history is unreadable.

**Examples.** A missing instant timestamp fails before reservation by the service. A forwarded serial payment with a new UETR fails correlation when matched against the original advice. A reject with no reason is unusable evidence and cannot release a pending hold. A valid message in the wrong profile fails. Keep the validation stage, local error, original references and evidence of zero postings for rejected input.

Before actual XML exchange, select release-specific schemas, usage guides, business headers, external code lists and any network-specific error mapping. Validate public positive and negative documents separately. No inferred Swift field version is approved.

## Instant inquiry sequence

For instant validation apply PRF-01. For the simulation use the status investigation purpose in EPC122-16 §2.8.1. Follow INS-16 in [[Instant-Transfers]]. Persist the initial query ID and delivery state with restoration. The sender resumes unsent work on restart. For uncertain transport delivery retry the same identity, never create a second logical request. After confirmed delivery only an authorized case operator may request a further linked inquiry while unresolved. Keep every attempt and response.

A complete authenticated delivery log proving the original never arrived permits a formal non-delivery rejection with reason. An unavailable log cannot prove absence. Escalate missing history and retain uncertainty. A hop holding a valid original result immediately returns it. Otherwise forward along the recorded route. The separate lab evidence of availability must also reach the payer bank before it reports completion. At the destination retransmit the original result when known. Follow the same authority checks on cached and direct answers. A duplicate response has no new financial or notification effect. No answer leaves the case open. Use the local alert in [[Payment-Recovery]] without treating it as a scheme expiry.
