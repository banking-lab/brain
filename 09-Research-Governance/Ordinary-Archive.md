# Ordinary SCT draft research archive

2026-12-29 · G001 and G008 at draft closure. See [[Ordinary-Audit]] and [[Ordinary-Evidence]]. Preserve these IDs and the conditions of review. The incomplete convention and policy assessments below describe the wider questions that were never decided. A new operational study requires fresh evidence. X002 was designed only. The challenge covered draft traceability at the research revisions below, before archival. It did not attest to a build or policy.

- G001 f97ccf31eaae2b0e96957a81f71156bf8f207d36d1ec37b6cf570b04566a0706. Independent challenge agent tested D027 and D028 against a posted debit and timely credit reported late. SCT-04, SCT-07 and SCT-18 retained alert history and prevented duplicate credit.
- G008 9263abc054ab1107b8106e8bc8556f0274ab70b3c0063ebc851d5393e898c538. The same reviewer challenged D030 and D031 with invalid retry scale and simultaneous funding and cap failure. ENT-08 through ENT-10 distinguish those outcomes.

Editorial clarifications after challenge apply to P032 and P041, which bound the fictional scope without claiming uniqueness, P043 which compares different issuers and P035 and P044 which concern the EU baseline only.

## Knowledge Gaps

| Gap | Affected rules | Open issue and consequence | Evidence needed to close |
|---|---|---|---|
| G001 | SCT-03 SCT-07 CLR-02 | What happens when a rejection at the final clearing window arrives after the overdue timer? An operator could both release and escalate. | Order evidence and public traces for rejection, missing status and delayed response at the deadline. |
| G008 | R1 | Amount checks and refusal priority live in unnumbered prose. Changing a source may leave them out of a narrow rule review. | Index the affected thresholds and show equality and one-unit failures as explicit cases. |

## Blocker Register

| Gap | Class | Blocks | Scope | Evidence state | Stop criterion | Reopen or change route when | Work that can continue | Author |
|---|---|---|---|---|---|---|---|---|
| G001 | scheme | research specification validation | Ordinary final-window rejection versus overdue timer | incomplete | Inspect applicable reject and window timing clauses and operator ordering | Obtain documented clock and rejection precedence or identify a local tie break | Draft competing event traces | Codex |
| G008 | convention | specification validation | Ordinary transfer field thresholds and refusal priority | incomplete | Map each field constraint and distinguish product refusal priorities | A rule and boundary examples exist for every operative threshold | Index existing prose and prepare example inputs | Codex |

## Evidence Search

