# Discovery review

The internal passage is a search anchor. E IDs identify external constraints or comparisons in [[Evidence-Search]]. Judgments are provisional until independently challenged under [[Blocker-Resolution]].

| Lead | Gap | Stage | Topic | Note | Exact passage fragment | Evidence | Assumption or question | Finding, exclusion or next action | State |
|---|---|---|---|---|---|---|---|---|---|
| D001 | G002 | internal | admission | Customer-Accounts | Decide available funds, limit capacity and reservation together | E040 E041 | Does admission already coordinate separate resources? | ACC-02 and the concurrency paragraph pair with ENT-05. Audit of the post-restoration branch is separate from simultaneous admission. | assessed |
| D002 | G002 | mechanism | reservation | Payment-Rules | Reserve funds and daily capacity together | E040 E041 E042 | Does lifting a funds hold necessarily clear every record? | The customer hold ends. Preserve bank cover. A separate pending counter is feasible but its effect is unresolved. | assessed |
| D003 | G002 | mechanism | identity | Message-Contracts | A fresh authorized intent needs a new key | E045 E032 | Is the second request a distinct order? | The draft replays an existing identity before checking limits. Equal amount and beneficiary alone cannot prove a retry. | assessed |
| D004 | G002 | mechanism | investigation | Instant-Transfers | After nine seconds without confirmation | E045 E002 | Can missing status become known before the next order? | An optional earlier inquiry may return formal non-delivery or a confirmation. No guaranteed completion time. | assessed |
| D005 | G002 | mechanism | settlement | Instant-Transfers | No delegation to infer availability from settlement | E041 E008 | Is settlement enough to close the original? | A settlement record alone cannot supply the missing beneficiary confirmation. | assessed |
| D006 | G002 | mechanism | reconciliation | Instant-Transfers | Track the case independently of notices and daily usage | E041 E045 | Does an open discrepancy imply pending usage? | Receipt of verified success may precede local settlement evidence. Keep case, result and balance separate. | assessed |
| D007 | G002 | mechanism | limits | Payment-Rules | With a daily limit, allow | E001 E039 | Is every subsequent amount exposed to the disagreement? | Compare both totals at the same effective cap. Only the interval in Q009 changes the arithmetic outcome. | assessed |
| D008 | G002 | mechanism | sequencing | Payment-Rules | Apply durable bank sequence across channels | E001 E039 | Which cap and result are known at receipt? | Use the same durable snapshot in both predictions. Later edits or replies cannot supply missing earlier knowledge. | assessed |
| D009 | G002 | mechanism | authority | Payment-Rules | explicit consent, current policy | E044 E001 | Is a pre-consent prompt equivalent to refusing an authorised order? | Separate the stages for review. A prompt cannot silently authorise refusal or extend a processing deadline. | assessed |
| D010 | G002 | reframe | amount | Delayed-Confirmation | €950 previously consumed | E001 E011 | Assume the first payment consumes all remaining headroom | Vary the confirmed base. With €900 confirmed and €50 unresolved, €50 fits both calculations, €50.01 differs and €100.01 exceeds both. | assessed |
| D011 | G002 | reframe | timing | Instant-Transfers | Still unresolved when restoration occurs | E045 E002 | Assume the original must stay unknown until the second decision | A verified result before the new order removes this uncertainty. A result afterward cannot justify an earlier inference. | assessed |
| D012 | G002 | reframe | independence | Message-Contracts | Concurrent identical submissions | E045 E039 | Assume every repeat uses fresh daily capacity | Only a separately identified intent reaches a new cap comparison. If identity evidence is unavailable the lab cannot classify the repeat. | assessed |
| D013 | G002 | reframe | scope | Payment-Rules | CUSTOMER pools | E046 E049 | Do two orders by one customer necessarily compete for the same limit? | Separate accounts can have independent capacity. A global instrument ceiling may apply separately. See Q011. | assessed |
| D014 | G002 | reframe | independence | Sepa-Instant-Country-Review | Both controls could bind | E055 E057 E058 E059 | Does a refused second order identify daily usage? | Vary cash and limit independently. Check any new reservation and the reason sequence before attributing refusal. | assessed |
| D015 | G014 | internal | liability | Ordinary-Transfers | Start liability assessment | E065 | Must trace await clearing? | Separate legal and operational cases | assessed |
| D016 | G014 | mechanism | reservation | Ordinary-Transfers | hold once | E069 | Is a hold still live? | Already consumed before dispatch | assessed |
| D017 | G014 | mechanism | identity | Message-Contracts | a retry | E078 | Can a retry be new? | Preserve original remedy identity | assessed |
| D018 | G014 | mechanism | sequencing | Customer-Accounts | Concurrency | E076 | Can booking lag? | Inspect separate posting status | assessed |
| D019 | G014 | mechanism | limits | Payment-Rules | bank ceiling | E068 | Can channel limits decide restoration? | Only an entry gate | assessed |
| D020 | G014 | mechanism | investigation | Payment-Recovery | one investigation | E065 | Must status precede trace? | Request trace independent of liability | assessed |
| D021 | G014 | mechanism | settlement | Ordinary-Transfers | Service settles | E070 E079 | Are all failures precommit? | Check actual service leg | assessed |
| D022 | G014 | mechanism | reconciliation | Ordinary-Transfers | bank exposure | E076 | Does refund prove reversal? | Keep payable until final evidence | assessed |
| D023 | G014 | mechanism | authority | Ordinary-Transfers | verified authority | E065 E123 E124 E127 E128 | Can subsequent proof authorize collection? | Compare a duplicate with a single due remedy. Require error, debt and authority separately | assessed |
| D024 | G014 | reframe | time | Ordinary-Transfers | A late report | E069 | Report delayed but credit timely? | Test actual bank credit independently of receipt | assessed |
| D026 | G014 | reframe | notice | Ordinary-Transfers | earliest known customer awareness | E065 E105 E107 E114 | Does the bank’s own alarm prove a claim or allow it to wait for one? | Vary notification and trace request separately at identical execution facts | assessed |
| D025 | G014 | reframe | prior credit | Ordinary-Transfers | Reuse any existing credit | E065 | What if restored before rejection? | Reconcile exposure without duplicate value | assessed |
| D027 | G003 | internal | balance | Customer-Accounts | Available falls | E145 | Does a hold transfer value? | No booked change | assessed |
| D028 | G003 | mechanism | reservation | Moroccan-Exchange-Controls | allocated on reservation | E134 | Does a refund restore capacity? | Preserve claim identity separately | assessed |
| D029 | G003 | mechanism | identity | Corridor-Cases | replay after credit | E145 | Does repeated advice mean new value? | Compare original journal before acting on duplicate | assessed |
| D030 | G003 | mechanism | sequencing | Moroccan-Exchange-Controls | serialize by durable | E134 | Concurrent returns or payments? | Allocate against one underlying right | assessed |
| D031 | G003 | mechanism | limits | Corridor-Cases | General advance ceiling | E134 | Can splitting change entitlement? | Aggregate on underlying import | assessed |
| D032 | G003 | mechanism | investigation | Payment-Recovery | Query FR | E145 | Is a reply proof of payment? | Require separate account evidence | assessed |
| D033 | G003 | mechanism | settlement | Corridor-Cases | Direct BE to MA settlement | E146 | Can rejection undo booking? | Require linked movement after settlement | assessed |
| D034 | G003 | mechanism | reconciliation | Correspondent-Operations | credit EUR suspense | E146 | Does receipt close the case? | Reconcile access and charges separately | assessed |
| D035 | G003 | mechanism | authority | Moroccan-Exchange-Controls | independent authority | E135 | Does cancellation permit collection? | Preserve separate decision | assessed |
| D036 | G003 | reframe | timing | Corridor-Cases | Friday FR credit | E134 | Shift advice without changing Friday receipt | Access and investigation clocks can diverge | assessed |
| D037 | G003 | reframe | pricing | Corridor-Cases | MAD 10 difference | E158 | Change only the FX price on return | Matched principal still leaves a difference | assessed |
| D040 | G004 | internal | balance | Customer-Accounts | Available falls | E181 | Does a hold transfer value? | No booked change | assessed |
| D041 | G004 | mechanism | reservation | Moroccan-Exchange-Controls | allocated on reservation | E170 | Does a refund restore capacity? | Preserve claim identity separately | assessed |
| D042 | G004 | mechanism | identity | Corridor-Cases | replay after credit | E181 | Does repeated advice mean new value? | Compare original journal before acting on duplicate | assessed |
| D043 | G004 | mechanism | sequencing | Moroccan-Exchange-Controls | serialize by durable | E170 | Concurrent returns or payments? | Allocate against one underlying right | assessed |
| D044 | G004 | mechanism | limits | Corridor-Cases | General advance ceiling | E170 | Can splitting change entitlement? | Aggregate on underlying import | assessed |
| D045 | G004 | mechanism | investigation | Payment-Recovery | Query FR | E181 | Is a reply proof of payment? | Require separate account evidence | assessed |
| D046 | G004 | mechanism | settlement | Corridor-Cases | Direct BE to MA settlement | E182 | Can rejection undo booking? | Require linked movement after settlement | assessed |
| D047 | G004 | mechanism | reconciliation | Correspondent-Operations | credit EUR suspense | E182 | Does receipt close the case? | Reconcile access and charges separately | assessed |
| D048 | G004 | mechanism | authority | Moroccan-Exchange-Controls | independent authority | E171 | Does cancellation permit collection? | Preserve separate decision | assessed |
| D049 | G004 | reframe | timing | Corridor-Cases | Friday FR credit | E170 | Shift advice without changing Friday receipt | Access and investigation clocks can diverge | assessed |
| D050 | G004 | reframe | pricing | Corridor-Cases | MAD 10 difference | E194 | Change only the FX price on return | Matched principal still leaves a difference | assessed |
| D051 | G007 | internal | control | Ledger-Coordination | durable order sequence | E217 | Can a queue decide? | Require the protected origin record | assessed |
| D052 | G007 | mechanism | reservation | Ledger-Coordination | Hold the full customer debit | E218 | Is release local proof of suppression? | Exclude every egress first | assessed |
| D053 | G007 | mechanism | identity | Bank-Adapter-Contract | durable deduplication | E217 | Is each delivery new? | Freeze operation and terms | assessed |
| D054 | G007 | mechanism | sequencing | Ledger-Coordination | Origin serializes | E214 | Can deletion win against an old worker? | Fence copied work | assessed |
| D055 | G007 | mechanism | limits | Ledger-Coordination | funding limits | E206 | Approval reserves FR funds? | Recheck liquidity on actual booking | assessed |
| D056 | G007 | mechanism | investigation | Ledger-Coordination | immediate inquiry | E208 | Does silence permit resend? | Trace original | assessed |
| D057 | G007 | mechanism | settlement | Ledger-Coordination | actual liquidity | E206 | Does readiness fund payment? | Require FR booking | assessed |
| D058 | G007 | mechanism | reconciliation | Ledger-Coordination | FR journal | E206 | Can local recovery erase funding? | Reconcile bank books separately | assessed |
| D059 | G007 | mechanism | authority | Ledger-Coordination | fresh authorization | E203 E204 | Does a changed order reuse authority? | Obtain new authority | assessed |
| D060 | G007 | reframe | worker | Ledger-Trials | copied payload | E217 | What if a lease ends while the worker sleeps? | Reject stale generation even for first delivery | assessed |
| D061 | G007 | reframe | withdrawal | Ledger-Trials | payer debit | E203 E204 | Can a later withdrawal matter after technical dispatch? | Preserve timely intake and independent exposure | assessed |
