# Implementation evidence

Only the documented behavior below was inspected. No institution was contacted and no sandbox was exercised. Use [[Blocker-Resolution]] for provenance rules.

| Study | Gap | Evidence | Method | Target and version | Documented capability | Limit or access condition |
|---|---|---|---|---|---|---|
| I001 | G002 | E010 | support | BNP Paribas Fortis instant transfer FAQ checked 2026-12-28 | Published account-level daily limit | No observable timeout injection or unresolved counter in this FAQ |
| I002 | G002 | E011 | reference | Solaris SEPA Instant Limits documentation checked 2026-12-28 | Describes successful usage and remaining amount by UTC day | No proof of admission behavior under missing confirmation. No access assumed |
| I003 | G002 | E001 E003 | simulation | Fictional BE and FR comparison design v1 | Proposed controllable clock and isolated order histories | Design only. Self-authored behavior cannot validate external practice |
| I004 | G002 | E034 | sandbox | ClearBank EU guide 2026-12-28 | Simulate a delayed outbound result | Customer counter managed by client |
| I005 | G002 | E035 E011 | sandbox | Solaris guides 2026-12-29 | Success, rejection and unresolved READY_FOR_CLEARING cases plus daily usage and limit failure reason | Partner access needed. No restoration of the first amount while unresolved and no documented second-order outcome |
| I006 | G002 | E036 | reference | Mambu configuration 2026-12-28 | Incoming rejection timer | Wrong direction |
| I007 | G002 | E037 | open-source | Mandas Core edfac6a | Public description of simulated transfers | No source files to inspect in pinned tree |
| I008 | G002 | E038 | integration-test | ScalaScript fb05dec | Proposed timeout and test coverage | No matching published test trace located |
| I009 | G002 | E042 | reference | Oracle Banking Payments Cloud Service 14.8.2.0.0 | Deposit system amount block, configurable accounting and investigation | No identified post-restoration retail limit test in inspected passages |
| I010 | G002 | E043 | reference | Marqeta Instant Card Transfers 2026-12-28 | Pending transfers count toward rolling 24-hour maximum | Analogy only. No SCT Inst restoration event |
| I011 | G002 | E047 | reference | KBC, Belgian retail instant transfer FAQ checked 2026-12-28 | Unknown status followed by final notification. Customer transaction limit at account level applies across channels. | No daily counter transition during silence |
| I012 | G002 | E048 | reference | Banque Populaire Occitane, French deposit account amendment effective 9 October 2025 checked 2026-12-28 | Releases reserved funds without confirmation at ten seconds. Remote banking ceilings are addressed separately. | Historical amendment, no post-restoration admission formula |
| I013 | G002 | E049 | reference | Belfius, Belgian retail payment limits checked 2026-12-28 | Global limit across accounts includes instant transfers. Additional instant-specific daily or transaction setting available. | Scope of the additional counter cannot be inferred from the global control |
| I014 | G002 | E050 | reference | Ballina Credit Union, Irish member terms for SCT Inst from October 2025 checked 2026-12-28 | Describes restoration after ten seconds and reserves a right to debit on later confirmed success and payment. | Irish contractual example only. No BE or FR collection authority or pending cap rule |
| I015 | G002 | E055 | reference | OTP banka SI October 2026 consumer terms p. 21 checked 2026-12-28 | Return then reserve again under authorization for up to 24 hours | No daily usage transition or observation of effective access |
| I016 | G002 | E056 | reference | BKS Bank Slovenia SI October 2025 consumer terms pp. 25–26 checked 2026-12-28 | New reservation for up to 24 hours | Historical edition only. No second admission rule |
| I017 | G002 | E057 | reference | BKS Bank Slovenia SI June 2026 definition and §3.6.3.1 checked 2026-12-28 | Daily sum refers to executed payments across account channels | No pending gate identified. Earlier reservation language unconfirmed in this section |
| I018 | G002 | E058 | reference | Primorska hranilnica Vipava SI October 2025 consumer terms before §9.3 checked 2026-12-28 | Conditional return language and authorization to reserve again pending result | No comparable duration or daily admission outcome established |
| I019 | G002 | E059 | reference | DKB DE business account FAQ on instant limits checked 2026-12-28 | General transfer or file limit first and additional account limit across channels | Business setting only. No pending daily comparison |
| I020 | G002 | E063 | reference | Oracle Banking Digital Experience 25.1.2 table 5-3 checked 2026-12-28 | Available and used amounts and counts for transactions and groups | Display only. No attribution of pending daily usage or linkage to the deposit hold. |
| I021 | G014 | E076 | reference | Oracle SCT 14.7.5 | Accounting queue. A network reject posts automatic reversal entries | Silent on missing proof. No national liability trigger from status |
| I022 | G014 | E077 | integration-test | Public GitHub search 29 December 2026 | Candidate screening for delayed reject and reimbursement | No matching test in screened results |
| I023 | G014 | E078 | sandbox | Solaris public SCT guide 29 December 2026 | Reference for retries | Public guide lacks paired fault and remedy control |
| I024 | G003 | E152 | reference | DDB January 2020 | Individual records, corrections and linked retries | No current bank acknowledgment or tested channel |
| I025 | G003 | E153 | support | SMART launch notice | Electronic submission path | No proof of payment execution or accepted declaration |
| I026 | G004 | E182 | reference | PMPG May 2025 scenario 2 | Two return messages after intermediary settlement | No tested FX allocation |
| I027 | G007 | E214 E217 | open-source | Fineract 1.16.1 and outbox comparator | Schedule deletion and local durability comparison | No integrated R4 exit proof |
| I028 | G007 | E212 E218 | open-source | TigerBeetle 0.18.2 | Post and void tests | No recipient gate |
| I029 | G007 | E213 | integration-test | Mojaloop v21.0.8 | Payee abort notification test source | No origin pause in cited case |
| I030 | G007 | E215 | reference | Oracle ACH G53888-02 | Cancellation preference | Different rail and unknown worker cut |
| I031 | G007 | E216 | sandbox | Mambu Payments API rolling capability search | Scheduled gateway execution | No inspected public crash injection and independent egress control |
| I032 | G014 | E676 | open-source | Public web search 31 December 2026 | Search for an open program that handles an ordinary transfer without a result up to the refund | No such program in the results. A program could not show when the money is owed |
| I033 | G014 | E065 E105 E121 E577 | simulation | Fictional comparison of the choices for one €50, design of 31 December 2026 | Same payment under each hypothesis, with the money of payer, bank and payee after each result | Design only. It shows what a choice costs and not what the law asks |
