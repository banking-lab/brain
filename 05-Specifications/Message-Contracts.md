# Payment message contracts

Draft for owner review · 2026-12-29 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Proposed semantic contract for the simulator. [[Payment-Messages]] owns the versioned EPC examples and profile differences. [[Correspondent-Payments]] covers Swift. The lab exchanges one item per message. These are business data requirements. They do not establish XML conformance, production CBPR+ validation or actual network integration.

### External instant message mapping

| Rule | Exchange | Profile constraint |
|---|---|---|
| PRF-01 | Single immediate SCT Inst under the 2025 EPC profiles | Between customer and bank use pain.001.001.09 to initiate and pain.002.001.10 to report status. Its ACCP may stand at group, payment information or transaction level and its report of a timed-out order may carry TM01. A refusal by the payer bank itself never does. Between banks use pacs.008.001.08 for the instruction, pacs.002.001.10 for confirmation (ACCP positive, RJCT negative) and pacs.028.001.03 for status investigation or for follow-up of an unanswered recall or customer request. Tell those two uses apart by purpose. In pacs.002 require group ACCP for one positive confirmation of an instant instruction. For negative confirmation distinguish group or item RJCT. Only TM01 toward the beneficiary bank, never TM01 toward the originator bank. Use camt.056.001.08 for a recall or customer request, camt.029.001.09 for its negative answer and pacs.004.001.09 for its positive answer only. Instant has no ordinary Return. |

### External ordinary mapping

| Rule | Exchange | Profile constraint |
|---|---|---|
| PRF-02 | Ordinary SCT instruction and exceptions | Use pacs.008.001.08, pacs.002.001.10 for Reject and pacs.004.001.09 for Return or positive recall response. Distinguish Recall and customer request in camt.056.001.08 and negative resolution in camt.029.001.09. Use camt.027.001.07 for non-receipt, camt.087.001.06 for value correction and camt.029.001.09 for answers. Use pacs.028.001.03 only to follow up an unanswered recall, customer request or inquiry. It has no use for the status of an ordinary original. A group PART does not identify an individual Reject. RJCR is the negative answer to a recall or customer request. For non-receipt ACNR confirms that the beneficiary was credited. RJNR reports no credit and must say why. It is evidence against success, not a Reject or a Return. For value correction ACVA accepts and asks for a fee or interest before correcting. MODI confirms the correction. It can be the first and only answer and can itself ask for payment unless ACVA already did. CVAA says the value date was already correct and RJVA refuses. Reconcile any payment separately. |
| PRF-03 | Ordinary exception | Match purpose, actor and settlement phase before interpreting the reason. ED05 for failed originator interbank funding, in a Reject. AM04 for insufficient beneficiary funds in a negative recovery answer, with CUST instead where data protection rules bar AM04. AM05 can accompany Reject or Return. AC04 for a closed account, in a Return or in a negative recovery answer, only where disclosure allowed. MS03 can replace AC04 in a Return and is never valid in a recovery answer. Never send a code that is untrue. If every true code is barred, the assigned operator settles the wording of the answer with the other bank. |

Keep local reasons separate from wire codes. Unknown code authority, conflicting phase or privacy uncertainty blocks automatic reliance and requires immediate investigation without pausing applicable duties. See [[Exception-Comparison]].

### Local semantic records

The following fields support audit and replay even for direct channels without XML. A record can join an authenticated envelope, payment history and a status body. The simulator requires these data locally. Only the profile determines what may be serialized. For other profiles see [[Payment-Messages]] and [[Correspondent-Payments]].