| Entry | Gap | Layer | State | Source | Checked | Issuer | Clause or search path | Applicable scope | Finding and limits |
|---|---|---|---|---|---|---|---|---|---|
| E080 | G001 | law | context | S077 | 2026-12-29 | EU | Arts 78–89 | Direct electronic EUR | D+1 credit and separate liability |
| E081 | G001 | guidance | context | S164 | 2026-12-29 | Banque de France | Délai | Classic | Receipt clock |
| E082 | G001 | scheme | context | S160 | 2026-12-29 | EPC | CT‑01.03 and .03R | Ordinary | Debit precedes send. Reject transmission can follow D+1 |
| E083 | G001 | operator | context | S161 | 2026-12-29 | EBA CLEARING | Key features | CGS | Queue optimisation, no lab timer |
| E084 | G001 | standard | context | S176 | 2026-12-29 | EPC | §3 ED05 | Interbank | Reject for failed bank funding, action per SLA |
| E085 | G001 | bank | context | S172 | 2026-12-29 | Belfius | Ordinary execution | BE retail | Before 20:00 case |
| E086 | G001 | bank | context | S173 | 2026-12-29 | ING | Annahmefrist | DE retail | 18:00 threshold |
| E087 | G001 | law | option:K016 | S077 | 2026-12-29 | EU | Art 78(1) | Payer bank | May set cut-off near day end subject to applicable rules |
| E088 | G001 | bank | context | S166 | 2026-12-29 | BoursoBank | Friday example | FR retail | Receipt visibility only |
| E089 | G001 | implementation | context | S163 | 2026-12-29 | Oracle | Accounting queue | SCT 14.7.5 | Separate booking state |
| E090 | G008 | law | context | S077 | 2026-12-29 | EU | Art 79 | Direct | Constraints on refusal |
| E091 | G008 | guidance | context | S164 | 2026-12-29 | Banque de France | Plafond | Classic | Online limits |
| E092 | G008 | scheme | option:K018 | S160 | 2026-12-29 | EPC | §2.5 | Originator | Product risk limits permitted within scheme |
| E093 | G008 | operator | context | S161 | 2026-12-29 | EBA CLEARING | CGS | Settlement | Interbank liquidity independent |
| E094 | G008 | standard | context | S067 | 2026-12-29 | EPC | p.22 2.19 | Interbank amount | Two fractional digits and inclusive range |
| E095 | G008 | bank | context | S097 | 2026-12-28 | Belfius | Digital payments | BE retail | Aggregate payment controls |
| E096 | G008 | bank | context | S174 | 2026-12-29 | BoursoBank | Transfer cap | FR retail | Per-account default |
| E097 | G008 | implementation | context | S075 | 2026-12-28 | Solaris | Transfer reference | Ordinary | Retry identity, no proof of first refusal |
| E098 | G008 | scheme | context | S160 | 2026-12-29 | EPC | CT‑01.02 | Origin | Instruction validation separate from field check |
| E099 | G008 | bank | context | S184 | 2026-12-29 | Bank of Ireland | §4.6 | IE digital | Bank per-transfer and daily ceilings |
| E100 | G008 | bank | context | S096 | 2026-12-28 | Banque Populaire Occitane | Clause c | FR retail | Adjustable limits including ordinary |
| E101 | G008 | implementation | searched | - | 2026-12-29 | GitHub | SEPA credit transfer validation 999999999.99 amount tests insufficient funds | Public source and integration tests | Invoice QR field check excluded. No paired payer decision in results |

## Configuration Review

| Setting | Gap | Role | Class | Decision and scope | Evidence | Alternatives or constraint | Observable test | Forbidden effect | Inconclusive if |
|---|---|---|---|---|---|---|---|---|---|
| K015 | G001 | primary | implementation | Q015 Local overdue alarm ordering | E082 E083 | Final proof before or after alarm | Replay B and B plus 1 ms | No double credit | Missing arrival history |
| K016 | G001 | related | bank | Payer bank near-close cut-off | E087 | Set near-close time / no discretionary cut-off | Compare placement after threshold | No implied CSM time | Terms unknown |
| K017 | G008 | primary | implementation | Q016 Local priority between invalid scale and inadequate funds | E094 E097 | Validate scale first or funds first | €1.001 without funds | No rounding | Lost scale |
| K018 | G008 | related | bank | Product risk ceiling | E092 | Applicable cap / no additional product cap | Change only cap at equality | No bypass of field | Contract missing |
| K019 | G008 | related | customer | Service selection and consent | E090 E098 | Authorize or stop | Stop before hold | No automatic switch | Consent missing |
| K020 | G008 | related | contract | Customer lower limits where offered | E099 E100 | Adjust within agreement | Compare lower cap with unchanged bank cap | No universal entitlement | Terms missing |

## Market Comparison

| Comparison | Gap | Setting | Evidence | Jurisdiction and channel | Product | Trigger | Outcome | What the document establishes or leaves open |
|---|---|---|---|---|---|---|---|---|
| M028 | G001 | K015 | E085 | BE retail | same | different | silent | Cut-off only |
| M029 | G001 | K015 | E086 | DE retail | same | different | silent | No alarm order |
| M030 | G001 | K015 | E088 | FR retail | same | different | silent | No bank arrival trace |
| M031 | G001 | K016 | E085 | BE retail | same | same | documented | Before 20:00 execution |
| M032 | G001 | K016 | E086 | DE retail | same | same | documented | 18:00 on working days |
| M033 | G008 | K017 | E095 | BE digital | unclear | different | silent | No paired failures |
| M034 | G008 | K017 | E096 | FR accounts | unclear | different | silent | No paired failures |
| M035 | G008 | K018 | E095 | BE digital | unclear | different | documented | Aggregate, not ordinary per-order cap |
| M036 | G008 | K018 | E096 | FR accounts | unclear | unclear | documented | General per-account setting |
| M037 | G008 | K017 | E099 | IE 365 | same | different | silent | Multiple caps without first-error rule |
| M038 | G008 | K017 | E100 | FR remote | same | different | silent | No combined validation |
| M039 | G008 | K018 | E099 | IE 365 | same | same | documented | Bank per-order ceiling distinct from lower customer limit |
| M040 | G008 | K018 | E100 | FR remote | same | different | documented | Customer-adjustable scope alone cannot establish bank risk cap |

