# Ordinary credit transfer evidence

Checked 2026-12-29 for immediate single electronic consumer EUR payments between fictional BE and FR credit institutions, both directions, no conversion, provider initiation, paper, future date, fee or negotiated shorter cycle. Documentary comparison only. See [[Ordinary-Audit]] and [[Ordinary-Transfers]].

S160 [EPC125-05 SCT 2025 v1.2 effective 30 September 2026](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC125-05%202025%20SCT%20Rulebook%20version%201.2.pdf), §§4.2–4.4. Participant calendars, disclosed cut-offs and D+1 bank credit. CT‑01.02 checks authenticity and IBAN plausibility. CT‑01.03 places debit on or after D before sending. CT‑01.04 supplies payee information. See the exceptions below.

S161 [EBA CLEARING STEP2-T settlement, rolling](https://www.ebaclearing.eu/services-sepa-payments/step2-t/settlement/), Background and key features. Cycle and continuous models coexisted to July 2022. On TARGET days bilateral payment orders queue for liquidity with optimisation. S045 also describes failed settlement instruction resubmission. Neither establishes strict FIFO, three windows, customer resubmission or the lab alarm.

S162 [Bundesbank November 2026 Verfahrensregeln SCT v1.0](https://www.bundesbank.de/resource/blob/602818/5c850349e3cbf8bb2f64f60133ae84da/472B63F073F071307366337C94F8C870/2026-11-15-verfahrensregeln-ueberweisungen-sepa-data.pdf), pp. 21, 28–29. The German service does not use the standard pre-settlement Reject for already credited delivery. Its SCL validation report is its own variant. Do not turn a file report into an item verdict on another service.

S163 [Oracle Banking Payments SCT 14.7.5 G15796-01 September 2024](https://docs.oracle.com/cd/G15796_01/PDF/User_Guides/Oracle-Banking-Payments_Modules/SEPA_Credit_Transfer.pdf), Accounting Handoff Status, Accounting Queue and SCT Message Versions. Accounting can have its own queue and version settings. A network status alone cannot prove an applied customer correction. Documentation only.

S164 [Banque de France Le virement SEPA, rolling](https://www.banque-france.fr/index.php/fr/a-votre-service/particuliers/mieux-connaitre-moyens-paiement/virement-sepa), Délai and plafond passages. One business day from receipt for classic electronic transfers and possible online limits. Do not use its country count as a scheme register.

S165 [KBC Mobile Betalen FAQ, rolling](https://www.kbc.be/particulieren/nl/product/betalen/zelf-bankieren/met-je-smartphone/mobile/kbc-mobile-faqs/betalen.html), Klassieke overschrijving, up to a bank working day. Separate authority for a future speed fallback. No implied rerouting.

S166 [BoursoBank délai de réception, rolling](https://www.boursobank.com/aide-en-ligne/banque/virement/virement-sepa-classique/question/quel-est-le-delai-de-reception-d-un-virement-classique-25353393), Friday example and advice after 1–3 working days concern customer visibility and proof requests. This does not extend D+1.

S167 [ING Germany Überweisungen FAQ, rolling](https://www.ing.de/hilfe/zahlungsverkehr/ueberweisen/ueberweisungen/), Standard selection and wrong IBAN or closed account passages. A possible later automatic return differs from compensation for unknown execution.

S168 [Belfius Règlement Général registered 18 December 2025](https://www.belfius.be/imagingservlet/GetDocument?id=EEPREGLARVPUBUNTIL_FR&src=mifid), §50 separates the payer bank’s proof of receipt, immediate reimbursement where liable and tracing on request. No specific unresolved midnight posting.

S169 [Crédit Agricole regional retail convention, 2018 file](https://www.credit-agricole.fr/content/dam/assetsca/cr868/npc/documents/informations-reglementaires/particuliers/convention_compte_particulier-2018.pdf), §3-2-1-3, mauvaise exécution. Prompt restitution, restoration where needed and tracing on request. Historical terms only, wrong identifiers treated separately.

S170 [EPC125-05 SCT 2023 v1.0](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2022-05/EPC125-05%202023%20SCT%20Rulebook%20version%201.0.pdf), CT‑01.03 and .03R already separate debit before sending from the next-day reject transmission bound. Historical cross-check only.

S171 [Légifrance L133-22 dated 5 August 2026](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000037294396/2026-08-05), Indexed excerpts support checking late value correction and restitution. Direct article and consolidated PDF retrieval failed. Do not certify current national law from excerpts.

## Which clock matters?

S038 confirms the 1.2 change from 1.1 concerns addresses only. Keep the address extension separate from profile constraints. S067 EPC115-06 v1.0 p. 22 field 2.19 sets EUR 0.01–999999999.99 inclusive with up to two fractional digits. Its dataset map pp. 6–7 and §2 govern exchange purposes in [[Payment-Messages]]. The field does not set channel limits, refusal order or a retail balance. No full schema check.

S160 §§4.2.1–3 and 4.3.2.1–2 distinguish the execution clock from a Reject sent preferably the same day and at latest the next banking business day after rejection. A D+1 refusal can therefore produce a D+2 transmission. This is neither a receipt deadline nor more execution time. Under CT‑01.03R repair and resend within execution time would be a new instruction with its own receipt. Otherwise notify and credit on agreed timing subject to applicable law. CT‑01.04R couples Return and funds within three banking business days after settlement. Use the original amount and path absent an agreed path exception. A voluntary send-back after credit is a new transfer.

S160 §§4.3.2.3–4 and 4.4 distinguish Recall, Request for Recall by the Originator and inquiry. Preserve execution date towards the CSM, debit date, request submission and responding bank receipt separately. A pre-settlement Recall follows CSM cancellation procedures. A positive post-settlement response needs debit authority, and scheme fees may apply. The lab excludes fee arrangements. Inquiry status follow-up is optional after the response deadline. A responder that already answered need not answer that reminder again.

## Liability and access

S077 PSD2 consolidation 17 January 2025 pp. 64–70, Articles 78–83 and 87–89, checked against the EUR-Lex PDF. Apply the electronic EUR timeline, full principal and immediate availability. Distinguish actual placement from deemed receipt. No early debit. Refusal needs a lawful basis and timely notice. Do not infer a right to refuse a conforming order from a configurable UI code. S051 Article 1 inserting 5c applies to both products as scoped in [[European-Credit-Transfers]].

Under Article 89(1), subject to Articles 71, 88(2)–(3) and 93, the direct payer bank bears liability unless it proves timely receipt by the payee bank. Where liable for non-execution or defective execution, refund without undue delay and restore as applicable with credit value no later than original debit. Where liable the payee bank must make funds available immediately and correct value. For delay the payer bank may request correction for its customer. Trace immediately on request without charge regardless of liability. Incorrect unique identifiers require the separate recovery efforts and cooperation of Article 88, subject also to verification duties. Do not infer a universal right of collection. Check charges and interest separately under Article 89(3).

See [[Ordinary-Liability]] for the subsequent national texts and notice analysis. S083 Belgian transposition of 19 July 2018, VII.48–50, VII.53, VII.55/2–3 supports separate refusal, proof, recovery and trace checks. Reproduction only. S171 has access limits. The subsequent review in [[Ordinary-Liability]] recovered L133-22 and checked the EU transition. Belgian amendment coverage, actual contract terms and the precise duty at missing proof remain open. A liability presumption is material even before a clearing answer. Neither a grace period nor an automatic universal midnight refund follows from the operator documentation. See G014 in [[Knowledge-Gaps]] and the jurisdiction checks in [[Ordinary-Liability]].

S172 [Belfius private payment execution FAQ, rolling](https://www.belfius.be/webapps/fr/selfcare/belfius/operations/Wanneer-overschrijving-uitgevoerd). Non-instant euro transfer to another bank, before 20:00 on working days. Check exceptions separately.

S173 [ING Germany price and service list, rolling](https://www.ing.de/preis-leistungsverzeichnis/?msockid=3317a251f3326691309bb4faf206674e). Annahmefrist, 18:00 on ING business days. Subsequent instructions shift for execution timing.

S174 [BoursoBank maximum transfer limit FAQ, rolling](https://www.boursobank.com/aide-en-ligne/banque/virement/generalites/question/quel-est-le-montant-maximum-du-plafond-de-virement-57927709). Default €15,000 per account. A general adjustable setting, no proof of field or refusal priority.
S160 §2.5 allows originator product risk limits. S097 Belfius digital limits aggregate across accounts for certain channels. Neither that practice nor S174 authorizes changing a concluded contract. S172 and S173 show two cut-offs, neither determines equality in the fictional 16:00 model.
S184 [Bank of Ireland 365 terms effective 8 February 2024](https://personalbanking.bankofireland.com/app/uploads/B365-Terms-and-Conditions-effective-8-February-2024.pdf) §§4.6–4.9 distinguish bank transaction and daily maxima, possible lower customer settings and receipt cut-off. S096 Banque Populaire Occitane amendment p. 2, clause c, also describes customer-adjustable monthly, daily and per-operation limits for ordinary and instant remote transfers. Historical contract evidence only. Neither establishes paired failure precedence or a general ordinary user entitlement.
S031 ISO FIToFICustomerCreditTransferV08 definition describes one or more instructions between agents. This confirms the need for per-item evidence even though the lab chooses one. See [[Payment-Messages]].
