# Independent verification model

Public review expectations, 29 December 2026. See [[Specification-Verification]] for grammar, evidence and exclusions. Each row below is an obligation for this finite review sample. No test here executes a transaction. I, O and C denote instant, ordinary and correspondent. X adds the expanded correspondent cases.

## Critical examples

Match a unique trigger and required observation in the same row. In structured examples verify rule ownership, expected evidence, forbidden action and uncertainty. The four earlier walkthroughs use their own three-column layout.

| Path | Set | Rule | Note | Trigger | Observation |
|---|---|---|---|---|---|
| confirm | I | INS-06 | Delayed-Confirmation | Definitive positive or rejection by 9,000 | Debit or lift hold once |
| equality | I | INS-14 | Delayed-Confirmation | Payer receives confirmed availability | €150 and €70 |
| timeout | I | INS-07 | Delayed-Confirmation | Still no usable confirmation at 10,000 | Immediately restore €200 |
| unrelated | I | INS-09 | Delayed-Confirmation | Unrelated €30 hold | €120 becomes €170 once |
| late | I | INS-08 | Delayed-Confirmation | After restoration receive settlement first | €200 and €70 |
| credit | I | INS-12 | Delayed-Confirmation | T at 23:59:55 | Last case breaches ten seconds |
| unapplied | I | INS-13 | Delayed-Confirmation | Service settles €50 but payee credit is absent | no increase in spendable recipient balance |
| query | I | REC-02 | Delayed-Confirmation | Crash after restoration decision | One unknown notice |
| instant-loss | I | REC-02 | Delayed-Confirmation | Drop all diagnostic spans | preserved case clock |
| dispatch | O | SCT-09 | Ordinary-Cases | Correct name but malformed IBAN | before send |
| unsent | O | SCT-03 | Ordinary-Cases | Crash after debit before delivery | €150 booked and available |
| reject | O | SCT-04 | Ordinary-Cases | ED05 rejection at last window | restore €200 once against payable |
| reject-send | O | SCT-11 | Ordinary-Cases | Final D+1 rejection | second within bound |
| return | O | SCT-12 | Ordinary-Cases | Closed destination after settlement | Voluntary case needs new transfer |
| timely | O | SCT-10 | Ordinary-Cases | Eligible payee bank credit at B minus | Only first timely |
| remedy | O | SCT-18 | Ordinary-Cases | €50 restored against exposure before answer | Payable ends zero |
| double | O | SCT-20 | Ordinary-Cases | Two original debits and a credit | Fail role counts |
| ordinary-loss | O | SCT-07 | Ordinary-Cases | Disable trace export just before B | One case and correlated attempts |
| withdrawal | O | SCT-03 | Ordinary-Cases | Drop the telemetry export between withdrawal | protected records |
| direct-in | C | R3 | Business-Specifications | FR → MA €100 at 10.80 | MA customer up MAD 1,080 |
| direct-out | C | R3 | Business-Specifications | MA → FR €100 at 10.80 | MA deposit at FR down €100 |
| advice | C | R4 | Business-Specifications | BE → MA €100 with advice lost | one credit on recovery |
| funding | C | R4 | Business-Specifications | MA → BE €100 with €99.99 | No BE credit or FR movement |
| exact | X | COR-03 | Corridor-Cases | FR payer with exactly €100 | zero booked and available |
| replay | X | COR-06 | Corridor-Cases | FR pays MA, then replay after credit | MA deposit €600 |
| export | X | MAD-04 | Corridor-Cases | BE pays MA exporter through FR | MA customer MAD 3,080 |
| import | X | MAD-02 | Corridor-Cases | MA pays FR for completed IT service | MA customer MAD 920 |
| serial | X | MAD-10 | Corridor-Cases | MA pays BE via FR | FR MA €400 and BE €600 |
| corridor-loss | X | MAD-10 | Corridor-Cases | Lose every span | Agent tool denial has zero postings |
| freeze | X | MAD-06 | Corridor-Cases | After funding add plausible MA list match | Restrict immediately |
| partial | X | MAD-09 | Corridor-Cases | Cancel €40 of outgoing €100 | €40 prompt recovery |
| service-clock | X | MAD-13 | Corridor-Cases | Day 90 full collection | availability is challenged immediately |
| reversal | X | MAD-15 | Corridor-Cases | Foreign bank confirms partial cancellation | no ordinary permission established |
| missing-data | X | MAD-14 | Corridor-Cases | FR forwards MA origin | detection, risk action and escalation |

## Independent paths and required posting roles