| Rule | Exchange | Required business data and conditions |
|---|---|---|
| MSG-01 | Local envelope record | Pin route, profile, release, type, authenticated sender and receiver, message ID, creation time and service. Keep transport, application header and business identifiers separate. Record receipt and delivery attempt outside the business body. |
| MSG-02 | Local order record | Authorized source, payee name and account, requested product, currency, amount, end-to-end reference and retry key. Add purpose and quote for international orders. Apply the shared identity sequence and the outcomes of an order key below. Never send the internal retry key to another bank. |
| MSG-03 | Outgoing instruction record | One transaction, message and transaction identifiers, end-to-end reference, debtor and creditor names and account identifiers, agents, interbank amount and currency, product and settlement context. Add original millisecond receipt for instant. Store UETR, instructing and instructed agents and applicable address data on international records only where required by the selected profile. |
| MSG-04 | Response record | Bind original message ID, family, transaction, direction and status level to the authenticated hop and authorised result issuer. Establish the issuer from the route and authentication evidence, because a positive result need not name it. Resolve omitted version suffixes only from the pinned original where allowed. Require reason for RJCT. Positive instant result requires the correct role and stage. No generic positive ordinary confirmation. |
| MSG-05 | Inquiry record | Query ID, original identifiers and investigation purpose. For original status return the verified original result where available. For a recall reminder require the cancellation reference and case instead. For a reminder about a customer request or inquiry require the reference of that case. Unresolved is local tracking only. Use the outgoing inquiry sequence below. |
| MSG-06 | camt.056 and camt.029 | Case ID, original identifiers, request or resolution reason, sender and time. Match the resolution to the request. |
| MSG-07 | pacs.004 | New return ID, original identifiers, amount, currency and reason. Distinguish the return of the original from a positive recovery answer, which carries FOCR and refers to the recovery case. Require original settlement evidence and separate reverse funding before any automatic monetary completion. In this slice only a full, single return is automated. Investigate variations. Book money that has proven to arrive as set out under unmatched money below. |
| MSG-08 | Customer report or account advice | Identify order or account, posting role, amount, currency, status and time. For local proof of booking link authoritative journal and value date independently. Do not require a lab journal ID on the wire. Distinguish a pending entry, a booked entry and usable funds. Correlate advice to the payment. |

| Rule | Exchange | Proposed decision |
|---|---|---|
| MSG-09 | Cross-profile receipt and recovery | Validate envelope, item and original context independently. Use only the supported fact. Isolate a conflicting, unproven or unsupported item and block new effects from it. Give it the life of an isolated message below. Preserve original duties and escalate immediately. See [[Message-Trials]]. |

**Validation order.**

1. Authenticate sender, receiver, service and entitlement. Reject an invalid new local submission.
2. Look up the message ID within that service, sender and receiver. An identical message returns its recorded state, whatever version applies now. Different content is a conflict.
3. Select the profile and check the version, cardinality and mandatory data. Isolate a message that fails.
4. Check profile fields, amount and reference consistency.
5. Look for the same payment under another message ID. Only then allow a financial effect.

Never generate a financial Reject or negative confirmation solely from a local parser failure. This is a lab restriction. For ordinary SCT the scheme allows reason FF01 before settlement when the file itself is invalid. Separate local service metadata from fields actually allowed on the wire. Never add lab-only fields to a scheme payload.

**Across releases.** Record a dated agreement per direction with service, usage guide, namespace, schema, header rules, code list, calendar, effective interval and supported replies. Keep both old and new versions during a permitted overlap. Select the inbound profile by the time the receiver recorded receipt. An interval includes its start and excludes its end. A restart or a late check does not change that time. Independently resolve the historical original. A later reply can use a different agreed version. An absent or ambiguous crosswalk requires inquiry. Never upgrade, downgrade, truncate data or invent mandatory fields to make a payload fit. A replay retains the original business decision. Distinguish missing route proof from known noncompliance. Do not postpone required notices, restoration or investigation while repairing evidence.

**Status boundaries.** Match the reporting party to the expected originator of the result, including where an authorised intermediary relays it. A gateway acknowledgement supports transport only. A customer report cannot substitute for an interbank result. For an instant positive require the instant local instrument, original instruction and valid group status. Distinguish service receipt, payer receipt and independent proof of usable funds under [[Instant-Transfers]]. An unresolved or malformed result cannot authorise collection, release or deadline reset. Confirmed contradictory outcomes require one investigation, preserved journals and both originals. Never resolve by arrival order. A technical conflict does not cancel a statutory duty.

