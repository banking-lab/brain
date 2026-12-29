# Public traces for specification checks

Hand-authored examples, not execution logs. Compare to [[Verification-Model]] and [[Specification-Verification]]. Amounts in minor units. Opening values are booked amounts. Other holds stay intact. EUR principal is independent of the payer currency. Each event gives the payer's booked balance, own hold and available funds after that event. These observations assume intact authority and evidenced timing unless specifically varied.

| Trace | Payer | Opening | Other | EUR | History |
|---|---|---|---|---|---|
| instant-success | BE.EUR.customer | 20000 | 0 | 5000 | consent=20000,0,20000 reserve=20000,5000,15000 send=20000,5000,15000 settle=20000,5000,15000 debit=15000,0,15000 replay=15000,0,15000 |
| instant-release | BE.EUR.customer | 20000 | 3000 | 5000 | consent=20000,0,17000 reserve=20000,5000,12000 send=20000,5000,12000 release=20000,0,17000 replay=20000,0,17000 |
| instant-late | BE.EUR.customer | 20000 | 0 | 5000 | consent=20000,0,20000 reserve=20000,5000,15000 send=20000,5000,15000 settle=20000,5000,15000 release=20000,0,20000 late=20000,0,20000 replay=20000,0,20000 |
| ordinary-reject | BE.EUR.customer | 20000 | 0 | 5000 | consent=20000,0,20000 reserve=20000,5000,15000 debit=15000,0,15000 send=15000,0,15000 reject=20000,0,20000 replay=20000,0,20000 |
| ordinary-return | BE.EUR.customer | 20000 | 0 | 5000 | consent=20000,0,20000 reserve=20000,5000,15000 debit=15000,0,15000 send=15000,0,15000 remedy=20000,0,20000 settle=20000,0,20000 return=20000,0,20000 replay=20000,0,20000 |
| ordinary-credit | BE.EUR.customer | 20000 | 0 | 5000 | consent=20000,0,20000 reserve=20000,5000,15000 debit=15000,0,15000 send=15000,0,15000 settle=15000,0,15000 replay=15000,0,15000 |
| direct | FR.EUR.customer | 10000 | 0 | 10000 | consent=10000,0,10000 reserve=10000,10000,0 debit=0,0,0 send=0,0,0 apply=0,0,0 replay=0,0,0 |
| reverse | MA.MAD.customer | 200000 | 0 | 10000 | consent=200000,0,200000 reserve=200000,108000,92000 send=200000,108000,92000 settle=200000,108000,92000 debit=92000,0,92000 replay=92000,0,92000 |
| serial-in | BE.EUR.customer | 20000 | 0 | 10000 | consent=20000,0,20000 reserve=20000,10000,10000 send=20000,10000,10000 settle=20000,10000,10000 debit=10000,0,10000 park=10000,0,10000 resume=10000,0,10000 replay=10000,0,10000 |
| serial-reject | MA.MAD.customer | 200000 | 0 | 10000 | consent=200000,0,200000 reserve=200000,108000,92000 send=200000,108000,92000 reject=200000,108000,92000 release=200000,0,200000 replay=200000,0,200000 |
| serial-out | MA.MAD.customer | 200000 | 0 | 10000 | consent=200000,0,200000 reserve=200000,108000,92000 send=200000,108000,92000 settle=200000,108000,92000 debit=92000,0,92000 apply=92000,0,92000 replay=92000,0,92000 |

## Journal excerpts

Each line is one pair, with both amounts independently supplied. The ordinary-return example covers the payer bank only. The serial-in example assumes proof of funds sufficient for suspense before the separate application decision. Zero journal rows are expected on rejection before booking and on simple release.

