# Payment mesh

The owner approved the three-bank topology and France’s dual role on 2026-12-28. See [[Decision-Log]]. The processing rules, service choices and examples below are proposals. All accounts, users, banks, permissions and middleware are local simulations. No institution connects to a real payment network.

See [[Payment-Rules]] for proposed eligibility conditions, thresholds, examples and remaining decisions.

## What the customer buys

A customer selects a source account, beneficiary name and account, amount, currency, purpose and speed. Before authorization show the bank, destination, expected debit, recipient amount or estimate, fees, exchange quote and expiry if applicable, expected delivery window and verification warnings. Record the authorized terms. Material changes require a fresh decision. Give the customer one reference for tracking, investigation and recovery.

BE and FR serve EUR accounts. MA serves ordinary MAD customer accounts in these examples. Its EUR nostro at FR is a bank asset. Customer EUR and convertible accounts require separate eligibility review and stay outside the proposed slice. Assume BE and FR participate in both SEPA products. For the examples, prefund both EUR correspondent accounts at FR and allow no overdrafts. Participation, permissions and liquidity must be initialized independently.

## Six directions

| Payer → payee | Messages and route | Where the interbank value moves |
|---|---|---|
| BE → FR | Ordinary SCT via scheduled clearing or SCT Inst via instant settlement | Debit BE and credit FR on the selected settlement service. |
| FR → BE | Same two choices, with roles reversed | Debit FR and credit BE on that service. |
| FR → MA | Direct Swift-style instruction | FR credits MA's EUR account at FR against the French payer's debit. |
| MA → FR | Direct Swift-style instruction | FR debits MA's EUR account under mandate and credits the French payee. |
| BE → MA | Serial Swift-style BE → FR → MA | FR debits BE's EUR account and credits MA's EUR account in one journal. |
| MA → BE | Serial Swift-style MA → FR → BE | FR debits MA's EUR account and credits BE's EUR account in one journal. |

### Why go through France?

In the approved topology, BE and MA have no direct settlement account with each other. Both have EUR accounts at FR. France is therefore required for funding in both directions under this arrangement. Geography and Swift do not require a French intermediary. A different correspondent agreement could change the path.

```mermaid
flowchart LR
    BE[Belgian bank] <--> SCT[Ordinary EUR clearing and settlement]
    SCT <--> FR[French bank]
    BE <--> INST[Instant EUR settlement]
    INST <--> FR
    BE <-->|Swift messages| DESK[French correspondent desk]
    DESK <-->|Swift messages| MA[Moroccan bank]
    DESK ---|Part of| FR
```

For a €100 payment with no fees, start each direction independently from the same snapshot. These are the balances on FR's books.

| Scenario | BE deposit at FR | MA deposit at FR | Total |
|---|---|---|---|
| Start | €500 | €300 | €800 |
| BE pays MA | €400 | €400 | €800 |
| MA pays BE | €600 | €200 | €800 |

FR earns no fee in this example. Neither a French retail account nor a SEPA service participates in these two routes. If FR is unavailable before dispatch, show the route as unavailable. If its response is missing after dispatch, ask FR for the booked entry before taking further action.

A local transfer within one bank stays on its own books. Route by the account-serving institutions, currency, service, reachability and authorization. Reject an unsupported service before dispatch. Offer a new quote if the user wants another service. Never silently downgrade instant, send a Moroccan account through SCT, or retry a pending order on another route.

## Simulated services and records

| Service | Responsibility and evidence |
|---|---|
| Directory | Version bank identifiers, account destinations, scheme reachability, currencies, correspondent mandates, service hours and cut-offs. Save the chosen route with the order. |
| Payee verification | Exchange name and account checks between BE and FR before authorization per [[European-Credit-Transfers]]. Store result, warning and payer decision. Changing the beneficiary invalidates the check. |
| Ordinary clearing | Check each instruction, group by execution window, route to EUR settlement, record per-item results and forward settled items. Queue insufficient liquidity to the configured cut-off then reject unsettled items. |
| Instant settlement | Reserve sending bank liquidity, request recipient acceptance and atomically move the reserved value on timely acceptance. Release on rejection or expiry. Issue separate results to each bank. No overnight queue. |
| Swift-style messaging | Check permitted sender, destination and message profile, assign delivery attempts and relay status by UETR. Inject delay, loss or duplication independently of bank postings. This service holds no money. |
| FR correspondent desk | Check mandate and available balance, post the EUR journal, issue account evidence and forward customer details. A retry after booking resumes delivery only. |
| Each bank | Own customer authorization, holds, entries, available balance, statements, FX, investigations and notifications. No cross-bank database access. |
| Judge | Read independent histories under [[Independent-Judge]]. Compare order, messages, settlement and customer availability. Keep private checks outside this vault. |