**Exceptions.** Match case, reason, amount, original references, agents and phase per leg. Before settlement an eligible Reject concerns the rejected instruction. After settlement preserve the funding and trace the return. A request, successful inquiry, advice and independent reverse settlement support different conclusions. Keep failed delivery, refusal, disputed delivery and an outstanding return distinguishable. Apply [[Ordinary-Transfers]], [[Correspondent-Operations]] and [[Payment-Recovery]] independently. Separate customer disclosure from restricted reasons.

### Shared identity sequence

Apply to all direct simulated customer orders. Use the authority check in [[Bank-Configuration]] before returning any prior state. Record the original run, bank, customer, debit account and retry key across channels. Compare immutable order data including product, payee, currency, exact amount, reference and applicable purpose, rate, quote and document versions. Exclude the channel, transport attempt and current session from equality. A payer reference alone cannot identify a retry.

Within one run, bank and customer the retry key names one order. Every other recorded term is compared, including the debit account. The same key with another debit account is a conflict. Serialize first use of a key with its immutable request and recorded outcome or in-progress state. Concurrent identical submissions observe that same identity. Changed terms under a used key return CONFLICT, even after an earlier business refusal. A fresh authorized intent needs a new key and a new payer authorization, even when all terms are the same. A retry of the same key needs neither. Replay after restart returns the existing status before checking new pricing, calendar, funds or limit versions. If the original dispatch is uncertain, investigate it. Unavailable identity history gives REVIEW, never a fresh execution. Distinguish confirmed first use from missing evidence.

**Outcomes of an order key.** An order is accepted once the bank has durably recorded that it accepts it. Only an accepted order, or one still being decided, can still pay. When the bank knows the state of the order, its answer tells the customer whether it can still pay. A denial, an outage or an unreadable history proves nothing about an earlier use of the key. When it is proven that this attempt recorded no order that could pay, that answer says only that this attempt did nothing and that the state of any earlier order under the key is unknown. It advises checking that state before ordering again. To pay after any other final answer the customer orders again with a new key and a new authorization, and the new order has its own receipt time.

| Outcome | What the key holds | What happens next |
|---|---|---|
| Denied before the order is read, because the session or entitlement is missing or cannot be read | No change. The denial is audited without using the key | A later entitled submission is treated as if this attempt had not happened. A key that already names an order still returns it |
| Stopped by an outage of the decision store | No change when it is proven that no order was recorded. The outage record has the attempt | The same as after a denial. Until the bank can prove that, the customer learns that the order may still pay. After recovery a recorded order is decided as in the row below. If none was recorded the key is unused and the customer is told |
| REVIEW because the history of keys or used authorizations cannot be read | Nothing yet. No hold, posting or dispatch | When the history is readable, a known key returns its recorded state. A proven first use is closed as not executed and the customer is told |
| REVIEW by any other rule before acceptance, for example for a missing setting, permission or document | REVIEW with its reason, closed as not executed. No hold, posting or dispatch | Final for this key, even after the reason is settled. The customer learns what is missing, as far as disclosure is allowed, and when it is settled. If the bank must supply it, a case with an owner alerts operations. An order waits in REVIEW only when the bank has recorded its acceptance, as the last row says. A rule that lets an order wait requires that record |
| Still being decided, also after a crash | The request | The customer sees that it may still pay. The service finishes the decision from the recorded request. An undecided one alerts operations. If the run ends first and a readable record shows no acceptance, it is closed as not executed and the customer is told. Without a readable record nothing is claimed about payment |
| CONFLICT | The first order, unchanged | The changed terms never become an order under this key |
| Refused, including closed as not executed | The refusal | Final. The same key and terms return it |
| Accepted, including an accepted order sent to REVIEW by another rule | The order and its state | The rule that owns the product or put it in REVIEW |

An unreadable session, grant, key or authorization history is a fault that alerts operations under [[Operational-Evidence]]. If the key history is still unreadable when follow-up ends, the submission stays recorded as undecided and nothing is claimed about payment.