Ordered events include no-op replay and fault delivery. A suffix names one or more required journal roles. The order of separate banks within a single observation is not a distributed atomicity claim. For direct FR → MA the FR pair precedes INGA dispatch under [[European-Corridor]]. Serial send denotes the first INDA instruction. The paired MA legs must occur together. A confirmed late instant success can precede or follow settlement evidence. These paths exercise the settlement-first variant. The early remedy in the ordinary trace is a supplied decision.

| Sequence | Set | Path | Events |
|---|---|---|---|
| instant-success | I | confirm | consent reserve send settle:benefit debit:spend replay |
| instant-release | I | unrelated | consent reserve send release replay |
| instant-late | I | late | consent reserve send settle:benefit release late:loss replay |
| ordinary-reject | O | reject | consent reserve debit:charge send reject:correct replay |
| ordinary-return | O | remedy | consent reserve debit:charge send remedy:advance settle:clear return:recover replay |
| ordinary-credit | O | timely | consent reserve debit:charge send settle:clear,benefit replay |
| direct | C | direct-in | consent reserve debit:fr-send send apply:buy,deliver replay |
| reverse | C | direct-out | consent reserve send settle:fr-receive debit:sell,collect replay |
| serial-in | C | advice | consent reserve send settle:through debit:origin park:suspend resume:release-fx,deliver replay |
| serial-reject | C | funding | consent reserve send reject release replay |
| serial-out | X | serial | consent reserve send settle:reverse-through debit:sell,collect apply:destination replay |

## Independent double entries

Each account is bank.currency.name. One unit is the ordered EUR principal in cents. MAD values use the exact scenario quote of 10.80. The role identifies the original intent and leg. Settlement service internals and capital balances remain outside these customer and respondent book excerpts.

| Role | Debit | Credit |
|---|---|---|
| spend | BE.EUR.customer | BE.EUR.asset |
| benefit | FR.EUR.asset | FR.EUR.customer |
| loss | BE.EUR.exposure | BE.EUR.asset |
| charge | BE.EUR.customer | BE.EUR.payable |
| correct | BE.EUR.payable | BE.EUR.customer |
| advance | BE.EUR.exposure | BE.EUR.customer |
| clear | BE.EUR.payable | BE.EUR.asset |
| recover | BE.EUR.asset | BE.EUR.exposure |
| fr-send | FR.EUR.customer | FR.EUR.ma |
| fr-receive | FR.EUR.ma | FR.EUR.customer |
| through | FR.EUR.be | FR.EUR.ma |
| reverse-through | FR.EUR.ma | FR.EUR.be |
| origin | BE.EUR.customer | BE.EUR.nostro |
| destination | BE.EUR.nostro | BE.EUR.customer |
| suspend | MA.EUR.nostro | MA.EUR.suspense |
| release-fx | MA.EUR.suspense | MA.EUR.fx |
| buy | MA.EUR.nostro | MA.EUR.fx |
| deliver | MA.MAD.fx | MA.MAD.customer |
| sell | MA.EUR.fx | MA.EUR.nostro |
| collect | MA.MAD.customer | MA.MAD.fx |

## Decision partitions

Finite, disjoint and exhaustive over the declared values. A star accepts any value on that axis. Precedence is expressed by the partition itself. No row order tie-break. The corridor permission test precedes any new movement. A freeze applies independently and does not erase funded value.

| Gate | Set | Axes | Outcomes |
|---|---|---|---|
| expiry | I | result=positive,negative,none,conflict hold=live,restored | complete cancel restore exposure close investigate restore-investigate |
| recovery | O | stage=unsettled,settled,credited prior=yes,no | correct clear return recover new-order |
| eligibility | C | blocked=yes,no permission=yes,no,unknown evidence=complete,missing | block review pass |
| access | X | freeze=yes,no proof=matched,missing clearance=yes,no | restrict investigate apply |

| Branch | Gate | Match | Outcome |
|---|---|---|---|
| one | expiry | positive live | complete |
| two | expiry | negative live | cancel |
| three | expiry | none live | restore |
| four | expiry | positive restored | exposure |
| five | expiry | negative restored | close |
| six | expiry | none restored | investigate |
| seven | expiry | conflict live | restore-investigate |
| conflict-closed | expiry | conflict restored | investigate |
| eight | recovery | unsettled no | correct |
| nine | recovery | unsettled yes | clear |
| ten | recovery | settled no | return |
| eleven | recovery | settled yes | recover |
| twelve | recovery | credited * | new-order |
| thirteen | eligibility | yes * * | block |
| fourteen | eligibility | no no * | block |
| fifteen | eligibility | no unknown * | review |
| sixteen | eligibility | no yes missing | review |
| seventeen | eligibility | no yes complete | pass |
| eighteen | access | yes * * | restrict |
| nineteen | access | no missing * | investigate |
| twenty | access | no matched no | investigate |
| twenty-one | access | no matched yes | apply |