| Entry | Trace | Event | Role | Debit | Amount | Credit | Amount |
|---|---|---|---|---|---|---|---|
| a | instant-success | settle | benefit | FR.EUR.asset | 5000 | FR.EUR.customer | 5000 |
| b | instant-success | debit | spend | BE.EUR.customer | 5000 | BE.EUR.asset | 5000 |
| c | instant-late | settle | benefit | FR.EUR.asset | 5000 | FR.EUR.customer | 5000 |
| d | instant-late | late | loss | BE.EUR.exposure | 5000 | BE.EUR.asset | 5000 |
| e | ordinary-reject | debit | charge | BE.EUR.customer | 5000 | BE.EUR.payable | 5000 |
| f | ordinary-reject | reject | correct | BE.EUR.payable | 5000 | BE.EUR.customer | 5000 |
| g | ordinary-return | debit | charge | BE.EUR.customer | 5000 | BE.EUR.payable | 5000 |
| h | ordinary-return | remedy | advance | BE.EUR.exposure | 5000 | BE.EUR.customer | 5000 |
| i | ordinary-return | settle | clear | BE.EUR.payable | 5000 | BE.EUR.asset | 5000 |
| j | ordinary-return | return | recover | BE.EUR.asset | 5000 | BE.EUR.exposure | 5000 |
| k | ordinary-credit | debit | charge | BE.EUR.customer | 5000 | BE.EUR.payable | 5000 |
| l | ordinary-credit | settle | clear | BE.EUR.payable | 5000 | BE.EUR.asset | 5000 |
| m | ordinary-credit | settle | benefit | FR.EUR.asset | 5000 | FR.EUR.customer | 5000 |
| n | direct | debit | fr-send | FR.EUR.customer | 10000 | FR.EUR.ma | 10000 |
| o | direct | apply | buy | MA.EUR.nostro | 10000 | MA.EUR.fx | 10000 |
| p | direct | apply | deliver | MA.MAD.fx | 108000 | MA.MAD.customer | 108000 |
| q | reverse | settle | fr-receive | FR.EUR.ma | 10000 | FR.EUR.customer | 10000 |
| r | reverse | debit | sell | MA.EUR.fx | 10000 | MA.EUR.nostro | 10000 |
| s | reverse | debit | collect | MA.MAD.customer | 108000 | MA.MAD.fx | 108000 |
| t | serial-in | settle | through | FR.EUR.be | 10000 | FR.EUR.ma | 10000 |
| u | serial-in | debit | origin | BE.EUR.customer | 10000 | BE.EUR.nostro | 10000 |
| v | serial-in | park | suspend | MA.EUR.nostro | 10000 | MA.EUR.suspense | 10000 |
| w | serial-in | resume | release-fx | MA.EUR.suspense | 10000 | MA.EUR.fx | 10000 |
| x | serial-in | resume | deliver | MA.MAD.fx | 108000 | MA.MAD.customer | 108000 |
| y | serial-out | settle | reverse-through | FR.EUR.ma | 10000 | FR.EUR.be | 10000 |
| z | serial-out | debit | sell | MA.EUR.fx | 10000 | MA.EUR.nostro | 10000 |
| aa | serial-out | debit | collect | MA.MAD.customer | 108000 | MA.MAD.fx | 108000 |
| ab | serial-out | apply | destination | BE.EUR.nostro | 10000 | BE.EUR.customer | 10000 |

## Time probes

Each row supplies an independent origin, event, unit, cutoff ordinal and results one tick before, exactly at and one tick after. For the ordinal anniversary compare the adjacent instants around the supplied anniversary. U means the observation interval straddles the cutoff or its bounds are absent. For credit the reference is the first instant outside D+1. A missed target never supplies a legal remedy by itself.

| Probe | Origin | Observation | Basis | Threshold | Before | At | After | Uncertain |
|---|---|---|---|---|---|---|---|---|
| result | payer-receipt | confirmation | ms | 10000 | in | in | out | U |
| access | payer-receipt | availability | ms | 10000 | in | in | out | U |
| clearing | rejection | reject-sent | banking-day | 1 | in | in | out | U |
| return | settlement | funds-sent | banking-day | 3 | in | in | out | U |
| credit | first-instant-after-D+1 | bank-credit | ms | 0 | in | out | out | U |
| quote | quote-issue | consent | ms | 60000 | in | out | out | U |
| export | performance | full-repatriation | day | 90 | in | in | out | U |
| sale | bank-receipt | sale | working-day | 3 | in | in | out | U |
| cancellation | funds-receipt | retransfer | anniversary | 1 | in | in | out | U |

## Operational controls for the original four walkthroughs

These public counterexamples challenge the draft. For each compare normal execution to the stated fault, then suppress the named evidence and require an inconclusive result. A proven duplicate always fails.