## Discovery Review

| Lead | Gap | Stage | Topic | Note | Exact passage fragment | Evidence | Assumption or question | Finding, exclusion or next action | State |
|---|---|---|---|---|---|---|---|---|---|
| D026 | G001 | internal | time | Business-Specifications | arrivals before deadlines | E082 | Is alarm independent? | Reuse arrival rule | assessed |
| D027 | G001 | reframe | posting | Ordinary-Transfers | outgoing payable | E082 | Hold still available? | Recredit after debit | assessed |
| D028 | G001 | reframe | proof | Ordinary-Transfers | A late report | E080 | Can proof arrive late for timely credit? | Preserve alert separately | assessed |
| D029 | G008 | internal | priority | Payment-Rules | first blocking reason | E094 | Are thresholds visible? | Index exact first failure | assessed |
| D030 | G008 | reframe | scale | Payment-Rules | invalid scale | E094 | Can 1.000 hide scale? | Compare lexical invalidity | assessed |
| D031 | G008 | reframe | gate | Payment-Rules | BANK_LIMIT | E092 | Is the cap the field? | Separate scope and reason | assessed |
| D032 | G001 | mechanism | reservation | Customer-Accounts | Reserve once | E080 E082 E083 E089 | Can reservation decide this event? | Debit consumes hold before reject | assessed |
| D040 | G008 | mechanism | reservation | Customer-Accounts | Reserve once | E090 E093 E094 E097 | Can reservation decide this event? | Amount failure precedes reservation | assessed |
| D033 | G001 | mechanism | identity | Message-Contracts | a retry | E080 E082 E083 E089 | Can identity decide this event? | No new send on late result | assessed |
| D041 | G008 | mechanism | identity | Message-Contracts | a retry | E090 E093 E094 E097 | Can identity decide this event? | Distinguish invalid scale before retry | assessed |
| D034 | G001 | mechanism | sequencing | Customer-Accounts | Concurrency | E080 E082 E083 E089 | Can sequencing decide this event? | Durable order at equality | assessed |
| D042 | G008 | mechanism | sequencing | Customer-Accounts | Concurrency | E090 E093 E094 E097 | Can sequencing decide this event? | No parallel double reservation | assessed |
| D035 | G001 | mechanism | limits | Payment-Rules | bank ceiling | E080 E082 E083 E089 | Can limits decide this event? | A customer ceiling cannot fund a queue | assessed |
| D043 | G008 | mechanism | limits | Payment-Rules | bank ceiling | E090 E093 E094 E097 | Can limits decide this event? | Independent field and bank cap | assessed |
| D036 | G001 | mechanism | investigation | Payment-Recovery | one investigation | E080 E082 E083 E089 | Can investigation decide this event? | Reuse case pattern without international timer | assessed |
| D044 | G008 | mechanism | investigation | Payment-Recovery | one investigation | E090 E093 E094 E097 | Can investigation decide this event? | A query cannot repair invalid input | assessed |
| D037 | G001 | mechanism | settlement | Ordinary-Transfers | Service settles | E080 E082 E083 E089 | Can settlement decide this event? | Compare actual commitment and receipt | assessed |
| D045 | G008 | mechanism | settlement | Ordinary-Transfers | Service settles | E090 E093 E094 E097 | Can settlement decide this event? | No interbank cover test at entry | assessed |
| D038 | G001 | mechanism | reconciliation | Ordinary-Transfers | bank exposure | E080 E082 E083 E089 | Can reconciliation decide this event? | Check prior remedy first | assessed |
| D046 | G008 | mechanism | reconciliation | Ordinary-Transfers | bank exposure | E090 E093 E094 E097 | Can reconciliation decide this event? | No journal on failure | assessed |
| D039 | G001 | mechanism | authority | Ordinary-Transfers | verified authority | E080 E082 E083 E089 | Can authority decide this event? | No collection from a late result | assessed |
| D047 | G008 | mechanism | authority | Ordinary-Transfers | verified authority | E090 E093 E094 E097 | Can authority decide this event? | Authenticate before disclosing reason | assessed |