Keep customer and message identities for the entire run, across midnight and restart. No elapsed timer permits reuse. An ended run accepts no further customer orders or retries. Until the declared end of follow-up it still accepts messages from other banks about its own payments, and holders can still view and ask about theirs. Match them and apply the rule that owns the result. After that only record them for the role that took over the open items. The run plan cannot set a shorter retention for identities than the end of follow-up. A new run uses a different namespace and cannot import an old request. An unresolved case at run end stays unresolved in the evidence. No live retention duration is inferred. This choice avoids a second debit after expiry and preserves deterministic replay without coupling independent fictional runs. See [[Payment-Control-Evidence]].

**Network duplicate rules.** Within one run bind a message to the authenticated service, sender, receiver and message ID. Preserve original bytes by protected reference, canonicalisation version and normalized business content. Revalidate access before disclosing any recorded result. An identical delivery retrieves the prior response or pending state only. No automatic new send. Ignore transport attempt timestamps for this comparison. A different payload under the same ID yields CONFLICT. That includes a changed creation time, which is part of the content. The conflict isolates the later message only. The first one keeps its state, clocks and effects. The same ID from another sender or service is another message. A new envelope for the same payment at the same bank and leg cannot produce a second journal. Preserve the original UETR across serial forwarding. Index economic roles separately by original, bank, leg and effect. A shared UETR cannot collapse different legs. An authorised linked return retains original references and its own identity. Never use a trace, end-to-end reference or UETR alone as a posting key. An unmatched status or return is isolated and changes no customer balance. Preserve original message identity, per-attempt receipt times and posting references. The evaluator reports inconclusive when identity or posting history is unreadable.

**Life of an isolated message.** Isolate and quarantine mean the same here. Isolating a message records its original bytes, sender, receipt time and reason. It opens a case with an owner at that bank and an alert that follows the course in [[Operational-Evidence]]. The message has no financial effect while it is isolated. Applicable deadlines and duties keep running, and any money that has arrived is booked as set out below.

Before the case of an instruction ends, establish two facts about the payment, not only about this message. Was it already processed at this bank under another message? Has money for it and this leg reached this bank? If either cannot be established the case stays open. It ends as soon as one of these findings is proven.

| Finding | End |
|---|---|
| The instruction repeats a payment already processed under another message | Close without effect and tell the sender its state. If more money arrived than that payment needs, treat the extra money as in the row for an invalid instruction whose money has arrived |
| The instruction is valid and the fault was in the receiver's own check or configuration | Process it once with its original receipt time, under the rules of its product. If a deadline has passed, those rules decide the result |
| The instruction is invalid or unsupported on a second check of the original bytes against the pinned profile, and no money for it has reached this bank and none was sent on | Send the negative answer that the profile allows, once, with its reason. If the profile has none, tell the sender of this proven non-execution. It covers this bank only and never releases the payer by itself while an earlier bank has moved money. Where a product or control rule first gives time to supply missing data, ask for the data and wait for that period. Supplied data never completes the original message. The sender supplies it in a complete new instruction with its own message ID, which is processed once and closes this case under the first finding. If none is received by the end of the period the result is negative from that moment, even when the answer is sent later |
| The instruction is invalid or unsupported and its money has reached this bank | Never answer that nothing was executed. Book the money to suspense and follow the return or recovery rule of the product and its deadline. If the product has none, tell the sender that the money is held and keep the suspense item open |
| A status, return, advice, answer or request is usable after all | Apply it once under the rule that owns it |
| A status, return, advice, answer or request is authentic but unusable, for example without a mandatory reason or not supported for the product | Close without effect and tell the sender why. The question it was meant to answer stays open in its own case |
| The message is forged, has no original at this bank or repeats a known message ID with other content | Close without effect. Tell the authenticated sender when there is one |

A final negative answer to an instruction, or the notice of non-execution that replaces it, is this bank's result for the payment on that leg. A later or still isolated instruction for the same payment gets that result again and is never processed. Money that arrives for it is treated as money for an invalid instruction. A sender that has already sent a replacement does not release the payer on the first answer until the replacement is answered or proven undelivered.