## Independent decisions

Order matters only for the vector below. Enumerate the last axis fastest. At instant expiry with conflicting evidence and an outstanding hold, restore immediately and investigate. Here cancel means release that reservation on definitive rejection. Ordinary recovery assumes an adjudicated failure or a voluntary repayment after usable credit. Prior means a prior remedy. An explicit denial blocks. Unknown scope goes to review. These are observations under the stated facts, never new legal triggers.

| Oracle | Results in Cartesian order |
|---|---|
| expiry | complete exposure cancel close restore investigate restore-investigate investigate |
| recovery | clear correct recover return new-order new-order |
| eligibility | block block block block block block pass review block block review review |
| access | restrict restrict restrict restrict apply investigate investigate investigate |

## Clocks

Anniversary equality here is a synthetic comparison only. Require an independently established calendar and cutoff before applying it. Each obligation has its own origin, unit and boundary. Compare the observed event with the limit relative to that origin. Times are synthetic and use integer millisecond or supplied calendar ordinals. Values for business days are already counted under a supplied applicable calendar. Missing calendar or receipt is unknown. No calendar conversion or decision on a disputed trigger is implied.

| Clock | Set | Rule | Start | Stop | Unit | Limit | Test | Rule text |
|---|---|---|---|---|---|---|---|---|
| result | I | INS-07 | payer-receipt | confirmation | ms | 10000 | inclusive | T + 10,000 ms |
| access | I | INS-12 | payer-receipt | availability | ms | 10000 | inclusive | within 10,000 ms |
| clearing | O | SCT-11 | rejection | reject-sent | banking-day | 1 | inclusive | next banking business day after rejection |
| return | O | SCT-12 | settlement | funds-sent | banking-day | 3 | inclusive | three banking business days after settlement |
| credit | O | SCT-10 | first-instant-after-D+1 | bank-credit | ms | 0 | exclusive | by end of D+1 |
| quote | C | FX-03 | quote-issue | consent | ms | 60000 | exclusive | excluding expiry |
| export | X | MAD-13 | performance | full-repatriation | day | 90 | inclusive | 90 days from performance |
| sale | X | MAD-13 | bank-receipt | sale | working-day | 3 | inclusive | three working days following bank receipt |
| cancellation | X | MAD-15 | funds-receipt | retransfer | anniversary | 1 | inclusive | one year from receipt |

## Authority and cross-document checks

Only the cited limb is compared. A rule-level reference is insufficient unless its public observation carries the named source and locator. A changed edition requires renewed manual review. The checks cannot establish interpretation.

| Claim | Path | Source | Locator in observation | Required wording in rule |
|---|---|---|---|---|
| restore | timeout | S051 | Art 5a(5) | Immediately restore the account |
| usable | credit | S051 | Art 5a(4)(c–d) | Immediately make funds usable |
| original | dispatch | S160 | CT‑01.02–03 | before sending |
| refusal | reject-send | S160 | CT‑01.03R | before settlement |
| reversal | return | S160 | CT‑01.04R | Return and original funds together |
| bank-credit | timely | S077 | Arts 83 and 87 | Immediately make funds available |
| repatriation | service-clock | S066 | arts 22 and 97 | from performance |
| authority | reversal | S066 | arts 13–14 | one year from receipt |
| wire | missing-data | S270 | arts 11–13 | intermediary information |

| Link | Set | First | Required phrase | Second | Required phrase |
|---|---|---|---|---|---|
| restoration | I | INS-07 | state absent this payment | INS-09 | Lift only this hold once |
| late-success | I | INS-08 | No automatic customer debit | ACC-06 | After timeout restoration |
| execution | O | SCT-09 | before sending | SCT-03 | then release one durable pacs.008 |
| rejection | O | SCT-11 | before settlement | SCT-04 | recredit deposit |
| compensation | O | SCT-18 | instead of paying twice | SCT-04 | once |
| valuation | C | FX-03 | agreed rate | FX-05 | both currency pairs atomically |
| idempotence | C | COR-04 | Never rebook | COR-03 | no existing journal |
| hold | X | ACC-02 | booked stays unchanged | COR-03 | consume that exact hold atomically |
| access | X | MAD-13 | remains open | COR-05 | immediate access escalation |