Use separate prefunded balances for ordinary and instant settlement. Record starting liquidity and both sides of every movement. This simplifies STEP2 and TIPS. A single simulated clock drives elapsed time, business calendars and delivery faults. Record occurrence and receipt times separately. A delivery fault cannot change a committed journal.

## Three public walkthroughs

### BE → FR ordinary, EUR 50

1. On a working Monday before cut-off, the payer checks the recipient, authorizes and reserves €50 of €200. Available balance becomes €150 and booked balance remains €200.
2. On D BE converts the hold to a €50 debit against outgoing payable, then submits pacs.008. Clearing accepts the item. At settlement the service moves €50 from BE to FR with one reference. BE clears the payable against its settlement asset.
3. FR receives the settled item and makes €50 available to its customer, taking €20 to €70. Reconcile both bank statements to the settlement reference. If FR instead discovers a closed account, book the incoming value to suspense and initiate a linked return under [[European-Credit-Transfers]]. Credit the payer back once returned funds arrive.

### FR → BE instant, EUR 50

Use the same starting customer amounts with roles swapped. At receipt reserve customer funds and request instant settlement. The service reserves FR liquidity. BE validates and responds positively, the service settles, BE makes funds available and FR finalizes the debit on receiving success. Save each timestamp and both confirmations. Apply the 5, 7, 9 and 10 second rules in [[European-Credit-Transfers]]. For a lost reply see [[Delayed-Confirmation]].

### BE → MA via FR, EUR 100 paid out in MAD

Assume zero fees, the fictional service export in [[Moroccan-Exchange-Controls]] and a fictional rate of 10.80 MAD per EUR locked by MA on authorization. Start BE's customer at €200, the BE and MA deposits at FR at €500 and €300, and the MA customer at MAD 20. Each row below describes a balanced local journal, with intermediate reservations omitted.

| Book | Debit | Credit |
|---|---|---|
| BE | Payer deposit liability €100 | BE nostro asset at FR €100 |
| FR | Deposit liability to BE €100 | Deposit liability to MA €100 |
| MA, EUR | MA nostro asset at FR €100 | EUR FX position €100 |
| MA, MAD | MAD FX position MAD 1,080 | Payee deposit liability MAD 1,080 |

BE reserves before sending. FR books once after checking funds. BE finalizes against the account evidence. MA matches the forwarded instruction to that evidence before conversion and credit. End balances are €100 for the payer, €400 in each correspondent deposit and MAD 1,100 for the recipient. The two FR deposits still total €800. Reconcile per currency, never by adding EUR and MAD. Treasury hedging and revaluation are outside this example.

For MA → BE, require the outbound purpose and documents in [[Moroccan-Exchange-Controls]]. For a €100 invoice at the same fictional rate, reserve MAD 1,080, check MA has €100 at FR, reverse the direction of both FX positions and move €100 from MA to BE at FR. BE credits €100 once. If FR has booked but delivery fails, investigate the booked leg and resend the advice under the original payment identity.

## What an operator may conclude

Track customer order, bank processing, message delivery, settlement, recipient availability and recovery separately. Show the last verified event, its source and time, the unresolved question and the next permitted action. See [[Payment-Messages]] for correlation. Only report completion with evidence of the recipient outcome. A subsequent return has its own history.

| Situation | Observable outcome | Forbidden effect |
|---|---|---|
| Missing mandate, expired quote, required document absent or insufficient customer funds | Explain refusal, review or requote before dispatch | No money movement or silent change of terms |
| Customer retries or network redelivers | Same order or message result, separate attempt record | No second reservation, debit, FX trade or credit |
| Rejection before settlement | Verify reason and posting state. Release only intact holds. For an ordinary booked debit verify one linked recredit or reuse a prior remedy under SCT-04 and SCT-18 in [[Ordinary-Transfers]] | No interbank settlement, second credit or release of a consumed hold |
| FR has booked but MA has no matched advice | Show funding and access separately. Investigate immediately, recognise proven incoming value once and flag any access delay under [[Moroccan-Exchange-Controls]] | No second FR movement, speculative credit or claim of failure |
| Recall denied or return pending | Show original result and separate recovery status | No promise of refund or deletion of history |
| Apparent success | One authorized set of balanced entries, required notices and recipient availability | No unrelated account changes, hidden duplicate or compensating refund masking a duplicate |

For **every** row and walkthrough, missing required observations make the affected check inconclusive. A proven forbidden effect fails even if other records are missing. An operator seeing an unknown result must not resubmit. Use an inquiry first. Reconcile open holds, unmatched entries, late messages and returns at the end of each run.

## Choices for the owner

Start with BE → FR ordinary and instant using the same €50 order, then add the FR correspondent and reverse the three-bank transfer. Review the proposed policies in [[Business-Specifications]] and decide whether cover payments or OCT Inst warrant a second phase. These decisions precede technology selection.