## Resolution Questions

| Question | Gap | Kind | State | Evidence | Precise question | Observable outcome | Forbidden inference or effect | Inconclusive when | Next step or reopening condition |
|---|---|---|---|---|---|---|---|---|---|
| Q015 | G001 | operational | conditional | E080 E082 E083 E084 | What does the payer know at B? | Trace only if neither final outcome known | Do not change settlement | No delivery log | Reopen on operator change |
| Q016 | G008 | operational | conditional | E090 E094 E097 | Which gate fails first in the existing sequence? | Field scale before funds | No rounding | Scale missing | Recheck on channel change |

## Implementation Evidence

| Study | Gap | Evidence | Method | Target and version | Documented capability | Limit or access condition |
|---|---|---|---|---|---|---|
| I024 | G001 | E089 | reference | Oracle 14.7.5 | Accounting status | No fictional B |
| I025 | G008 | E097 | reference | Solaris guide | Replay identity | No invalid scale precedence |
| I026 | G008 | E101 | open-source | GitHub 29 December 2026 | Invoice QR check | No bank admission |
| I027 | G008 | E101 | integration-test | GitHub 29 December 2026 | Screened public test leads | No paired test found |
| I028 | G008 | E097 | sandbox | Solaris public guide | Searched invalid amount and insufficient funds | No controlled fault pair established |
| I029 | G008 | E094 E090 | simulation | Fictional entry design | Controlled first failure | No approved build |

## Competing Hypotheses

| Hypothesis | Gap | Evidence | Alternative | Support or rationale | Counterevidence or counterexample | Regulatory fit | Financial and operational effects | Falsifier | Uncertainty |
|---|---|---|---|---|---|---|---|---|---|
| H005 | G008 | E094 E090 | Check precision before funds | Follows existing draft | Different client may validate funds first | Internal order only | Invalid amount, no hold | Insufficient funds first | Channel implementations unknown |
| H006 | G008 | E094 E090 | Check available funds first | Could detect certain shortage | Exposes balance-dependent reason for malformed amount | Cannot waive precision | Funds reason only, no booking | Invalid amount first | Channel implementations unknown |

## Experiment Plans

| Experiment | Gap | Hypotheses | Study | Setup | Steps | Observe | Forbidden | Inconclusive if | State | Run date | Evidence note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| X002 | G008 | H005 H006 | I029 | Reset authorized €0 balance and fresh key | Try €1.001, retry after restart, then €1.00 with €0 and €1 | First reason and posting history, equality reserves only valid amount | No malformed debit, duplicate or real transfer | Missing scale or hidden reason | planned | - | - |

## Research Expansion