## Boundary faults

Each named observation is required separately. Shared examples may support several boundaries only through their identified evidence. Controls use protected evidence. These are design checks only.

| Fault | Set | Boundary | Path | Required checks | Expected signal | Forbidden fragment | Missing fragment |
|---|---|---|---|---|---|---|---|
| timer | I | payer | instant-loss | logging monitoring tracing audit privacy proof | health alert | Delay restoration | Trusted clock |
| restart | I | inquiry | query | inquiry recovery proof | same ID across attempts | second initial query | Durable case |
| absent-credit | I | payee | unapplied | proof | funded pending | Claim completion | Payee ledger |
| intake | O | origin | withdrawal | logging monitoring tracing audit privacy proof | protected records | disclose the instruction | Protected intake |
| alarm | O | inquiry | ordinary-loss | logging monitoring tracing audit privacy proof | Alarm on monitoring loss | resend value | Clock bound |
| cut | O | clearing | reject | sequence proof recovery | historical alarm | erase alert | noncommitment |
| no-availability | O | payee | timely | deadline authority | immediate availability | Shift availability | spendability |
| retry | X | correspondent | exact | capacity sequence proof | Replay reads that booking | rebook | hold owner |
| report | X | agent | corridor-loss | logging monitoring tracing audit privacy proof | one correction | resend funds | protected log |
| restriction | X | compliance | freeze | deadline inquiry privacy | notify concurrently | Return frozen funds | list version |
| forwarding | X | intermediary | missing-data | consent proof | risk action | Drop fields | Forwarded record |
| balance | C | origin | own-hold | capacity proof audit | original booking | second debit | hold identity |
| relay | C | correspondent | lost-advice | logging monitoring tracing proof | one investigation | repeat settlement | FR journal |
| fx | C | beneficiary | incomplete-fx | privacy proof audit | neither currency | raw party data | currency journal |

## Further public obligations

These rows use the same path columns as above. The control examples are in [[Public-Traces]].

| Path | Set | Rule | Note | Trigger | Observation |
|---|---|---|---|---|---|
| own-hold | C | COR-03 | Public-Traces | Whole €100 held | original booking |
| lost-advice | C | COR-05 | Public-Traces | Drop FR advice | one investigation |
| incomplete-fx | C | FX-05 | Public-Traces | Lose MA process | neither currency |

## Competing observations

The letters in each Race follow the order of the outcome columns. The result is the first authoritative branch, even if later evidence changes the final position. R marks restart after a crash at that cut. See [[History-Review]]. No inference about legal order from worker clocks.

| Path | Set | Rule | Note | Trigger | Observation |
|---|---|---|---|---|---|
| competing | O | SCT-03 | Ordinary-Cases | swap durable order | Preserve actual request arrival |
| statement | X | COR-05 | Corridor-Cases | Friday FR credit | Confirmed incoming €100 held in suspense |
| repair-advice | X | COR-04 | Corridor-Cases | Request missing journal | Restore advice only |

| Race | Path | Events | A | B |
|---|---|---|---|---|
| request-first | competing | AB | Withdrawal first blocks dispatch | Dispatch first preserves one original |
| first-proof | late | AB | First order books discrepancy | Reverse order shows pending exposure |

| Boundary | Path | Outcome | Offered | Required | Attempts/postings | Posting reference |
|---|---|---|---|---|---|---|
| restored-retry | query | restore | durable dedup query | durable dedup query | 2/0 | - |
| withdrawal-review | competing | review | durable intake | intake durable | 0/0 | - |
| before-delivery | unsent | commit | durable dedup query | durable query | 1/0 | - |
| repair-only | repair-advice | repair | statement dedup | statement dedup | 2/0 | - |
| absent-advice | lost-advice | unknown | query durable | query | 0/0 | - |

D is the dispatch decision, W the withdrawal gate. F is FR credit, A INGA dispatch. S is settlement evidence and P late positive evidence. The validity sets describe the specific proposition under test, such as whether dispatch preceded withdrawal. They do not exclude the other order from the product.

| Causal | Path | Events | Known edges | Orders supporting proposition | Finding |
|---|---|---|---|---|---|
| unordered | competing | DW | - | DW | inconclusive |
| intake-first | competing | DW | W<D | DW | violation |
| cycle | competing | DW | W<D D<W | DW | conflict |
| direct-order | direct-in | FA | F<A | FA | supported |
| both-safe | late | SP | - | SP PS | supported |

## Exclusive dispatch