Closing a repeat without a rejection is a choice of this lab. The scheme codes also allow a rejection with AM05, S176 page 7 for ordinary payments and S068 §2.2.2 for instant ones, which would concern the repeat only and never the first payment. The state of the first payment is not sent as an ACCP for an instant repeat, because the service could then settle the repeat.

These ends apply to banks. When the fictional clearing or instant service isolates a message, the sending bank has no result and follows its own clock and inquiry.

Two results with their own message IDs that contradict each other are not a repeated ID. They go to investigation under [[Payment-Recovery]].

The assigned operator proposes a finding with its evidence. A second authorised operator of the same bank confirms it. The service then carries out the end. An exact authenticated match under a product rule, including money in suspense, stays automatic. The same two steps apply when a match needs judgement. A finding is never proposed and confirmed by one person. If no second operator qualifies, the case stays open and escalates.

An inquiry about an isolated message receives only what the records prove, for example received, isolated, posting unknown. That is never sent as a positive or negative result. The instant profile has no message for it, so the banks exchange it outside the profile and record it. For an ordinary non-receipt claim RJNR with reason RNPR fits only while the payment is received and not processed. After a rejection, a Return or a regulatory block the reason is ARJT, ARDT or RR04.

None of these ends delays or replaces a duty to restore, compensate or accept a withdrawal under another rule.

A run that ends leaves an undecided case open.

**Unmatched money.** A return or other message proves no money by itself. When independent settlement evidence proves that money reached the bank, book it once. If it belongs to a known payment, the rule that owns that payment applies first, including clearing an open exposure or outflow. Whatever no rule can apply, such as the rest of a second or partial return, is debited to the asset that received it and credited to suspense in the same currency. No customer balance changes until the money is matched. Then debit suspense and never recognise the asset again. The suspense item stays open with its owner until then. No rule in this set sends unmatched money back.

**Examples.** A missing instant timestamp fails before reservation by the service. A forwarded serial payment with a new UETR fails correlation when matched against the original advice. A reject with no reason is unusable evidence and cannot release a pending hold. A valid message in the wrong profile fails. Keep the validation stage, local error, original references and evidence of zero postings for rejected input.

Before actual XML exchange, select release-specific schemas, usage guides, business headers, external code lists and any network-specific error mapping. Validate public positive and negative documents separately. No inferred Swift field version is approved.

## Outgoing inquiry sequence

Apply to every inquiry, recall, customer request and reminder on every product. Store its ID, purpose, case and delivery state with the case before the first attempt to send. After a restart the sender finishes unsent work. Keep one logical request across transport attempts.

- When delivery is uncertain and the service removes duplicates, retry with the same ID.
- When delivery is uncertain and the service does not remove duplicates, the assigned operator compares the delivery log with the service and asks the other bank whether the request arrived. If the profile has no message for that question, use the agreed contact channel and record it.
- When it is proven that the request never arrived, send it with the same ID. This is its first delivery, not a second request. If the period for asking has ended by then, record that and tell the customer.
- When an inquiry stays uncertain, the operator may request one linked inquiry with a new ID. A recall or customer request is never sent under a new ID.
- After confirmed delivery only the assigned operator may request a further linked inquiry while the case is unresolved.

A status inquiry moves no money. An answer to an ordinary claim can ask for a fee or interest. Across linked claims for the same payment and purpose such a request is met at most once.

Keep every attempt and response. No answer leaves the case open.

## Instant inquiry sequence

For instant validation apply PRF-01. For the simulation use the status investigation purpose in EPC122-16 §2.8.1. Follow INS-16 in [[Instant-Transfers]]. Apply the outgoing inquiry sequence. A complete authenticated delivery log proving the original never arrived permits a formal non-delivery rejection with reason. An unavailable log cannot prove absence. Escalate missing history and retain uncertainty. A hop holding a valid original result immediately returns it. Otherwise forward along the recorded route. The separate lab evidence of availability must also reach the payer bank before it reports completion. At the destination retransmit the original result when known. Follow the same authority checks on cached and direct answers. A duplicate response has no new financial or notification effect. No answer leaves the case open. Use the local alert in [[Payment-Recovery]] without treating it as a scheme expiry.