| Step | Gap | Stage | Target | Evidence | Checked | Search or comparison | Finding and limits | State |
|---|---|---|---|---|---|---|---|---|
| P028 | G001 | domestic | BE FR | E085 E088 | 2026-12-29 | Compare bank timing and control disclosures | No combined fault exposed | checked |
| P029 | G001 | peers | DE | E086 | 2026-12-29 | Compare other domestic EUR service | Contract controls differ | checked |
| P030 | G001 | language | fr | E085 E088 | 2026-12-29 | virement SEPA / rejet tardif | Exclude collections and isolate account controls | checked |
| P031 | G001 | language | de | E086 | 2026-12-29 | SEPA-Überweisung / Ablehnung | Generic rules or unrelated instant terms insufficient | checked |
| P032 | G001 | footprint | Scope fictional trigger only | E080 E082 E083 E089 | 2026-12-29 | BE FR plus comparable euro peers | This review tests the specified lab sequence. No claim about market consensus. Widen for a real channel study | bounded |
| P033 | G001 | mechanism | D032 D033 D034 D035 D036 D037 D038 D039 K015 | E080 E082 E083 E089 | 2026-12-29 | Compare custody, identity, event order, approval, limits and journals | See [[Ordinary-Cases]] for distinguishing observations | checked |
| P034 | G001 | history | Dated editions | E080 E082 E083 E089 | 2026-12-29 | Check dates in [[Ordinary-Evidence]] | S170 and S160 separate decision and send | checked |
| P035 | G001 | authority | EU and national | E080 E082 E083 E089 | 2026-12-29 | EU Article 79 and EPC. See G014 for national limits | No commercial discretion from silence | checked |
| P036 | G001 | stop | Traceability only | E080 E082 E083 E089 | 2026-12-29 | Inspect operative clauses and paired traces | No market choice sought. Reopen on terms, changed profile, operator agreement or authorized tests | checked |
| P037 | G008 | domestic | BE FR | E095 E096 E100 | 2026-12-29 | Compare bank timing and control disclosures | No combined fault exposed | checked |
| P038 | G008 | peers | IE | E099 | 2026-12-29 | Compare other domestic EUR service | Contract controls differ | checked |
| P039 | G008 | language | fr | E095 E096 E100 | 2026-12-29 | virement SEPA / dépassement du plafond | Exclude collections and isolate account controls | checked |
| P040 | G008 | language | nl | E095 E096 E100 | 2026-12-29 | klassieke overschrijving / limiet | Generic rules or unrelated instant terms insufficient | checked |
| P041 | G008 | footprint | Scope fictional trigger only | E090 E093 E094 E097 | 2026-12-29 | BE FR plus comparable euro peers | This review tests the specified lab sequence. No claim about market consensus. Widen for a real channel study | bounded |
| P042 | G008 | mechanism | D040 D041 D042 D043 D044 D045 D046 D047 K017 K020 | E090 E093 E094 E097 | 2026-12-29 | Compare custody, identity, event order, approval, limits and journals | See [[Ordinary-Cases]] for distinguishing observations | checked |
| P043 | G008 | history | Dated editions | E090 E093 E094 E097 | 2026-12-29 | Check dates in [[Ordinary-Evidence]] | Cross-market check of different issuers in 2024 and 2025. No same-bank evolution inferred | checked |
| P044 | G008 | authority | EU and national | E090 E093 E094 E097 | 2026-12-29 | EU Article 79 and EPC. See G014 for national limits | No commercial discretion from silence | checked |
| P045 | G008 | stop | Traceability only | E090 E093 E094 E097 | 2026-12-29 | Inspect operative clauses and paired traces | No market choice sought. Reopen on terms, changed profile, operator agreement or authorized tests | checked |

## Resolution Attempts

| Attempt | Gap | Target | Checked | Status | Action and result | Alternative and result or next action | Evidence | Reopen when | Work revision |
|---|---|---|---|---|---|---|---|---|---|
| A124 | G001 | I024 | 2026-12-29 | limited | Oracle separates handoff and queue | STEP2 also leaves fictional alarm order to local design | E089 E083 | Operator delivery trace | d9de1913254820d47c7a3f4cd2c181f12c4b5ae93b75041a9072116443467e97 |
| A125 | G008 | I025 | 2026-12-29 | limited | Solaris identity checked | Field source alone cannot predict both failures | E097 E094 | Documented error priority | 0e0bf568891df8f23b2d48f885c14f25be68ee419b2225cecf2faf0f6bcbaf78 |
| A126 | G008 | I026 | 2026-12-29 | limited | QR generation excluded | Solaris reference lacks order of gates | E101 E097 | New bank validation source | 0e0bf568891df8f23b2d48f885c14f25be68ee419b2225cecf2faf0f6bcbaf78 |
| A127 | G008 | I027 | 2026-12-29 | limited | No paired integration result found | Compare first failure predictions in X002 | E101 E094 | Dual fault fixture | 0e0bf568891df8f23b2d48f885c14f25be68ee419b2225cecf2faf0f6bcbaf78 |
| A128 | G008 | I028 | 2026-12-29 | limited | No controlled combination shown | GitHub examples do not demonstrate a bank gate | E097 E101 | Published sandbox control | 0e0bf568891df8f23b2d48f885c14f25be68ee419b2225cecf2faf0f6bcbaf78 |
| A129 | G008 | X002 | 2026-12-29 | authorization | No authorized build or execution | Compared H005 and H006 analytically in public cases | E094 E090 | Isolated approved implementation | 0e0bf568891df8f23b2d48f885c14f25be68ee419b2225cecf2faf0f6bcbaf78 |