A is a valid committed dispatch, B an effective pre-commit stop and C the expiry boundary. Each symbol is an attempt against the same version. If C comes before A the latter attempt is too late. At equality C precedes A. R denotes loss of the worker after the preceding durable prefix. The projection assumes the next worker restarts before the next listed event. The uncertain cut is separate.

| Path | Set | Rule | Note | Trigger | Observation |
|---|---|---|---|---|---|
| guard | D | DLT-07 | Ledger-Trials | Bind one version | invalidate stale approval |
| election | D | DLT-08 | Ledger-Trials | Race dispatch | one terminal decision |
| strict | D | DLT-09 | Ledger-Trials | Final approval at | Equality and later block dispatch |
| copy | D | ADP-04 | Ledger-Trials | Pause worker | Zero egress |
| blind | D | DLT-10 | Ledger-Trials | Commit at 29,999 | query original by stable ID |
| funded-stop | D | DLT-10 | Ledger-Trials | Withdrawal between | Late advice preserves exposure |
| late-authority | D | DLT-13 | Ledger-Trials | Vary FR liquidity | Verify recipient access separately |
| alarm-owner | D | DLT-14 | Ledger-Trials | Lose advice and alarm | Escalate once |
| handoff | D | DLT-08 | Ledger-Trials | Lose every span during failover | one decision |
| repeat | D | ADP-05 | Ledger-Trials | Same opaque identity | Quarantine changed terms |
| version | D | ADP-06 | Ledger-Trials | Revoke participant version | Pause new coordination |

| Race | Path | Events | A | B | C |
|---|---|---|---|---|---|
| exclusive | election | ABC | Dispatch first preserves intent and work | Stop first seals every exit | Expiry first seals every exit |

| Boundary | Path | Outcome | Offered | Required | Attempts/postings | Posting reference |
|---|---|---|---|---|---|---|
| won | election | commit | atomic fence dedup lookup | atomic fence lookup dedup | 2/1 | F9 |
| stopped | copy | suppress | fence seal | fence seal | 0/0 | - |
| lost-reply | blind | unknown | durable lookup | durable lookup | 1/0 | - |
| disputed | funded-stop | review | intake control | intake control | 0/0 | - |

| Causal | Path | Events | Known edges | Orders supporting proposition | Finding |
|---|---|---|---|---|---|
| expiry-equal | strict | AC | C<A | AC | violation |
| lost-decision | blind | AB | - | AB | inconclusive |
| stale-send | copy | AB | B<A | AB | violation |

| Clock | Set | Rule | Start | Stop | Unit | Limit | Test | Rule text |
|---|---|---|---|---|---|---|---|---|
| preparation | D | DLT-06 | authorization | dispatch-commit | ms | 30000 | exclusive | T + 30,000 |

| Link | Set | First | Required phrase | Second | Required phrase |
|---|---|---|---|---|---|
| worker | D | DLT-08 | exact outgoing work | ADP-04 | current generation |
| authority-stop | D | DLT-10 | missing receipt cannot authorise | MAD-07 | actual debit |
| advice-proof | D | DLT-13 | without customer debit or customer FX | MAD-07 | actual debit |
| recovery-clock | D | DLT-14 | 60 seconds | REC-03 | Query FR |

| Fault | Set | Boundary | Path | Required checks | Expected signal | Forbidden fragment | Missing fragment |
|---|---|---|---|---|---|---|---|
| stale | D | gateway | copy | proof recovery | record denial | copied payload | egress roster |
| ambiguous | D | receiver | blind | proof inquiry | Stop automatic retry | release by timeout | dedup horizon |
| denied | D | agent | handoff | logging monitoring tracing audit privacy proof | monitor-loss alert | agent override | Observer heartbeat |
| recovery-owner | D | operator | alarm-owner | monitoring deadline | original due time | silently close | case owner |

## Adjacent recovery obligations

| Path | Set | Rule | Note | Trigger | Observation |
|---|---|---|---|---|---|
| service-replay | I | CLR-06 | Delayed-Confirmation | Service commits, acknowledgement lost | original settlement ID |
| notice-replay | I | INS-11 | Delayed-Confirmation | at 10,001 then replay | Duplicate adds none |
| original-reference | D | MSG-02 | Delayed-Confirmation | Two channels submit the same key | No time-based reset |
| expired-quote | D | MSG-02 | Delayed-Confirmation | Replay a BE to MA order | Both mutations conflict |
| opposed | O | SCT-04 | Ordinary-Cases | Receive settlement and matched rejection | Quarantine contradiction immediately |
| recall-race | O | SCT-19 | Ordinary-Cases | Race Recall with commit | Positive requires reverse settlement |
| sealed-payable | O | SCT-03 | Ordinary-Cases | proves no instruction can leave | Reverse payable to deposit once |
| debit-order | X | MAD-07 | Corridor-Cases | Effective MA withdrawal before debit | post EUR unresolved outflow |
| later-price | X | MAD-09 | Corridor-Cases | Applied inbound €100 duplicate | pending allocation under G004 |

