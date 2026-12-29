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
