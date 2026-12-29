# Correspondent account operations

Draft for owner review · 2026-12-28 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Apply R3 and R4. [[Decision-Log]] fixes FR's role. [[Correspondent-Payments]] explains the model. The proposed first service uses serial or direct pacs.008, one EUR principal, no cover, overdraft, fee or netting. Service is continuously available in the lab unless a fault is scheduled.

| Rule | Condition at FR | Required action |
|---|---|---|
| COR-01 | Customer order authorized, MA checks complete, valid quote and authorized instruction | Match sender, destination, UETR, amount, mandate and expected deposit owners. A network acknowledgment alone authorizes no posting. |
| COR-02 | Sender deposit (FR customer on direct outward) available EUR below required principal | Reject before booking. Record funding reason. Origin releases only on definitive failure. |
| COR-03 | Funds sufficient and no existing journal for this transfer | Lock the affected balances and book the applicable pair below together. Preserve the outcome before issuing advice. |
| COR-04 | Identical instruction arrives again | Return existing result. Recover missing delivery from the original journal. Never rebook. Changed economics under the same identity require investigation. |
| COR-05 | Advice or account evidence missing at destination | Hold the case open. Ask FR for the missing evidence. Block speculative conversion and credit. Apply immediate access escalation in [[Moroccan-Exchange-Controls]] even before the inquiry alarm. |
| COR-06 | Current authority and access checks pass and both records agree on reference, parties, value date, currency and amount | Apply or verify one beneficiary credit with [[Foreign-Exchange]] where relevant. Notify origin of final availability. |

| Direction | FR debit | FR credit |
|---|---|---|
| BE → MA | BE deposit | MA deposit |
| MA → BE | MA deposit | BE deposit |
| FR → MA | FR payer deposit | MA deposit |
| MA → FR | MA deposit | FR recipient deposit if eligible, otherwise suspense after booking |

On a direct FR customer leg, use FR's own journal as account evidence. BE as sender debits the customer liability and credits its FR nostro asset on confirmation. BE as recipient debits its FR nostro and credits the customer. For MA use the paired currency journals in [[Foreign-Exchange]]. If funds are proven received but cannot be applied, debit the incoming asset and credit EUR suspense once. On resolution debit suspense instead of recognizing the asset again. No unilateral reversal of FR's entry.

**Funding boundaries.** For a €100 send, €99.99 available fails, €100 leaves zero and €100.01 leaves €0.01. A €300 booked deposit with €250 reserved has only €50 available. Two simultaneous €100 instructions against €150 produce one booking and one rejection in FR acceptance order. Missing mandate evidence requires review even with ample funds. Compare the original and mirrored entries from [[Payment-Mesh]].
See [[Exception-Comparison]] for the limits of reusing other products’ recovery procedures. No new reversal authority follows.
