# European credit transfers

Research checked 2026-12-28. Compared the legal duties for ordinary euro-area credit institutions with EPC processing rules and two operators' descriptions. Links below identify the editions used. These are documentary findings. No participant directory, live payment or scheme certification was tested.

## Who can reach whom?

The [EPC geographic list, EPC409-09 v8.0, 24 December 2025](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2025-12/EPC409-09%20EPC%20List%20of%20SEPA%20Scheme%20Countries%20v8.0.pdf) includes Belgium and France and excludes Morocco. A bank still needs scheme adherence and an operational route for the requested service. An IBAN, a euro balance or a BIC alone proves none of these. Check ordinary and instant reachability independently. A Moroccan customer using an account at a French bank poses a different routing question from a customer using an account at the Moroccan bank.

Use the 2025 [SCT v1.2, EPC125-05](https://www.europeanpaymentscouncil.eu/document-library/rulebooks/2025-sepa-credit-transfer-rulebook-version-12) and [SCT Inst v1.2, EPC004-16](https://www.europeanpaymentscouncil.eu/document-library/rulebooks/2025-sepa-instant-credit-transfer-rulebook-version-1-2) baselines. The EPC identifies address changes only from v1.1, so the detailed processing references below use the corresponding earlier text. See [[Payment-Messages]] for the different Swift transition.

## Before the payer authorizes

[Regulation (EU) 2024/886, Article 1](https://eur-lex.europa.eu/eli/reg/2024/886/oj) inserts Articles 5a–5d into Regulation 260/2012. For our Belgian and French banks offering ordinary euro credit transfers, assume in-scope payment accounts and individual electronic orders. Euro-area bank deadlines were 9 January 2025 for receiving instant payments and charge parity, 9 October 2025 for sending and verification of payee. Other institution types, bulk opt-outs and non-euro jurisdictions need separate analysis.

- Offer instant transfers through the same initiation channels. An instant transfer cannot cost more than the corresponding ordinary service. This does not guarantee free transfers. Let the payer set and change a daily or per-transaction instant limit before ordering. Refuse excess orders and explain how to change the limit. The [EPC instant overview, undated](https://www.europeanpaymentscouncil.eu/what-we-do/sepa-instant-credit-transfer) removes the old scheme-wide amount ceiling.
- For **both** products, check name against account identifier free of charge immediately after entry and before offering authorization. The requesting bank asks the responding bank through a separate verification service. A match permits proceeding, a close match presents the associated name, a mismatch warns of possible misdirection, and an unavailable check leaves identity unverified. Show the risk and let the payer decide. An independent fraud or account restriction may still block execution. A match neither reserves funds nor guarantees legitimacy. See [EPC VOP v1.1](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-03/EPC218-23%20v1.1%202026%20Verification%20Of%20Payee%20Scheme%20Rulebook_0.pdf) and [effective date, 20 September 2026](https://www.europeanpaymentscouncil.eu/news-insights/news/verification-payee-scheme-rulebook-updates-0).
- Article 5d requires checking users against applicable targeted EU financial restrictions immediately on changes and at least daily. For this specific check, avoid repeating the user screening during execution of each instant transfer. Other sanctions and fraud controls remain separate. No real screening is part of this lab.

## Ordinary SEPA Credit Transfer (SCT)

1. Establish receipt. Under [PSD2, Directive 2015/2366, Articles 78, 83 and 87](https://eur-lex.europa.eu/eli/dir/2015/2366/2015-12-23/eng), a non-business day or an order after the disclosed cut-off can move deemed receipt to the next business day. A future order has its own agreed date. Keep submission, receipt, requested execution, settlement, value date and availability distinct.
2. The payer's payment service provider (PSP) checks authority, account, balance and route. It submits an interbank credit transfer to a clearing and settlement mechanism (CSM). The CSM checks, routes and arranges settlement. The payee's PSP applies the incoming credit.
3. For this electronic EUR-to-EUR case, credit the payee PSP's account by the end of the business day following receipt. Make funds available immediately upon that credit in the eligible no-conversion case, with credit value date no later than the day of credit to the PSP. Example with no holidays and aligned calendars, Friday after cut-off means Monday receipt and Tuesday outer deadline. Earlier completion is possible.
4. [EBA CLEARING STEP2 SCT features, undated](https://www.ebaclearing.eu/services-sepa-payments/step2-sct/key-features/) describe scheduling and continuous gross settlement in central bank funds. Grouping instructions in a file does not imply net settlement. File validation proves neither individual execution nor customer availability.

### Exceptions and recovery

See [EPC125-05 v1.1 §4.3.2](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2025-09/EPC125-05%202025%20SCT%20Rulebook%20version%201.1.pdf), [return procedure §4.3.2.2](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2024-11/EPC125-05%202025%20SCT%20Rulebook%20version%201.0.pdf) and [EPC135-18 v6.0 reason guidance](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2024-11/EPC135-18%20v6.0%20Guidance%20on%20Reason%20Codes%20for%20SCT%20R-transactions.pdf). Use the applicable banking business calendar for interbank windows.

| Event | Initiator and deadline | Consequence |
|---|---|---|
| Reject | PSP or CSM before settlement | Report the reason against the instruction. No settled leg to unwind. |
| Return | Beneficiary PSP cannot apply settled funds, for example a closed account | Send back funds and linked return by three banking business days after settlement. Preserve both movements. |
| Recall | Originating PSP for duplicate or technical error within ten banking business days of execution, or fraudulent origination within 13 months | Receiving PSP responds within 15 banking business days of receipt. A positive response returns funds. A refusal leaves the original intact. |
| Request for recall by originator | Customer seeks recovery for another reason, original debit within the preceding 13 months | Separate request subject to recovery conditions and beneficiary agreement. Never promise recovery. |
| Inquiry | Payer reports non-receipt or asks about value date | Investigate the existing transfer. No new instruction follows from an inquiry. |

## Instant euro credit transfer (SCT Inst)

Service runs around the clock. Use [EPC timing summary](https://www.europeanpaymentscouncil.eu/what-we-do/epc-payment-schemes/sepa-instant-credit-transfer-sct-inst/sepa-instant-credit-transfer), [EPC004-16 v1.1 §§4.2.1–4.2.3](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2025-10/EPC004-16%202025%20SCT%20Instant%20Rulebook%20v1.1.pdf), [CT-01.11R through CT-01.13R](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2025-10/EPC004-16%202025%20SCT%20Instant%20Rulebook%20v1.1.pdf) and [Article 5a(4)–(5)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32024R0886). For immediate electronic orders record receipt at authorization with millisecond precision. Never restart elapsed time at a gateway.

| Elapsed from receipt | Meaning |
|---|---|
| 0 | Payer PSP immediately checks conditions and funds, reserves or debits and sends. |
| 5 s | Normal target for the payer PSP to receive a positive or negative result. Missing the target alone is no rejection. |
| 7 s | Beneficiary-side CSM must have the beneficiary PSP's response. If missing, apply the hard timeout and generate a negative result. A beneficiary PSP certain its response cannot arrive in time must withhold funds and respond negatively. |
| 9 s | Deadline for the result to reach the payer PSP under the scheme's exceptional path. |
| 10 s | Legal limit for availability and confirmation from the payee PSP. If the payer PSP lacks confirmation by then, immediately restore the payer account as if the transaction had not occurred and inform the payer. Keep investigating. |
| Later | Immediately notify the payer of a late positive or negative outcome. Further recovery after late success falls outside the scheme's prescribed handling. |

### Instant audit evidence · 2026-12-28

For R2 assume ordinary Belgian and French credit institutions, immediate electronic EUR orders, no conversion, package, paper, agreed future start or shorter bilateral timeout. S051 is the Official Journal act of 19 March 2024, Article 1 inserting Article 5a into Regulation 260/2012, pp. 9–11. Paragraphs 3 and 8 anchor receipt at the payer bank regardless of day and give the euro-area dates above. Authorization and receipt coincide in this simulation. Paragraph 4(b) permits reservation or debit. Under 4(c–e) check actual availability and confirmation separately, use the date of account credit as credit value date and notify the payer and any applicable initiation provider free of charge. The draft models direct orders only.

Paragraph 5 tests for **confirmation of availability received by the payer bank**. A negative result already dealt with by releasing the hold leaves nothing to restore again. Silence requires immediate restoration even if settlement later proves successful. Paragraph 6 governs user limits and excess notices. It gives no explicit counter transition for unresolved transfers in the text inspected.

S039 confirms that v1.2 took effect on 30 September 2026 with address-only changes. Use S050 v1.1 solely for unchanged processing. Steps 3–5 on p. 15 require certainty that the beneficiary service received the positive response before funds become usable. Final settlement processing is separate. Section 4.2.3 C–D also requires rejection when the next hop cannot be reached in time. Under CT-01.11R–13R preserve settlement certainty while awaiting a result and report late outcomes immediately. Further handling of late success is outside those steps. Section 4.4 permits investigation after nine seconds via the original path. Intermediaries check delivery, report proven non-delivery or retransmit a known result, otherwise pass the query onward for the beneficiary response. Respond immediately. No scheme retry count or completion deadline is specified. S068, EPC122-16 2025 v1.0 §2.8.1, maps this purpose to EPC dataset 07, distinct from recall follow-up. See [[Payment-Rules]] for the p. 18 field check. No full wire validation was attempted.

S069, [Commission implementation Q&A, 84-page edition](https://finance.ec.europa.eu/document/download/f597b1a5-2a7b-481d-882c-80fb1c5cc3d5_en), pp. 20–21 and questions 58, 60–61, 63–64, is interpretive guidance. A service could confirm on the payee bank’s behalf under an agreed arrangement. A settlement entry alone does not establish such authority. Allow no inquiry grace period or automatic retry after technical rejection. Account or customer scope is possible with one limit across channels. Older timelines in the questions describe earlier arrangements. These checks do not resolve national recovery rights or establish a complete amendment history. See [[Instant-Audit]].

A lost **client** response while the payer bank has confirmation does not trigger that bank restoration rule. A lost **interbank** result can. See [[Delayed-Confirmation]].

[ECB TIPS overview](https://www.ecb.europa.eu/paym/target/tips/html/index.en.html) and [TIPS UDFS R2026.NOV, instant payment transaction](https://www.ecb.europa.eu/paym/target/target-professional-use-documents-links/tips/shared/pdf/TIPS_UDFS_R2026.NOV_20260327_clean.pdf) describe final settlement in central bank money. TIPS reserves liquidity, forwards the instruction, then settles on acceptance or releases the reservation on failure. A participant's liquidity and its customer's balance are distinct. [EBA CLEARING RT1, service description](https://www.ebaclearing.eu/services-instant-payments/rt1/) is another instant system. Neither operator defines the scheme. [[Payment-Mesh]] models one path per product and omits actual membership, maintenance arrangements and interoperability.

### Entry and funding evidence · checked 2026-12-28

S037, EPC409-09 v8.0 p. 4, identifies BE and FR as EUR jurisdictions only. S041, the EPC overview under “No maximum amount”, removes the scheme ceiling. It does not remove user or field constraints. S051 pp. 10–12, Articles 5a(4)(a), 5b(2) and 5c(1)(a), (5) and (7), covers the direct electronic name and account case, timing, channel access, free verification and warning consequences. Use the OJ PDF for these provisions where S040 did not render. S042, EPC218-23 v1.1 pp. 12, 21–23 and 34, distinguishes results and limits disclosure of the returned name to close match. S043 confirms the 20 September 2026 transition. No API conformance, legal-entity identifier matching, initiation provider or bulk decision was assessed.

S053, ECB TIPS UDFS R2026.NOV §1.5.2.1, confirms reserve, forward, settle or release and subsequent advice in the reservation model. Exclude the separate model without reservation. S045, STEP2 SCT “Key features”, describes continuous gross settlement only for ordinary SCT. Neither source establishes lab journal design or the payer’s proof of usable funds. S050 p. 16 steps 7a–b address results within nine seconds. The lab explicitly proposes the accounting in the remaining interval to ten seconds in [[Instant-Transfers]].
See [[Ordinary-Evidence]] for the direct v1.2 process check, debit sequence, simultaneous return funding and separate liability review on 2026-12-29.