| Race | Path | Events | A | B |
|---|---|---|---|---|
| recall-order | recall-race | AB | Before commit require proven cancellation | After commit match case and reason |
| debit-boundary | debit-order | AB | Release unrestricted hold | After debit open recovery instead |

## Scope of proof

For each proposition compare the recorded observations in [[Public-Traces]]. These local review intervals limit a fixture, never the validity of law or the lifetime of a claim. Start is inclusive and stop exclusive. A match supports only the named proposition. Incompatibility rejects its use for that proposition. Missing evidence is inconclusive. Neither outcome determines the fate of funds. See [[Message-Audit]].

| Path | Set | Rule | Note | Trigger | Observation |
|---|---|---|---|---|---|
| issuer-control | P | MSG-04 | Delayed-Confirmation | wrong-issuer positive | Malformed evidence quarantined |

| Proposition | Path | Start | Stop | Only supported fact | Required dimensions |
|---|---|---|---|---|---|
| acceptance | issuer-control | 2026-09-30 | 2027-01-01 | Payee bank acceptance reported to its service | profile=Inst25 instrument=INST sender=payeePSP receiver=payeeCSM purpose=original status=group-ACCP original=O42 leg=L1 |

## Message and adapter evidence

M concerns message authority. A extends the message scope across interfaces. Keep mandatory evidence in protected records even when diagnostic sampling is disabled.

| Path | Set | Rule | Note | Trigger | Observation |
|---|---|---|---|---|---|
| route-check | M | MSG-09 | Message-Trials | Same pacs.008.001.08 | One authorised route or quarantine |
| relay-check | M | MSG-09 | Message-Trials | Authorized relay | ACK records transport only |
| version-check | M | MSG-09 | Message-Trials | Delayed reply after | No crosswalk means review |
| timeline | M | MSG-09 | Message-Trials | Compare EPC and Swift | November 2029 Tracker cancellation |
| retired-date | M | MSG-09 | Message-Trials | Replay the withdrawn | Enforce current information duties |
| service-leg | M | MSG-09 | Message-Trials | Keep UETR across FR | One FR journal |
| no-cover | M | MSG-09 | Message-Trials | Offer separate CORE | Neither is a supported serial continuation |
| restricted | M | MSG-09 | Message-Trials | Lose spans and duplicate | denied disclosure |
| original-name | M | PRF-01 | Delayed-Confirmation | Group ACCP with INST | Quarantine the latter two |
| reason-route | M | PRF-01 | Delayed-Confirmation | Same TM01 | only toward beneficiary |
| reminder | M | MSG-05 | Delayed-Confirmation | Replay a pacs.028 | Investigate the wrong reference |
| revoked-role | M | MSG-04 | Delayed-Confirmation | Replay an unchanged message | Deny disclosure |
| item-identity | M | PRF-02 | Ordinary-Cases | External batch has PART | Isolate the unsupported batch |
| resolution | M | MSG-06 | Ordinary-Cases | Same camt.029 family | Match case and resolution separately |
| report-owner | M | MSG-08 | Corridor-Cases | Pending then booked | Keep beneficiary access separate |
| lost-offset | A | ADP-07 | Message-Trials | Store broker offset | One role despite two sources |
| external-output | A | ADP-07 | Message-Trials | Crash between financial effect | independently recorded effect |
| hidden-debit | A | ADP-07 | Message-Trials | Import balanced statement | role count fails |
| pages | A | ADP-01 | Ledger-Trials | Opening €500 | Halt at the missing page |
| backfill | A | ADP-03 | Ledger-Trials | Lost subscription | open inquiry on finality conflict |
| disconnected | A | ADP-07 | Message-Trials | Disconnect after tentative | Stop on a different finalized hash |
| agent-repair | A | ADP-07 | Message-Trials | Operator and agent resume | one recovery owner |