| Checks | Rules | Trigger | Expected evidence | Forbidden | Inconclusive if |
|---|---|---|---|---|---|
| outcome capacity proof audit | COR-03 | Whole €100 held for the FR payer then restart at zero free | Consume the authorised reservation once. Lookup returns original booking with immutable actor and hold reference | Require fresh capacity or make a second debit | No hold identity or matching order |
| outcome logging monitoring tracing proof | COR-05 | Drop FR advice and restart relay with no spans | Durable journal and delivery attempts linked to one investigation. Independent overdue alarm and original receipt retained | Claim usable funds or repeat settlement | FR journal or alert history absent |
| outcome privacy proof audit | FX-05 | Lose MA process between currency postings and deny an agent export | Before recovery neither currency pair commits. Record denied access and verify one complete pair per currency after replay | Commit one side or export raw party data | Either currency journal or authorisation record missing |

## Restart and observer examples

Each cell lists complete public order witnesses with the first branch expected by the reviewer. Attempt fields give physical attempt, operation, frozen terms and new posting or a dash. Retry paths here use the same authorised kind of request. Closed refers to the particular recovery task. A handoff keeps the outstanding duty visible.

| Orders | Histories |
|---|---|
| request-first | RAB=A ARB=A ABR=A RBA=B BRA=B BAR=B |
| first-proof | RAB=A ARB=A ABR=A RBA=B BRA=B BAR=B |

| Witness | Effects | Attempts | Recovery |
|---|---|---|---|
| restored-retry | restore inquiry | q1/P/v1/- q2/P/v1/- | start>query query>closed,escalated |
| withdrawal-review | retain review | - | start>escalated |
| before-delivery | intent work retain | s1/P/v1/- | start>trace trace>closed,escalated |
| repair-only | funded advice | a1/P/v1/- a2/P/v1/- | start>reconcile reconcile>closed,escalated |
| absent-advice | retain inquiry | - | start>escalated |

## Dispatch orders

| Orders | Histories |
|---|---|
| exclusive | RABC=A ARBC=A ABRC=A ABCR=A RACB=A ARCB=A ACRB=A ACBR=A RBAC=B BRAC=B BARC=B BACR=B RBCA=B BRCA=B BCRA=B BCAR=B RCAB=C CRAB=C CARB=C CABR=C RCBA=C CRBA=C CBRA=C CBAR=C |

| Witness | Effects | Attempts | Recovery |
|---|---|---|---|
| won | intent work retain | a/P/v1/F9 b/P/v1/- | start>lookup lookup>closed,escalated |
| stopped | tombstone release | - | start>closed,escalated |
| lost-reply | retain inquiry | a/P/v1/- | start>trace trace>escalated |
| disputed | retain review | - | start>escalated |

| Probe | Origin | Observation | Basis | Threshold | Before | At | After | Uncertain |
|---|---|---|---|---|---|---|---|---|
| preparation | authorization | dispatch-commit | ms | 30000 | in | out | out | U |

## Adjacent restart cuts

For recall-order A is recall intake and B is commitment. For debit-boundary A is effective withdrawal intake and B is payer debit. A later attempt cannot override the first branch. Treat legal effect as a supplied fact.

| Orders | Histories |
|---|---|
| recall-order | ABR=A BAR=B RAB=A RBA=B ARB=A BRA=B |
| debit-boundary | ARB=A BRA=B RAB=A ABR=A RBA=B BAR=B |

## Scope witnesses

Dates use the fixture's governing business date. Each observed value represents an independently checked binding for one proposition. The question mark means no reliable observation. Deliberate negatives keep the payload type constant.

