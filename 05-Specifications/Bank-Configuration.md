# Bank configuration and participation

Draft for owner review · 2026-12-28 · Apply the shared evidence and failure rules in [[Business-Specifications]].

[[Decision-Log]] fixes the institutions and correspondent topology. This proposed starting configuration is fictional. No real identifier or network registration is needed.

| Bank | Customer currency | Products | Services and time zone |
|---|---|---|---|
| BE | EUR | Local, SCT, SCT Inst, international | Ordinary and instant EUR settlement accounts, EUR deposit at FR, Europe/Brussels |
| FR | EUR | Local, SCT, SCT Inst, international | Ordinary and instant EUR settlement accounts, servicer of BE and MA deposits, Europe/Paris |
| MA | MAD | Local, international | EUR deposit at FR, quote provider, Africa/Casablanca |

Each configuration has a version, bank, effective interval, permitted accounts, send and receive flags per product, directory entries, hours, currency, channel permissions, connected services and mandates. Store timestamps in UTC milliseconds. Use the bank zone for business dates. Freeze the time-zone data version in each run.

| Rule | Condition | Required decision and example |
|---|---|---|
| CFG-01 | Exactly one effective version at the decision time | Include start and exclude end. For a change at 12:00, 11:59:59.999 uses the old version, 12:00 uses the new. Missing or overlapping versions yield REVIEW. |
| CFG-02 | Sender enabled, recipient enabled, both on the same service and link operational | Allow route evaluation. Disabling FR instant receipt only blocks incoming instant orders to FR. Ordinary SCT remains independently available. |
| CFG-03 | A required permission is explicitly denied or service is down | Denied mandate yields FORBIDDEN. Outage yields ROUTE_UNAVAILABLE. Missing mandate evidence yields REVIEW. No alternate correspondent. |
| CFG-04 | Configuration changes between quote and dispatch | Recheck at authorization and immediately before dispatch. Changed customer terms require fresh consent. Lost route or product eligibility before send cancels an unsent reservation. An account restriction follows ACC-09 and a lost customer authority CFG-06. After send, retain the original route and investigate. |
| CFG-05 | A user switches banks | Require a session issued by the selected bank and a local account entitlement. A BE customer cannot use a BE session at FR even with the same display name. Apply the authority matrix below before every action. |

### Experimental instant profiles

For the comparison in [[Decision-Log]], select an explicit fictional run and payer bank. Only a local isolated simulation with synthetic data may load these records. Reject a live destination, missing isolation, unrecognized value or ambiguous selection before any reservation or dispatch. Record REVIEW with the reason. Never infer a profile from a country, recipient, channel or correspondent. There is no default.

| Setting | Run | Bank | Profile version | Scope | Variant |
|---|---|---|---|---|---|
| K001 | Compare | FR | FR-A | ACCOUNT | RETAIN |
| K001 | Compare | BE | BE-A | CUSTOMER | RELEASE |
| K001 | Swap | FR | FR-B | ACCOUNT | RELEASE |
| K001 | Swap | BE | BE-B | CUSTOMER | RETAIN |

Each run uses fresh state. Pin the payer profile and scope for the entire run, including restart, midnight and replay. Within the profile the customer can still change the limit under [[Payment-Rules]]. Store the selected profile, actual limit version and original daily bucket on each order. A version change requires a fresh run. Lost evidence after dispatch must never delay restoration or create a new debit. Preserve the case, report an inconclusive comparison and stop new affected admissions pending review.

Record both configuration versions, affected direction and decision. Configuration changes alone produce no payment messages or journals. An outage flag is a fault scenario. It cannot be used as an ordinary instant service calendar. See [[European-Credit-Transfers]].
## Shared authority for direct orders

Draft for all three fictional banks across local, ordinary, instant and correspondent orders. Separate permissions are checked at the acting bank. Supplier banks can act only on authenticated interbank instructions within their own role. See [[Payment-Control-Evidence]] for the difference between user consent, a business mandate and an operator grant.

| Actor | Allowed | Refused |
|---|---|---|
| Locally entitled holder | Set a supported personal limit, authorize own order, stop before submission, inspect own order and account, ask for a withdrawal, trace, recall or inquiry about an own payment and report a payment that they did not order | Direct journals, other customers’ orders or unilateral reversal |
| Local operator assigned to case | Read case evidence, request a permitted linked inquiry, propose a finding on the case or confirm one that another operator proposed, and escalate | Consent, limit edit, collection, write-off, manual journal and confirming an own proposal |
| Authenticated payment service | Apply recorded transitions in its own bank | Customer consent, access to another bank’s private ledger |
| Foreign session or unassigned operator | No order or case access | Lookup, change or dispatch |

An action that the table does not list is refused, unless another rule names who may take it. Accepting a request only records it, gives it an owner and gives no right to the money. The rule that owns the request decides the answer. If no rule covers it for that product, the holder is told so at once. A report of a payment that the holder did not order is always recorded and investigated.

A case is assigned when it opens to the operator whom the bank declared for that kind of case. Each operator who is sent an alert about the case is assigned to it at that moment, and whoever acknowledges the alert becomes its owner. The owner can at once add another authorised operator, for example to confirm a finding. All need a current operator grant at that bank, and assignment gives only the rights in the table. It ends when the case closes or the bank withdraws it. Neither an alert nor the case owner can renew an assignment that the bank withdrew. Only the bank can. If nobody qualifies, the case stays open and escalates.

At each action check bank, current session, account or assigned case, action and current grant version together. Record the subject, scope, action, version, decision and time without revealing protected data. Deny expired, missing or revoked rights before revealing history. A session at the intermediary confers no authority over a correspondent customer. Never combine privileges across roles to approve an order. No delegated, emergency or manual financial override is modeled. For authority that changes after an order or task has started, use CFG-06 and CFG-07 in [[Account-Lifecycle]].

Before accepting direct electronic orders require a successful simulated payer authorization bound to the account, amount, currency, beneficiary and terms. A login or a verification match alone is insufficient. Keep authentication outcome and consent evidence separate. In the direct remote euro scenario require evidence of strong authentication linked to amount and payee. No exemption or live credential is modeled. A changed amount or payee invalidates the prior proof for the new request. One authorization supports one order identity. A new order needs a new authorization even with the same terms. A retry of the same order does not. Recheck the applicable withdrawal boundary in [[Payment-Rules]]. A stopped draft, lookup or denied action cannot post or dispatch. If the evaluator cannot read the grant or authorization history, the affected verdict is inconclusive.
## Ordinary service boundary

Use ENT-08 through ENT-10 in [[Payment-Rules]] and the disclosed calendar in [[Ordinary-Transfers]]. Bank product limits and cut-offs require applicable terms. The customer chooses service and consent. The operator supplies settlement windows. A delivery fault can vary independently of a decision. No G002 profile, liability switch or automatic product substitution applies to R1.