| Link | Set | First | Required phrase | Second | Required phrase |
|---|---|---|---|---|---|
| distinct-roles | M | MSG-01 | authenticated sender and receiver | MSG-04 | authorised result issuer |
| case-binding | M | MSG-05 | cancellation reference | MSG-06 | Match the resolution |
| item-binding | M | PRF-02 | group PART | MSG-04 | status level |
| reverse-leg | M | MSG-07 | separate reverse funding | MSG-08 | usable funds |
| durable-output | A | ADP-05 | durable work request | ADP-07 | independent checkpoint |
| event-proof | A | ADP-03 | approved finality | ADP-07 | complete source range |

| Claim | Path | Source | Locator in observation | Required wording in rule |
|---|---|---|---|---|
| instant-direction | reason-route | S068 | §2.2 | Only TM01 toward |
| ordinary-part | item-identity | S067 | §2.3 | group PART |
| epc-timing | timeline | S315 | 29 October | Cross-profile receipt |
| swift-timing | timeline | S316 | pp6–7 | Cross-profile receipt |
| external-position | external-output | S321 | delivery semantics | complete source range |

| Fault | Set | Boundary | Path | Required checks | Expected signal | Forbidden fragment | Missing fragment |
|---|---|---|---|---|---|---|---|
| relay-wrong | M | issuer | relay-check | proof deadline inquiry | Quarantine forgery | debit again | Issuer chain |
| denied-query | M | agent | restricted | logging monitoring tracing audit privacy proof | Independent monitor | raw parties | heartbeat |
| unlisted | M | file | item-identity | proof recovery | correct reason and phase | accept the unlisted | File manifest |
| missing-page | A | importer | pages | proof recovery | Pending stays separate | fill a gap | complete page roster |
| removed-log | A | ledger | disconnected | proof recovery | No final effect | Reverse bank funds | Trusted checkpoint |
| lost-reply-bank | A | remote | lost-offset | sequence proof inquiry | Query primary | debit twice | Source range |
| revoked-agent | A | agent | agent-repair | logging monitoring tracing audit privacy proof | Deny stale permission | leak payload | frozen roster |

| Proposition | Path | Start | Stop | Only supported fact | Required dimensions |
|---|---|---|---|---|---|
| stop-reason | reason-route | 2026-09-30 | 2027-01-01 | Beneficiary-facing timeout message | profile=Inst25 direction=toPayee status=RJCT reason=TM01 original=O42 |
| rejected-item | item-identity | 2026-09-30 | 2027-01-01 | Rejection for the comparison item | profile=SCT25 issuer=service level=item item=P4 status=RJCT phase=before reason=valid |
| nonreceipt | resolution | 2026-09-30 | 2027-01-01 | Accepted non-receipt claim | profile=SCT25 issuer=payeePSP type=camt.029 case=claim-N purpose=nonreceipt result=ACNR |
| compatible | version-check | 2027-01-01 | 2027-02-01 | Fictional cross-version reply | service=demo original=v1 reply=v2 crosswalk=approved |
| first-leg | service-leg | 2026-12-01 | 2027-01-01 | FR correspondent booking | issuer=FR leg=BE-FR uetr=U42 role=account journal=F9 state=booked |
| file-proof | pages | 2026-12-01 | 2027-01-01 | One complete statement | account=FR-MA currency=EUR period=Dec revision=2 pages=complete opening=prior-close totals=matched |
| final-event | backfill | 2026-12-01 | 2027-01-01 | Eligible participant event only | chain=N1 genesis=G1 participant=FR service=coordination role=signer contract=C1 event=H7 receipt=success history=complete finality=confirmed |
| cursor-proof | external-output | 2026-12-01 | 2027-01-01 | Completed external effect | partition=P2 position=41 prefix=complete operation=O42 evidence=bank-journal |
| confirmed-change | resolution | 2026-09-30 | 2027-01-01 | Confirmed value-date response | profile=SCT25 issuer=payeePSP type=camt.029 case=claim-V purpose=valueDate result=MODI |

## Required counterexamples

Hold every other dimension fixed. A dash means none. The date column is independent of observed facts.

| Contrast | Proposition | Conflicting | Unknown | Date |
|---|---|---|---|---|
| inst-impostor | acceptance | sender | - | in |
| inst-lost | acceptance | - | sender | in |
| timeout-up | stop-reason | direction | - | in |
| batch-only | rejected-item | level status | item reason | in |
| other-case | nonreceipt | case | - | in |
| premature | compatible | - | - | before |
| missing-map | compatible | - | crosswalk | in |
| same-tracker | first-leg | leg | - | in |
| lost-page | file-proof | pages | - | in |
| tentative | final-event | finality | - | in |
| offset-only | cursor-proof | evidence | - | in |
| awaiting-fee | confirmed-change | result | - | in |