| Record | Proposition | Date | Facts | Finding |
|---|---|---|---|---|
| inst-confirm | acceptance | 2026-12-29 | profile=Inst25 instrument=INST sender=payeePSP receiver=payeeCSM purpose=original status=group-ACCP original=O42 leg=L1 | supports |
| inst-impostor | acceptance | 2026-12-29 | profile=Inst25 instrument=INST sender=otherPSP receiver=payeeCSM purpose=original status=group-ACCP original=O42 leg=L1 | incompatible |
| inst-lost | acceptance | 2026-12-29 | profile=Inst25 instrument=INST sender=? receiver=payeeCSM purpose=original status=group-ACCP original=O42 leg=L1 | inconclusive |
| timeout-down | stop-reason | 2026-12-29 | profile=Inst25 direction=toPayee status=RJCT reason=TM01 original=O42 | supports |
| timeout-up | stop-reason | 2026-12-29 | profile=Inst25 direction=toPayer status=RJCT reason=TM01 original=O42 | incompatible |
| item-four | rejected-item | 2026-12-29 | profile=SCT25 issuer=service level=item item=P4 status=RJCT phase=before reason=valid | supports |
| batch-only | rejected-item | 2026-12-29 | profile=SCT25 issuer=service level=group item=? status=PART phase=before reason=? | incompatible |
| claim-answer | nonreceipt | 2026-12-29 | profile=SCT25 issuer=payeePSP type=camt.029 case=claim-N purpose=nonreceipt result=ACNR | supports |
| other-case | nonreceipt | 2026-12-29 | profile=SCT25 issuer=payeePSP type=camt.029 case=recall-R purpose=nonreceipt result=ACNR | incompatible |
| new-window | compatible | 2027-01-01 | service=demo original=v1 reply=v2 crosswalk=approved | supports |
| premature | compatible | 2026-12-31 | service=demo original=v1 reply=v2 crosswalk=approved | incompatible |
| missing-map | compatible | 2027-01-01 | service=demo original=v1 reply=v2 crosswalk=? | inconclusive |
| journal-fr | first-leg | 2026-12-29 | issuer=FR leg=BE-FR uetr=U42 role=account journal=F9 state=booked | supports |
| same-tracker | first-leg | 2026-12-29 | issuer=FR leg=FR-MA uetr=U42 role=account journal=F9 state=booked | incompatible |
| all-pages | file-proof | 2026-12-29 | account=FR-MA currency=EUR period=Dec revision=2 pages=complete opening=prior-close totals=matched | supports |
| lost-page | file-proof | 2026-12-29 | account=FR-MA currency=EUR period=Dec revision=2 pages=gap opening=prior-close totals=matched | incompatible |
| chain-proof | final-event | 2026-12-29 | chain=N1 genesis=G1 participant=FR service=coordination role=signer contract=C1 event=H7 receipt=success history=complete finality=confirmed | supports |
| tentative | final-event | 2026-12-29 | chain=N1 genesis=G1 participant=FR service=coordination role=signer contract=C1 event=H7 receipt=success history=complete finality=pending | incompatible |
| output-proved | cursor-proof | 2026-12-29 | partition=P2 position=41 prefix=complete operation=O42 evidence=bank-journal | supports |
| offset-only | cursor-proof | 2026-12-29 | partition=P2 position=41 prefix=complete operation=O42 evidence=broker | incompatible |
| confirmed-date | confirmed-change | 2026-12-29 | profile=SCT25 issuer=payeePSP type=camt.029 case=claim-V purpose=valueDate result=MODI | supports |
| awaiting-fee | confirmed-change | 2026-12-29 | profile=SCT25 issuer=payeePSP type=camt.029 case=claim-V purpose=valueDate result=ACVA | incompatible |

## Correspondent statements and unresolved items

Separate synthetic statements after all shown movements. Signed entries from the account holder's perspective. Each reference identifies a single leg in [[Verification-Model]]. Omit no pages. No other movement or overdraft. Cuts are independent.

| Close | Scope | Opening | Entries | Closing |
|---|---|---|---|---|
| in-ma | MA-FR-EUR-D1-v2 | 500 | I1:10000 | 10500 |
| in-be | BE-FR-EUR-D1-v1 | 10000 | I2:-10000 | 0 |
| out-ma | MA-FR-EUR-D2-v1 | 10100 | O1:-10000 | 100 |
| out-be | BE-FR-EUR-D2-v1 | 0 | O2:10000 | 10000 |
| local-fr | MA-FR-EUR-D3-v1 | 200 | F1:10000 | 10200 |
| local-ma | MA-FR-EUR-D4-v1 | 10000 | F2:-10000 | 0 |

| Amount | MAD centimes |
|---|---|
| below-half | 1080 |
| exact-half | 1081 |
| above-half | 1081 |
| dust-zero | blocked |
| dust-one | 1 |
| return-ticket | 107000 |

| Roster | Outstanding EUR cents |
|---|---|
| net-zero | K1:10000 K2:-10000 |
| partial-clear | K2:-10000 |
| fully-clear | - |
