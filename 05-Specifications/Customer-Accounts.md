# Customer accounts and reservations

Draft for owner review · 2026-12-28 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Local ledger proposal for each bank. Only a holder, or a person whose power for the holder is recorded under [[Account-Mandates]], can initiate a customer order in this slice. Only a locally assigned case operator may inquire under [[Bank-Configuration]]. A customer cannot post directly to a settlement, correspondent or FX account. ACC-01 in [[Payment-Entry]] says when the state of the source account stops a new order. It holds for every product.

| Rule | Condition | Result |
|---|---|---|
| ACC-02 | Active source and full debit ≤ booked balance less active holds and any amount that is set apart | Reserve once. Available falls, booked stays unchanged. No overdraft. |
| ACC-03 | Insufficient available amount | INSUFFICIENT_FUNDS. Never partially reserve. |
| ACC-04 | Local accounts active, distinct and eligible | In one balanced entry debit payer deposit liability and credit recipient deposit liability. Reject identical accounts. No external message. |
| ACC-05 | Definitive failure before booking | Release the matching hold once. A restricted or closed account follows ACC-26. Repeated failure changes nothing. A missing reply follows [[Payment-Recovery]]. |
| ACC-06 | Authoritative success with outstanding hold | Replace the hold with the final debit in one local transaction. If the account was restricted after sending follow ACC-10. After timeout restoration follow [[Instant-Transfers]] instead. |
| ACC-07 | Recipient closed or blocked for credits | Refuse local or instant before acceptance. A freeze that still permits crediting follows ACC-27. After ordinary settlement use [[Ordinary-Transfers]]. After FR booking use [[Correspondent-Operations]]. |

If an account is restricted or closed, or a person loses authority, while an order is outstanding, use [[Account-Lifecycle]]. If the holder dies, loses capacity or becomes insolvent, or the bank ends the account, [[Account-Holder-Events]] prevails over any conflicting rule.

For ordinary transfers see [[Ordinary-Transfers]] for consumption at pre-send debit. No hold remains to convert on settlement.

**Set apart.** An amount is set apart if a recorded restriction covers it or could cover it, or if it is contested. How much that is stands in the drafts of [[Account-Lifecycle]]. As long as they are not approved, an assigned person decides the amount and records it. Until then an order that meets such a restriction goes to REVIEW, and nothing is held.

**Journal convention.** Debit a deposit liability to reduce a customer balance. Credit a bank asset to reduce it. Each bank balances each currency separately. Keep an immutable journal reference linking order, leg and posting role. Each role books once per leg. A hold is separate from the journal. Corrections get linked entries.

**Concurrency.** Process orders sharing a balance or spending limit in durable acceptance sequence. Decide available funds, limit capacity and reservation together. A crash either records all three effects or none. On restart read the recorded result before resuming. Duplicate requests use [[Payment-Messages]].

**Example.** With €200 booked and €40 already held, €160 can be reserved and €160.01 cannot. Two simultaneous €100 requests with different keys leave €60 available after the first. The second fails. For a hold-to-settlement product, if the first settles, €100 is booked and €40 still held. If that product fails with the hold intact, €200 stays booked and €160 becomes available. For ordinary SCT the first debit instead leaves €100 booked and €60 available. A definitive clearing rejection restores €200 booked and €160 available through one linked credit, reusing any prior remedy. Capture each balance and hold transition. No unrelated hold may move.