## Independent book controls

Use [[Book-Review]]. Scope fixes owner, servicer, currency, cut and revision. Use a separate fixture per trace.

| Pair | Trace | Asset | Liability | Prior close | Scope | Item |
|---|---|---|---|---|---|---|
| in-ma | serial-in | MA.EUR.nostro | FR.EUR.ma | 500 | MA-FR-EUR-D1-v2 | I1 |
| in-be | serial-in | BE.EUR.nostro | FR.EUR.be | 10000 | BE-FR-EUR-D1-v1 | I2 |
| out-ma | serial-out | MA.EUR.nostro | FR.EUR.ma | 10100 | MA-FR-EUR-D2-v1 | O1 |
| out-be | serial-out | BE.EUR.nostro | FR.EUR.be | 0 | BE-FR-EUR-D2-v1 | O2 |
| local-fr | direct | MA.EUR.nostro | FR.EUR.ma | 200 | MA-FR-EUR-D3-v1 | F1 |
| local-ma | reverse | MA.EUR.nostro | FR.EUR.ma | 10000 | MA-FR-EUR-D4-v1 | F2 |

| Ticket | EUR cents | MAD per EUR |
|---|---|---|
| below-half | 100 | 10.8049 |
| exact-half | 100 | 10.8050 |
| above-half | 100 | 10.8051 |
| dust-zero | 1 | 0.49 |
| dust-one | 1 | 0.50 |
| return-ticket | 10000 | 10.70 |

| Outstanding | Unresolved references and signed minor units |
|---|---|
| net-zero | K1:10000 K2:-10000 |
| partial-clear | K2:-10000 |
| fully-clear | - |

| Path | Group | Rule | Note | Trigger | Expected |
|---|---|---|---|---|---|
| local-post | B | BKS-01 | Book-Cases | Eligible local payer | Recipient booked €60 |
| clearing-post | B | BKS-01 | Book-Cases | Service positions | Recover advice only |
| remedy-post | B | BKS-01 | Book-Cases | Ordinary debit €50 | One customer remedy |
| scope-cut | B | BKS-02 | Book-Cases | One statement file | Preserve the gap |
| mirrors | B | BKS-02 | Book-Cases | Repeat €100 | Release EUR suspense once |
| paired-fx | B | BKS-03 | Book-Cases | crash between local pairs | Both local pairs or neither |
| price-diff | B | BKS-03 | Book-Cases | separately evidenced return | Keep differences open |
| net-zero-open | B | BKS-04 | Book-Cases | Opposite €100 | only K2 with unchanged age |
| roll-close | B | BKS-04 | Book-Cases | Correction arrives | Preserve earlier revision |
| book-access | B | BKS-04 | Book-Cases | Revoke agent | Independent roster detects loss |
| frozen-after-send | B | ACC-10 | Lifecycle-Cases | Asset freeze at 2 s, valid success | €50 contested |
| closed-then-rejected | B | ACC-11 | Lifecycle-Cases | The payer closes, then clearing rejects | €50 named obligation once |
| frozen-payable | B | ACC-10 | Lifecycle-Cases | already debited and queued unfunded | with €50 payable |
| frozen-payee | B | ACC-12 | Lifecycle-Cases | Instant €50 from BE to a frozen FR payee | holds €50 exposure |
| closed-frozen | B | ACC-13 | Lifecycle-Cases | gives one month's notice | stay frozen after closure |
| lost-signatory | B | CFG-06 | Lifecycle-Cases | A signatory validly authorises | order continues once |
| restricted-roster | B | BKS-05 | Book-Cases | €50 contested after an asset freeze | Independent roster finds the missing item |

| Claim | Path | Source | Locator | Assertion |
|---|---|---|---|---|
| cash-cut | scope-cut | S324 | A.2 | account, currency and statement cut |
| fx-final | scope-cut | S323 | §20.30 | Require item allocation |
| atomic-leg | paired-fx | S325 | Currency Exchange | both local currency pairs |
| aging | net-zero-open | S326 | pp55–57 | Preserve each outstanding item |

| Fault | Group | Boundary | Path | Checks | Signal | Forbidden | Missing |
|---|---|---|---|---|---|---|---|
| late-close | B | cut | roll-close | proof deadline | recompute affected openings | Rewrite original | Cut uncertainty |
| book-owner | B | access | book-access | logging monitoring tracing audit privacy proof | Deny stale task | self-approve | Independent access |
| parked | B | recovery | mirrors | sequence recovery | Quarantine wrong reference | Credit again | Missing FR journal |
